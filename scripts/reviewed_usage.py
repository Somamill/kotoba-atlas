"""Apply small source-reviewed editorial senses to existing lexical identities.

No upstream raw record is changed. One explicitly reviewed, pinned wrong sense
may be omitted from lookup/export while its original source record is retained.
"""
import json
from pathlib import Path
import re

from adapters import LANGUAGES
from structured import digest, normalized

SOURCE = {
    'id': 'atlas-reviewed-usage',
    'license': 'CC-BY-SA-4.0',
    'attribution': 'Original Kotoba Atlas editorial meanings, usage examples and query aliases. Linked sources attest usage, not copied definitions.',
}


def strings(values, label, allow_empty=False):
    if not isinstance(values, list) or (not values and not allow_empty) or any(
        not isinstance(value, str) or not value.strip() for value in values
    ):
        raise ValueError('Invalid reviewed usage '+label)
    if len(set(map(normalized, values))) != len(values):
        raise ValueError('Duplicate reviewed usage '+label)
    return values


def apply_reviewed_usage(builder, path):
    data = json.loads(Path(path).read_text(encoding='utf-8'))
    if data.get('schemaVersion') != 1 or data.get('license') != SOURCE['license']:
        raise ValueError('Invalid reviewed usage licence/schema')
    entries = data['entries']
    if len({item['entryId'] for item in entries}) != len(entries):
        raise ValueError('Duplicate reviewed usage identity')
    db = builder.db
    db.execute('SAVEPOINT reviewed_usage')
    try:
        for item in entries:
            entry_id = item['entryId']
            if not re.fullmatch(r'jmdict:ja:[0-9]+', entry_id):
                raise ValueError('Reviewed usage requires a canonical JMdict identity')
            identity = db.execute('SELECT source_language,kind,rules FROM entries WHERE id=?', (entry_id,)).fetchone()
            if not identity or identity[:2] != ('ja', 'lexical'):
                raise ValueError('Reviewed usage missing canonical lexical identity: '+entry_id)
            form = db.execute("""SELECT payload FROM forms WHERE entry_id=? AND text=? AND reading=?
                  AND kind='headword'""", (entry_id, item['term'], item['reading'])).fetchone()
            if not form:
                raise ValueError('Reviewed usage form/reading drift: '+entry_id)
            refs = strings(item['references'], 'references')
            if any(not url.startswith('https://') for url in refs):
                raise ValueError('Reviewed usage requires HTTPS source references')
            record_id = SOURCE['id']+':'+digest(item)
            approved = []
            seen = set()
            for note in item['senses']:
                language = note['language']
                if language not in LANGUAGES or language in seen:
                    raise ValueError('Invalid or repeated reviewed usage language')
                seen.add(language)
                glosses = strings(note['glosses'], 'glosses')
                aliases = strings(note.get('searchAliases', []), 'search aliases', allow_empty=True)
                tags = strings(note['tags'], 'tags')
                example = note['example']
                if not isinstance(example.get('text'), str) or not example['text'].strip():
                    raise ValueError('Reviewed usage requires original example')
                if 'translation' in example and example.get('translationLanguage') != language:
                    raise ValueError('Reviewed usage example language mismatch')
                if not isinstance(note['register'], str) or not note['register'].strip():
                    raise ValueError('Reviewed usage requires register note')
                payload = {
                    'language': language, 'kind': 'editorial-usage', 'glosses': glosses,
                    'tags': tags, 'register': note['register'], 'restrictions': {},
                    'examples': [example], 'references': refs,
                }
                if aliases:
                    payload['searchAliases'] = aliases
                payload['id'] = entry_id+':reviewed:'+language+':'+digest(payload)
                payload['sourceRecords'] = [record_id]
                approved.append(payload)
            if not approved:
                raise ValueError('Reviewed usage requires a sense')

            obsolete = item.get('suppress')
            if obsolete:
                old = db.execute('SELECT entry_id,language,payload FROM senses WHERE id=?',
                                 (obsolete['senseId'],)).fetchone()
                linked = db.execute("""SELECT 1 FROM source_records s JOIN entry_source_records l
                      ON l.record_id=s.id WHERE s.id=? AND s.source_id='jmdict-simplified'
                      AND l.entry_id=?""", (obsolete['sourceRecord'], entry_id)).fetchone()
                if not old or not linked or old[:2] != (entry_id, 'de') or 'de' not in seen:
                    raise ValueError('Reviewed sense suppression source drift: '+entry_id)
                original = json.loads(old[2])
                if original.get('kind') != 'definition' or original.get('sourceRecords') != [obsolete['sourceRecord']]:
                    raise ValueError('Reviewed sense suppression provenance changed: '+entry_id)
                # Keep source_records and entry_source_records intact for attribution and audit.
                db.execute('DELETE FROM senses WHERE id=?', (obsolete['senseId'],))
            builder.add({
                'id': entry_id, 'sourceLanguage': 'ja', 'kind': 'lexical',
                'headwords': [json.loads(form[0])], 'inflections': identity[2].split(),
                'sources': [SOURCE], 'sourceRecords': [{
                    'id': record_id, 'source': SOURCE['id'], 'record': item,
                }], 'senses': approved,
            })
    except Exception:
        db.execute('ROLLBACK TO SAVEPOINT reviewed_usage')
        db.execute('RELEASE SAVEPOINT reviewed_usage')
        raise
    db.execute('RELEASE SAVEPOINT reviewed_usage')
