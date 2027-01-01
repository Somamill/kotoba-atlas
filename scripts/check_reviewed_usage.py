#!/usr/bin/env python3
"""Local pinned-source regression for the schema-2 editorial candidate.

Reads only selected licensed JMdict entries from the exact existing source ZIP.
Produces isolated small packages through the actual producer and both browser
exports; no source archive, data payload, publication or network operation here.
"""
import argparse
import gzip
import json
from pathlib import Path
import sqlite3
import tempfile
import zipfile

from adapters import jmdict, words
from browser_contract import export as export_browser
from contract import Builder, export, sha
from contract_lookup import AtlasIndex
from reviewed_usage import apply_reviewed_usage

ROOT = Path(__file__).resolve().parents[1]
CONTROLS = {'1267760', '1318680', '1156320', '1267730', '1677740', '1665080', '1232660'}
PRIDE = 'jmdict:ja:2827805'
PRE = 'jmdict:ja:2126050'
POST = 'jmdict:ja:1532270'
PROVERB = 'jmdict:ja:2417840'
REVISION = '0.0.0-beta.1'  # temporary test package only


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def load_index(manifest, release, target):
    core = None
    packs = {}
    for descriptor in manifest['packages']:
        path = target/descriptor['file'].removesuffix('.gz')
        path.write_bytes(gzip.decompress((release/descriptor['file']).read_bytes()))
        require(sha(path) == descriptor['uncompressedSha256'], 'Package checksum drift')
        if descriptor['role'] == 'core':
            core = path
        elif descriptor['role'] == 'language':
            packs[descriptor['language']] = path
    return AtlasIndex(core, packs)


def query_ids(index, query, primary='de'):
    return [row['entryId'] for row in index.search(query, primary)]


def run(archive):
    fixture_path = ROOT/'data/reviewed-usage.json'
    fixture = json.loads(fixture_path.read_text())
    spec = next(x for x in json.loads((ROOT/'data/sources-v2.lock.json').read_text())['sources']
                if x['id'] == 'jmdict-simplified')
    require(sha(archive) == spec['sha256'], 'Incorrect upstream source checksum')
    wanted = {item['entryId'].rsplit(':', 1)[-1] for item in fixture['entries']} | CONTROLS
    selected = [word for word in words(archive) if word['id'] in wanted]
    require({word['id'] for word in selected} == wanted, 'Pinned upstream identity missing')
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        subset = root/'source.zip'
        with zipfile.ZipFile(subset, 'w') as z:
            z.writestr('subset.json', json.dumps({'words': selected}, ensure_ascii=False))
        builder = Builder(root/'before.sqlite', REVISION)
        for record in jmdict(subset, spec):
            builder.add(record)
        builder.finish()
        # Copy a committed intermediate before any editorial changes.
        builder.db.close()
        before = load_index(export(root/'before.sqlite', root/'baseline', REVISION),
                            root/'baseline', root/'baseline')
        queries = ['stolz sein auf jemanden', 'auf jemanden stolz sein', 'stolz auf jemanden sein',
                   'ich bin stolz auf dich', 'stolz auf dich', 'Guter Rutsch', 'Guten Rutsch']
        try:
            for query in queries[:5]:
                require(PRIDE not in query_ids(before, query), 'Unexpected baseline pride match: '+query)
            for query in queries[5:]:
                require(PRE not in query_ids(before, query), 'Unexpected baseline New Year match: '+query)
            original_de = next(row for row in before.search('終わりよければすべてよし', 'de') if row['entryId'] == PROVERB)
            expected_old = fixture['entries'][4]['suppress']['senseId']
            require(any(s['id'] == expected_old for s in original_de['senses']), 'Wrong source sense not reproduced')
        finally:
            before.close()

        # Reopen the exact build in place (Builder schema is already initialized).
        builder.db = sqlite3.connect(root/'before.sqlite')
        initial = builder.db.execute('SELECT count(*) FROM senses').fetchone()[0]
        original_payloads = dict(builder.db.execute('SELECT id,payload FROM source_records'))
        original_records = len(original_payloads)
        # A tampered form must reject the entire transaction and leave old data in place.
        changed = json.loads(fixture_path.read_text())
        changed['entries'][-1]['reading'] = 'invalid'
        invalid = root/'invalid.json'
        invalid.write_text(json.dumps(changed))
        try:
            apply_reviewed_usage(builder, invalid)
            raise AssertionError('Wrong form did not fail closed')
        except ValueError:
            pass
        require(builder.db.execute('SELECT count(*) FROM senses').fetchone()[0] == initial,
                'Rejected editorial pass partially changed data')
        changed = json.loads(fixture_path.read_text())
        changed['entries'][4]['suppress']['sourceRecord'] = 'wrong'
        invalid.write_text(json.dumps(changed))
        try:
            apply_reviewed_usage(builder, invalid)
            raise AssertionError('Wrong provenance did not fail closed')
        except ValueError:
            pass
        require(builder.db.execute('SELECT count(*) FROM source_records').fetchone()[0] == original_records,
                'Rejected provenance partially changed source data')
        apply_reviewed_usage(builder, fixture_path)
        builder.finish()
        added = sum(len(x['senses']) for x in fixture['entries'])
        require(builder.db.execute('SELECT count(*) FROM senses').fetchone()[0] == initial+added-sum('suppress' in item for item in fixture['entries']),
                'Unexpected change in source-sense count')
        old_source = fixture['entries'][4]['suppress']['sourceRecord']
        require(builder.db.execute('SELECT 1 FROM source_records WHERE id=?', (old_source,)).fetchone(),
                'Original wrong sense source provenance was lost')
        require(not builder.db.execute('SELECT 1 FROM senses WHERE id=?', (expected_old,)).fetchone(),
                'Incorrect sense still searchable')
        require(builder.db.execute('SELECT count(*) FROM entries').fetchone()[0] == len(wanted),
                'Created or lost an entry identity')
        retained = dict(builder.db.execute('SELECT id,payload FROM source_records'))
        require(all(retained.get(key) == value for key, value in original_payloads.items()),
                'Original licensed source record bytes changed')
        builder.close()

        release = root/'candidate'
        index = load_index(export(root/'before.sqlite', release, REVISION), release, release)
        try:
            for query in queries:
                # The exact FTS phrase (not loose token intersection) must hit the intended identity.
                ids = {row[0] for row in index.db.execute(
                    """SELECT entry_id FROM reverse_keys WHERE language='de' AND id IN
                       (SELECT rowid FROM reverse_search WHERE reverse_search MATCH ?)""",
                    ('"' + query + '"',))}
                require((PRIDE if query in queries[:5] else PRE) in ids,
                        'Whole-phrase index match failed: '+query)
            for query in queries[:5]:
                first = index.search(query, 'de')[0]
                require(first['entryId'] == PRIDE and not first['fallback'], 'Pride query did not rank first: '+query)
                require(any(g == 'auf jemanden stolz sein' for s in first['senses'] for g in s['glosses']),
                        'Pride German sense absent')
            for query in queries[5:]:
                ids = query_ids(index, query)
                require(ids and ids[0] == PRE and POST not in ids, 'Pre/post-year greeting mixed: '+query)
            require(query_ids(index, 'Frohes neues Jahr')[0] == POST, 'Post-year greeting not first')
            require(PRE not in query_ids(index, 'Frohes neues Jahr'), 'Pre-year greeting mixed into post-year lookup')
            require(query_ids(index, 'Ende gut, alles gut')[0] == PROVERB, 'Proverb not found')
            for query, expected in [('für digitale Inhalte bezahlen', 'jmdict:ja:1195770'),
                                    ('etwas aufschlüsseln', 'jmdict:ja:2016890'),
                                    ('komplexe Punkte ordnen', 'jmdict:ja:1272390'),
                                    ('ehrlich gesagt', 'jmdict:ja:1377980')]:
                require(expected in query_ids(index, query), 'Missing reviewed modern sense: '+query)
            require('jmdict:ja:1267760' in query_ids(index, '誇る'), 'Boasting control lost')
            require(PRIDE not in query_ids(index, 'prahlen'), 'Pride result conflated with boasting')
            for language in ('de', 'en', 'ja'):
                require('jmdict:ja:1272390' in query_ids(index, '交通整理', language),
                        'Recognized entry lost in '+language)
            require(query_ids(index, 'ich bin stolz auf dich')[0] == PRIDE, 'Reverse alias failed')
            print(json.dumps({q: query_ids(index, q)[:3] for q in queries+['Frohes neues Jahr','Ende gut, alles gut']},
                             ensure_ascii=False))
        finally:
            index.close()

        for language in ('en','de'):
            browser = export_browser(root/'before.sqlite', root/'browser', REVISION, language, optimize=False)
            with zipfile.ZipFile(browser) as z:
                rows = [row for n in z.namelist() if n.startswith('term_bank_') for row in json.loads(z.read(n))]
            require(rows and all(len(row)==8 for row in rows), 'Bad browser rows')
            if language == 'de':
                pride = next(row for row in rows if row[0]=='誇りに思う' and row[6]==2827805)
                require(any('auf jemanden stolz sein' in g for g in pride[5]), 'Browser pride sense absent')
                proverb = next(row for row in rows if row[0]=='終わりよければすべてよし' and row[6]==2417840)
                require(not any('Shakespeare' in g for g in proverb[5]), 'Wrong proverb title retained')
                require(not any('ich bin stolz auf dich' in g.casefold() for g in pride[5] if not g.startswith('Example:')),
                        'Search aliases leaked into glossary instead of original example')
        print('PASS:', len(wanted), 'pinned upstream entries;', added, 'new editorial senses, reviewed bad source senses omitted:', sum('suppress' in item for item in fixture['entries']), '; provenance retained; both browser exports and native reference search.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('jmdict_zip', type=Path)
    run(parser.parse_args().jmdict_zip)
