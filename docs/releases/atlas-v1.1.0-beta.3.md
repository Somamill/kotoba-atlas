# Atlas 1.1.0 beta 3

This preview adds German reverse lookup for place names and everyday expressions. It retains the schema-2 core, ten optional language packs, English fallback and the original identifiers for sourced entries.

[Public release](https://github.com/Somamill/kotoba-atlas/releases/tag/atlas-v1.1.0-beta.3) · [Manifest](https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.1.0-beta.3/consumer-manifest.json) · [SHA-256 checksums](https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.1.0-beta.3/SHA256SUMS.txt)

- All 12 native artifacts passed checksum, SQLite integrity and core-binding validation. [Native checks](https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.1.0-beta.3/artifact-check.json)
- All 22 shared queries passed against the complete Swift reader using the beta.3 core with the English and German packs. [Lookup results](https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.1.0-beta.3/full-workload.tsv)
- The producer passed 58 tests with zero skips. The pinned Yomitan parser and legacy Migaku importer validated each 1,297,414-term ZIP. [German Yomitan](https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.1.0-beta.3/yomitan-German.json) · [German Migaku](https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.1.0-beta.3/migaku-German.json)
- The reviewed German phrases point to a Japanese expression or an applicable entry and contextual example. [Sources and next coverage cases](../validation/german-phrase-shortlist.md)
