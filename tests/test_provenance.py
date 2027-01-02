"""Provenance must survive source-adapter input and package export."""
import copy
import gzip
import json
from pathlib import Path
import sqlite3
import sys
import tempfile
import unittest
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from adapters import jmdict, omw
from contract import Builder, export
from contract_lookup import AtlasIndex


class ProvenanceTests(unittest.TestCase):
    def records(self, root):
        source = root/'source.zip'
        with zipfile.ZipFile(source, 'w') as archive:
            archive.writestr('words.json', (Path(__file__).parent/'fixtures/jmdict-consumer-words.json').read_bytes())
        records = {r['id']: r for r in jmdict(source, {'id': 'jmdict-fixture', 'license': 'CC-BY-SA-4.0'})}
        return records['jmdict:ja:1502400'], records['jmdict:ja:1852260']

    def test_export_rejects_source_record_of_different_entry(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            first, second = self.records(root)
            sense = next(s for s in second['senses'] if s['language'] == 'en')
            sense['sourceRecords'] = [first['sourceRecords'][0]['id']]
            builder = Builder(root/'build.sqlite', '0.0.0-test.1')
            try:
                builder.add(first); builder.add(second); builder.finish()
            finally:
                builder.close()
            with self.assertRaisesRegex(ValueError, 'Sense source record is not linked to its canonical entry'):
                export(root/'build.sqlite', root/'release', '0.0.0-test.1')
            self.assertFalse((root/'release').exists())

    def test_identical_source_record_reuse_allowed_conflicting_payload_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            first, _ = self.records(root)
            builder = Builder(root/'build.sqlite', '0.0.0-test.1')
            try:
                builder.add(first); builder.add(copy.deepcopy(first))
                raw = first['sourceRecords'][0]
                changed = copy.deepcopy(first)
                changed['sourceRecords'][0]['record']['id'] = 'incorrect-upstream-id'
                with self.assertRaisesRegex(ValueError, 'Conflicting source record identity'):
                    builder.add(changed)
                stored = json.loads(builder.db.execute('SELECT payload FROM source_records WHERE id=?',
                                                       (raw['id'],)).fetchone()[0])
                self.assertEqual(stored, raw)
            finally:
                builder.close()

    def test_export_rejects_missing_original_source_metadata(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            first, _ = self.records(root)
            first['sources'] = []
            builder = Builder(root/'build.sqlite', '0.0.0-test.1')
            try:
                builder.add(first); builder.finish()
            finally:
                builder.close()
            with self.assertRaisesRegex(ValueError, 'Source record has no source metadata'):
                export(root/'build.sqlite', root/'release', '0.0.0-test.1')
            self.assertFalse((root/'release').exists())

    def test_export_rejects_invalid_intermediate_link(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            first, _ = self.records(root)
            builder = Builder(root/'build.sqlite', '0.0.0-test.1')
            try:
                builder.add(first)
                builder.db.execute('UPDATE entry_source_records SET record_id=?', ('missing-record',))
                builder.finish()
            finally:
                builder.close()
            with self.assertRaisesRegex(ValueError, 'Dangling entry/source record link'):
                export(root/'build.sqlite', root/'release', '0.0.0-test.1')
            self.assertFalse((root/'release').exists())

    def test_wordnet_shared_record_remains_attached_to_each_valid_entry(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root/'ja').write_text('00001740-n\tjpn:lemma\t実体\n00001740-n\tjpn:def\t0\t実在するもの\n')
            (root/'en').write_text('00001740-n\tlemma\tentity\n')
            specs = [dict(id='test-'+lang, language=lang, path=lang, license='test fixture') for lang in ('ja','en')]
            records = list(omw(specs, root))
            builder = Builder(root/'build.sqlite', '0.0.0-test.1')
            try:
                for record in records:
                    builder.add(record)
                builder.finish()
            finally:
                builder.close()
            manifest = export(root/'build.sqlite', root/'release', '0.0.0-test.1')
            paths = {}
            for package in manifest['packages']:
                target = root/package['id'].replace(':', '-')
                target.write_bytes(gzip.decompress((root/'release'/package['file']).read_bytes()))
                paths[package['id']] = target
            index = AtlasIndex(paths['core'], {'en': paths['language:en'], 'ja': paths['language:ja']})
            try:
                with sqlite3.connect(paths['source-records']) as archive:
                    links = set(archive.execute('SELECT entry_id,record_id FROM entry_source_records'))
                    for query in ('実体','entity'):
                        entries = index.search(query, 'en')
                        self.assertTrue(entries, query)
                        for entry in entries:
                            for sense in entry['senses']:
                                self.assertTrue(all((entry['entryId'], ref) in links for ref in sense['sourceRecords']))
                    self.assertTrue(archive.execute(
                        'SELECT record_id FROM entry_source_records GROUP BY record_id HAVING count(*)>1').fetchall())
            finally:
                index.close()

    def test_builder_rejects_non_array_source_record_references(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            first, _ = self.records(root)
            first['senses'][0]['sourceRecords'] = first['sourceRecords'][0]['id']
            builder = Builder(root/'build.sqlite', '0.0.0-test.1')
            try:
                with self.assertRaisesRegex(ValueError, 'Invalid sense'):
                    builder.add(first)
            finally:
                builder.close()


if __name__ == '__main__':
    unittest.main()
