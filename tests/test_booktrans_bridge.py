#!/usr/bin/env python3
"""Regression tests for note injection; no book content or external tools required."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts' / 'booktrans_bridge.py'


class InjectTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)
        self.out = self.d / 'output_chunk0001.md'

    def tearDown(self):
        self.tmp.cleanup()

    def prepare(self, rows, distinct, text):
        (self.d / 'marker_alignment.json').write_text(json.dumps(rows))
        (self.d / 'notes_test_map.json').write_text(json.dumps({
            'chunks': [1], 'order': [r['href'].partition('#')[2] for r in rows if r['href']],
            'distinct': distinct,
        }))
        (self.d / 'notes_test_ko.md').write_text('\n\n'.join(
            f'<!-- note {n} -->\nNote {n}' for n in range(1, len(distinct) + 1)))
        self.out.write_text(text)

    def run_inject(self, *extra):
        return subprocess.run([sys.executable, str(SCRIPT), 'inject', str(self.d), '0001',
                               'test', *extra], capture_output=True, text=True)

    def test_unresolved_does_not_shift_next_note(self):
        self.prepare([
            {'index': 0, 'chunk': 1, 'sym': '♦', 'href': None},
            {'index': 1, 'chunk': 1, 'sym': '♦', 'href': 'notes.html#right'},
        ], ['right'], 'first^♦^ second^♦^')
        result = self.run_inject('--allow-unresolved')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('first^♦^ second[^test1]', self.out.read_text())
        self.assertIn('[^test1]: Note 1', self.out.read_text())

    def test_content_dagger_remains_when_only_diamond_is_a_note(self):
        self.prepare([{'index': 0, 'chunk': 1, 'sym': '♦', 'href': 'n.html#n'}],
                     ['n'], 'cipher^†^ and note^♦^')
        result = self.run_inject()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('cipher^†^ and note[^test1]', self.out.read_text())

    def test_marker_mismatch_does_not_change_output(self):
        self.prepare([{'index': 0, 'chunk': 1, 'sym': '♦', 'href': 'n.html#n'}],
                     ['n'], 'missing marker')
        result = self.run_inject()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('marker sequence differs', result.stderr)
        self.assertEqual(self.out.read_text(), 'missing marker')

    def test_repeated_target_has_one_definition(self):
        self.prepare([
            {'index': 0, 'chunk': 1, 'sym': '♦', 'href': 'n.html#same'},
            {'index': 1, 'chunk': 1, 'sym': '♦', 'href': 'n.html#same'},
        ], ['same'], 'first^♦^ second^♦^')
        result = self.run_inject()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.out.read_text().count('[^test1]:'), 1)


if __name__ == '__main__':
    unittest.main()
