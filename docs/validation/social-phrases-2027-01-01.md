# Everyday social expressions and emotional nuance — January 2027

Companion to [the reviewed phrase corrections](reviewed-phrase-corrections-2027-01-01.md) and the owner's request to include more natural multiword expressions like "stolz sein auf jemanden". This implements 28 additional German contextual senses (not new Japanese headwords), with original examples and explicit, independently reviewed German query variants.

The pinned JMdict adapter source was inspected for 82 exploratory Japanese spellings/base forms. All 28 selected canonical forms/readings and sense distinctions are verified in the existing SHA-pinned JMdict source. Their German primary meanings were checked in the actual complete published native German beta.2 pack. The data file's source references include actual Japanese usage and independent references where available: the Japan Foundation's [Japanese–German vocabulary list](https://marugoto.jpf.go.jp/assets/docs/download/intermediate2/MarugotoIntermediate2VocabularyList_DE.pdf), [Irodori](https://www.irodori.jpf.go.jp/assets/data/elementary02/pdf/Z_L17.pdf#page=11), [Goethe-Institut's verb-preposition lessons](https://lernplattform.goethe.de/pluginfile.php/1502007/mod_folder/content/0/DT_Training_Online_B1_RM-GR_K01-18_de.pdf#page=26), [NINJAL idiom reference](https://www2.ninjal.ac.jp/dictionaries/IPALBN/2kanyo.html), [JICA native use](https://www.jica.go.jp/volunteer/outline/publication/pamphlet/crossroad/202107/pickup_07_06/index.html), research/educational usage and the licensed multilingual JMdict record. For cases without a separately verified independent example, the existing exact bilingual JMdict sense is the anchor; the new examples and German collocations are original editorial interpretations, not quotations or comprehensive translations.

## Complete released-data audit

Released German SQLite pack, expanded SHA-256 `8acb36019ea71fcbe9de102242cc8f73e7b64788d165dcb74aad4d2ace9ecf00`: **166,106 sense payloads**, scanned for all 109 normalized additional gloss/alias strings (whole-word boundary literal phrase occurrence in gloss, excluding examples). **Six** had any match in the released DE pack; only **one** had a literal match on the intended entry. This is not a statement that 108 Japanese words are absent: their canonical IDs are already there, some have shorter German meanings, and native lookup can retrieve nonliteral token intersections. The [exact read-only evidence](social-phrases-2027-01-01.evidence.json) is machine-generated; repeated independent boundary matches (overlapping variants included) produced identical output, SHA-256 `581aefca95b358a434d82243f7b778d0ebcf9f9f2ce6f84eda5940142cea3031`.

## Additional constructions

| Japanese expression | Existing JMdict ID | Reviewed German collocation | Sample explicit query |
|---|---:|---|---|
| 恋しい | 1558760 | jemanden vermissen | ich vermisse dich |
| 楽しみにする | 1207260 | sich auf etwas freuen | ich freue mich darauf |
| 喜ぶ | 1218760 | sich über etwas freuen | sich darüber freuen |
| 心配 | 1360930 | sich Sorgen um jemanden machen | ich mache mir sorgen um dich |
| 根に持つ | 1290050 | jemandem etwas nachtragen | etwas nachtragen |
| 気を悪くする | 1221820 | etwas übel nehmen | jemandem etwas übel nehmen |
| 後悔 | 1269510 | etwas bereuen | ich bereue es |
| 気を遣う | 1591980 | auf jemanden Rücksicht nehmen | rücksicht auf jemanden nehmen |
| 見捨てる | 1259660 | jemanden im Stich lassen | lass mich nicht im stich |
| 慣れる | 1212670 | sich an etwas gewöhnen | ich gewöhne mich daran |
| 困らせる | 1289550 | jemanden in Verlegenheit bringen | jemanden in bedrängnis bringen |
| 遠慮 | 1178450 | sich aus Höflichkeit zurückhalten | sich nicht aufdrängen wollen |
| 我慢 | 1196970 | etwas aushalten müssen | ich kann es nicht mehr aushalten |
| 落ち込む | 1548570 | sich niedergeschlagen fühlen | ich bin niedergeschlagen |
| 気が合う | 1221570 | gut mit jemandem auskommen | wir sind auf einer wellenlänge |
| 気を許す | 1221840 | jemandem gegenüber die Vorsicht ablegen | bei jemandem die deckung fallen lassen |
| 頼りにする | 2139800 | sich auf jemanden verlassen | ich verlasse mich auf dich |
| 当てにする | 2019390 | mit etwas rechnen | ich rechne damit |
| 仲直り | 1426000 | sich mit jemandem wieder vertragen | sich wieder versöhnen |
| 気に入る | 1221740 | Gefallen an etwas finden | das gefällt mir gut |
| 気にする | 1221680 | sich wegen etwas Gedanken machen | mach dir keinen kopf |
| 納得 | 1470080 | von einer Erklärung überzeugt sein | das leuchtet mir ein |
| 感謝 | 1212380 | jemandem für etwas dankbar sein | ich bin dir dankbar |
| 打ち解ける | 1408620 | sich jemandem gegenüber öffnen | sich jemandem öffnen |
| 気が進まない | 2056640 | nicht recht Lust haben, etwas zu tun | ich habe keine rechte lust |
| 気持ちを切り替える | 2854886 | innerlich umschalten | mental umschalten |
| 諦めがつく | 2209440 | sich mit etwas abfinden können | ich habe mich damit abgefunden |
| 大目に見る | 1415110 | bei jemandem ein Auge zudrücken | ein auge zudrücken |

Each proposed equivalent is contextual: consult the original example and register notes in [reviewed-usage.json](../../data/reviewed-usage.json).  恋しい expresses longing, not every sense of missen; 楽しみにする anticipates something while 喜ぶ reacts to an actual welcome event. 心配 (concern) differs from 気を遣う (social consideration); 頼りにする is trust/reliance while 当てにする counts on an expected resource. 気に入る is liking, not 気にする apprehension. No synonym expansion is done algorithmically and arbitrary sentences are not translated.

## Corrected direction of an existing sense

Existing Japanese idiom 気を悪くする (1221820) is **subject/experiencer-side**: feeling offended by a comment or action. The actual released German sense ID `jmdict:ja:1221820:sense:db33158863c067e252a22efcbccca5142ae86483ef96ba76d7ac3388e0739d36:de` incorrectly describes causing offense to another person. Independent Japanese linguistic discussion in [Hiroshima University repository](https://ir.lib.hiroshima-u.ac.jp/38918/files/18487#page=5) supports the subject-side interpretation. Restore the independently worded positive/negative equivalent and example, preserve the raw licensed source record and its entry association (exact source-record pin), and omit only the reviewed erroneous lookup sense. The previous 2417840 proverb correction remains unchanged. A mismatching source ID aborts and rolls back both corrections and all new editorial additions together.

## Test actual pipeline on a bounded real source subset

```sh
# Verify archive/pack hashes against current official pins first.
python3 scripts/audit_social_phrases.py de.sqlite > /tmp/social-audit.json
cmp /tmp/social-audit.json docs/validation/social-phrases-2027-01-01.evidence.json
python3 scripts/check_social_phrases.py /path/to/jmdict-all-3.6.2+20261116213322.json.zip
python3 scripts/check_reviewed_usage.py /path/to/jmdict-all-3.6.2+20261116213322.json.zip
```

The exact pinned source SHA remains `3a13576085e15262299d9bdf83a8c188dcfb3ddeda636768b469e6e3049f8564`. `check_social_phrases.py` acquires no new data or network connection; it reads 54 existing upstream IDs (37 targets, 17 contrastive controls), runs actual adapter/Builder/export and compressed schema-2 reference search, validates original source payload preservation and re-exports both browser languages. **3 of 82** first-gloss/inflected German phrase queries initially located the intended entry first; **82 of 82** in the candidate returned the desired canonical entry first, with German primary senses. It also explicitly tests full quoted FTS phrase matches, uppercase/whitespace normalization, two existing Japanese inflection paths, negative role reversal (wrong German agentive gloss not searchable for 1221820), ten contrastive queries, and old pride/New Year queries. Wrong second-suppression source provenance must roll back all staged changes; original source records remain byte-identical. Exact IDs remain unchanged. The previous review check also passes on 44 pinned identities, with 41 total editorial senses and two precisely pinned omissions. Both EN and DE browser exports preserve eight-column format and correct contextual German gloss, with English fallback removed only where an actual German primary sense now exists.

This is bounded source-fed regression evidence, not a full-corpus rank, release-size, native Swift/Android or portable UI certification. Existing `#31` source behavior continues; no publication, version bump, Actions, main merge or native device build.
