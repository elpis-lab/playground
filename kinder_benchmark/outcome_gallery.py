"""Index completed outcome recordings without modifying source videos or reports.

Run ``python -m kinder_benchmark.outcome_gallery`` again as recordings finish.
Only the three gallery outputs and optional new-video poster images are written.
"""

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from fractions import Fraction
import hashlib
from html import escape
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
from urllib.parse import quote

PROJECT = Path(__file__).resolve().parents[1]


def read_json(path, default=None):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return default


def read_seed_report(path):
    """Read reported unsolved seeds without treating unfinished variants as solved."""
    if not path.is_file():
        return {}
    contents = path.read_text()
    sections = dict(re.findall(r'^### ([^\n]+)\n(.*?)(?=^### |\Z)',
                               contents, flags=re.MULTILINE | re.DOTALL))
    records = {}
    for line in contents.splitlines():
        match = re.match(r'^\| \[([^]]+)\]\(([^)]+)\) \|', line)
        if not match:
            continue
        name, anchor = match.groups()
        columns = [part.strip() for part in line.split('|')]
        if len(columns) < 8 or not columns[2].isdigit():
            continue
        runs, successes = int(columns[2]), int(columns[3])
        section = sections.get(name, '')
        failed = re.search(r'^\*\*Unsolved seeds\*\* ([\d, ]+)$', section, re.MULTILINE)
        seeds = [int(seed.strip()) for seed in failed.group(1).split(',')] if failed else []
        if len(seeds) != len(set(seeds)) or len(seeds) != runs - successes:
            raise ValueError(f'Failed seed list does not match the report totals for {name}')
        records['kinder/' + name] = {
            'completed_runs': runs, 'successes': successes,
            'failure_seeds': seeds, 'scene_timeouts': int(columns[6]),
            'errors': int(columns[7]), 'anchor': anchor,
        }
    return records


def failed_seed_caption(row):
    """Show the full source seed list beneath each video for that variant."""
    report = row.get('report_300')
    if not report or not report['failure_seeds']:
        return ''
    seeds = ', '.join(map(str, report['failure_seeds']))
    source = escape(quote(report['source']) + report['anchor'], quote=True)
    return (f'<details class="failed-seeds" open><summary><strong>Failed seeds in the 300-seed report</strong>'
            f' · {len(report["failure_seeds"])} / {report["completed_runs"]} completed runs</summary>'
            f'<p class="seed-list">{seeds}</p>'
            f'<p class="meta">Source: <a href="{source}">planner_results_300.md</a>. '
            'This list describes the source evaluation; the video shows one replay.</p></details>')


def digest(path):
    sha = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            sha.update(block)
    return sha.hexdigest()


def relative(path, base):
    return Path(os.path.relpath(path, base)).as_posix()


def variant_anchor(environment):
    """Stable fragment identifier for a registered benchmark variant."""
    return environment.removeprefix('kinder/').lower()


def preserve_originals(inventory, root):
    results = []
    for original in inventory.get('original_files', []):
        path = root / original['path']
        if not path.is_file():
            results.append({'path': original['path'], 'status': 'missing'})
            continue
        stat = path.stat()
        same = digest(path) == original['sha256']
        results.append({'path': original['path'], 'status': 'unchanged' if same else 'content_changed',
                        'mtime_unchanged': stat.st_mtime_ns == original.get('mtime_ns'),
                        'size_unchanged': stat.st_size == original.get('size_bytes')})
    return {'method': 'SHA-256 of every original file against reports/existing_video_inventory.json',
            'total': len(results), 'unchanged': sum(r['status'] == 'unchanged' for r in results),
            'all_preserved': bool(results) and all(r['status'] == 'unchanged' for r in results),
            'metadata_unchanged': all(r.get('mtime_unchanged') and r.get('size_unchanged') for r in results),
            'files': results}


def probe_video(path):
    command = ['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-count_frames',
               '-show_entries', 'stream=codec_name,width,height,avg_frame_rate,nb_frames,nb_read_frames,duration:format=duration',
               '-of', 'json', str(path)]
    result = subprocess.run(command, text=True, capture_output=True, timeout=300)
    if result.returncode or result.stderr.strip():
        raise ValueError('ffprobe decode validation failed: ' + result.stderr.strip()[:300])
    data = json.loads(result.stdout)
    stream = data['streams'][0]
    frames = int(stream['nb_read_frames'])
    fps = float(Fraction(stream['avg_frame_rate']))
    if frames <= 0 or fps <= 0 or stream['width'] <= 0 or stream['height'] <= 0:
        raise ValueError('Video has no readable frames or invalid dimensions/frame rate')
    if stream.get('nb_frames', 'N/A') != 'N/A' and int(stream['nb_frames']) != frames:
        raise ValueError('Decoded frame count differs from the MP4 frame count')
    duration = data.get('format', {}).get('duration') or stream.get('duration')
    return {'frames': frames, 'fps': fps, 'dimensions': [stream['width'], stream['height']],
            'duration_seconds': float(duration),
            'codec': stream['codec_name'], 'validation': 'ffprobe -count_frames'}


def scan_video(path, directory, root, original_by_name, previous_by_name, refresh):
    report = path.with_suffix('.json')
    base = {'video': path.name, 'report': report.name, 'original': path.name in original_by_name}
    if '.partial.' in path.name:
        return {**base, 'valid': False, 'issues': ['Incomplete partial recording; excluded']}
    data = read_json(report)
    if not isinstance(data, dict):
        return {**base, 'valid': False, 'issues': ['No complete JSON sidecar yet']}
    episodes = data.get('episodes', [])
    if data.get('agent') != 'planner' or not isinstance(episodes, list) or len(episodes) != 1 or not isinstance(episodes[0], dict):
        return {**base, 'valid': False, 'issues': ['Expected one planner episode in the sidecar']}
    episode = episodes[0]
    recording = data.get('recording') or {}
    if not isinstance(recording, dict):
        return {**base, 'valid': False, 'issues': ['Malformed recording metadata']}
    try:
        steps = int(episode['steps'])
        seed = int(episode['seed'])
        if steps < 0 or seed < 0:
            raise ValueError('Negative seed or step count')
        stat = path.stat()
        sha = digest(path)
        cached = previous_by_name.get(path.name)
        original = original_by_name.get(path.name)
        if not refresh and cached and cached.get('valid') and cached.get('sha256') == sha:
            probe = {k: cached[k] for k in ('frames', 'fps', 'dimensions', 'duration_seconds', 'codec', 'validation')}
            probe['validation'] = 'Cached ffprobe result; SHA-256 unchanged'
        elif not refresh and original and original.get('complete') and original.get('sha256') == sha:
            probe = {k: original[k] for k in ('frames', 'fps', 'dimensions', 'duration_seconds')}
            probe['codec'] = original['ffprobe']['streams'][0]['codec_name']
            probe['validation'] = 'Original ffprobe result; SHA-256 unchanged'
        else:
            probe = probe_video(path)
        expected_frames = steps + round(3 * probe['fps'])
        if probe['frames'] != expected_frames:
            raise ValueError(f"Expected {expected_frames} frames from episode, decoded {probe['frames']}")
        if recording.get('fps') is not None and abs(float(recording['fps']) - probe['fps']) > 0.001:
            raise ValueError('Frame rate differs from recording metadata')
        if episode.get('terminated') is True:
            outcome, kind = 'success', 'success'
        elif data.get('actual_outcome') in ('recording_cutoff', 'source_timeout_cutoff'):
            outcome, kind = 'incomplete_recording', data['actual_outcome']
        elif episode.get('timed_out') is True:
            outcome, kind = 'failure', 'scene_timeout'
        elif episode.get('truncated') is True or steps >= data.get('max_steps', float('inf')):
            outcome, kind = 'failure', 'step_limit' if steps >= data.get('max_steps', float('inf')) else 'environment_truncation'
        else:
            outcome, kind = 'incomplete_recording', 'unknown_stop'
        poster = path.with_suffix('.jpg')
        if not poster.is_file():
            poster = directory / (path.stem + '.poster.jpg')
        return {**base, 'environment': data['environment'], 'seed': seed, 'steps': steps,
                'outcome': outcome, 'failure_kind': None if outcome == 'success' else kind,
                'expected_outcome': data.get('expected_outcome'),
                'actual_outcome': data.get('actual_outcome'),
                'terminated': episode.get('terminated') is True, 'timed_out': episode.get('timed_out') is True,
                'max_steps': data.get('max_steps'), 'timeout_seconds': data.get('timeout_seconds'),
                'recording': recording, 'poster': poster.name if poster.is_file() else None,
                'sha256': sha, 'size_bytes': stat.st_size, 'mtime_ns': stat.st_mtime_ns,
                'valid': True, 'issues': [], **probe}
    except (KeyError, IndexError, TypeError, ValueError, OSError, subprocess.TimeoutExpired) as exc:
        return {**base, 'valid': False, 'issues': [str(exc)]}


def read_comparisons(path, root, videos, registered):
    """Validate explicitly selected historical-failure / same-seed success pairs.

    The optional manifest is {"schema_version": 1, "comparisons": [...]}, with
    environment, before_video, after_video, and evaluation_report in each entry.
    Video names are flat filenames; evaluation_report is relative to the repo.
    Outcomes and seeds come from validated rollout sidecars, never the manifest.
    """
    if not path.is_file():
        return {}
    manifest = read_json(path)
    if (not isinstance(manifest, dict) or manifest.get('schema_version') != 1
            or not isinstance(manifest.get('comparisons'), list)):
        raise ValueError('Malformed planner comparison manifest; expected schema_version 1 and comparisons list')
    by_name = {video['video']: video for video in videos}
    comparisons = {}
    for entry in manifest['comparisons']:
        if not isinstance(entry, dict):
            raise ValueError('Each planner comparison must be an object')
        env_id = entry.get('environment')
        if not isinstance(env_id, str) or env_id not in registered or env_id in comparisons:
            raise ValueError(f'Comparison environment is unavailable or duplicated: {env_id!r}')
        selected = []
        for key in ('before_video', 'after_video'):
            name = entry.get(key)
            if not isinstance(name, str) or Path(name).name != name or '/' in name or '\\' in name or not name.endswith('.mp4'):
                raise ValueError(f'{key} must be a flat MP4 filename')
            video = by_name.get(name)
            if not video or not video.get('valid'):
                raise ValueError(f'Comparison video is missing or invalid: {name}')
            if video.get('environment') != env_id:
                raise ValueError(f'Comparison video environment differs from manifest: {name}')
            if type(video.get('seed')) is not int or video['seed'] < 0:
                raise ValueError(f'Comparison video has an invalid seed: {name}')
            selected.append(video)
        before, after = selected
        if before['video'] == after['video'] or before['seed'] != after['seed']:
            raise ValueError(f'Comparison videos must be distinct recordings of the exact same seed: {env_id}')
        if before.get('outcome') != 'failure' or before.get('terminated') is not False:
            raise ValueError(f'Historical comparison video must be an actual failure: {before["video"]}')
        if (after.get('outcome') != 'success' or after.get('terminated') is not True
                or after.get('timed_out') or after.get('actual_outcome') in ('recording_cutoff', 'source_timeout_cutoff')):
            raise ValueError(f'After-fix comparison video must reach the environment goal: {after["video"]}')
        report_name = entry.get('evaluation_report')
        if not isinstance(report_name, str) or not report_name or '\\' in report_name:
            raise ValueError('evaluation_report must be a repository-relative file path')
        report = Path(report_name)
        if report.is_absolute() or '..' in report.parts:
            raise ValueError('evaluation_report must stay within the repository')
        resolved = (root / report).resolve()
        if not resolved.is_relative_to(root.resolve()) or not resolved.is_file():
            raise ValueError(f'Updated evaluation report is missing or outside the repository: {report_name}')
        comparisons[env_id] = {'environment': env_id, 'seed': before['seed'],
                               'before': before, 'after': after,
                               'evaluation_report': report.as_posix(),
                               'evaluation_report_sha256': digest(resolved)}
    return comparisons


def select_outcomes(options, comparison=None, previous_row=None):
    """Keep ordinary success selection separate from an explicit comparison."""
    eligible = options
    if comparison:
        eligible = [video for video in options if video['video'] != comparison['after']['video']]
    success = next((video for video in eligible if video['outcome'] == 'success'), None)
    failure = next((video for video in eligible if video['outcome'] == 'failure'), None)
    if comparison:
        previous_success = (previous_row or {}).get('success') or {}
        success = next((video for video in eligible if video['outcome'] == 'success'
                        and video['video'] == previous_success.get('video')), success)
        failure = comparison['before']
    return success, failure


def search_records(root):
    result = []
    directory = root / 'reports/video_seed_search'
    paths = sorted(directory.glob('*.json')) + sorted((root / '.venv/video_staging').glob('**/*.json'))
    for path in paths:
        data = read_json(path)
        if not isinstance(data, dict) or not data.get('environment'):
            continue
        for episode in data.get('episodes', []):
            result.append({'environment': data['environment'], **episode,
                           'max_steps': data.get('max_steps'), 'timeout_seconds': data.get('timeout_seconds'),
                           'expected_outcome': data.get('expected_outcome'), 'actual_outcome': data.get('actual_outcome'),
                           'recording': data.get('recording'),
                           'evidence_kind': 'staged_recording_report' if '.venv' in path.parts else 'supplementary_episode_report',
                           'report': relative(path, root)})
    return result


def budget_label(video):
    action_limit = video.get('max_steps')
    timeout = video.get('timeout_seconds')
    parts = [f'{action_limit:,}-action budget'] if isinstance(action_limit, int) else []
    if timeout is not None:
        parts.append(f'{timeout:g} s computation budget (rendering excluded)' if video.get('recording') else f'{timeout:g} s scene budget')
    elif video['original']:
        parts.append('no time limit recorded')
    return '; '.join(parts)


def outcome_label(video):
    if video['terminated']:
        return 'Success — goal reached'
    return {'scene_timeout': 'Failure — computation timeout' if video.get('recording') else 'Failure — scene timeout',
            'step_limit': 'Failure — action limit', 'environment_truncation': 'Failure — environment truncated',
            'source_timeout_cutoff': 'Incomplete — historical timeout cutoff',
            'recording_cutoff': 'Incomplete — recording cutoff'}.get(video.get('failure_kind'), 'Incomplete — stop reason unavailable')


def search_note(row):
    attempts = row['search_attempts']
    if not attempts:
        return ''
    seeds = sorted({r['seed'] for r in attempts})
    text = 'Additional tested seeds: ' + ', '.join(map(str, seeds)) + '.'
    if all(r.get('terminated') is True for r in attempts):
        return text + ' All of these completed reruns succeeded.'
    success = sorted({r['seed'] for r in attempts if r.get('terminated') is True})
    failures = sorted({r['seed'] for r in attempts if r.get('terminated') is False and
                       (r.get('timed_out') or r.get('truncated') or
                        r.get('steps', -1) >= r.get('max_steps', float('inf')))})
    if success:
        text += ' Successful seeds: ' + ', '.join(map(str, success)) + '.'
    if failures:
        text += ' Unsuccessful seeds: ' + ', '.join(map(str, failures)) + '.'
    return text


def discrepancy_note(discrepancy):
    if discrepancy['actual_outcome'] == 'success':
        if not discrepancy.get('video'):
            return (f"Seed {discrepancy['seed']} was documented as a failure, but a supplementary rerun "
                    f"reached the goal in {discrepancy['steps']:,} actions. "
                    'This successful replay is evidence, not a published failure video.')
        return (f"Seed {discrepancy['seed']} was expected to fail, but the recorded rerun "
                f"reached the goal in {discrepancy['steps']:,} actions. The recording is a success video.")
    return (f"Seed {discrepancy['seed']} was expected to succeed, but the recorded rerun "
            f"ended with {discrepancy['actual_outcome'].replace('_', ' ')} after {discrepancy['steps']:,} actions.")


def slot_note(row, outcome):
    if outcome == 'failure' and not row['failure_required']:
        if row.get('report_300', {}).get('failure_seeds'):
            return 'The 300-seed report lists failures; no failure video has been recorded for this variant.'
        return 'No failed seed in the available evaluation results or completed new recordings.'
    if outcome == 'failure':
        recovered = [r for r in row.get('replay_discrepancies', []) if r['actual_outcome'] == 'success']
        if recovered:
            reproduction = ''
            if row.get('current_success_seeds') and not row.get('current_failed_seeds'):
                seeds = row['current_success_seeds']
                reproduction = (f" No failure reproduced across {len(seeds)} distinct completed rerun seeds "
                                f"({', '.join(map(str, seeds))}).")
            return (' '.join(discrepancy_note(r) for r in recovered) + ' ' + search_note(row) + reproduction +
                    ' No completed failure recording is available. The historical failure count remains in the stored evaluation.').strip()
        return 'A failed seed is documented; a completed failure recording is not available yet.'
    successes = row['latest_success_seeds']
    search_successes = [r['seed'] for r in row['search_attempts'] if r.get('terminated') is True]
    if successes or search_successes:
        seeds = sorted(set(successes + search_successes))
        return f"Successful seed(s) {', '.join(map(str, seeds))} are known; recording is not available yet."
    checked = sorted(set(row['latest_failure_seeds'] + [r['seed'] for r in row['search_attempts']]))
    return 'No successful run verified in tested seeds ' + ', '.join(map(str, checked)) + '. A success video cannot be labelled without a verified success.'


def make_poster(video, directory, protected):
    if video['original'] or video.get('poster'):
        return
    path = directory / (Path(video['video']).stem + '.poster.jpg')
    if path.name in protected or path.exists():
        return
    result = subprocess.run(['ffmpeg', '-v', 'error', '-nostdin', '-n', '-i', str(directory / video['video']),
                             '-frames:v', '1', '-q:v', '3', str(path)], capture_output=True, text=True, timeout=60)
    if result.returncode == 0:
        video['poster'] = path.name


def atomic_write(path, contents):
    with tempfile.NamedTemporaryFile('w', encoding='utf-8', dir=path.parent, prefix='.' + path.name, delete=False) as stream:
        stream.write(contents)
        temporary = Path(stream.name)
    temporary.replace(path)


def markdown_report(data):
    summary, preservation = data['summary'], data['preservation']
    lines = ['# Benchmark outcome videos', '',
             f"**{summary['success_videos']}/125 success videos · {summary['failure_videos']}/{summary['failure_slots']} failure videos · {summary['original_videos_reused']} original videos reused.**", '',
             'Open the [searchable video gallery](outcomes.html). [300-seed source report](../reports/planner_results_300.md) · [Earlier failure audit](../reports/latest_failures.md) · [Machine-readable gallery](outcomes.json).', '',
             'Failed seed lists come from `reports/planner_results_300.md`, which schedules seeds 0–299 with 7,000 actions and a 600-second scene limit. Counts use the completed runs actually present in that report. Each variant has at most one selected failure video; the seed lists describe the source evaluation.', '',
             'The earlier evaluation covers all 125 variants, seeds 0–2, a 7,000-action limit, and a 420-second scene timeout. It recorded 344 successes, 19 action-limit failures and 12 timeouts. Existing recordings are reused with their original budgets. New timeouts count reset, planning and simulation, excluding rendering and encoding. Each video shows its actual outcome.', '',
             f"Original-file preservation: **{preservation['unchanged']}/{preservation['total']} SHA-256 hashes unchanged**. Original videos, images, JSON, logs, README and index files are protected.", '',
             '## Source replay discrepancies', '']
    if data['replay_discrepancies']:
        for discrepancy in data['replay_discrepancies']:
            row = next(r for r in data['variants'] if r['environment'] == discrepancy['environment'])
            lines.append(f"- **{row['name']}:** {discrepancy_note(discrepancy)} {search_note(row)} "
                         f"[Recorded episode]({quote(discrepancy['report'])}).")
        lines += ['', 'These are current rerun outcomes. The earlier three-seed evaluation remains 31 failures across 16 variants; it has not been rewritten to match the new recordings.', '']
    else:
        lines += ['No completed new recording differs from its expected success/failure outcome.', '']
    if data.get('comparisons'):
        lines += ['## After fix — same-seed comparisons', '',
                  f"**{len(data['comparisons'])} validated comparison(s).** Each pair preserves the historical failure and shows a new environment success for the exact same variant and seed. The ordinary success column remains separate. Historical failed-seed lists are unchanged.", '',
                  '| Variant | Seed | Historical failure — preserved | After fix — same seed | Updated evaluation |',
                  '| --- | ---: | --- | --- | --- |']
        for comparison in data['comparisons']:
            before, after = comparison['before'], comparison['after']
            name = comparison['environment'].removeprefix('kinder/')
            anchor = quote(variant_anchor(comparison['environment']))
            lines.append(f"| [{name}](outcomes.html#{anchor}) | {comparison['seed']} | "
                         f"[Old failure · {before['steps']:,} actions]({quote(before['video'])}) | "
                         f"[New success · {after['steps']:,} actions]({quote(after['video'])}) | "
                         f"[Evaluation after the fix]({quote(comparison['evaluation_report_link'])}) |")
        lines.append('')
    lines += ['## Coverage gaps', '']
    gaps = [r for r in data['variants'] if r['success'] is None or r['failure_required'] and r['failure'] is None]
    if gaps:
        for row in gaps:
            for outcome in ('success', 'failure'):
                if row[outcome] is None and (outcome == 'success' or row['failure_required']):
                    lines.append(f"- **{row['name']} — {outcome}:** {slot_note(row, outcome)}")
    else:
        lines.append('Every required slot has a completed, validated recording.')
    lines += ['', '## All 125 variants', '', '| Variant | Success | Failure | Failed seeds in planner_results_300.md |', '| --- | --- | --- | --- |']
    for row in data['variants']:
        cells = []
        for outcome in ('success', 'failure'):
            video = row[outcome]
            if video:
                origin = 'reused' if video['original'] else 'new'
                cells.append(f"[Seed {video['seed']} · {video['steps']:,} actions]({quote(video['video'])}) — {outcome_label(video)}; {origin}; {budget_label(video)}")
            else:
                cells.append(slot_note(row, outcome))
        source = row.get('report_300', {})
        seeds = ', '.join(map(str, source.get('failure_seeds', [])))
        seed_text = (seeds or 'None reported') if source else 'No completed results in this report'
        if source:
            seed_text += f" ([{source['completed_runs']} completed runs]({quote(source['source'])}{source['anchor']}))"
        lines.append(f"| {row['name']} | {cells[0]} | {cells[1]} | {seed_text} |")
    lines += ['', '## Validation', '',
              'Completed MP4s must have a one-episode planner sidecar, decode through ffprobe, and contain exactly `steps + 3 × FPS` frames (initial and final stills included). Unchanged files reuse their previously decoded validation only after a matching SHA-256 check. Partial or unmatched files do not fill a gallery slot.', '',
              'Refresh after more jobs finish: `python -m kinder_benchmark.outcome_gallery`.', '']
    return '\n'.join(lines)


def html_report(data):
    summary = data['summary']
    cards = []
    for row in data['variants']:
        slots = []
        comparison = row.get('comparison')
        choices = [('success', row['success'], 'Success'),
                   ('failure', row['failure'], 'Historical failure — preserved' if comparison else 'Failure')]
        if comparison:
            choices.append(('after_fix', comparison['after'], 'After fix — same seed'))
        for outcome, video, heading in choices:
            if video is None:
                body = f'<p class="gap">{escape(slot_note(row, outcome))}</p>'
            else:
                poster = f' poster="{escape(quote(video["poster"]), quote=True)}"' if video.get('poster') else ''
                video_url = escape(quote(video['video']), quote=True)
                status_class = 'success' if outcome == 'after_fix' else outcome
                origin = ('New recording after the planner fix' if outcome == 'after_fix' else
                          'Historical recording — preserved' if comparison and outcome == 'failure' else
                          'Reused original' if video['original'] else 'New recording')
                body = (f'<p class="status {status_class}">{escape(outcome_label(video))}</p>'
                        f'<video controls preload="none" playsinline{poster} src="{video_url}"></video>'
                        f'<p>Seed {video["seed"]} · {video["steps"]:,} actions · {video["duration_seconds"]:.1f} s playback</p>'
                        f'<p class="meta">{origin} · {escape(budget_label(video))}</p>'
                        f'<p><a href="{video_url}">MP4</a> · <a href="{escape(quote(video["report"]), quote=True)}">Episode JSON</a></p>')
                if outcome == 'after_fix':
                    evaluation = escape(quote(comparison['evaluation_report_link']), quote=True)
                    body += f'<p><a href="{video_url}" target="_blank" rel="noopener">Open fixed-seed video in a new tab</a></p>'
                    body += (f'<p class="comparison-note">The new run reaches the environment goal on '
                             f'<strong>the same seed {comparison["seed"]}</strong> as the preserved failure beside it. '
                             f'<a href="{evaluation}">Updated evaluation after the fix</a>.</p>')
                else:
                    body += failed_seed_caption(row)
                if video['original'] and outcome == 'failure' and video.get('max_steps') != row['latest_max_steps']:
                    body += '<p class="notice">Historical failure recording: its action budget differs from the latest evaluation. Kept to avoid generating a duplicate.</p>'
            slots.append(f'<section class="slot"><h3>{escape(heading)}</h3>{body}</section>')
        tags = ' '.join(tag for tag, flag in [('success', row['success'] is not None), ('failure', row['failure'] is not None),
                         ('missing-success', row['success'] is None), ('missing-failure', row['failure_required'] and row['failure'] is None)] if flag)
        latest = ', '.join(map(str, row['latest_failure_seeds'])) or 'none'
        source = row.get('report_300', {})
        evaluation_note = (f"Original 300-seed report: {len(source['failure_seeds'])} failed / {source['completed_runs']} completed runs"
                           if source else f'Earlier evaluation (seeds 0–2), failed seeds: {latest}')
        if source.get('errors'):
            evaluation_note += f" · {source['errors']} runtime errors"
        attempt_note = ''
        if row['search_attempts']:
            attempt_note = f'<p class="meta">{escape(search_note(row))} Outcomes and provenance are included in outcomes.json.</p>'
        slots_class = 'slots has-comparison' if comparison else 'slots'
        notes = row.get('planner_notes', {})
        explanation = ''
        if notes.get('strategy'):
            explanation = '<div class="planner-notes"><p><strong>Strategy:</strong> ' + escape(notes['strategy']) + '</p>'
            for field, label in [('previous_failure', 'Why it failed before'), ('fix', 'What changed'), ('validation', 'Verified results')]:
                if notes.get(field):
                    explanation += f'<p><strong>{label}:</strong> {escape(notes[field])}</p>'
            if notes.get('report_link'):
                explanation += f'<p><a href="{escape(quote(notes["report_link"]), quote=True)}">Evaluation and diagnosis</a></p>'
            elif notes.get('source_link'):
                explanation += f'<p class="meta"><a href="{escape(quote(notes["source_link"]), quote=True)}">Planner strategy documentation</a></p>'
            explanation += '</div>'
        anchor = escape(variant_anchor(row['environment']), quote=True)
        cards.append(f'<article id="{anchor}" data-family="{escape(row["family"], quote=True)}" data-tags="{tags}">'
                     f'<h2>{escape(row["name"])}</h2><p class="meta">{escape(evaluation_note)}</p>'
                     + explanation + attempt_note + f'<div class="{slots_class}">' + ''.join(slots) + '</div></article>')
    family_options = ''.join(f'<option>{escape(family)}</option>' for family in sorted({r['family'] for r in data['variants']}))
    stamp = escape(data['generated_at_utc'])
    comparison_intro = (f'<p><strong>{len(data["comparisons"])} same-seed comparison(s)</strong>: '
                        'a third column shows success after a planner fix beside its preserved historical failure. '
                        'Each comparison links to the updated evaluation; source failure lists remain historical.</p>') if data.get('comparisons') else ''
    slot_intro = ('Each row is one registered benchmark variant. The ordinary success and failure columns are retained; '
                  'registered comparisons add a success-after-fix column for the same seed. '
                  'Success requires the environment’s goal flag. Available failure videos are reused.'
                  if data.get('comparisons') else
                  'Each row is one registered benchmark variant, with at most one success and one failure video. '
                  'Success requires the environment’s goal flag. Available failure videos are reused.')
    discrepancy_html = ''
    if data['replay_discrepancies']:
        items = []
        for discrepancy in data['replay_discrepancies']:
            row = next(r for r in data['variants'] if r['environment'] == discrepancy['environment'])
            items.append(f'<li><strong>{escape(row["name"])}</strong>: {escape(discrepancy_note(discrepancy))} '
                         f'{escape(search_note(row))} <a href="{escape(quote(discrepancy["report"]), quote=True)}">Recorded episode</a>.</li>')
        discrepancy_html = ('<aside class="notice"><h2>Source replay discrepancies</h2><ul>' + ''.join(items) +
                            '</ul><p>Current reruns are reported separately. The earlier three-seed evaluation remains 31 failures across 16 variants.</p></aside>')
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>KinDER outcome videos</title><style>
:root{{color-scheme:light;--ink:#182431;--muted:#586879;--line:#d8e1e9;--blue:#175d96}}
*{{box-sizing:border-box}}body{{margin:0;background:#f2f5f8;color:var(--ink);font:16px/1.5 system-ui,sans-serif}}
main{{max-width:1380px;margin:auto;padding:32px 24px}}h1{{margin:0;font-size:2rem}}h2{{font-size:1.08rem;overflow-wrap:anywhere;margin:0}}h3{{margin:0 0 12px;font-size:1rem}}
a{{color:var(--blue)}}header p{{max-width:1080px}}.summary{{font-size:1.15rem;font-weight:650}}.meta{{color:var(--muted);font-size:.9rem}}
.failed-seeds{{margin-top:16px;padding:12px;border:1px solid var(--line);border-radius:6px;background:#fff}}.failed-seeds summary{{cursor:pointer;font-size:.88rem}}.seed-list{{font:13px/1.7 ui-monospace,monospace;overflow-wrap:anywhere;margin:10px 0}}
.filters{{display:flex;flex-wrap:wrap;gap:12px;position:sticky;top:0;background:#f2f5f8f5;padding:14px 0;z-index:2;border-bottom:1px solid var(--line)}}
label{{display:flex;flex-direction:column;gap:4px;font-size:.82rem;font-weight:650}}input,select{{font:inherit;font-size:1rem;padding:9px;border:1px solid #b9c8d5;border-radius:6px;background:white;max-width:100%}}input{{width:350px}}
article{{margin:24px 0;padding:20px;background:#fff;border:1px solid var(--line);border-radius:12px;scroll-margin-top:110px}}article[hidden]{{display:none}}.slots{{display:grid;grid-template-columns:1fr 1fr;gap:20px}}.slots.has-comparison{{grid-template-columns:repeat(3,minmax(0,1fr))}}.slot{{min-width:0;background:#f8fafc;border-radius:8px;padding:16px}}
video{{display:block;width:100%;max-height:520px;background:#101820;border-radius:6px}}.status{{font-size:.92rem;font-weight:650}}.success{{color:#166c41}}.failure{{color:#9e452c}}.gap,.notice{{color:#79551b;background:#fff4d9;padding:12px;border-radius:6px}}.gap{{min-height:110px}}footer{{margin-top:32px;color:var(--muted);font-size:.85rem}}@media(max-width:760px){{main{{padding:20px 12px}}.slots,.slots.has-comparison{{grid-template-columns:1fr}}input{{width:290px}}}}
</style></head><body><main><header><h1>KinDER outcome videos</h1>
<p class="summary">{summary['success_videos']} / 125 success videos · {summary['failure_videos']} / {summary['failure_slots']} failure videos · {summary['original_videos_reused']} originals reused</p>
<p>{slot_intro}</p>
{comparison_intro}
<p><a href="../reports/planner_results_300.md">300-seed source report</a> · <a href="../reports/latest_failures.md">Earlier failure audit</a> · <a href="OUTCOMES.md">Coverage report</a> · <a href="outcomes.json">Episode and provenance data</a></p>
<p class="meta">Failed seed lists beneath the videos come from planner_results_300.md: seeds 0–299, 7,000 actions, 600-second scene timeout. Lists and counts reflect the completed runs present in that report. Video captions show the actual replay outcome.</p>
<p class="meta">Earlier evaluation: seeds 0–2, 7,000 actions, 420-second scene timeout; 344 / 375 scenes solved. Reused videos retain their recorded budgets. New computation timeouts exclude rendering and encoding. Playback omits planning delays.</p>
<p class="meta">Preservation: {data['preservation']['unchanged']} / {data['preservation']['total']} original file hashes unchanged.</p></header>{discrepancy_html}
<div class="filters"><label>Search variants<input id="search" type="search" placeholder="Variant, object count, task…"></label><label>Family<select id="family"><option value="">All families</option>{family_options}</select></label>
<label>Outcome<select id="outcome"><option value="">All variants</option><option value="success">Has success video</option><option value="failure">Has failure video</option><option value="missing-success">Missing success video</option><option value="missing-failure">Missing failure video</option></select></label></div><p id="count" aria-live="polite">125 variants shown</p>
{''.join(cards)}<footer>Generated {stamp}. Rerun <code>python -m kinder_benchmark.outcome_gallery</code> after recordings finish. Videos load only when played.</footer></main>
<script>
const cards=[...document.querySelectorAll('article')];const search=document.querySelector('#search'),family=document.querySelector('#family'),outcome=document.querySelector('#outcome');
function filter(){{const q=search.value.toLowerCase().trim();let shown=0;for(const card of cards){{const visible=(!q||card.querySelector('h2').textContent.toLowerCase().includes(q))&&(!family.value||card.dataset.family===family.value)&&(!outcome.value||card.dataset.tags.split(' ').includes(outcome.value));card.hidden=!visible;if(!visible)card.querySelectorAll('video').forEach(v=>v.pause());if(visible)shown++;}}document.querySelector('#count').textContent=shown+' / '+cards.length+' variants shown';}}
for(const element of [search,family,outcome])element.addEventListener('input',filter);
</script></body></html>'''


def generate(directory, audit_path, inventory_path, *, jobs=2, refresh=False, posters=False,
             seed_report_path=PROJECT / 'reports/planner_results_300.md', comparison_manifest_path=None):
    root = PROJECT
    directory = directory.resolve()
    audit = read_json(audit_path)
    inventory = read_json(inventory_path)
    if not audit or not inventory:
        raise ValueError('The failure audit and original video inventory must exist before gallery generation')
    previous = read_json(directory / 'outcomes.json', {})
    strategies = read_json(directory / 'planner_strategies.json', {})
    seed_records = read_seed_report(seed_report_path)
    original_by_name = {r['video']: r for r in inventory.get('videos', [])}
    previous_by_name = {r['video']: r for r in previous.get('videos', [])}
    previous_by_environment = {r['environment']: r for r in previous.get('variants', [])}
    preservation = preserve_originals(inventory, root)
    paths = sorted(directory.glob('*.mp4'))
    def scan(path):
        return scan_video(path, directory, root, original_by_name, previous_by_name, refresh)
    with ThreadPoolExecutor(max_workers=jobs) as executor:
        videos = list(executor.map(scan, paths))
    comparison_manifest_path = Path(comparison_manifest_path or directory / 'planner_comparisons.json').resolve()
    comparisons = read_comparisons(comparison_manifest_path, root, videos,
                                   {row['environment'] for row in audit['variants']})
    for comparison in comparisons.values():
        comparison['evaluation_report_link'] = relative(root / comparison['evaluation_report'], directory)
    attempts = search_records(root)
    variants = []
    for audit_row in audit['variants']:
        env_id = audit_row['environment']
        options = [v for v in videos if v.get('valid') and v.get('environment') == env_id]
        options.sort(key=lambda v: (not v['original'], v['seed'], v['steps'], v['video']))
        comparison = comparisons.get(env_id)
        success, failure = select_outcomes(options, comparison, previous_by_environment.get(env_id))
        new_failures = [v['seed'] for v in options if v['outcome'] == 'failure' and not v['original']]
        variant_attempts = [r for r in attempts if r['environment'] == env_id]
        current_success_seeds = {v['seed'] for v in options if v['terminated'] and not v['original']}
        current_success_seeds.update(r['seed'] for r in variant_attempts if r.get('terminated') is True)
        current_failed_seeds = set(new_failures)
        current_failed_seeds.update(r['seed'] for r in variant_attempts if r.get('terminated') is False and
                                   (r.get('timed_out') or r.get('truncated') or
                                    r.get('steps', -1) >= r.get('max_steps', float('inf'))))
        discrepancies = []
        for video in options:
            expected = video.get('expected_outcome')
            if not video['original'] and expected in ('success', 'failure') and video['outcome'] in ('success', 'failure') and expected != video['outcome']:
                discrepancies.append({'environment': env_id, 'seed': video['seed'], 'steps': video['steps'],
                                      'expected_outcome': expected,
                                      'actual_outcome': 'success' if video['terminated'] else video['failure_kind'],
                                      'source': video['recording'].get('source'),
                                      'video': video['video'], 'report': video['report'],
                                      'latest_stored_seed_outcome': 'failure' if video['seed'] in audit_row['failure_seeds'] else
                                          ('success' if video['seed'] in audit_row['success_seeds'] else 'not_tested')})
        for attempt in variant_attempts:
            seed = attempt['seed']
            if attempt.get('terminated') is not True or seed not in audit_row['failure_seeds']:
                continue
            if any(d['seed'] == seed and d['actual_outcome'] == 'success' for d in discrepancies):
                continue
            discrepancies.append({'environment': env_id, 'seed': seed, 'steps': attempt['steps'],
                                  'expected_outcome': 'failure', 'actual_outcome': 'success',
                                  'source': {'report': audit['primary_source'],
                                             'outcome': 'scene_timeout' if seed in audit_row['timeout_seeds'] else 'step_limit'},
                                  'video': None, 'report': relative(root / attempt['report'], directory),
                                  'evidence_kind': attempt.get('evidence_kind'),
                                  'latest_stored_seed_outcome': 'failure'})
        row = {'environment': env_id, 'name': env_id.removeprefix('kinder/'), 'anchor': variant_anchor(env_id), 'family': audit_row['family'],
               'report_300': ({**seed_records[env_id], 'source': relative(seed_report_path.resolve(), directory)}
                              if env_id in seed_records else {}),
               'latest_success_seeds': audit_row['success_seeds'], 'latest_failure_seeds': audit_row['failure_seeds'],
               'latest_timeout_seeds': audit_row['timeout_seeds'], 'latest_max_steps': audit_row['max_steps'],
               'latest_timeout_seconds': audit_row['timeout_seconds'],
               'failure_required': bool(audit_row['failure_seeds'] or new_failures or comparison),
               'success': success, 'failure': failure,
               'comparison': comparison,
               'replay_discrepancies': discrepancies,
               'current_success_seeds': sorted(current_success_seeds),
               'current_failed_seeds': sorted(current_failed_seeds),
               'search_attempts': variant_attempts}
        variants.append(row)
        notes = {**strategies.get('families', {}).get(row['family'], {}),
                 **strategies.get('variants', {}).get(env_id, {})}
        if notes.get('report'):
            notes['report_link'] = relative(root / notes['report'], directory)
        if notes.get('source'):
            notes['source_link'] = relative(root / notes['source'], directory)
        row['planner_notes'] = notes
    if posters:
        protected = {Path(r['path']).name for r in inventory.get('original_files', [])}
        for row in variants:
            for outcome in ('success', 'failure'):
                if row[outcome]:
                    make_poster(row[outcome], directory, protected)
            if row['comparison']:
                make_poster(row['comparison']['after'], directory, protected)
    selected = list({video['video']: video for row in variants
                     for video in (row['success'], row['failure'],
                                   row['comparison']['after'] if row['comparison'] else None)
                     if video}.values())
    summary = {'families': len({r['family'] for r in variants}), 'variants': len(variants),
               'success_videos': sum(r['success'] is not None for r in variants),
               'failure_slots': sum(r['failure_required'] for r in variants),
               'failure_videos': sum(r['failure'] is not None for r in variants),
               'original_videos_reused': sum(v['original'] for v in selected),
               'new_videos_selected': sum(not v['original'] for v in selected),
               'same_seed_comparisons': len(comparisons),
               'comparison_variants': list(comparisons),
               'source_replay_discrepancies': sum(len(r['replay_discrepancies']) for r in variants),
               'missing_success_variants': [r['environment'] for r in variants if r['success'] is None],
               'missing_failure_variants': [r['environment'] for r in variants if r['failure_required'] and r['failure'] is None],
               'invalid_or_pending_files': [v['video'] for v in videos if not v['valid']]}
    data = {'schema_version': 1, 'generated_at_utc': datetime.now(timezone.utc).isoformat(),
            'comparison_manifest': ({'source': relative(comparison_manifest_path, root),
                                     'sha256': digest(comparison_manifest_path)} if comparison_manifest_path.is_file() else None),
            'comparisons': [row['comparison'] for row in variants if row['comparison']],
            'seed_report_300': {'source': relative(seed_report_path.resolve(), root),
                                'sha256': digest(seed_report_path) if seed_report_path.is_file() else None,
                                'variants_with_results': len(seed_records)},
            'audit_source': relative(audit_path.resolve(), root), 'inventory_source': relative(inventory_path.resolve(), root),
            'latest_stored_evaluation': {'source': audit['primary_source'], 'summary': audit['summary'],
                                         'run_settings': audit['run_settings']},
            'replay_discrepancies': [d for r in variants for d in r['replay_discrepancies']],
            'summary': summary, 'preservation': preservation, 'variants': variants, 'videos': videos}
    for filename, contents in [('OUTCOMES.md', markdown_report(data)), ('outcomes.html', html_report(data)),
                               ('outcomes.json', json.dumps(data, indent=2) + '\n')]:
        atomic_write(directory / filename, contents)
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--directory', type=Path, default=PROJECT / 'vidoes')
    parser.add_argument('--audit', type=Path, default=PROJECT / 'reports/latest_failure_audit.json')
    parser.add_argument('--inventory', type=Path, default=PROJECT / 'reports/existing_video_inventory.json')
    parser.add_argument('--jobs', type=int, default=2)
    parser.add_argument('--refresh-validation', action='store_true', help='Decode all completed MP4s again even if unchanged')
    parser.add_argument('--posters', action='store_true', help='Extract first-frame posters for new selected videos only')
    parser.add_argument('--seed-report', type=Path, default=PROJECT / 'reports/planner_results_300.md')
    parser.add_argument('--comparisons', type=Path, help='Optional manifest; defaults to DIRECTORY/planner_comparisons.json')
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error('--jobs must be positive')
    data = generate(args.directory, args.audit, args.inventory, jobs=args.jobs,
                    refresh=args.refresh_validation, posters=args.posters, seed_report_path=args.seed_report,
                    comparison_manifest_path=args.comparisons)
    print(json.dumps({'summary': data['summary'], 'preservation': {k: v for k, v in data['preservation'].items() if k != 'files'}}, indent=2))
    if not data['preservation']['all_preserved']:
        parser.exit(1, 'Original-file preservation mismatch; see outcomes.json.\n')


if __name__ == '__main__':
    main()
