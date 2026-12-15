# NOT FINAL — proofread round 2 (independent) — 2026-w52-de-ja

Independent proofread (fresh, skeptical). German core frozen; Japanese
explanation layer checked item by item against core-de FINAL text.
Read-only: no source changed, nothing inserted/committed/pushed.

## Findings (3)

1. **P6 exercise C instruction — wrong grammar term 原級 for verb Grundform.**
   - Printed: 「正しい形で補ってください。原級は括弧の中です。」
   - Core: "Ergänzen Sie mit der richtigen Form (die Grundform steht in
     Klammern)." Items 93/95/96 bracket verb infinitives (werden / steigen /
     beginnen); item 94 (ob) has no bracket at all.
   - 原級 is the positive degree of adjectives/adverbs (correct on P4 C
     KOMPARATIV for viel/spät/früh/wenig). For verb base forms the Japanese
     term is 原形 (or 不定形). As printed, the instruction misnames what is
     in the brackets.
   - Should be e.g.: 「正しい形で補ってください。原形は括弧の中です。」
     (P4 C keeps 原級.)

2. **P2 UND SIE — scope narrowing: nach Hause → 実家.**
   - Printed: 「クリスマスに実家へ帰りますか。」
   - Core: "Fahren Sie an Weihnachten nach Hause?" — home, not specifically
     the parental/family home (実家). The Japanese adds an assumption the
     core does not make.
   - Should be e.g.: 「クリスマスに家へ帰りますか。」

3. **P3 FESTWÖRTER der Glühwein — mistranslated modifier.**
   - Printed: 「der Glühwein — 香辛料で温めたワイン」
   - Core: "der Glühwein — warmer Wein mit Gewürzen" (warm wine with
     spices). 香辛料で温めた reads as "warmed by means of spices"; the
     spices are an ingredient, not the heating means.
   - Should be e.g.: 「香辛料入りの温かいワイン」

## Ambiguity noted, not counted as a finding

- P6 gloss geheim: 「投票内容が分からないこと」. Intended scope is the
  secret ballot (core article: "Die Wahl war geheim", 44 von 83 known), but
  投票内容が分からない can also read as "the content/result of the vote is
  unknown", which contradicts the printed 44/83. Clearer would be
  「誰がどう投票したか分からないこと」. Builder/coordinator to adjudicate;
  not required for the verdict above, which already fails on finding 1.

## Checked and passed

- Four SHA recomputed, match dispatch and KIT exactly:
  text a3e2ff57b8fcd41327f6d02a4300adbfc016a407a5c7ffeeb013b92d10230bc7
  45,531 B; print 83fa33a4512a636c3cb240b89426ffccb768e6531633fdd02ac6754fc4ca34b8
  730,410 B; web 7b17489b4bcbdc11c26ed503d92cfbf9abe7b3f9fc7ca89a16b56c6d8279eec3
  614,206 B; ABSTRACT c89720c37cce3106643add9573c9fdaef4e76678596a73d0f187996e9752985d
  391 B. Core-de four SHA also recomputed and match dispatch
  (e27a13ed…/bd8ed9bc…/bdc70814…/4ba68580…).
- ABSTRACT: Japanese, single line (one trailing newline), no ASCII double
  quotes; VOL.9, 12月23日水曜日 (2026-12-23 is Wednesday, Europe/Berlin
  date -d), A2–B2, 150問, topics all from this issue.
- 150 exercises, numbering 1–150 continuous, by page
  {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}; registry vs core
  n/page/level/key/note diffs all [] (150/150, reg.json compared directly);
  types Japanese only. All answers re-checked against stems/text
  (incl. 36,5+33,8+29,7=100; 14,60−13,90=70 Cent; 2×25/2×33; 5+5 Pfand).
- TO-FILL 10/10 verbatim vs core (normalized set identical: 1 Bundesrat
  18.12, 2 Handball 20.12, 3 Bundesliga 20.12, 4 Darts 19./23.12,
  5 Sportler 20.12, 6 Deutschland singt 23.12, 7 weather 24.12,
  8 Jumanji 28.12, 9 chart 28.12, 10 letters vor VOL.10) in text.md and
  both PDF text layers (grep 10/10/10).
- Japanese layer otherwise faithful: erstmals 初めて (women at all four
  hills, P4 + P8 118); müssen modal kept (請求しなければお金を失います,
  deadline 31. Dezember / 締め切り); tense distractors P8 cloze consistent
  with keys; Euro scope (数詞の後でも -s を付けません ein/fünf Euro,
  硬貨などでは die Euros; je Meter 1メートルあたり, Durchschnitt 平均値,
  Mindestlohn je Stunde, Deutschlandticket im Monat, Pfand
  カップを返すともらえるお金); Sternsinger chalk 20/27 = 2027, stars =
  Stern von Bethlehem, no Japanese gloss contradicts; Wintersonnenwende
  一年で夜が最も長い日; Adventskranz caption three violet + one rose and
  all four flames visible on P1 card.
- Gates re-run by me: occlusion_audit 0 flags (selftest OK);
  p8 compare CLEAN, noted 150/150 both, missing=[] extra_count=0
  uncertain=[] keydiff=[]; freeze diff rc=0, added CJK 2,001 (Japanese
  layer), added Latin 73 run fragments at CJK boundaries, no new German
  core text; boxtitle 31 titles / 299 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal; spill 32 boxes, 0 SPILL / 91 OBSERVE.
- Both PDFs 8 pages, 1462.5×2025 pt; pdftotext print vs web
  byte-identical 46,535 B; PDF normalized text length equals text.md
  (33,088 chars), cards/PDFs not stale (svg 19:00 → cards 20:01 → PDFs
  20:05 UTC, all after text.md 18:58).
- Fonts: SVG families Newsreader 1667 / Noto Sans CJK JP 285 /
  Noto Serif CJK JP 70 / UnifrakturMaguntia 1; pdffonts print+web
  Noto Sans/Serif CJK jp/JP only, 0 SC/TC/KR. CJK↔Latin junctions on
  cards show no eaten spaces (e.g. P7 ein Euro、fünf Euro。ただし… die
  Euros と言います; sinken は; 14.60 は 13.90 より); the two SVG text
  nodes starting with 、/。 are mid-line junction fragments, not line
  starts — kinsoku visually clean on all 8 cards.
- 8 cards viewed: no overflow/overlap/footer intrusion, box titles
  complete, badge/footer pairing （ドイツ語テキスト　日本語解説 + N/8
  ページ) on every page, images credited as core (assets diff vs core
  empty, CREDITS.md identical). KIT is this edition's (de-ja, VOL.9).
- Dates/weekdays verified Europe/Berlin date -d: 21 Mon, 23 Wed, 24 Thu,
  27 Sun, 29 Tue Dec 2026; 8 Jan 2027 Fri — all match print.

Verdict: NOT FINAL — fix findings 1–3 (Japanese layer only), rebuild,
re-render, and re-proofread a full round. Mechanical gates are green;
the failure is translation accuracy, not layout.
