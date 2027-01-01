#!/usr/bin/env python3
"""Verify source-backed German social constructions against real pinned data."""
import argparse
import json
from pathlib import Path
import sqlite3
import tempfile
import zipfile

from adapters import jmdict, words
from browser_contract import export as export_browser
from check_reviewed_usage import ROOT, REVISION, load_index, query_ids, require
from contract import Builder, export, sha
from reviewed_usage import apply_reviewed_usage

# Additional deliberately similar concepts, not generated dictionary data.
CONTROLS = {'1198180','1289780','2833583','1851450','1309180','1473210','1221700',
            '1267760','1318680','1156320','1359730','1207250','1436730','1271310',
            '1557350','1153890','1003170'}
BASE_COUNT = 9


def run(source_archive):
    path = ROOT/'data/reviewed-usage.json'
    data = json.loads(path.read_text())
    spec = next(x for x in json.loads((ROOT/'data/sources-v2.lock.json').read_text())['sources']
                if x['id']=='jmdict-simplified')
    require(sha(source_archive)==spec['sha256'], 'Incorrect pinned upstream bytes')
    new = data['entries'][BASE_COUNT:]
    wanted = {item['entryId'].rsplit(':',1)[-1] for item in data['entries']} | CONTROLS
    selected = [word for word in words(source_archive) if word['id'] in wanted]
    require({word['id'] for word in selected}==wanted, 'Missing canonical source entries')
    queries = []
    for item in new:
        sense = item['senses'][0]
        # First gloss and every explicit inflected alias: user-facing reverse tests.
        queries.extend((query, item['entryId']) for query in [sense['glosses'][0], *sense['searchAliases']])
    require(len({q.casefold() for q,_ in queries})==len(queries), 'Ambiguous review query fixture')
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        subset = root/'source.zip'
        with zipfile.ZipFile(subset,'w') as zipped:
            zipped.writestr('subset.json', json.dumps({'words':selected}, ensure_ascii=False))
        build = root/'intermediate.sqlite'
        builder = Builder(build, REVISION)
        for record in jmdict(subset,spec):
            builder.add(record)
        builder.finish()
        records_before = dict(builder.db.execute('SELECT id,payload FROM source_records'))
        sense_count = builder.db.execute('SELECT count(*) FROM senses').fetchone()[0]
        builder.close()
        before_release = root/'baseline'
        baseline = load_index(export(build,before_release,REVISION),before_release,before_release)
        try:
            base_first = sum(query_ids(baseline,q)[:1]==[target] for q,target in queries)
            base_found = sum(target in query_ids(baseline,q) for q,target in queries)
        finally:
            baseline.close()

        builder.db = sqlite3.connect(build)
        flawed = json.loads(path.read_text())
        next(x for x in flawed['entries'] if x['entryId']=='jmdict:ja:1221820')['suppress']['sourceRecord']='wrong'
        invalid = root/'invalid.json'
        invalid.write_text(json.dumps(flawed))
        try:
            apply_reviewed_usage(builder, invalid)
            raise AssertionError('Second suppression with wrong provenance did not fail')
        except ValueError:
            pass
        require(dict(builder.db.execute('SELECT id,payload FROM source_records'))==records_before,
                'Rejected social overlay changed provenance')
        require(builder.db.execute('SELECT count(*) FROM senses').fetchone()[0]==sense_count,
                'Rejected social overlay changed senses')
        apply_reviewed_usage(builder,path)
        builder.finish()
        num_suppressed = sum('suppress' in x for x in data['entries'])
        num_added = sum(len(x['senses']) for x in data['entries'])
        require(builder.db.execute('SELECT count(*) FROM senses').fetchone()[0]==sense_count+num_added-num_suppressed,
                'Unexpected number of sense changes')
        require(builder.db.execute('SELECT count(*) FROM entries').fetchone()[0]==len(wanted),
                'Unexpected new or removed entry identity')
        records_after = dict(builder.db.execute('SELECT id,payload FROM source_records'))
        require(all(records_after.get(k)==v for k,v in records_before.items()), 'Original source payload changed')
        for x in data['entries']:
            if 'suppress' in x:
                old=x['suppress']
                require(old['sourceRecord'] in records_after, 'Original source record lost')
                require(not builder.db.execute('SELECT 1 FROM senses WHERE id=?',(old['senseId'],)).fetchone(),
                        'Reviewed German old sense still searchable')
        builder.close()

        release = root/'candidate'
        index = load_index(export(build,release,REVISION),release,release)
        failures = []
        try:
            for query,target in queries:
                first = index.search(query,'de')
                if not first or first[0]['entryId']!=target or first[0]['fallback']:
                    failures.append((query,target,[r['entryId'] for r in first[:3]]))
                match = ('"' +query+ '"',)
                exact = {row[0] for row in index.db.execute(
                    """SELECT entry_id FROM reverse_keys WHERE language='de' AND id IN
                    (SELECT rowid FROM reverse_search WHERE reverse_search MATCH ?)""", match)}
                require(target in exact,'Whole phrase FTS missed '+query)
            print('baseline first',base_first,'found',base_found,'of',len(queries))
            print('candidate ranking misses',failures)
            require(not failures,'German query did not rank expected identity first')
            pairs = [
                ('sich auf etwas freuen','1207260','1218760'),
                ('sich über etwas freuen','1218760','1207260'),
                ('ich mache mir sorgen um dich','1360930','1591980'),
                ('auf jemanden Rücksicht nehmen','1591980','1360930'),
                ('jemandem etwas nachtragen','1290050','1221820'),
                ('jemandem etwas übel nehmen','1221820','1290050'),
                ('ich verlasse mich auf dich','2139800','2019390'),
                ('ich zähle darauf','2019390','2139800'),
                ('Gefallen an etwas finden','1221740','1221680'),
                ('mach dir keinen kopf','1221680','1221740'),
            ]
            for query,target,confusable in pairs:
                hits=query_ids(index,query)
                require(hits[:1]==['jmdict:ja:'+target] and 'jmdict:ja:'+confusable not in hits[:1],
                        'Confusable contexts ranked incorrectly: '+query)
            # Former German agent/experiencer reversal must no longer retrieve this subject-side idiom.
            require('jmdict:ja:1221820' not in query_ids(index,'jmdn. kränken'),'Wrong direction remains')
            require(query_ids(index,'SICH AUF ETWAS FREUEN')[:1]==['jmdict:ja:1207260'],'Case-normalization regression')
            require(query_ids(index,'  ich vermisse dich  ')[:1]==['jmdict:ja:1558760'],'Whitespace normalization regression')
            # Spot-check Japanese inflection already implemented (not an invented German sentence translator).
            require('jmdict:ja:1212670' in query_ids(index,'慣れた'),'Japanese inflected control lost')
            require('jmdict:ja:1548570' in query_ids(index,'落ち込んだ'),'Japanese inflected control lost')
            require(query_ids(index,'ich bin stolz auf dich')[:1]==['jmdict:ja:2827805'],'Prior pride regression')
            require(query_ids(index,'Guten Rutsch')[:1]==['jmdict:ja:2126050'],'Prior New Year regression')
        finally:
            index.close()
        for language in ('en','de'):
            browser=export_browser(build,root/'browser',REVISION,language,optimize=False)
            with zipfile.ZipFile(browser) as zipped:
                rows=[row for name in zipped.namelist() if name.startswith('term_bank_')
                      for row in json.loads(zipped.read(name))]
            require(rows and all(len(row)==8 for row in rows),'Browser shape')
            if language=='de':
                for item in new:
                    seq=int(item['entryId'].rsplit(':',1)[-1])
                    matches=[r for r in rows if r[0]==item['term'] and r[6]==seq]
                    require(matches and any(item['senses'][0]['glosses'][0] in g
                            for row in matches for g in row[5]),'German browser missing '+item['term'])
                    require(not any('[English fallback]' in gl for row in matches for gl in row[5]),
                            'Reviewed DE sense still English fallback: '+item['term'])
        print('PASS',len(wanted),'pinned identities,',len(new),'new social senses,',len(queries),
              'whole German construction/variant tests; old corrections, native reference, both browser exports and transaction integrity.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('jmdict_zip',type=Path)
    run(parser.parse_args().jmdict_zip)
