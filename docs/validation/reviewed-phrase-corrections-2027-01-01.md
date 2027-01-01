# Reviewed phrase and sense corrections — January 2027

This candidate implements a narrow portion of the [expression audit](expression-gap-audit-2027-01-01.md) and the owner's request for natural German multiword lookup. It is not a published dictionary. It does not mark any of the earlier #24 cases completed.

## Source and rationale

The actual beta.2 English/German browser ZIPs verified in the audit were scanned for the new example. `誇りに思う` is **already** JMdict entry 2827805, reading ほこりにおもう. The two browser rows (JMdict plus distinct OMW record) both have English fallback in the German export. No German gloss in the complete 1,297,412-row German export contained the four exact strings `stolz sein auf jemanden`, `auf jemanden stolz sein`, `ich bin stolz auf dich` or `stolz auf dich`. Other words have pride/boasting definitions; these are not an adequate replacement for positive pride in a person.

The verified [native German pack](https://github.com/Somamill/kotoba-atlas/releases/tag/atlas-v1.1.0-beta.2) compressed SHA-256 is `24bc27149e614c90452eee17cc66b5435401520355a34b0463390bb60c05e06e`; expanded `8acb36019ea71fcbe9de102242cc8f73e7b64788d165dcb74aad4d2ace9ecf00`. Binding is the published beta.2 core SHA. The exact existing German sense of proverb 2417840 conflates general proverbial usage and Shakespeare's work; its original stable sense/source-record IDs are pinned in the candidate. Its separate work entry remains untouched. The narrow omission affects only the erroneous German lexical sense and preserves raw JMdict source bytes and the entry-source-record association in the source archive.

The [reviewed data file](../../data/reviewed-usage.json) contains original project-authored meanings, explanations and examples, not copied source prose. References include actual native Japanese usage documented by the [Japan Football Association](https://www.jfa.jp/samuraiblue_2026/news/00036494/), [Japan Foundation](https://asiawa.jpf.go.jp/partners/voice/blog/2026_01_18/), the primary Agency for Cultural Affairs language surveys, Osaka's established proverb materials, NINJAL research, and [Goethe-Institut's German grammatical usage materials](https://www.goethe.de/resources/files/pdf130/didaktisierungsvorschlag_tanztraeume.pdf#page=29). Sources attest semantic distinctions and register; no source definitions, copyrighted example passages or audio are reproduced. Original new contributions are licensed under CC BY-SA 4.0 under Atlas's existing contribution terms.

| Japanese | Stable existing ID | Change |
|---|---:|---|
| 誇りに思う | 2827805 | German positive pride in person/achievement, original sentence and explicit reverse-query variants. No automatic translation of arbitrary sentences. |
| 良いお年を | 2126050 | German Guter/Guten Rutsch, pre-New-Year farewell. |
| 良いお年をお迎えください | 2759500 | German polite longer form, pre-New-Year. |
| 明けましておめでとうございます | 1532270 | German Frohes/Gutes neues Jahr, post-New-Year. Existing valid German sense retained. |
| 終わりよければすべてよし | 2417840 | Corrected German general proverb. Exactly one obsolete, source-pinned German lexical sense excluded; original provenance retained. |
| 課金 | 1195770 | Modern payer-side German sense, preserve original provider-side meanings. |
| 紐解く | 2016890 | German figurative uncovering/understanding sense, preserve older senses. |
| 交通整理 | 1272390 | Figurative workplace meaning in DE/EN/JA, literal traffic control unchanged. |
| 正味 | 1377980 | Colloquial candid-statement discourse marker in DE/EN/JA. Don't merge unrelated homophones. Standalone しょーみ alias remains pending separate form/sense-specific review. |

## How it is applied

`scripts/reviewed_usage.py` validates the exact existing lexical entry and source spelling/reading; no new headword identities are created. Every new sense is content-addressed with independent editorial source attribution, original example, register and source references. The one obsolete sense is traced back to its precise previously verified original German sense and raw source record. A stale source identity/form/source-record or wrong language causes rollback of the entire editorial transaction; no partial application. All original source record bytes remain unchanged. Existing licensed senses in other languages, meanings of homographs, rules and forms are not edited.

The schema-2 producer invokes the review overlay after existing source and usage ingestion, prior to export. `searchAliases` are optional, curated exact query strings for ONE sense, indexed in the existing core FTS alongside glosses/equivalents. They are not substituted for lexical glosses, not auto-generated sentences and not exported as glossary text. The reference lookup recognizes an exact alias for ranking, while browser exports display normal German lexical equivalents and the original example. The native app's current query path and future #48 phrase-first draft are separate consumers; their actual full corpus and signed-device behavior remain to be verified before release. This candidate does not alter legacy schema-1 builds or existing published packages.

## Actual regression, no full-corpus claims

```sh
# Exact project-pinned source archive from data/sources-v2.lock.json
# sha256 3a13576085e15262299d9bdf83a8c188dcfb3ddeda636768b469e6e3049f8564
python3 scripts/check_reviewed_usage.py /path/to/jmdict-all-3.6.2+20261116213322.json.zip
```

The check streams the existing pinned archive and stages **16 actual upstream entries** (9 targets + 7 deliberate pride/boasting/homophone controls) in a temporary local directory; there is no full-corpus generation. Local exact `ijson==3.4.0.post0` and `fastjsonschema==2.22.3` installed independently; candidate built through the real JMdict adapter, schema-2 producer, compressed core and EN/DE/JA packs and EN/DE browser exports. The native reference `AtlasIndex.search` on actual candidate bytes verifies:

- Baseline: the five tested German pride phrase variants do not retrieve 2827805. Candidate: all five return 2827805 first with German primary sense and exclude boasting from the direct reverse lookup for `prahlen`. Query aliases remain separate from the displayed glosses. Explicit phrase FTS queries match the correct canonical identity.
- Baseline: Guter/Guten Rutsch do not retrieve 2126050. Candidate: 2126050 is first in both queries; Guten Rutsch may also return the polite 2759500. Frohes neues Jahr retrieves 1532270 without the pre-New-Year entry.
- Correct 2417840 proverb sense in German browser and native reference; erroneous original sense excluded from lookup, raw source record payload and attribution retained. Original source records compared byte-for-byte before/after.
- Modern German payer, figurative and colloquial definitions match correct identities; 交通整理 has EN/JA/DE entries; valid source meanings remain.
- Wrong source form/reading or suppression source-record reproductions reject the entire overlay without partial mutation. Final count 16 lexical identities unchanged, 13 additional editorial senses and one obsolete German source sense omitted.

Transient initial QA failure: synthetic revision label was not a valid browser edition version. Rerunning with temporary local test-only version 0.0.0-beta.1 fixed the test harness; no product version bump or release tag. The final regression passes with that test identifier. Full source archive/provenance/actual app UI/device tests, full import/size/reverse ranking check and complete release pipeline remain mandatory. No published data or app release, main merge or Actions.
