# Expression and register gap audit — 1 January 2027

**Measured follow-up to [#24](https://github.com/Somamill/kotoba-atlas/issues/24), [#23](https://github.com/Somamill/kotoba-atlas/pull/23) and [#26](https://github.com/Somamill/kotoba-atlas/pull/26), not a new lexical release.** The earlier 21 remediation cases remain open.

This independent sample consists of 30 everyday Japanese expressions and 78 distinct normalized queries, including workplace shorthand, contemporary slang, seasonal greetings, idioms, proverbs, base forms and alternative spellings. The source manifest and original learner-oriented interpretations are in [the query fixture](expression-gap-audit-2027-01-01.json). Primary evidence: Agency for Cultural Affairs's latest national language-use survey (conducted Jan–Mar 2026) and its previous survey, Japan Foundation's natural seasonal usage, the Osaka Prefecture proverb materials, NINJAL's original sociolinguistic research, and Japanese survey/newsroom/editorial sources in 2026. These are not a frequency-ranked national sample. Exploratory variants are not necessarily attested forms and must not be automatically admitted as aliases.

## Actual evidence

- Verified **published beta.2** English and German browser ZIPs from [official release](https://github.com/Somamill/kotoba-atlas/releases/tag/atlas-v1.1.0-beta.2): 260 term banks and 1,297,412 term rows per archive (2,594,824 in total). [Published stable 1.0.3](https://github.com/Somamill/kotoba-atlas/releases/tag/atlas-v1.0.3) remains the stable channel; this pass does not remeasure it.
- Verified Japanese native SQLite release gzip SHA-256 `5aca52a56b16559e0ee05b4c8ab55cf0bd58ccd6894eef042d4a60f2a8a1445f`, expanded SHA-256 `9749fe030da5c00203c990c5e6844e7a4e299fdca94731b97f83f11259c2aac9`, its revision and shared-core binding. **No native core or native EN pack was loaded this pass.**
- **18 of 30** canonical strings have browser exact normalized term rows in both editions; one more, ひもとく, has matching reading rows, so 11 have neither exact term nor reading. This does not establish native absence, segmentation failure, or Yomitan UI failure. Browser exact row counts and reading hits are separate; a reading can match multiple homophones.
- 78 unique exported sequence IDs across all variant form and reading matches; 7 match the JAPANESE pack's actual primary-sense IDs (all OMW records; 9 total senses). The remaining 71 did not match a primary JA sense identity in this pack, **not** 71 missing Japanese headwords. Browser sequence crosswalk uses `browser_contract.sequence` from the producer; base identity and form restrictions in core, alternative native-only records, and actual fallback presentation are unverified.
- [Machine-readable result](expression-gap-audit-2027-01-01.evidence.json) includes counts, sequence IDs and native matches, not copied definitions, examples or source texts. SHA-256 `440dd5ce87d92deedd4286307f0ab208cf27357b195eb605b166f6ef9a05e3d6`.

## Prioritized maintainer review

Definitions below are independent review summaries, not ready-to-import source payloads. The survey documents divergent interpretations, not a reason to replace a traditional meaning with its opposite. Preserve existing licensed senses, add context where supported and confirm form/reading and source restrictions before fixes.

| Canonical query | Browser EN/DE exact forms | Review disposition |
|---|---:|---|
| えいやで決める | 0/0 | PHRASE + SENSE: base interjection 2036430 exists; no workplace decision sense in inspected EN or DE glosses. Test colloquial えいやで (make a call despite uncertainty), not every verb continuation. |
| 交通整理する | 0/0 | SENSE: 1272390 and OMW literal traffic-control meanings in EN/DE/JA do not cover figurative organization of issues. Preserve literal activity. |
| 正直ベースで | 0/0 | PHRASE: neither full nor shorter 正直ベース has an exact term row. Candidate fixed business expression; verify approved lexical source. |
| ツーカーの仲 | 1/1 | DE: 2252950 correct EN; English fallback in DE. Base 2830503 already has a useful DE explanation; keep unrelated former mobile-service identities separate. |
| なるはやで | 0/0 | PHRASE + DE: base 2834105 has EN meaning and DE fallback; prioritize native German equivalent and phrase/particle lookup rather than new ID. |
| ひもとく | 0/0 | READING + DE: three reading rows (one sequence 2016890). EN written variants include modern uncovering sense; German primary lacks that sense, matched OMW JA records only cover reading. Verify primary/fallback rules and form restrictions. |
| 佳境に入る | 0/0 | PHRASE: 1189700 covers engaging stage, OMW includes culmination in EN/JA. Test whole phrase, distinguish exciting part from merely nearing finish. |
| 流れに棹さす | 0/0 | PHRASE + WARNING: base 2423400 has opposite figurative directions in EN; DE only literal boating. Survey shows widespread reversal of the traditional meaning. Explain the distinction and preserve both source-marked senses; do not present them as freely interchangeable. |
| 気が置けない | 1/1 | DE + WARNING: 2089790 correct EN, DE fallback; traditional meaning is comfortable familiarity, not someone to distrust. Variant 気がおけない has no exact row. |
| 噴飯もの | 2/2 | WARNING: 1906740 EN includes both absurdity and anger; DE has absurdity only. Distinguish traditional ridicule meaning and modern observed interpretation, not an unmarked replacement. Two forms normalize via Unicode. |
| 課金する | 0/0 | SENSE + PHRASE: 1195770 EN includes paying for digital goods, DE concentrates on billing/charges; OMW JA is charge amount only. Differentiate payer from provider. |
| ポチる | 1/1 | OK: online ordering in EN/DE; kana-normalized ぽちる retrieves same form. |
| 映える | 2/2 | DE: preserve separate ばえる 2849575 (EN fallback) and はえる 1600620 (DE present), never merge homographs solely by spelling. |
| エモい | 2/2 | OK for modern emotive usage: EN/DE primary, retain other source senses; avoid conflating unrelated senses. |
| 家電 | 2/2 | OK: distinct reading-specific landline 2120530 and appliance 1192380, both have EN/DE; regression control. |
| 付かぬ事 | 1/1 | CHECK ALIAS: 1495620 EN meaning correctly unrelated question; つかぬこと and つかぬ事 covered; 付かぬこと no exact term row. Preserve politeness/register, verify source before new alias. |
| したり顔 | 1/1 | OK: EN/DE self-satisfaction correctly covered. |
| にやける | 2/2 | DE: 2476040 EN includes history and common modern grinning; DE fallback. Preserve historical meaning but clearly mark historical versus current register. |
| 役不足 | 1/1 | WARNING: 1735670 EN both directions, DE traditional underchallenge only; explicit usage warning prevents users confusing with being underqualified. |
| 潮時 | 2/2 | OK base semantics; context can indicate right moment to stop. Add usage examples only if useful; no reason to discard positive opportunity meaning. |
| 良いお年を | 1/1 | DE: 2126050 and polite longer 2759500 have EN but DE fallback. Add independently authored German seasonal equivalent before New Year; future reverse tests below. A separate complete lexical-gloss substring probe (excluding examples and metadata) found zero German rows containing normalized `guter rutsch` or `guten rutsch`; English `happy new year` matched 38 distinct (form, reading, sequence) triples, including both pre- and post-New-Year entries. The established alternate spelling 良い年をお迎えください is also present (2837759). This is lexical content evidence, not native reverse-query execution. |
| 明けましておめでとうございます | 1/1 | ALIAS: 1532270 EN/DE correct; shorter 明けましておめでとう or あけましておめでとう have no exact term rows. Validate linked casual variant with licensed upstream, not conflation with year-end greeting. |
| 今年もよろしくお願いします | 0/0 | PHRASE: full and shortened forms absent exact; abbreviation ことよろ 2117420 exists but is broadly a New Year greeting, not specific explanation of continuing goodwill. |
| あけおめ | 2/2 | DE: 1982920 valid EN, DE fallback, casual register. |
| 雨降って地固まる | 1/1 | DE: 1172000 correct EN, DE fallback. Learner-oriented German meaning should retain post-conflict strengthening, not promise every difficulty is good. |
| 虎穴に入らずんば虎子を得ず | 2/2 | DE: 2083490 EN correct, two readings plus 虎児 variant; DE fallback. Preserve readings and risk-versus-gain figurative meaning. |
| 終わりよければすべてよし | 2/2 | **MISATTRIBUTED SENSE:** lexical 2417840 EN proverb, DE text frames the German phrase as Shakespeare's play (bank 2 row 137). Separate work identity 3443195293472494 already exists. Distinguish proverb general usage from the work title. |
| ホビ活 | 0/0 | WATCH/LEXICAL REVIEW: 2026 survey attestation, all tested forms lack direct exact hits. Seek approved source or additional contextual attestation, no invented headword. |
| 伊能忠敬界隈 | 0/0 | WATCH/PHRASE: 2026 radio and survey attestation of long-distance walkers, niche humorous SNS label; candidate productive 界隈 pattern support. |
| しょーみ | 0/0 | SENSE + ALIAS: publisher attestation plus NINJAL study on しょうみ; 1377980 正味 EN/DE covered net amount/content, not informal candid-statement sense. Separate name/place homophones. |

### Specific next acceptance checks for dict.

- Whole lookup: なるはやで, 交通整理する, 流れに棹さす, 今年もよろしくお願いします; retain compositional segmentation rather than inventing a separate headword for each possible inflection.
- Form and reading: ひもとく should retrieve the existing written canonical entry; `映える / ばえる / はえる` and `家電 / いえでん / かでん` should keep the right reading-specific senses. Test native Apple/Android, portable and browser host separately; all of these are **pending**.
- Reverse: `Guten Rutsch` / `Guter Rutsch` should find 良いお年を or polite longer variant with pre-1-January meaning; `Frohes neues Jahr` should find the post-New-Year greeting; `Ende gut, alles gut` should retrieve lexical proverb as well as, but separately from, the titled play. Check native selected-language/fallback and full phrase search rather than asserting a result based solely on browser glosses.
- All change candidates must be checked against approved sources and released native EN/JA/DE data, schema/form restrictions, notices and regression output. This audit only stages evidence and original review wording, **not a lexical import**.

## Reproduce

```sh
# Obtain exact artifacts from the published beta.2 release; verify SHA256SUMS first.
gzip -dc Kotoba_Atlas_1_1_0_beta_2_ja.sqlite.gz > ja.sqlite
python3 scripts/audit_expression_coverage.py docs/validation/expression-gap-audit-2027-01-01.json \
    --en Kotoba_Atlas_English_v1_1_0_beta_2.zip \
    --de Kotoba_Atlas_German_v1_1_0_beta_2.zip --ja ja.sqlite > /tmp/expression-audit.json
cmp /tmp/expression-audit.json docs/validation/expression-gap-audit-2027-01-01.evidence.json
python3 -m unittest discover -s tests -p test_expression_coverage.py -v
```

Verified two independent complete scans of the real artifacts with identical output, all four independent synthetic tests (form/read distinction, sequence crosswalk, mutated checksum rejection, mismatched core binding rejection). No source glosses, examples, transcripts, or survey figures have been copied into the new fixture or report. No native device, actual consumer host integration or full dictionary rebuild tested. Shared docs-only policy updater run and exact v29 managed diff reviewed. No dictionary data changed, no Actions, no release.

