"""Validate explicit same-seed comparisons without writing production galleries."""

from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from kinder_benchmark import outcome_gallery as gallery


ENV = 'kinder/DynObstruction2D-o0-v0'
OTHER_ENV = 'kinder/Motion2D-p0-v0'


def video(name, *, seed=7, outcome='success', environment=ENV):
    return {'video': name, 'report': Path(name).with_suffix('.json').name,
            'environment': environment, 'seed': seed, 'steps': 100,
            'valid': True, 'original': False, 'outcome': outcome,
            'terminated': outcome == 'success', 'timed_out': False,
            'failure_kind': 'step_limit' if outcome == 'failure' else None,
            'expected_outcome': outcome, 'actual_outcome': outcome,
            'max_steps': 7000, 'timeout_seconds': 600,
            'recording': {}, 'duration_seconds': 4.67, 'fps': 60,
            'poster': None}


class ComparisonTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.directory = self.root / 'vidoes'
        self.directory.mkdir()
        (self.root / 'reports').mkdir()
        self.evaluation = self.root / 'reports/after.md'
        self.evaluation.write_text('New evaluation, preserved by gallery tests.\n')
        self.manifest_path = self.directory / 'planner_comparisons.json'
        self.entry = {'environment': ENV, 'before_video': 'old-failure.mp4',
                      'after_video': 'new-success_after-fix.mp4',
                      'evaluation_report': 'reports/after.md'}
        self.before = video(self.entry['before_video'], outcome='failure')
        self.after = video(self.entry['after_video'])
        self.normal = video('normal-success.mp4', seed=0)

    def write_manifest(self, entries=None):
        self.manifest_path.write_text(json.dumps({'schema_version': 1,
            'comparisons': entries if entries is not None else [self.entry]}))

    def read(self, videos=None):
        return gallery.read_comparisons(self.manifest_path, self.root,
            videos if videos is not None else [self.normal, self.before, self.after], {ENV, OTHER_ENV})

    def test_absent_manifest_preserves_selection(self):
        self.assertEqual(self.read(), {})
        self.assertEqual(gallery.select_outcomes([self.normal, self.before, self.after]),
                         (self.normal, self.before))

    def test_valid_pair_uses_actual_seed_and_preserves_normal_success(self):
        self.write_manifest()
        comparison = self.read()[ENV]
        self.assertEqual(comparison['seed'], 7)
        self.assertEqual(comparison['evaluation_report'], 'reports/after.md')
        self.assertEqual(comparison['evaluation_report_sha256'], gallery.digest(self.evaluation))
        # A new comparison must not replace the previously selected success,
        # even if another ordinary success would sort before it.
        earlier = video('earlier-success.mp4', seed=0)
        previous = video('previous-success.mp4', seed=10)
        success, failure = gallery.select_outcomes(
            [self.after, earlier, self.before, previous], comparison, {'success': previous})
        self.assertIs(success, previous)
        self.assertIs(failure, self.before)
        self.assertIsNone(gallery.select_outcomes([self.after, self.before], comparison)[0])

    def test_invalid_media_or_unmatched_outcomes_are_rejected(self):
        self.write_manifest()
        cases = [
            ('after', {'seed': 8}),
            ('after', {'environment': OTHER_ENV}),
            ('after', {'valid': False}),
            ('after', {'outcome': 'failure', 'terminated': False, 'expected_outcome': 'success'}),
            ('after', {'terminated': False}),
            ('after', {'timed_out': True}),
            ('after', {'actual_outcome': 'recording_cutoff'}),
            ('before', {'outcome': 'success', 'terminated': True}),
            ('before', {'outcome': 'incomplete_recording'}),
            ('before', {'valid': False}),
        ]
        for side, changes in cases:
            with self.subTest(side=side, changes=changes):
                before, after = deepcopy(self.before), deepcopy(self.after)
                (before if side == 'before' else after).update(changes)
                with self.assertRaises(ValueError):
                    self.read([before, after])

    def test_manifest_paths_registration_and_duplicates_are_checked(self):
        entries = [
            {**self.entry, 'environment': 'kinder/Unavailable-v0'},
            {**self.entry, 'before_video': '../old-failure.mp4'},
            {**self.entry, 'after_video': 'missing.mp4'},
            {**self.entry, 'evaluation_report': '../outside.md'},
            {**self.entry, 'evaluation_report': '/absolute.md'},
            {**self.entry, 'evaluation_report': 'reports/missing.md'},
        ]
        for entry in entries:
            with self.subTest(entry=entry):
                self.write_manifest([entry])
                with self.assertRaises(ValueError):
                    self.read()
        self.write_manifest([self.entry, self.entry])
        with self.assertRaises(ValueError):
            self.read()

    def test_gallery_selection_poster_and_responsive_comparison_rendering(self):
        self.write_manifest()
        other = video('motion-success.mp4', seed=0, environment=OTHER_ENV)
        videos = {row['video']: row for row in [self.normal, self.before, self.after, other]}
        for name in videos:
            (self.directory / name).write_bytes(b'fixture; media scan is mocked')
        previous = {'videos': [], 'variants': [{'environment': ENV, 'success': self.normal, 'failure': self.before}]}
        (self.directory / 'outcomes.json').write_text(json.dumps(previous))
        audit_rows = []
        for environment, family in [(ENV, 'DynObstruction2D'), (OTHER_ENV, 'Motion2D')]:
            audit_rows.append({'environment': environment, 'family': family,
                'success_seeds': [0], 'failure_seeds': [7] if environment == ENV else [],
                'timeout_seeds': [], 'max_steps': 7000, 'timeout_seconds': 600})
        audit_path = self.root / 'reports/audit.json'
        audit_path.write_text(json.dumps({'variants': audit_rows, 'primary_source': 'historical.md',
                                         'summary': {}, 'run_settings': {}}))
        inventory_path = self.root / 'reports/inventory.json'
        inventory_path.write_text(json.dumps({'videos': [], 'original_files': []}))
        source = self.root / 'reports/historical.md'
        source.write_text('Historical report must not change.\n')
        historical = {ENV: {'completed_runs': 300, 'successes': 299, 'failure_seeds': [7],
                            'scene_timeouts': 0, 'errors': 0, 'anchor': '#dynobstruction'}}
        protected = {path: path.read_bytes() for path in self.root.rglob('*') if path.is_file()}
        output = {}
        posters = []
        def make_poster(row, directory, originals):
            posters.append(row['video'])
            row['poster'] = Path(row['video']).stem + '.poster.jpg'
        with patch.object(gallery, 'PROJECT', self.root), \
             patch.object(gallery, 'read_seed_report', return_value=historical), \
             patch.object(gallery, 'scan_video', side_effect=lambda path, *args: deepcopy(videos[path.name])), \
             patch.object(gallery, 'search_records', return_value=[]), \
             patch.object(gallery, 'preserve_originals', return_value={'unchanged': 1, 'total': 1, 'all_preserved': True}), \
             patch.object(gallery, 'make_poster', side_effect=make_poster), \
             patch.object(gallery, 'atomic_write', side_effect=lambda path, contents: output.update({path.name: contents})):
            data = gallery.generate(self.directory, audit_path, inventory_path, posters=True,
                                    seed_report_path=source)
        row, unrelated = data['variants']
        self.assertEqual(row['success']['video'], self.normal['video'])
        self.assertEqual(row['failure']['video'], self.before['video'])
        self.assertEqual(row['comparison']['after']['video'], self.after['video'])
        self.assertIsNone(unrelated['comparison'])
        self.assertEqual(row['report_300']['failure_seeds'], [7])
        self.assertEqual(data['summary']['same_seed_comparisons'], 1)
        self.assertEqual(data['summary']['success_videos'], 2)
        self.assertIn(self.after['video'], posters)
        html = output['outcomes.html']
        self.assertIn('id="dynobstruction2d-o0-v0"', html)
        self.assertIn('id="motion2d-p0-v0"', html)
        self.assertEqual(row['anchor'], 'dynobstruction2d-o0-v0')
        self.assertEqual(html.count('<div class="slots has-comparison">'), 1)
        self.assertEqual(html.count('<h3>After fix — same seed</h3>'), 1)
        self.assertLess(html.index('src="old-failure.mp4"'), html.index('src="new-success_after-fix.mp4"'))
        self.assertIn('.slots,.slots.has-comparison{grid-template-columns:1fr}', html)
        self.assertIn('new-success_after-fix.poster.jpg', html)
        self.assertIn('../reports/after.md', html)
        self.assertIn('Historical failure — preserved', html)
        self.assertIn('After fix — same-seed comparisons', output['OUTCOMES.md'])
        self.assertIn('outcomes.html#dynobstruction2d-o0-v0', output['OUTCOMES.md'])
        self.assertEqual(json.loads(output['outcomes.json'])['comparisons'][0]['seed'], 7)
        for path, original in protected.items():
            self.assertEqual(path.read_bytes(), original)
        self.assertFalse((self.directory / 'outcomes.html').exists())


if __name__ == '__main__':
    unittest.main()
