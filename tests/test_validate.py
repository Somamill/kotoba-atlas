"""Fixture-only tests for the browser archive validator."""
import collections
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from validate import validate_archive


TERMS = ['羅睺', '物ノ怪', '鎌かけて', '鎌かける', '鎌を掛ける', '食べる',
         '天驅ける', '驅ける', '濕氣る', '湿氣る', '濕気る']
ASSET = b'atlas-unparsed-crc-marker'


def fixture(path):
    """A synthetic archive containing every regression key, not dictionary data."""
    v1 = {'鎌かける', '食べる', '天驅ける', '驅ける'}
    v5 = {'濕氣る', '湿氣る', '濕気る'}
    rows = [[term, '', '', 'v1' if term in v1 else 'v5' if term in v5 else '',
             0, ['[EN • Synthetic] test-only'], index, '']
            for index, term in enumerate(TERMS)]
    with zipfile.ZipFile(path, 'w', compression=zipfile.ZIP_STORED) as archive:
        archive.writestr('index.json', json.dumps(
            {'title': 'Validator fixture', 'revision': '1.0.0', 'format': 3}))
        archive.writestr('term_bank_1.json', json.dumps(rows, ensure_ascii=False))
        for bank in ['term_meta_bank_1.json', 'kanji_bank_1.json', 'tag_bank_1.json']:
            archive.writestr(bank, '[]')
        archive.writestr('licenses/wadoku.txt', 'test fixture notice')
        archive.writestr('assets/probe.bin', ASSET + bytes(3 * 1024 * 1024))


def validators():
    return {kind: Mock() for kind in
            ('index', 'term-bank-v3', 'term-meta-bank-v3', 'kanji-bank-v3', 'tag-bank-v3')}


class ValidationTests(unittest.TestCase):
    def test_schema_members_are_inflated_once_and_other_members_checked(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'fixture.zip'
            fixture(path)
            opened = collections.Counter()
            reads = []
            original_open = zipfile.ZipFile.open
            original_read = zipfile.ZipExtFile.read

            def tracked_open(archive, name, *args, **kwargs):
                opened[name.filename if isinstance(name, zipfile.ZipInfo) else name] += 1
                return original_open(archive, name, *args, **kwargs)

            def tracked_read(stream, n=-1):
                if stream.name == 'assets/probe.bin':
                    reads.append(n)
                return original_read(stream, n)

            expected_sha = hashlib.sha256(path.read_bytes()).hexdigest()
            checks = validators()
            with patch.object(zipfile.ZipFile, 'open', tracked_open), \
                 patch.object(zipfile.ZipExtFile, 'read', tracked_read), \
                 patch.object(Path, 'read_bytes', side_effect=AssertionError('Unbounded archive read')):
                report = validate_archive(path, checks)
            self.assertEqual(report['sha256'], expected_sha)
            self.assertEqual(report['entries'], len(TERMS))
            self.assertEqual(report['banks'], 1)
            self.assertEqual(set(report['examples']), set(TERMS))
            for bank in ['term_bank_1.json', 'term_meta_bank_1.json', 'kanji_bank_1.json',
                         'tag_bank_1.json', 'licenses/wadoku.txt', 'assets/probe.bin']:
                self.assertEqual(opened[bank], 1, bank)
            self.assertTrue(reads)
            self.assertTrue(all(0 < size <= 1024 * 1024 for size in reads))
            for check in checks.values():
                check.assert_called_once()

    def test_corrupt_unparsed_member_still_fails(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'fixture.zip'
            fixture(path)
            content = path.read_bytes()
            self.assertEqual(content.count(ASSET), 1)
            path.write_bytes(content.replace(ASSET, b'X' + ASSET[1:]))
            with self.assertRaises(zipfile.BadZipFile):
                validate_archive(path, validators())

    def test_corrupt_schema_bank_still_fails(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'fixture.zip'
            fixture(path)
            content = path.read_bytes()
            marker = b'test-only'
            self.assertGreater(content.count(marker), 0)
            path.write_bytes(content.replace(marker, b'X' + marker[1:], 1))
            with self.assertRaises(zipfile.BadZipFile):
                validate_archive(path, validators())
