"""Recheck receipts cannot survive an aborted producer gate."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import release_gate


class ReleaseGateReceiptTests(unittest.TestCase):
    def setUp(self):
        root = tempfile.TemporaryDirectory()
        self.addCleanup(root.cleanup)
        self.report = Path(root.name) / 'gate.json'
        self.report.write_text('{"passed":true,"tests":999}')

    def test_wrong_dependency_version_invalidates_stale_pass(self):
        with patch.object(sys, 'argv', ['release_gate', '--report', str(self.report)]):
            with patch.object(release_gate, 'version', return_value='0'):
                with self.assertRaises(RuntimeError):
                    release_gate.main()
        self.assertFalse(self.report.exists())

    def test_missing_dependency_invalidates_stale_pass(self):
        with patch.object(sys, 'argv', ['release_gate', '--report', str(self.report)]):
            with patch.object(release_gate, 'version', side_effect=RuntimeError('missing')):
                with self.assertRaises(RuntimeError):
                    release_gate.main()
        self.assertFalse(self.report.exists())

    def test_atomic_receipt_when_tests_run(self):
        from types import SimpleNamespace
        versions = {'SudachiPy':'0.6.11','SudachiDict-core':'20250129','ijson':'3.4.0.post0'}
        tokenizer = SimpleNamespace(Dictionary=lambda: SimpleNamespace(create=lambda:SimpleNamespace(tokenize=lambda _:[])))
        with patch.object(sys, 'argv', ['release_gate', '--report', str(self.report)]), \
             patch.dict(sys.modules, {'sudachipy': SimpleNamespace(dictionary=tokenizer)}), \
             patch.object(release_gate, 'version', side_effect=versions.__getitem__), \
             patch.object(unittest.defaultTestLoader, 'discover', side_effect=lambda _: unittest.TestSuite([unittest.FunctionTestCase(lambda: None)])):
            # This test verifies receipt replacement only, not producer-suite coverage.
            release_gate.main()
            result = json.loads(self.report.read_text())
            self.assertEqual(result['tests'],1)
            self.assertTrue(result['passed'])
            self.assertEqual(list(self.report.parent.glob('*.part')),[])
            with patch.object(unittest.defaultTestLoader, 'discover', return_value=unittest.TestSuite()):
                with self.assertRaises(SystemExit):
                    release_gate.main()
                self.assertFalse(json.loads(self.report.read_text())['passed'])
            with patch.object(Path, 'replace', side_effect=OSError("simulated disk failure")):
                with self.assertRaises(OSError):
                    release_gate.main()
            self.assertFalse(self.report.exists())
            self.assertEqual(list(self.report.parent.glob('*.part')),[])


if __name__ == '__main__':
    unittest.main()
