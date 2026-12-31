# Future work: contemporary vocabulary, idioms, proverbs and bilingual phrase search

Status: proposed backlog, not implemented or tested against published artifacts. Related: [lexical quality tracker #24](https://github.com/Somamill/kotoba-atlas/issues/24) and [audit #23](https://github.com/Somamill/kotoba-atlas/pull/23). The consumer app is dict.; Atlas owns lexical data and indexes, the app owns native lookup and presentation.

## User outcome

A learner should be able to type or paste a whole Japanese expression, a German or English equivalent, or an expression in a sentence and find the relevant Japanese lexical entry/sense. In particular, the owner's example “Guter Rutsch” (usual German greeting “Guten Rutsch!”) should resolve to the contextually appropriate Japanese year-end greeting 良いお年を, not word-by-word results for good/sliding. Distinguish the greeting used before New Year from 明けましておめでとうございます after it. Recognize useful conventional variants when licensed evidence supports the equivalence. This is offline reference lookup, not an unrestricted sentence translator.

## Candidate acceptance matrix (not a claim that these are missing)

| Type | Query / variant | Intended Japanese result or behavior to verify |
| --- | --- | --- |
| German reverse phrase | Guter Rutsch; Guten Rutsch!; guten rutsch ins neue jahr | 良いお年を / よいお年を, year-end context, not literal sliding |
| New Year contrast | Frohes neues Jahr! | 明けましておめでとう（ございます）; distinguish from the year-end farewell |
| English reverse phrase | Happy New Year; have a happy new year | Show context-appropriate alternatives when meaning/timing is ambiguous, not a single universal equivalence |
| Japanese greeting | 良いお年をお迎えください | Recognize a sourced polite form and/or canonical greeting without arbitrary phrase generation |
| Everyday formula | お疲れ様です; お先に失礼します | Appropriate context-dependent meanings and register, preserve politeness |
| Idiom | 猫の手も借りたい; so beschäftigt, dass man jede Hilfe gebrauchen kann | Attested idiomatic sense, not only 猫 or 手 |
| Proverb | 猿も木から落ちる; Auch Meister machen Fehler | Proverb meaning and separately marked literal reading where useful |
| Proverb | 急がば回れ; Eile mit Weile | Related proverb/equivalent with context caveat, not claim of identical meaning in all situations |
| Proverb | 石の上にも三年; 七転び八起き | Whole expression and authentic meaning, variants only if verified |
| Four-character expression | 一期一会; 一石二鳥 | Canonical entry, reading, usage, and matching translations |
| Contemporary Japanese | ドパる; ギュられる; フィジカルAI; ばり; 界隈; 滅 | Reuse all 21 tracked audit cases; don't duplicate issues or invent missing senses |
| Compositional/inflected phrase | ばり気まずい; 盛れてる; キャンセル界隈; 鎌かけてる | Resolve source-checked phrases/inflections as appropriate; do not add every word chain as a headword |
| Negative controls | literal Rutsch/rutschen, random word chains, unrelated homographs, unsupported spellings | Remain ordinary lexical searches or report no reliable equivalent rather than fabricate an idiom |

## Producer backlog

- [ ] Inventory actual latest source entries and compiled outputs for the above and issue #24. Separate missing source records, incomplete senses, absent reverse keys, alias/segmentation problems and ranking failures. Record correct canonical IDs and query variants.
- [ ] Expand a curated, source-backed set of established 慣用句, ことわざ, 四字熟語, 定型表現, compounds and contemporary slang from reliable Japanese material. Prefer JMdict/Jitendex/Wiktionary or other specifically approved licensed sources; use recent native podcast/video/news material for attestations only. Follow DATA-LICENSES.md and preserve source notice, source identity, reading, tags, usage/register and form-specific sense restrictions. Use original prose/examples for reviewed project supplements; do not ingest copyrighted transcripts or proprietary dictionary definitions. No guessed pitch/frequency/translation.
- [ ] Support whole German and English reverse expressions, with reviewed semantically equivalent Japanese senses (not literal word substitution). Distinguish conventional idiomatic equivalents, approximate explanatory glosses and literal translations. Include German case, umlauts, punctuation, full-/halfwidth and whitespace variants, and only reviewed morphological/spelling aliases. Do not collapse distinct readings or homographs. Retain searchable original variants and current definition-language constraints.
- [ ] Audit the existing phrase supplement, usage identity annotations, reverse index and consumer reference lookup before introducing schema changes. Prefer source-backed entries, aliases and indexed phrase keys within schema 2; if incompatible capability changes are necessary, version them and preserve old consumer compatibility.
- [ ] Generate shared, release-format fixtures covering direct headword/reading, longer phrase, reverse phrase, context, punctuation/case, multiple valid senses, fallback, negative and regression controls. Apply the same test records to producer Python lookup and all consumers. Verify the 21 issue #24 cases individually, EN/DE/JA and browser parity without claiming all optional packs are complete.
- [ ] Compare full corpus vs fixture evidence, including coverage, exact/semantic matches, false positives, native/browser exported source notices, hashes, index size and latency. Run `tests/test_contract.py`, `scripts/consumer_fixtures.py`, reference lookup and current local pipeline gates with fresh candidate directory. Preserve schema/pack binding and rollback.
- [ ] After producer candidate verifies, link consumer implementation PR and fixture commit. Publish only on explicit authorization, never via GitHub Actions. Do not close item until installed consumer behavior is demonstrated (or explicitly distinguish verified producer from pending consumer).

No dictionary data, package manifest, release, app build or GitHub Actions settings are changed by this proposal.
