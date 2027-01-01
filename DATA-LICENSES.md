# Dictionary data and attribution

This is a collection of independently labeled dictionary contributions. **There is no single blanket licence for its data.** The MIT licence covers the builder and project-authored documentation only. It does not relicense any source dictionaries or brand assets.

- **WaDoku / WaDoku pitch:** Copyright Ulrich Apel and WaDoku contributors. The WaDoku data/file licence permits specified free-of-charge distribution and format conversion subject to its conditions. Keep the complete supplied licence with the data. See `licenses/wadoku.txt` and https://www.wadoku.de/wiki/display/WAD/Wadoku.de-Daten+Lizenz. Do not sell a copy of this collection in disregard of those terms. WaDoku paragraphs remain separately identified; their terms do not relicense other sources.
- **JMdict, JMnedict, KANJIDIC:** Electronic Dictionaries Research Group. This publication includes material from the EDRDG dictionary files under their licence provisions. https://www.edrdg.org/edrdg/licence.html and https://creativecommons.org/licenses/by-sa/4.0/.
- **Jitendex:** Stephen Kraus and contributors, CC BY-SA 4.0, https://jitendex.org/pages/legal.html. This build changes rich glossary markup into plain text and groups contributions under source labels. Adapted Jitendex text retains CC BY-SA 4.0. Its source attribution and links are retained in `SOURCES.json`.
- **Wiktionary:** Wiktionary contributors, via Kaikki and wty, CC BY-SA 4.0. https://en.wiktionary.org/ and https://kaikki.org/. Converted to plain glossary text with source labels. Original entry provenance available from the corresponding Wiktionary headword; wty metadata is retained in `SOURCES.json`.
- **NINJAL grammar-pattern data:** National Institute for Japanese Language and Linguistics, Prashant Pardeshi, Yuriko Sunakawa. 日本語文型データベース version 2026.01, DOI https://doi.org/10.15084/0002000610, CC BY 4.0. Plain-text adaptation; no claim of endorsement. Converter: https://github.com/W1ght/ninjal-bunkei-yomitan.
- **Yōkai reference:** Wikidata contributors (CC0), Japanese Wikipedia contributors (CC BY-SA 4.0), conversion by Bee's Yomitan Dictionaries. Original source attribution is embedded in `SOURCES.json`. Images are not included. Changes: plain-text adaptation with source labels.
- **Jiten global frequency data:** Jiten / Jitensoft and contributors, CC BY-SA 4.0. https://jiten.moe/guides/yomitan-frequency-dictionaries. Converted to labeled rank notes.
- **Project spelling and phrase supplement:** project-authored explanations under CC BY-SA 4.0. Explicitly reviewed spellings and phrases; not generated dictionary meanings.

The public archive contains only the sources marked for public inclusion. Material without verified redistribution terms is excluded from that archive. A **personal** build may also contain Pixiv summaries, JPDB frequency notes, and the user's locally supplied commercial Daijirin. No public redistribution rights to these sources are granted or asserted. Do not upload a personal archive or cache to GitHub.

Full original index metadata, source URLs, hashes, and embedded source notices are retained inside each dictionary archive in `SOURCES.json`. Pitch and frequency are included as readable text and as native Yomichan metadata; scalar WaDoku devoicing positions are normalized to arrays. KANJIDIC native character/tag banks are also retained. Formatting, images, fonts, and audio are omitted. The original meaning text is not deliberately paraphrased or shortened.

Creative Commons licence texts: https://creativecommons.org/licenses/by-sa/4.0/legalcode and https://creativecommons.org/licenses/by/4.0/legalcode. Source-specific obligations remain in force for any further distribution.

## Atlas usage notes (1.0.1)

`data/usage-notes.json` supplies short English/German usage adaptations and original Japanese example sentences. Its lexical references are Wiktionary contributors, linked individually in that file and each exported entry. Lexical adaptations, German translations and examples are distributed under CC BY-SA 4.0. Changes include paraphrasing, translation, register notes and examples written for Kotoba Atlas. The narrower and broader senses of 蛙化現象 are distinguished using the English and Japanese Wiktionary entries. Source histories and contributor lists are available from those linked pages. These notes supplement the existing sources and do not replace their notices.

For WaDoku EDICT entries such as 半分, the German edition displays noun and adverb labels on their own lines and retains the number printed with each label. Where the export repeats both lists of glosses verbatim, the builder keeps one copy per group in source order.

## Reviewed schema-2 usage (candidate)

`data/reviewed-usage.json` contains independently authored editorial meanings, register notes, query aliases and examples, contributed under CC BY-SA 4.0. Listed references attest usage; no source glossary passages or examples are imported. Where a precise German lexical sense is superseded, the original source record and entry attribution remain byte-for-byte in the optional source archive; the separately attributed editorial sense is used in lookup/export. See [reviewed phrase and sense corrections](docs/validation/reviewed-phrase-corrections-2027-01-01.md). Public release is contingent on the complete licensed-source build and native consumer gate.
