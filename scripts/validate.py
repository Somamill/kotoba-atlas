#!/usr/bin/env python3
"""Validate every bank against pinned upstream Yomitan schemas and check regressions."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import urllib.request
import zipfile


REF = 'ce1b1bffa0e8819716317f3717932a7fe91e8d52'
ROOT = Path(__file__).resolve().parents[1]


def load_validators():
    import fastjsonschema
    cache = ROOT / '.cache/schemas' / REF
    cache.mkdir(parents=True, exist_ok=True)
    validators = {}
    for kind in ['index', 'term-bank-v3', 'term-meta-bank-v3', 'kanji-bank-v3', 'tag-bank-v3']:
        name = 'dictionary-' + kind + '-schema.json'
        path = cache / name
        if not path.exists():
            data = urllib.request.urlopen('https://raw.githubusercontent.com/yomidevs/yomitan/' + REF + '/ext/data/schemas/' + name).read()
            json.loads(data)
            temporary = path.with_suffix('.' + str(os.getpid()) + '.tmp')
            temporary.write_bytes(data)
            temporary.replace(path)
        validators[kind] = fastjsonschema.compile(json.loads(path.read_text()))
    return validators


def validate_archive(archive_path, validators):
    examples = {term: [] for term in ['羅睺', '物ノ怪', '鎌かけて', '鎌かける', '鎌を掛ける', '食べる',
                                    '天驅ける', '驅ける', '濕氣る', '湿氣る', '濕気る']}
    with zipfile.ZipFile(archive_path) as archive:
        edition_index = json.loads(archive.read('index.json'))
    edition = edition_index.get('targetLanguage')
    edition_archive = edition_index['title'].replace('_', ' ').startswith('Kotoba Atlas')
    profile = 'migaku-word-banks' if edition_index['title'].endswith('_Migaku') else 'full'
    if edition_archive and edition_index['revision'] != '1.0.0':
        with zipfile.ZipFile(archive_path) as check:
            assert 'index.json' in check.namelist(), 'Missing root index'
            assert len(check.namelist()) == len(set(check.namelist())), 'Duplicate ZIP members'
            assert all(not name.startswith('/') and '..' not in name.split('/') and '\\' not in name for name in check.namelist()), 'Unsafe archive path'
            if profile == 'migaku-word-banks':
                assert __import__('re').fullmatch(r'[A-Za-z_][A-Za-z0-9_]*', archive_path.stem), 'Unsafe legacy Migaku dictionary name'
                assert all(not name.endswith('.json') or name == 'index.json' or __import__('re').fullmatch(r'term_bank_\d+\.json', name) for name in check.namelist()), 'Unexpected JSON bank in Migaku export'
                assert check.read('SOURCES.txt'), 'Missing source manifest'
        if edition_index['revision'] not in {'1.0.0', '1.0.1'}:
            assert profile == 'full', 'Only complete language editions are released'
            from editions import edition_stem
            assert archive_path.stem == edition_stem(edition, edition_index['revision']), 'Unexpected edition filename'
        if edition_index['revision'] not in {'1.0.0', '1.0.1', '1.0.2'}:
            from editions import check_transfer_budget
            check_transfer_budget(archive_path.stat().st_size)
        for term in ['てぇてぇ', 'ぬまる', '沼る', '推し活する', 'ワンチャン', '蛙化現象']:
            examples[term] = []
    entries = banks = 0
    with zipfile.ZipFile(archive_path) as archive:
        assert 'licenses/wadoku.txt' in archive.namelist(), 'Missing source licence'
        # Exhaust every member to keep CRC verification, but do not inflate an
        # entire multi-gigabyte dictionary once for testzip and again for schemas.
        for info in archive.infolist():
            name = info.filename
            if edition_archive and name.startswith(('term_bank_', 'term_meta_bank_', 'kanji_bank_', 'tag_bank_')):
                assert info.file_size <= 2 * 1024 * 1024, 'Oversized dictionary bank: ' + name
            if name == 'index.json':
                validators['index'](json.loads(archive.read(info)))
                continue
            if name.startswith('term_meta_bank_'):
                validators['term-meta-bank-v3'](json.loads(archive.read(info)))
                continue
            if name.startswith('kanji_bank_'):
                validators['kanji-bank-v3'](json.loads(archive.read(info)))
                continue
            if name.startswith('tag_bank_'):
                validators['tag-bank-v3'](json.loads(archive.read(info)))
                continue
            if not name.startswith('term_bank_'):
                # Source notices, images, and other non-schema members still
                # need CRC validation. Read through EOF with a bounded buffer.
                with archive.open(info) as stream:
                    while stream.read(1024 * 1024):
                        pass
                continue
            rows = json.loads(archive.read(info))
            validators['term-bank-v3'](rows)
            for row in rows:
                assert row[0] and row[5] and all(isinstance(g, str) and g for g in row[5])
                if row[0] in examples:
                    examples[row[0]].append({'reading': row[1], 'rules': row[3], 'sources': [g.split('\n', 1)[0] for g in row[5]]})
                if edition_archive:
                    labels = [g.split('\n', 1)[0] for g in row[5]]
                    assert any(not s.startswith(('[Pitch •', '[Frequency •')) for s in labels), 'Metadata-only search result'
                    has_de = any(s.startswith('[DE •') for s in labels)
                    has_en = any(s.startswith('[EN •') for s in labels)
                    if edition == 'en':
                        assert not has_de, 'German definition in English edition'
                    if edition == 'de' and has_de:
                        assert not has_en, 'Redundant English fallback beside German definition'
                    assert not ('[EN • Jitendex]' in labels and '[EN • JMdict]' in labels), 'Overlapping core dictionaries'
            entries += len(rows)
            banks += 1
            if banks % 50 == 0:
                print('Validated', banks, 'banks /', entries, 'entries', flush=True)
    assert all(examples.values()), 'Missing regression term'
    assert any('v1' in row['rules'].split() for row in examples['鎌かける']), 'Lost phrase deinflection rule'
    assert any('v1' in row['rules'].split() for row in examples['食べる']), 'Lost source deinflection rule'
    for term, rule in [('天驅ける', 'v1'), ('驅ける', 'v1'), ('濕氣る', 'v5'), ('湿氣る', 'v5'), ('濕気る', 'v5')]:
        assert any(rule in row['rules'].split() for row in examples[term]), 'Lost alternate-spelling verb rule: ' + term
    assert any('EN' in s for row in examples['羅睺'] for s in row['sources']), 'Missing English definition'
    with archive_path.open('rb') as stream:
        checksum = hashlib.file_digest(stream, 'sha256').hexdigest()
    return {'archive': archive_path.name, 'entries': entries, 'banks': banks,
              'sha256': checksum,
              'upstream_schema_ref': REF, 'schema_validation': 'all included index, word, metadata, kanji and tag banks passed',
              'examples': examples, 'browser_import_tested': False,
              'edition': edition, 'profile': profile, 'edition_policy_validation': edition_archive,
              'limitation': 'Schema and lexical tests do not verify host tokenization or browser import.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    args = parser.parse_args()
    report = validate_archive(args.archive, load_validators())
    dest = args.archive.with_suffix('.validation.json')
    dest.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print('PASS:', report['entries'], 'entries;', report['banks'], 'banks;', dest.name, flush=True)


if __name__ == '__main__':
    main()
