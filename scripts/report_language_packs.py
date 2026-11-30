#!/usr/bin/env python3
"""Report published Atlas pack coverage and optionally verify downloads in memory."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.request import urlopen


NAMES = {
    "ar": "Arabic", "en": "English", "fr": "French", "de": "German",
    "id": "Indonesian", "ja": "Japanese", "pt": "Portuguese",
    "ru": "Russian", "es": "Spanish", "zh": "Chinese",
}
CHUNK_BYTES = 1 << 20


def verify_download(package):
    digest = hashlib.sha256()
    size = 0
    with urlopen(package["url"], timeout=45) as response:
        while chunk := response.read(CHUNK_BYTES):
            digest.update(chunk)
            size += len(chunk)
            if size > package["compressedBytes"]:
                raise ValueError(f'{package["id"]} exceeds its declared size')
    if size != package["compressedBytes"] or digest.hexdigest() != package["sha256"]:
        raise ValueError(f'{package["id"]} failed size or SHA-256 verification')
    print(f'Verified {package["id"]}: {size:,} bytes', file=sys.stderr, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--verify-downloads", action="store_true")
    args = parser.parse_args()
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    revision = manifest["dictionaryRevision"]
    if manifest["schemaVersion"] != 2 or not re.fullmatch(r"[0-9A-Za-z.-]+", revision):
        raise ValueError("Expected a versioned Atlas schema-2 manifest")
    packages = manifest["packages"]
    packs = {p["language"]: p for p in packages if p["role"] == "language"}
    coverage = {row["language"]: row for row in manifest["capabilities"]}
    cores = [p for p in packages if p["role"] == "core"]
    if len(cores) != 1 or packs.keys() != coverage.keys() or "en" not in packs:
        raise ValueError("Language pack descriptors and coverage do not agree")
    if len(packs) != sum(p["role"] == "language" for p in packages):
        raise ValueError("Duplicate language pack descriptors")
    expected_base = f"https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v{revision}/"
    if args.verify_downloads:
        for package in [cores[0], *packs.values()]:
            if not re.fullmatch(r"[A-Za-z0-9_.-]+\.sqlite\.gz", package["file"]) or (
                package["url"] != expected_base + package["file"]
            ):
                raise ValueError(f'Unexpected release URL for {package["id"]}')
            verify_download(package)
    print("| Language | Japanese-source entries | Material | Download | Installed |")
    print("| --- | ---: | --- | ---: | ---: |")
    for code, package in sorted(packs.items(), key=lambda item: NAMES.get(item[0], item[0])):
        japanese = next(row for row in coverage[code]["bySourceLanguage"] if row["sourceLanguage"] == "ja")
        kinds = japanese["senseKinds"]
        labels = [label for key, label in (
            ("definition", "Definitions"),
            ("translation-equivalent", "Translation equivalents"),
            ("proper-name-translation", "Proper-name translations"),
        ) if kinds.get(key)]
        material = " + ".join(labels)
        download = package["compressedBytes"] / 1_000_000
        installed = package["uncompressedBytes"] / 1_000_000
        print(f'| {NAMES.get(code, code)} (`{code}`) | {japanese["primaryLanguageEntries"]:,} '
              f'| {material} | [{download:.1f} MB]({package["url"]}) | {installed:.1f} MB |')


if __name__ == "__main__":
    main()
