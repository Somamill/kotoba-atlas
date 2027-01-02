# German to Japanese lookup priorities

The Erzgebirge and New Year fixes establish the lookup path. This shortlist extends [the phrase roadmap](https://github.com/Somamill/kotoba-atlas/pull/26) to practical travel and daily conversation. Deduplicate against the [30-case audit](https://github.com/Somamill/kotoba-atlas/pull/30) and the [social-phrase candidate](https://github.com/Somamill/kotoba-atlas/pull/32) before editing entries.

## Measured cases

The dict. Swift reader searched the published Atlas beta.2 core with German selected and English installed. This records the first result in that configuration. The German queries below are original lookup prompts.

| Priority | German query | Observed | Expected Japanese entry or expression |
| --- | --- | --- | --- |
| 1 | Bodensee | Latin-script Bodensee first | ボーデン湖 |
| 1 | Schwarzwald | Latin-script Schwarzwald first | シュヴァルツヴァルト or 黒い森, with geographic context |
| 1 | Romantische Straße | No result | ロマンティック街道 or ロマンチック街道 |
| 1 | Entschuldigung, das habe ich nicht verstanden | No result | A polite clarification such as すみません、よくわかりませんでした |
| 1 | Ich habe mich verlaufen und komme etwas später | No result | Match the two useful spans around 道に迷う and 遅れる |
| 1 | Könnten Sie mir den Weg zur Post erklären? | No result | Find 行き方を教えてください with destination substitution |
| 1 | Ich habe eine Allergie | No result | Find アレルギーがある, with the relevant food context when supplied |
| 1 | Bitte ohne Sojasoße | No result | Find a request about omitting 醤油, distinguished from a serving instruction |

Measure and rank geographic senses separately from same-spelling Latin entries. Verify Japanese names against Japanese references and entity identity against the relevant visitor authority. [Bodensee tourism](https://www.bodensee.eu/en) · [Schwarzwald tourism](https://www.schwarzwald-tourismus.info/) · [Romantische Straße tourism](https://romantischestrasse.de/en/) · [Japanese labels for Bodensee](https://ja.wikipedia.org/wiki/ボーデン湖), [Schwarzwald](https://ja.wikipedia.org/wiki/シュヴァルツヴァルト), and [Romantische Straße](https://ja.wikipedia.org/wiki/ロマンティック街道)

## Additional regression candidates

| Type | Japanese anchor | German lookup to try | What to verify |
| --- | --- | --- | --- |
| Fixed expression | よろしくお願いします | Freut mich, Sie kennenzulernen | Distinguish first introduction from a request or ongoing cooperation |
| Spoken clarification | どう読むか教えてもらえませんか | Können Sie mir sagen, wie man das liest? | Match the request and preserve polite register |
| Productive request | ～をお願いします | Für mich bitte einen Kaffee | Validate the construction across drink and menu substitutions |
| Advice | 早めに予約したほうがいい | Sie sollten lieber früh reservieren | Test the advice construction with another verb |
| Permission | 休みを取ってもいいですか | Darf ich mir freinehmen? | Separate asking permission from stating a plan |
| Everyday vocabulary | 行き方・道に迷う・予約・ポイントカード | Wegbeschreibung, sich verlaufen, reservieren, Kundenkarte | Check existing senses before proposing any additional aliases |

Japan Foundation lesson indexes attest the Japanese situations and expressions. Starter lessons 2, 3 and 6 cover clarification, introductions and ordering. Elementary 1 lessons 6, 7, 9 and 14 cover directions, lateness, readings and permission. Elementary 2 lessons 3–5 and 11 cover allergies, serving, reservations and loyalty cards. [Starter](https://www.irodori.jpf.go.jp/en/starter/pdf.html) · [Elementary 1](https://www.irodori.jpf.go.jp/en/elementary01/pdf.html) · [Elementary 2](https://www.irodori.jpf.go.jp/en/elementary02/pdf.html)

For each fixed phrase or place name, identify the canonical record and confirm the sense and attribution before adding a searchable equivalent. Exercise productive chains with slots, inflections and exact returned text spans. Check the first result with German selected, run an unrelated-query control, and record whether the remedy belongs in lexical data, ranking or segmentation. The beta.3 candidate adds the eight measured cases and four additional entries from this shortlist. Shared tests check 22 queries and spellings. General handling for unseen productive chains remains open. The curated German queries point to a Japanese entry and a contextual example.
