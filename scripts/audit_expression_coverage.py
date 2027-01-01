#!/usr/bin/env python3
"""Audit published browser exact forms/readings and crosswalk to a native JA pack.

This is a release evidence tool, not a dictionary builder or consumer UI test.
It emits no copied glosses, examples or lexical assets.
"""
import argparse
import hashlib
import json
import re
import sqlite3
import zipfile
from contextlib import closing
from pathlib import Path

from structured import normalized


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def verify(path, expected):
    actual = sha256(path)
    if actual != expected:
        raise ValueError(f"Unexpected checksum for {path.name}: {actual}")
    return actual


def browser_sequence(identity):
    # Match browser_contract.sequence; browser exports reject sequence collisions.
    if identity.startswith("jmdict:ja:"):
        return int(identity.rsplit(":", 1)[-1])
    return 1_000_000_000 + int(hashlib.sha256(identity.encode()).hexdigest()[:13], 16)


def inspect_browser(path, expected, words):
    digest = verify(path, expected)
    result = {word: {"form": 0, "reading": 0, "sequences": set()} for word in words}
    rows = banks = 0
    with zipfile.ZipFile(path) as archive:
        index = json.loads(archive.read("index.json"))
        for member in archive.namelist():
            if not re.fullmatch(r"term_bank_\d+\.json", member):
                continue
            banks += 1
            for row in json.loads(archive.read(member)):
                rows += 1
                form, reading = (normalized(row[i]) for i in (0, 1))
                for value, kind in ((form, "form"), (reading, "reading")):
                    if value in result:
                        result[value][kind] += 1
                        result[value]["sequences"].add(row[6])
    for info in result.values():
        info["sequences"] = sorted(info["sequences"])
    return {"sha256": digest, "revision": index["revision"], "banks": banks,
            "termRows": rows, "queries": result}


def inspect_ja(path, expected, core_hash, wanted):
    digest = verify(path, expected)
    with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)) as db:
        db.execute("PRAGMA trusted_schema=OFF")
        about = dict(db.execute("SELECT key,value FROM about"))
        if about.get("schema") != "2" or about.get("language") != "ja" or about.get("core_sha256") != core_hash:
            raise ValueError("Mismatched native JA pack binding")
        matches = {}
        for identity, senses in db.execute("SELECT entry_id,count(*) FROM senses GROUP BY entry_id"):
            sequence = browser_sequence(identity)
            if sequence not in wanted:
                continue
            if sequence in matches and matches[sequence]["entryId"] != identity:
                raise ValueError("Browser sequence collision")
            matches[sequence] = {"entryId": identity, "senseCount": senses}
    return {"sha256": digest, "revision": about["revision"], "coreSha256": core_hash,
            "matchedBrowserSequences": len(matches), "searchedBrowserSequences": len(wanted),
            "entries": {str(k): v for k, v in sorted(matches.items())}}


def audit(fixture, en, de, ja):
    queries = {normalized(word) for item in fixture["expressions"]
               for word in [item["query"], *item["variants"]]}
    if "" in queries:
        raise ValueError("Empty query")
    browser = {lang: inspect_browser(path, fixture["artifacts"][lang], queries)
               for lang, path in (("en", en), ("de", de))}
    wanted = {seq for info in browser.values() for query in info["queries"].values()
              for seq in query["sequences"]}
    native = inspect_ja(ja, fixture["artifacts"]["jaExpanded"],
                        fixture["artifacts"]["coreExpanded"], wanted)
    for info in [*browser.values(), native]:
        if info["revision"] != fixture["revision"]:
            raise ValueError("Unexpected dictionary revision")
    return {"revision": fixture["revision"], "normalizedQueryCount": len(queries),
            "canonicalCount": len(fixture["expressions"]), "browser": browser,
            "nativeJapanese": native}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", type=Path)
    parser.add_argument("--en", required=True, type=Path)
    parser.add_argument("--de", required=True, type=Path)
    parser.add_argument("--ja", required=True, type=Path, help="Verified decompressed Japanese SQLite language pack; no core required")
    args = parser.parse_args()
    report = audit(json.loads(args.fixture.read_text(encoding="utf-8")), args.en, args.de, args.ja)
    print(json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
