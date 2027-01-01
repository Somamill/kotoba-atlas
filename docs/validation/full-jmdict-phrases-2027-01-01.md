# Complete pinned JMdict German reverse lookup and homophone gate — 2027-01-01

Scope: full **JMdict source snapshot**, not a complete multi-source Atlas release nor a native app. Built with the actual schema-2 Builder and package exporter from Atlas #32 (5156ebf9dde5e2ac1290185f77208828b7986756). No downloaded source or generated dictionary is included in this PR. The 24 MB source archive SHA-256 is `3a13576085e15262299d9bdf83a8c188dcfb3ddeda636768b469e6e3049f8564` (JMdict-simplified 3.6.2+20261116213322, exact lock). It contains 219,127 source entries. The separately released German beta.2 previously checked has 166,106 senses; that release includes other producer stages.

## Rebuild and results

In an isolated environment with the repository requirements, use a fresh directory:

```sh
python scripts/check_full_jmdict_phrases.py /path/to/pinned-jmdict.zip /path/to/new-qa-output
python scripts/check_full_jmdict_phrases.py /path/to/pinned-jmdict.zip /path/to/new-qa-output --verify-built
```

The actual offline build produced baseline and candidate gzip packages. Expanded core+EN+DE hashes and compressed checksums are verified before reference lookup. The intermediate build's complete upstream raw records and associations remained hash-identical (219,127 each). Raw-source row hash `322c78a66795dd20fbdca8a0763f4e90e5500f776efd9db0647f4f9b3aff34df`; association hash `70d4f1e0617b9a01725d3ecc5508b76bf27bc6d8a7267f8919b3353281c85701`. All 219,127 entry identities preserved. Baseline 542,080 total senses / 166,097 German; candidate 542,119 total / 166,132 German (41 added, 2 exact suppressions). Both original source records retained.

| Package | Baseline compressed / expanded bytes | Candidate compressed / expanded bytes |
|---|---:|---:|
| Core | 85,434,221 / 306,991,104 | 85,441,619 / 306,995,200 |
| Provenance | 62,055,518 / 470,061,056 | 62,079,822 / 470,122,496 |
| English | 44,077,956 / 279,183,360 | 44,079,114 / 279,183,360 |
| German | 28,074,350 / 186,224,640 | 28,090,564 / 186,236,928 |

Expanded core SHA baseline `71e29e75882777593a27518d0a73cdb2e15d588fcc45221c50432f2f38b2bf4e`, candidate `0f5ea92f9600b9c0039ad82d776f58198042895dd5c8161869e318a3f1185f58`. Temporary revision 0.0.0-beta.1, not publishable.

German first-ranked reviewed identity: 1/94 baseline → 93/94 candidate; retrieved with German primary in top 40: 4/94 → 94/94. All 82 new social phrases rank first. The only exact collision is `Ende gut, alles gut`: existing 結果オーライ (2224750) also has that exact source gloss and appears first; canonical proverb 終わりよければすべてよし (2417840) is second, with primary German. Preserve both; don't arbitrarily promote editorial glosses above exact source synonyms. Initial build experiment included four non-German sense tests in the German query set; the final gate explicitly filters German (94) and reruns against both same generated packages.

The independent #28 phrase planner (4e03e30ea74501afc9b0dd5d05eb05f4dfb66fc9) with #31 exact alias scoring retained was compared without rebuilding. Same 93/94 first, 94/94 present. This PR does not merge that planner or modify the frozen dictionary app native branch.

## Actual homophone failure and fix

`こうかい` previously sorted by canonical ID after equal penalty and selected-language status. 黄海 (Gelbes Meer) had common=false and rank 1; 後悔 common=true rank 2; 公開 rank 5; 航海 rank 8. The source already marks reading commonness in form payloads. Use commonness of the matched form only as a tie-break inside direct exact/normalized-match penalties, after existing source-language/match tier/name/fallback/penalty rules, before canonical ID. Do not infer absolute frequency or globally promote common entries across unrelated match classes.

On the generated complete source core, result is 後悔 #1, 公海 #2, 公開 #3, 更改 #4, 航海 #5, 黄海 #6; exact kanji queries still rank their own identity first, including uncommon 黄海. The gate also checks こうしょう, きかん, せいかく, はし for all comparable common exact-reading results before uncommon ones without dropping the latter. Reading-linked candidates and reverse-only matches are excluded from the new boost. Real German primary results remain primary; no fallback promotion.

The final `--verify-built` gate passed on both actual generated packages; the existing 54-entry/82-query source regression and old reviewed usage checks were rerun. Multi-source Atlas pipeline validation (JMnedict, WordNet, examples, metadata and redirects), actual native Swift/Android/portable UI, and signed release remain independent gates. No release or store update is authorized by this evidence.
