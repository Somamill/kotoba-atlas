"""Read-only literal German gloss coverage audit of the pinned beta.2 DE pack.

Not a consumer lookup test: exact boundary matches in existing gloss strings,
excluding source examples. Query variants are tested separately even if nested.
"""
import argparse
import sqlite3
import json
import re
from pathlib import Path
from contextlib import closing
from audit_expression_coverage import verify
from structured import normalized

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = '8acb36019ea71fcbe9de102242cc8f73e7b64788d165dcb74aad4d2ace9ecf00'


def audit(path):
    verify(path, EXPECTED)
    candidate = json.loads((ROOT/'data/reviewed-usage.json').read_text())
    rows = candidate['entries'][9:]
    lookup = {}
    for item in rows:
        for sense in item['senses']:
            for query in sense['glosses']+sense['searchAliases']:
                key = normalized(query)
                if key in lookup:
                    raise ValueError('Duplicate phrase in audit: '+query)
                lookup[key] = item['entryId']
    hits = {key:set() for key in lookup}
    patterns = {key:re.compile(r'(?<!\w)'+re.escape(key)+r'(?!\w)') for key in lookup}
    count = 0
    with closing(sqlite3.connect(path.resolve().as_uri()+'?mode=ro', uri=True)) as db:
        db.execute('PRAGMA trusted_schema=OFF')
        about = dict(db.execute('SELECT key,value FROM about'))
        if about.get('revision') != '1.1.0-beta.2' or about.get('language') != 'de' or about.get('schema') != '2':
            raise ValueError('Mismatch in complete published DE native pack')
        for identity, payload in db.execute('SELECT entry_id,payload FROM senses'):
            count += 1
            for gloss in json.loads(payload)['glosses']:
                value = normalized(gloss)
                for key, pattern in patterns.items():
                    if key in value and pattern.search(value):
                        hits[key].add(identity)
    return {'sourceSHA256':EXPECTED,'senseCount':count,'queries':{
        key:{'target':lookup[key],'matchingEntries':sorted(hits[key]),
             'targetLiteralMatch':lookup[key] in hits[key]} for key in lookup}}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('de_sqlite',type=Path)
    print(json.dumps(audit(parser.parse_args().de_sqlite),ensure_ascii=False,sort_keys=True,indent=2))
