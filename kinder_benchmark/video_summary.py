"""Refresh the gallery and dated generation summary from completed artifacts.

Run ``python -m kinder_benchmark.video_summary --posters`` after recording jobs
finish. This updates reports and optional new-video posters, never rollouts.
"""
import argparse
from collections import Counter
from datetime import datetime, timezone
import json
import os
from pathlib import Path

from .outcome_gallery import generate, read_json, atomic_write, slot_note

ROOT = Path(__file__).resolve().parents[1]
DIRECTORY = ROOT / 'vidoes'
REPORTS = ROOT / 'reports'
BEGIN = '<!-- current-replay:start -->'
END = '<!-- current-replay:end -->'


def seeds_text(seeds):
    return ', '.join(map(str, sorted(set(seeds)))) or 'None'


def report_link(video):
    return '../vidoes/' + video


def index_summary(filename, scope, expected_variants):
    path = REPORTS / 'video_seed_search' / filename
    data = read_json(path, {})
    records = data.get('records', [])
    successes = [r for r in records if r.get('terminated') is True]
    def canonical(environment):
        return environment if environment.startswith('kinder/') else 'kinder/' + environment

    finished = {canonical(environment) for environment in data.get('finished_variants', [])}
    for environment, status in data.get('variants', {}).items():
        if status.get('status', '').startswith('completed') or status.get('status') == 'success_found':
            finished.add(canonical(environment))
    planned = set(data.get('settings', {}).get('seeds', []))
    for environment in expected_variants:
        checked = {r.get('seed') for r in records if r.get('environment') == environment}
        if planned and planned <= checked or any(r.get('environment') == environment for r in successes):
            finished.add(environment)
    return {'filename': filename, 'scope': scope, 'records': records, 'successes': successes,
            'finished': sorted(finished), 'pending': sorted(set(expected_variants) - finished),
            'settings': data.get('settings', {})}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--skip-gallery', action='store_true')
    parser.add_argument('--posters', action='store_true', help='Extract posters for new selected videos only')
    args = parser.parse_args()
    if args.skip_gallery:
        gallery = read_json(DIRECTORY / 'outcomes.json')
        if not gallery:
            parser.error('Generate outcomes.json first or omit --skip-gallery')
    else:
        gallery = generate(DIRECTORY, REPORTS / 'latest_failure_audit.json', REPORTS / 'existing_video_inventory.json', posters=args.posters)
    audit = read_json(REPORTS / 'latest_failure_audit.json')
    summary = gallery['summary']
    stamp = datetime.now(timezone.utc).isoformat(timespec='seconds')
    variants = gallery['variants']
    missing_success = [r for r in variants if r['success'] is None]
    missing_failure = [r for r in variants if r['failure_required'] and r['failure'] is None]
    selected = [r[k] for r in variants for k in ('success', 'failure') if r[k] is not None]
    current_failures = [v for v in selected if not v['original'] and v['outcome'] == 'failure']
    outcomes = Counter(v['failure_kind'] for v in current_failures)
    no_latest_success = [r['environment'] for r in audit['variants'] if not r['success_seeds']]
    scopes = [
        index_summary('index.json', 'Initial seven-variant search, seeds 3–5', no_latest_success),
        index_summary('extended_index.json', 'Bed right arm, wheelchair left leg and cupboard12, seeds 6–12', [
            'kinder/LimbRepositioning3D-bed-right-arm-v0', 'kinder/LimbRepositioning3D-wheelchair-left-leg-v0',
            'kinder/SortClutteredBlocks3D-o12-sort_the_blocks_into_the_cupboard-v0']),
        index_summary('scoop_extended_index.json', 'Final ScoopPour50/100 search, seeds 6–7 only', [
            'kinder/ScoopPour3D-o50-v0', 'kinder/ScoopPour3D-o100-v0']),
    ]
    locks = sorted(str(p.relative_to(ROOT)) for directory in (DIRECTORY, ROOT / '.venv/video_staging')
                   for p in directory.glob('**/*.recording.lock'))
    unmatched_logs = sorted(str(p.relative_to(ROOT)) for p in (REPORTS / 'video_seed_search').glob('*.log')
                            if not p.with_suffix('.json').is_file())
    pending = sum(len(scope['pending']) for scope in scopes)
    lines = ['# Benchmark video generation summary', '', f'Updated **{stamp}** from completed files. This report is rerunnable and describes a snapshot; unfinished jobs are listed below.', '',
             f"**{summary['success_videos']} of 125 variants have a verified success video. {summary['failure_videos']} of {summary['failure_slots']} documented/new failure slots have a verified failure video.**", '',
             f"All **{summary['original_videos_reused']} original complete videos** are reused. The gallery currently selects **{summary['new_videos_selected']} newly generated videos**, for {len(selected)} selected clips total.", '',
             '[Interactive gallery](../vidoes/outcomes.html) · [All 125 variants and coverage gaps](../vidoes/OUTCOMES.md) · [Structured gallery](../vidoes/outcomes.json) · [Latest stored failure audit](latest_failures.md).', '',
             '## Latest stored evaluation', '',
             'The [stored full-suite evaluation](planner_results_all_variants.md) remains **344 successes and 31 failures in 375 scenes**, across 125 variants and 33 families. Its failures affect **16 variants**: **19 action limits**, **12 scene timeouts**, and **zero runtime errors**. It used seeds 0–2, 7,000 actions, and a 420-second scene timeout.', '',
             'These figures have not been replaced by the new replay outcomes. The videos are selected demonstrations, not a newly balanced full-suite evaluation.', '',
             '## Current recordings and replay outcomes', '',
             f"The selected new failure recordings contain {outcomes.get('step_limit', 0)} action-limit failures, {outcomes.get('scene_timeout', 0)} computation-timeout failures, and {outcomes.get('environment_truncation', 0)} other environment truncations. Success labels require `episode.terminated == true`.", '',
             'New computation limits include reset, agent construction, planning, action validation and simulation, excluding rendering and encoding. The reused ScoopPour100 seed-0 failure clip keeps its original **1,000-action budget with no recorded timeout**; it is not relabelled as a replay of the latest 7,000-action/420-second evaluation.', '',
             '### Historical failed seeds that succeeded on replay', '']
    discrepant_variants = []
    for row in variants:
        recovered = [d for d in row.get('replay_discrepancies', []) if d['actual_outcome'] == 'success']
        if not recovered:
            continue
        discrepant_variants.append(row)
        evidence = '; '.join(f"seed {d['seed']} → success after {d['steps']:,} actions" for d in recovered)
        lines.append(f"- **{row['name']}:** {evidence}. Current successful seeds: {seeds_text(row['current_success_seeds'])}. Current failed seeds: {seeds_text(row['current_failed_seeds'])}.")
        evidence_links = []
        for d in recovered:
            path = (DIRECTORY / d['report']).resolve()
            evidence_links.append(f"[Seed {d['seed']} episode]({Path(os.path.relpath(path, REPORTS)).as_posix()})")
        lines.append('  ' + ' · '.join(evidence_links))
    if not discrepant_variants:
        lines.append('No completed current replay of a documented failed seed has succeeded yet.')
    lines += ['', 'A successful rerun is never published or labelled as a failure. Supplementary episode reports also count as replay evidence when a duplicate success video stays in staging instead of being added to `vidoes`.', '',
              '## Success-video gaps', '', '| Variant | Stored failed seeds | Current failed seeds | Current successful seeds |', '| --- | --- | --- | --- |']
    for row in missing_success:
        lines.append(f"| {row['name']} | {seeds_text(row['latest_failure_seeds'])} | {seeds_text(row['current_failed_seeds'])} | {seeds_text(row['current_success_seeds'])} |")
    if not missing_success:
        lines.append('| None — every variant has a verified success video | — | — | — |')
    if missing_success and all(not row['current_success_seeds'] and not row['latest_success_seeds'] for row in missing_success):
        gap_note = 'No success was found for these variants in the completed trials. This does not establish that the tasks cannot be solved.'
    elif missing_success:
        gap_note = 'The table lists completed trials for each video gap. Any known successful seed still needs a completed recording.'
    else:
        gap_note = 'Every variant has a verified success video.'
    lines += ['', gap_note, '',
              '## Failure-video gaps', '']
    if missing_failure:
        for row in missing_failure:
            lines.append(f"- **{row['name']}:** {slot_note(row, 'failure')}")
    else:
        lines.append('All documented/new failure slots have a validated recording.')
    lines += ['', '## Bounded additional seed searches', '', '| Search | Completed episodes | Successful episodes | Finished variants | Pending variants |', '| --- | ---: | ---: | ---: | --- |']
    for scope in scopes:
        links = f"[{scope['scope']}](video_seed_search/{scope['filename']})"
        lines.append(f"| {links} | {len(scope['records'])} | {len(scope['successes'])} | {len(scope['finished'])} | {', '.join(v.removeprefix('kinder/') for v in scope['pending']) or 'None'} |")
    lines += ['', 'All three bounded searches use the unchanged current planner, a 7,000-action limit, and a 420-second timeout. Each variant stops when a success is found. The final ScoopPour extension ends at seed 7; no additional seeds are implied.', '']
    for scope in scopes:
        for candidate in scope['successes']:
            lines.append(f"- **{candidate['environment'].removeprefix('kinder/')}**, seed {candidate['seed']}: success after {candidate['steps']:,} actions ([episode]({Path(os.path.relpath(ROOT / candidate['report'], REPORTS)).as_posix()})).")
    lines += ['', '## Pending or incomplete artifacts', '']
    if not locks and not unmatched_logs and not pending:
        lines.append('No recording lock, unfinished bounded search, or search log without a final episode report remains in this snapshot.')
    else:
        lines.extend(['These entries must be refreshed after completion; a log without an episode report can be running or interrupted.', ''])
        lines += [f'- Recording lock: `{path}`' for path in locks]
        lines += [f'- Search log without final JSON: `{path}`' for path in unmatched_logs]
        if pending:
            lines.append(f'- Bounded search variants still pending: {pending}.')
    preservation = gallery['preservation']
    lines += ['', '## Validation and preservation', '',
              f"**{preservation['unchanged']}/{preservation['total']} original SHA-256 hashes unchanged.** Original metadata unchanged: **{preservation['metadata_unchanged']}**. All selected MP4s pass decoded-frame-count validation against their episode reports; unchanged files reuse that validation only after their SHA-256 hashes match.", '',
              'The original 30 complete videos, original README/index, video sidecars, logs, posters and the pre-existing partial clip are preserved. The partial clip is excluded from coverage. Planner code is unchanged.', '',
              'To refresh this summary, the gallery, and the dated replay note:', '',
              '```bash', '.venv/bin/python -m kinder_benchmark.video_summary --posters', '```', '']
    atomic_write(REPORTS / 'video_generation_summary.md', '\n'.join(lines))

    replay = [BEGIN, '', '## Current replay update', '', f'**Updated {stamp}.** This dated section is a current artifact snapshot. The stored full-suite results above remain unchanged: 31 failures across 16 variants.', '',
              f"The gallery currently has **{summary['success_videos']}/125 success videos** and **{summary['failure_videos']}/{summary['failure_slots']} failure videos**, with all **{summary['original_videos_reused']} original complete clips reused**. See the [generation summary](video_generation_summary.md) for pending work, exact searched seeds, and budgets.", '']
    for row in discrepant_variants:
        recovered = [d for d in row['replay_discrepancies'] if d['actual_outcome'] == 'success']
        descriptions = '; '.join(f"seed {d['seed']} now succeeds in {d['steps']:,} actions" for d in recovered)
        replay.append(f"- **{row['name']}:** {descriptions}. Current successful seeds: {seeds_text(row['current_success_seeds'])}; current failed seeds: {seeds_text(row['current_failed_seeds'])}. No successful replay is labelled as a failure.")
    replay += ['', f"**{len(missing_success)} variants still lack a verified success video** in this snapshot: " + (', '.join('`' + r['name'] + '`' for r in missing_success) or 'none') + '.', '',
               'The new seed searches and video replays are separate from the stored comprehensive evaluation. In particular, new computation timeouts exclude rendering and encoding, and the reused ScoopPour100 failure retains its original 1,000-action budget.', '', END]
    latest = REPORTS / 'latest_failures.md'
    content = latest.read_text()
    if BEGIN in content:
        before, remainder = content.split(BEGIN, 1)
        after = remainder.split(END, 1)[1] if END in remainder else ''
        content = before.rstrip() + '\n\n' + '\n'.join(replay) + after
    else:
        content = content.rstrip() + '\n\n' + '\n'.join(replay) + '\n'
    atomic_write(latest, content)
    print(json.dumps({'updated_at': stamp, 'success_videos': summary['success_videos'],
                      'failure_videos': summary['failure_videos'], 'failure_slots': summary['failure_slots'],
                      'missing_success_variants': len(missing_success), 'replay_discrepancy_variants': len(discrepant_variants),
                      'recording_locks': len(locks), 'search_variants_pending': pending,
                      'original_files_preserved': preservation['all_preserved']}, indent=2))


if __name__ == '__main__':
    main()
