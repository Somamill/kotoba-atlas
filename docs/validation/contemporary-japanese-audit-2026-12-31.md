# Contemporary Japanese lexical audit — 31 December 2026 JST

**Measured backlog, not a release.** Checked actual published Kotoba Atlas stable 1.0.3 and preview 1.1.0-beta.2 English/German browser ZIPs, plus the public beta.2 native core and EN/DE/JA language packs. Japanese-language candidate sources include actual recent podcast episode titles and notes, YouTube video descriptions, publisher/linguistic surveys, news and industry/official material. No audio/video transcripts were acquired; no third-party wording copied into lexical data. This deliberately selected sample is not representative coverage of all Japanese.

## Findings

55 query forms: 28 with native lexical IDs, 25 without an exact normalized form, 2 name-only. **21 targeted fixes**, 13 OK, 6 notes, 10 watch, 4 phrase/segmentation tests, 1 exploratory variant. This is not 21 new words: existing wrong or incomplete senses and language regressions count as fixes. The browser exact counts are row counts (including names/metadata); native results count lexical IDs/name IDs, not senses. NFKC + casefold + kana normalization as implemented in `scripts/structured.py`; inspect readings, labels, EN/DE/JA sense payloads, not mere substring matches. Native lookup below was direct read-only database inspection, not app UI testing.

### Prioritized fixes (21 rows)

| Query | Stable EN/DE rows | Beta EN/DE rows | Native lexical/name IDs | Verified finding and proposed change | Sources |
|---|---:|---:|---:|---|---|
| ドパる | 0/0 | 0/0 | 0/0 | Missing; godan-r slang verb for becoming intensely excited or absorbed by rewarding stimuli (not just short videos). | S2,Y1 |
| ギュられる | 0/0 | 0/0 | 0/0 | Missing; colloquial lexicalized passive for AI replacing one's work. Do not invent a base ギュる. | S2,Y1 |
| フレネミー | 1/2 | 1/1 | 1/0 | Valid EN; German primary gloss present in stable, beta fallback only. Restore reviewed German explanation of an ostensibly friendly but hostile/rivalrous person. | S1,S2,P2 |
| メロい | 1/2 | 1/1 | 1/0 | Valid EN; stable DE had German meaning, beta DE/JA fallback. Restore German (hinreißend, zum Dahinschmelzen), retain i-adjective and slang. | S1,S2 |
| 冷笑系 | 0/0 | 0/0 | 0/0 | Missing informal label for a detached, habitually cynical/mocking persona. | S1,S4 |
| 滅 | 2/2 | 1/1 | 1/0 | EN modern overwhelm sense present; DE primary only traditional/literal senses, suppressing modern meaning. Add contemporary German sense while retaining established meanings. | S1,S3,S5 |
| 界隈 | 1/1 | 2/2 | 2/0 | EN community/scene sense present; stable DE had it, beta DE geographical meaning only. Restore community/scene in German. | S7,S6 |
| ばり | 2/3 | 5/5 | 5/2 | **Wrong German intensifier gloss:** ID 2852114 has EN very/extremely but DE technical Grat. Correct DE sehr/extrem; keep engineering noun ID 2099810 separate. | S6 |
| セロ活 | 0/0 | 0/0 | 0/0 | Missing; popular label for calming/recharging activities, no biochemical claim. | S8,S9,P4 |
| ドパ消費 | 0/0 | 0/0 | 0/0 | Missing; marketing/trend label for consumption for immediate excitement/stimulation. | S9,S10,P4 |
| ホビ垢 | 0/0 | 0/0 | 0/0 | Missing; informal social account focused on hobbies or personal interests, ほびあか. | S8 |
| 風呂キャンセル界隈 | 1/1 | 1/1 | 1/0 | Current gloss overattributes skipped bathing to laziness. Include fatigue/reluctance or joking self-identification without medical diagnosis. | S7,S12 |
| キャンセル界隈 | 0/0 | 0/0 | 0/0 | Missing useful productive pattern for people skipping customary actions. Add a usage note/pattern, not every possible compound. | S7,S12 |
| 予後 | 1/1 | 2/2 | 2/0 | Medical senses present; missing figurative later outcome/prospects (e.g. social or personal development). Add marked informal/online sense, preserve medical senses. | S2,S13 |
| フィジカルAI | 0/1 | 0/0 | 0/0 | Stable DE had physical-AI gloss; absent beta and native. AI perceiving/acting in physical environment, e.g. robotics. | S2,T1 |
| 重だるい | 0/0 | 0/0 | 0/0 | Missing おもだるい, heavy/sluggish/fatigued bodily sensation. | S2 |
| 匿名・流動型犯罪グループ | 0/1 | 0/0 | 0/0 | Official full term present stable DE, absent beta/native; restore full form/alias for トクリュウ/匿流. | G1,S2 |
| 宮都 | 1/1 | 3/3 | 0/3 | Name-only hits, missing common noun きゅうと, historical imperial/royal capital or seat of government. Preserve names. | S2,G2 |
| 背徳グルメ | 0/0 | 0/0 | 0/0 | Missing はいとくぐるめ, indulgent/guilty-pleasure food, often rich or high-calorie. | S11 |
| スクイーズ | 1/2 | 1/1 | 1/0 | Existing squeeze/format senses omit tactile squeezable toy. Not every toy is necessarily soft. | S8,T3 |
| ドーパミンデトックス | 0/0 | 0/0 | 0/0 | Missing popular label for reducing habitual rewarding activities; not a literal dopamine purge or established medical treatment. | S10,T4 |

### Additional queries (all 34 remaining)

| Query | Native lexical/name IDs | Disposition and finding | Sources |
|---|---:|---|---|
| ドパガキ | 1/0 | NOTE: EN current correct, may be self-mocking or derogatory and not restricted to children. | S1,S3,S4,P1 |
| ドパい | 0/0 | WATCH: reported related slang adjective; seek independent in-context attestation. | S2,S15 |
| 冷笑 | 2/0 | NOTE: ordinary sneer senses correct; consider contemporary social context. | S1,S4 |
| 上等界隈 | 0/0 | WATCH: tough/rebellious gal/TV vibe, niche. | S6,Y2 |
| 気まずい | 2/0 | OK: awkward/embarrassing. | S6 |
| ばり気まずい | 0/0 | PHRASE: compositional, test after fixing ばり DE. | S6 |
| ばり気まづい | 0/0 | PHRASE: nonstandard spelling in publisher table; tolerant search rather than standard headword. | S6 |
| 盛る | 3/0 | OK: existing exaggeration/makeup; appearance result best checked with 盛れる. | S6 |
| 盛れてる | 0/0 | PHRASE: direct probe confirmed 盛れる ID 2842314, appearance-enhancing meaning. Test contraction/deinflection, not a standalone headword gap. | S6 |
| にゃす | 0/0 | WATCH: playful acknowledgment/suffix. | S6 |
| にゃーす | 0/0 | WATCH: playful variant; independent use needed. | S6 |
| にょ | 1/0 | WATCH: existing exact native hit is unrelated Buddhist term; do not replace it with playful suffix. | S6 |
| ザウルス | 0/1 | WATCH: name only; gal playful suffix, retain name. | S6 |
| ワホー | 0/0 | WATCH: creator catchphrase revival, not durable lexeme yet. | S3,S6 |
| 横バウンス | 0/0 | WATCH: niche dance movement; confirm wider instructional usage. | S6 |
| セロトニン消費 | 0/0 | WATCH: analytical marketing phrase, calming/slower consumption. | S10 |
| 推し活 | 1/0 | OK: covers fan support; broader fan targets optional future note. | S1,S8 |
| タイパ | 1/1 | OK: time value vs time spent; place name separate. | S11 |
| 風呂キャン | 1/0 | OK: skipping bathing due to tiredness or low energy. | S7,S12 |
| 包丁キャンセル界隈 | 0/0 | PHRASE: avoiding knife-based preparation; pattern test, not every compound needs entry. | S12,Y3 |
| バイブコーディング | 1/0 | NOTE: EN equivalent valid but terse; plain explanation of AI prompting to create code. | T2 |
| ヴァイブコーディング | 0/0 | VARIANT: exploratory plausible spelling, not independently attested in this scan; do not add. | — |
| AIエージェント | 1/0 | OK: native fullwidth form normalizes correctly. | T2 |
| マイクロアグレッション | 1/0 | NOTE: EN equivalent valid, learner explanation useful. | S2 |
| トクリュウ | 1/5 | NOTE: general criminal-group gloss valid but add anonymity/fluid membership and full-form reference. | S2,G1 |
| 匿流 | 1/0 | NOTE: same entry as トクリュウ; improve shared sense, preserve variant. | S2,G1 |
| お盆玉 | 1/0 | OK: Bon gift, often cash from family. | S2 |
| 御盆玉 | 1/0 | OK: same canonical entry variant. | S2 |
| ピックルボール | 1/0 | OK: paddle sport. | S2,S9 |
| ショートスリーパー | 1/0 | OK: person needing little sleep; no medical claims. | S2,S3 |
| 言語化 | 1/0 | OK: putting into words. | S14 |
| プラットフォーム資本主義 | 0/0 | WATCH: compositional specialist phrase; check wider corpus. | P3 |
| アテンションエコノミー | 1/0 | OK: correct attention economy equivalent. | P3 |
| 知らんけど | 1/0 | OK: tentative hedge/disclaimer. | S2,S3 |

### Repeatable regression locators (bank rows 1-based)

- ばり/バリ `jmdict:ja:2852114`: EN beta bank 256 rows 1447-1448, DE beta bank 12 rows 4742-4743 (wrong sense); noun `jmdict:ja:2099810` separately correctly returns English burr fallback in DE beta bank 202 rows 3003-3004.
- 滅 `jmdict:ja:2871029`: EN beta bank 186 row 1333 contemporary overwhelm sense; DE beta bank 29 row 3705 only older senses.
- 界隈 `jmdict:ja:1202130`: EN beta bank 215 row 976 community/scene; stable DE bank 87 row 2242 community/scene; DE beta bank 32 row 1492 geography only. Separate OMW geography record does not compensate.
- メロい `jmdict:ja:2868218`: stable DE bank 111 row 332 German; beta DE bank 215 row 1124 fallback. フレネミー `jmdict:ja:2801710`: stable DE bank 44 row 1146 German; beta DE bank 210 row 4184 fallback.
- 予後 `jmdict:ja:1542950` and OMW medical record: only medical senses in tested EN/DE/JA payloads. スクイーズ `jmdict:ja:2015090`: no tactile-toy sense.
- 宮都: native name IDs `jmnedict:ja:5216103`, `5216104`, `5216105`; no common noun/きゅうと.
- フィジカルAI stable DE bank 124 row 2809; 匿名・流動型犯罪グループ stable DE bank 128 row 875. Both lost from beta. Check WaDoku license/approved pack scope before restore; do not silently import excluded sources.

## Actual artifacts and reproduction

Checkout `a7a230e4f10bcefb4d473987fca484eae29baf18`. Verified four downloaded public browser release ZIPs against published [stable SHA256SUMS](https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.0.3/SHA256SUMS) and [beta SHA256SUMS](https://github.com/Somamill/kotoba-atlas/releases/download/atlas-v1.1.0-beta.2/SHA256SUMS). Complete scans: 5,241,686 term-bank rows total.

| Archive | Banks | Rows | SHA256 |
|---|---:|---:|---|
| Stable EN | 224 | 1,080,167 | `6c72623b31a202710a74dcea65633ae013c207b4aa3db3aaa6270db51168ea8e` |
| Stable DE | 316 | 1,566,695 | `1de80db4849fd81deced4bab50ebcf4a103e89a76c9039ce41e5c48d28486eaf` |
| Beta EN | 260 | 1,297,412 | `eb027eed0c9a2848e8f8428ad29549c9159e53d7a2f48a5d1f2e3cb0b499ecc2` |
| Beta DE | 260 | 1,297,412 | `1951837b99b29de16af108e4fd143019a67e05576fc28870137cd1324ca640ef` |

Native core, English, German and Japanese gzip and expanded hashes all matched `data/native-v2-beta.json`. Expanded hashes respectively `0afe8fc089ccb8b6b326345d7e15effaafd79b40574fea515a229b72218a55cf`, `0ffbca0d81a97136d5d240e86b7cde1ae0f8ba1e8b38cf680f145a9fe1dce8de`, `8acb36019ea71fcbe9de102242cc8f73e7b64788d165dcb74aad4d2ace9ecf00`, `9749fe030da5c00203c990c5e6844e7a4e299fdca94731b97f83f11259c2aac9`.

Reproduce exact native form counts on verified decompressed SQLite packages:

```python
import json, sqlite3, sys
from pathlib import Path
sys.path.insert(0, "scripts")
from structured import normalized
db = sqlite3.connect(Path("Core.sqlite").resolve().as_uri()+"?mode=ro",uri=True)
db.execute("PRAGMA trusted_schema=OFF")
for lang in ("en","de","ja"):
    db.execute("ATTACH DATABASE ? AS "+lang,
       (Path(lang+".sqlite").resolve().as_uri()+"?mode=ro",))
for q in ("ばり","界隈","滅","ドパる","宮都","スクイーズ"):
    ids = db.execute("""SELECT DISTINCT e.id,e.kind FROM forms f
        JOIN entries e ON e.id=f.entry_id WHERE f.normalized=?
        ORDER BY e.id""",(normalized(q),)).fetchall()
    print(q,ids)
    for ident,kind in ids:
        for lang in ("en","de","ja"):
            rows = db.execute("SELECT payload FROM "+lang+
                ".senses WHERE entry_id=? ORDER BY id",(ident,))
            print(ident,lang,[json.loads(x[0]).get("glosses") for x in rows])
```

Browser probe: iterate every `term_bank_N.json` in ZIP (`re.fullmatch(r"term_bank_\\d+\\.json", name)`), JSON decode, check normalized `row[0]` against query, then verify reading, tags, lexical gloss `row[5]` and sequence ID. Do not count metadata as a meaning or assume phrase segmentation fails merely because direct exact lookup is absent. Checks did not exercise actual consumer UI.

## Source evidence (Japanese, 2026)

Sources are attestations, not permission to reproduce definitions or media. No protected wording, captions or lyrics added. The descriptions below are original summaries.

- S1: [Simeji presents Z世代トレンドアワード2026](https://app.simeji.me/blog/details/16125), Oct–Nov 11,443 responses. Attribution: 提供：Simeji presents Z世代トレンドアワード2026.
- S2: [Sanseido new-word award, 1 Dec](https://prtimes.com/main/html/rd/p/000000159.000014647.html); [editorial rankings](https://dictionary.sanseido-publ.co.jp/shingo/2026/best10/) and [selection commentary](https://dictionary.sanseido-publ.co.jp/shingo/2026/best10/Preferenceall.html). Potential durable terminology, not nationwide frequency.
- S3: [CyberAgent Gen Z 2026 research](https://www.cyberagent.co.jp/news/detail/id=34093).
- S4: [Material/若者リアルラボ second-half trends](https://prtimes.com/main/html/rd/p/000000006.000186598.html), ages 15–29.
- S5: [JKラボ survey](https://prtimes.com/main/html/rd/p/000000004.000190866.html). Distinguishes words encountered from words actually spoken/used.
- S6: [egg/HJ gal language report, 2 Nov](https://www.hj-s.co.jp/ja/news/2026-egg-top10-1). Niche register and creator reports.
- S7: [ALC 日本語ジャーナル on 界隈, 20 Jan](https://nj.alc.co.jp/entry/2026/01/20/094430).
- S8: [SHIBUYA109 lab. 2026 report](https://prtimes.com/main/html/rd/p/000000445.000033586.html).
- S9: [ENCOUNT on セロ活 and ドパ消費, Dec](https://encount.press/archives/1125266/).
- S10: [TBWA HAKUHODO social-listening report](https://www.tbwahakuhodo.co.jp/news/65dbsocialmediatrends2026/), Jan–Nov observations.
- S11: [Gurunavi 今年の一皿 announcement, 2 Dec](https://corporate.gnavi.co.jp/release/2026/gztd6exqxd/).
- S12: [TBS on キャンセル界隈](https://newsdig.tbs.co.jp/articles/-/2922860?display=1); [Tokyo Gas on 風呂キャンセル](https://uchi.tokyo-gas.co.jp/topics/10255).
- S13: [Sanseido figurative 予後 commentary](https://dictionary.sanseido-publ.co.jp/shingo/2026/best10/Preference05.html), [real nonmedical use in Japanese blog, 28 Mar](https://note.com/tokiwaokusawa/n/n1be2f39bb2b2).
- S14: [Jiyukokumin-sha 2026 new/trending words award](https://www.jiyu.co.jp/singo/).
- S15: [GetNews internet slang award](https://getnews.jp/archives/3759735).
- Y1: [TBS official YouTube description](https://www.youtube.com/watch?v=JPfN8DvY-0M), Dec.
- Y2: [egg official YouTube announcement](https://www.youtube.com/watch?v=_WGvnvGd0FU), 1 Nov; linked in S6.
- Y3: [TBS YouTube on 包丁キャンセル](https://www.youtube.com/watch?v=FdPu2t3oy4I).
- P1: [POSSEの小さな声ラジオ #14](https://podcasts.apple.com/jp/podcast/id6810712793?i=1000809362474), 25 Dec episode title/notes; ドパガキ.
- P2: [のんべんだらりと暮らすだけ](https://podcasts.apple.com/jp/podcast/id1872846918?i=1000805401106), 2 Dec episode title/notes; フレネミー.
- P3: [POSSEの小さな声ラジオ #13](https://podcasts.apple.com/jp/podcast/id6810712793?i=1000808391540), 19 Dec notes; プラットフォーム資本主義 / アテンションエコノミー.
- P4: [TBS Radio youth consumption](https://www.tbsradio.jp/articles/114596/) Dec, ドパ/セロ figurative labels not neuroscience.
- T1: [Fujitsu physical AI, 9 Dec](https://global.fujitsu/ja-jp/pr/news/2026/12/09-01).
- T2: [NSSOL enterprise vibe coding, 6 Aug](https://www.nssol.nipponsteel.com/press/2026/20260806_110000.html).
- T3: [Ishikawa Toy manufacturer announcement, Oct](https://www.atpress.ne.jp/news/640611).
- T4: [Japanese clinic on dopamine detox, Dec](https://plus-cl.jp/column/treatments/treatments-19/), no established medical technique.
- G1: [Tokyo Metropolitan Government, official terminology](https://www.tomin-anzen.metro.tokyo.lg.jp/chian/bouryokudan/bouhaiibent/0000002306).
- G2: [Agency for Cultural Affairs, 26 Jul](https://www.bunka.go.jp/koho_hodo_oshirase/hodohappyo/94413401.html); S2 supplies the common-noun reading.

## Acceptance for next implementation PR

1. Check latest licensed upstream data before authoring a supplement; attach stable source identity and original project-authored wording/example under appropriate terms. Respect DATA-LICENSES.md and source attribution. Do not copy proprietary definitions or transcripts. Re-confirm source alignment for IDs and preserve known valid meanings.
2. Add deterministic fixtures for 21 FIX rows, distinguishing new entries, sense errors, aliases and language-specific coverage. Test German intensifier separately from burr; test multilingual primary/fallback selection without hiding modern senses.
3. Verify full schema-2 EN/DE/JA and both browser artifacts, consumer lookups (including ばり気まずい, 盛れてる, キャンセル界隈), source notices and hashes. Do not invent pitch/frequency or claim language coverage not verified.
4. Revisit narrow meme watchlist in new native sources rather than bulk-importing ephemeral or compositional forms.

Validation performed: four real release ZIP full scans, all four native package hashes and SQLite exact form/sense probes; manual comparison to Japanese sources. Shared policy sync attempted, returned HTTP 403, verified local policy read/preserved. No build, native UI test or Actions run. No producer data changed or release published.
