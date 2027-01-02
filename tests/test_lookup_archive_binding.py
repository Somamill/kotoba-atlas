"""Synthetic tests for binding index row locations to the same archive bytes."""
import contextlib
import hashlib
import io
import json
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import lookup


class ArchiveBindingTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.archive = self.root / 'source.zip'
        self.replacement = self.root / 'new.zip'
        self.index = self.root / 'index.sqlite'
        self.write(self.archive, '猫', 'cat')
        self.write(self.replacement, '犬', 'dog')
        self.expected = hashlib.sha256(self.archive.read_bytes()).hexdigest()

    @staticmethod
    def write(path, term, gloss):
        with zipfile.ZipFile(path, 'w') as source:
            source.writestr('term_bank_1.json', json.dumps([[term, 'かな', '', '', 10, [gloss], -1, '']]))

    def test_replaced_archive_during_index_build_does_not_publish(self):
        lookup.build_index(self.archive, self.index)
        previous = self.index.read_bytes()
        original = zipfile.ZipFile.read

        def replace_after_read(source, *args, **kwargs):
            result = original(source, *args, **kwargs)
            if self.replacement.exists():
                self.replacement.replace(self.archive)
            return result

        with patch.object(zipfile.ZipFile, 'read', replace_after_read):
            with self.assertRaisesRegex(ValueError, 'Archive changed'):
                lookup.build_index(self.archive, self.index)
        self.assertEqual(self.index.read_bytes(), previous)
        self.assertEqual(list(self.root.glob('*.part')), [])

    def test_cli_does_not_attach_new_archive_gloss_to_old_index(self):
        original_digest = hashlib.file_digest
        def replace_after_digest(*args, **kwargs):
            result = original_digest(*args, **kwargs)
            if self.replacement.exists():
                self.replacement.replace(self.archive)
            return result

        with patch.object(lookup, 'AtlasLookup') as lookup_class, \
             patch.object(hashlib, 'file_digest', replace_after_digest), \
             patch.object(sys, 'argv', ['lookup', '--index', str(self.index), '--archive',
                                       str(self.archive), '--text', '猫']), \
             contextlib.redirect_stdout(io.StringIO()) as output:
            instance = lookup_class.return_value
            instance.metadata = {'archive_sha256': self.expected}
            instance.analyze.return_value = {'matches': [{'entry': {'bank': 'term_bank_1.json',
                                                                     'position': 0}}]}
            with self.assertRaisesRegex(ValueError, 'Archive changed'):
                lookup.main()
            self.assertEqual(output.getvalue(), '')

    def test_in_place_change_during_details_is_rejected(self):
        original = zipfile.ZipFile.read

        def mutate_after_read(source, *args, **kwargs):
            data = original(source, *args, **kwargs)
            self.archive.write_bytes(self.replacement.read_bytes())
            return data

        with patch.object(zipfile.ZipFile, 'read', mutate_after_read):
            with self.assertRaisesRegex(ValueError, 'Archive changed'):
                with lookup.verified_archive(self.archive, self.expected) as (source, _):
                    source.read('term_bank_1.json')

    def test_verified_archive_rejects_different_digest(self):
        with self.assertRaisesRegex(ValueError, 'does not match this index'):
            with lookup.verified_archive(self.replacement, self.expected):
                self.fail('mismatched archive accepted')

    def test_legacy_lookup_index_requires_rebuild(self):
        lookup.build_index(self.archive, self.index)
        with sqlite3.connect(self.index) as db:
            db.execute("UPDATE metadata SET value='3' WHERE key='analyzer_version'")
        with self.assertRaisesRegex(ValueError, 'rebuild the local index'):
            lookup.AtlasLookup(self.index)

    def test_unchanged_archive_records_correct_digest_and_gloss(self):
        self.assertEqual(lookup.build_index(self.archive, self.index), 1)
        with sqlite3.connect(self.index) as db:
            self.assertEqual(db.execute("SELECT value FROM metadata WHERE key='archive_sha256'").fetchone()[0],
                             self.expected)
            self.assertEqual(db.execute("SELECT term FROM entries").fetchone()[0], '猫')
        with patch.object(lookup, 'AtlasLookup') as lookup_class, \
             patch.object(sys, 'argv', ['lookup', '--index', str(self.index), '--archive',
                                       str(self.archive), '--text', '猫']), \
             contextlib.redirect_stdout(io.StringIO()) as output:
            instance = lookup_class.return_value
            instance.metadata = {'archive_sha256': self.expected}
            instance.analyze.return_value = {'matches': [{'entry': {'bank': 'term_bank_1.json',
                                                                     'position': 0}}]}
            lookup.main()
        self.assertEqual(json.loads(output.getvalue())['matches'][0]['definitions'], ['cat'])

if __name__ == '__main__':
    unittest.main()
