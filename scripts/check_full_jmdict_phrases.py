#!/usr/bin/env python3
"""Offline full JMdict source regression (not the complete Atlas release).

Build the entire hash-pinned JMdict archive, export actual baseline/candidate
schema-2 packages, measure real reference ranks and check source integrity.
No network/download, publication, or pre-existing directory overwrite.
"""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import shutil
import sqlite3
import time

from adapters import jmdict
from check_reviewed_usage import ROOT, REVISION, require
from contract import Builder, export, sha
from contract_lookup import AtlasIndex
from reviewed_usage import apply_reviewed_usage


def unpack_index(manifest, directory):
    paths = {}
    for desc in manifest['packages']:
        if desc['role'] != 'core' and not (
                desc['role'] == 'language' and desc['language'] in {'en', 'de'}):
            continue
        compressed = directory / desc['file']
        require(sha(compressed) == desc['sha256'], 'Compressed package mismatch')
        expanded = compressed.with_suffix('')
        if not expanded.exists():
            with gzip.open(compressed, 'rb') as src, expanded.open('xb') as dst:
                shutil.copyfileobj(src, dst, length=1024*1024)
        require(sha(expanded) == desc['uncompressedSha256'], 'Expanded package mismatch')
        paths[desc['language'] if desc['role'] == 'language' else 'core'] = expanded
    core = paths.pop('core')
    return AtlasIndex(core, paths)


def snapshot(db, overlay_source_id):
    """Hash every original raw source row and its association in bounded memory."""
    out = {}
    for name, sql in (
        ('records', 'SELECT id,source_id,payload FROM source_records WHERE source_id != ? ORDER BY id'),
        ('associations', '''SELECT e.entry_id,e.record_id FROM entry_source_records e
                          JOIN source_records r ON e.record_id=r.id WHERE r.source_id != ?
                          ORDER BY e.entry_id,e.record_id''')):
        h, count = hashlib.sha256(), 0
        for row in db.execute(sql, (overlay_source_id,)):
            h.update(json.dumps(row, ensure_ascii=False, separators=(',', ':')).encode())
            h.update(b'\n'); count += 1
        out[name] = {'sha256': h.hexdigest(), 'rows': count}
    return out


def ranking(index, queries):
    out = []
    for query, target in queries:
        start = time.monotonic()
        hits = index.search(query, 'de', limit=40)
        ids = [h['entryId'] for h in hits]
        rank = ids.index(target)+1 if target in ids else None
        out.append({'query': query, 'expected': target, 'rank': rank,
                    'top3': ids[:3], 'primary': rank is not None and not hits[rank-1]['fallback'],
                    'elapsedMs': round(1000*(time.monotonic()-start), 3)})
    return out


# A valid lexical synonym may tie a new editorial gloss. Keep both.
COLLISION = ('Ende gut, alles gut', 'jmdict:ja:2417840', 'jmdict:ja:2224750')


def accepted(row):
    if row['rank']==1 and row['primary']:
        return True
    return (row['query'],row['expected'],row['top3'][0] if row['top3'] else None)==COLLISION and row['rank']==2 and row['primary']


def homophones(index):
    result = {}
    for kana in ('こうかい','こうしょう','きかん','せいかく','はし'):
        hits=index.search(kana,'de')
        comparable=[h for h in hits if h['matchPenalty']==0 and not h['fallback']]
        common=[h['matchedForm'].get('common') is True for h in comparable]
        require(common and any(common), 'Missing common matches: '+kana)
        require(common == sorted(common, reverse=True), 'Common reading below uncommon reading: '+kana)
        result[kana]=[{'id':h['entryId'],'common':h['matchedForm'].get('common') is True} for h in comparable]
    for spelling, identity in {'黄海':'1181830','後悔':'1269510','公開':'1273370','航海':'1281250'}.items():
        hits=index.search(spelling,'de')
        require(hits and hits[0]['entryId']=='jmdict:ja:'+identity and not hits[0]['fallback'],
                'Exact spelling or primary language changed: '+spelling)
    require(result['こうかい'][0]['id']=='jmdict:ja:1269510', 'Expected common first reading')
    require(any(h['id']=='jmdict:ja:1181830' for h in result['こうかい']), 'Uncommon homophone lost')
    return result


def check_existing(directory):
    """Recheck actual generated packages without rebuilding or overwriting."""
    data=json.loads((ROOT/'data/reviewed-usage.json').read_text())
    queries=[(q,x['entryId']) for x in data['entries'] for sense in x['senses'] if sense['language']=='de'
             for q in [sense['glosses'][0],*sense.get('searchAliases',[])]]
    reports={}
    for name in ('baseline','candidate'):
        root=directory/name
        manifest=json.loads((root/'consumer-manifest.json').read_text())
        index=unpack_index(manifest,root)
        try:
            reports[name]=ranking(index,queries)
            if name=='candidate':
                reports['homophones']=homophones(index)
        finally:
            index.close()
    misses=[r for r in reports['candidate'] if not accepted(r)]
    print('German first baseline',sum(r['rank']==1 and r['primary'] for r in reports['baseline']),
          'candidate',sum(r['rank']==1 and r['primary'] for r in reports['candidate']),
          'of',len(queries), 'unapproved failures',misses,flush=True)
    require(not misses,'Unexpected full JMdict ranking regression')
    return reports


def run(archive, directory):
    require(not directory.exists(), 'Use a fresh output directory')
    lock = ROOT/'data/sources-v2.lock.json'
    overlay = ROOT/'data/reviewed-usage.json'
    spec = next(s for s in json.loads(lock.read_text())['sources'] if s['id']=='jmdict-simplified')
    require(sha(archive)==spec['sha256'], 'Wrong upstream bytes')
    reviewed = json.loads(overlay.read_text())
    queries = [(q,x['entryId']) for x in reviewed['entries'] for sense in x['senses'] if sense['language']=='de'
               for q in [sense['glosses'][0], *sense.get('searchAliases', [])]]
    directory.mkdir(parents=True)
    build = directory/'build.sqlite'
    builder = Builder(build, REVISION)
    try:
        count = 0
        for record in jmdict(archive, spec):
            builder.add(record); count += 1
            if count % 25000 == 0:
                builder.db.commit()
                print('Source entries', count, flush=True)
        builder.finish()
        origin = '__no_editorial_source_yet__'
        # Scope exact upstream source records only; additional editorial records
        # must not alter upstream bytes or entry associations.
        before = snapshot(builder.db, origin)
        entries = builder.db.execute('SELECT count(*) FROM entries').fetchone()[0]
        senses = builder.db.execute('SELECT count(*) FROM senses').fetchone()[0]
        primary = builder.db.execute("SELECT count(*) FROM senses WHERE language='de'").fetchone()[0]
        print('Built', entries, 'entries', senses, 'senses', primary, 'German', flush=True)
        builder.close()
        base_dir = directory/'baseline'
        bm = export(build, base_dir, REVISION)
        index = unpack_index(bm, base_dir)
        try:
            base = ranking(index, queries)
        finally:
            index.close()
        print('Baseline first',sum(r['rank']==1 and r['primary'] for r in base),'of',len(base),flush=True)
        builder.db = sqlite3.connect(build)
        apply_reviewed_usage(builder,overlay)
        builder.finish()
        source_ids = [row[0] for row in builder.db.execute('SELECT id FROM sources WHERE id!=?',(spec['id'],))]
        require(len(source_ids)==1, 'Unexpected extra source')
        after = snapshot(builder.db, source_ids[0])
        require(before==after, 'Upstream source rows/associations changed')
        require(builder.db.execute('SELECT count(*) FROM entries').fetchone()[0]==entries, 'Entry identity count changed')
        expected = senses + sum(len(x['senses']) - int('suppress' in x) for x in reviewed['entries'])
        require(builder.db.execute('SELECT count(*) FROM senses').fetchone()[0]==expected, 'Unexpected sense delta')
        for x in reviewed['entries']:
            if 'suppress' in x:
                old = x['suppress']
                require(builder.db.execute('SELECT 1 FROM source_records WHERE id=?',(old['sourceRecord'],)).fetchone(), 'Missing original record')
                require(not builder.db.execute('SELECT 1 FROM senses WHERE id=?',(old['senseId'],)).fetchone(), 'Invalid old sense remains')
        builder.close()
        cand_dir = directory/'candidate'
        cm = export(build, cand_dir, REVISION)
        index = unpack_index(cm,cand_dir)
        try:
            candidate = ranking(index,queries)
            homophone_results=homophones(index)
        finally:
            index.close()
        misses = [r for r in candidate if not accepted(r)]
        report = {'scope':'entire pinned JMdict only; no JMnedict, WordNet, legacy/redirect sources or native UI',
                  'sourceSha256':spec['sha256'],'overlaySha256':sha(overlay),'lockSha256':sha(lock),
                  'sourceEntries':count,'entryCount':entries,'baselineSenseCount':senses,
                  'baselineGermanSenses':primary,'candidateSenseCount':expected,
                  'provenance':before,'queryCount':len(queries),
                  'baselineFirst':sum(r['rank']==1 and r['primary'] for r in base),
                  'candidateFirst':sum(r['rank']==1 and r['primary'] for r in candidate),
                  'homophones':homophone_results,
                  'baseline':base,'candidate':candidate,'misses':misses,
                  'baselineCoreSha256':bm['packages'][0]['uncompressedSha256'],
                  'candidateCoreSha256':cm['packages'][0]['uncompressedSha256']}
        (directory/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
        print('Candidate first',report['candidateFirst'],'of',len(queries),'misses',misses,flush=True)
        require(not misses, 'Full JMdict ranking failures; see report.json')
    finally:
        builder.close()


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('jmdict_zip',type=Path)
    parser.add_argument('output',type=Path)
    parser.add_argument('--verify-built',action='store_true',help='Recheck local generated packages; no rebuild or provenance re-audit')
    args=parser.parse_args()
    if args.verify_built:
        check_existing(args.output)
    else:
        run(args.jmdict_zip,args.output)
