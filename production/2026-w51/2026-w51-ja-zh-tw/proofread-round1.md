# Proofread Round 1 — 2026-w51-ja-zh-tw (self-proofread, 2026-12-07)

Edition: Japanese target, Traditional Chinese reader. Source: core-ja round-3 FINAL (0 issues).
Method: skeptical fresh-eyes read of the rendered product (.text.md + SVGs + rendered cards),
facts re-checked against new web sources, dates verified with `date -d`, all 150 keys checked
against the articles, 8 cards visually inspected.

## 1. Text read (full .text.md, P1–P8)

- All 150 exercises read; all 150 answers checked against the articles.
- Weekday-cloze keys verified: 14 Mon A, 16 Wed B, 17 Thu A, 18 Fri B, 19 Sat A, 20 Sun B,
  23 Wed A, 24 Thu B.
- 判斷對錯 keys verified: 61 ×, 62 ○, 63 ○, 64 ×; 75 ○, 76 ×, 77 ○, 78 ×.
- Key 98 × ("加息尚未决定，只是方针已传达" → Traditional: 加息尚未決定，只是方針已傳達) —
  correctly reflects the hike as policy communicated, not decided.
- Model text (H 區) 166 chars.
- TO-FILL slots: 5, all boxed and unfilled (P3 今年の漢字 winning kanji; P3 紅白曲目;
  P4 高校駅伝 winners; P5 M-1 winner; P6 日銀 decision result). Never invented.

## 2. Dates verified (`TZ='Asia/Tokyo' date -d`, 2026-12-07)

Dec 1 Tue, Dec 3 Thu, Dec 4 Fri, Dec 7 Mon, Dec 9 Wed, Dec 12 Sat, Dec 13 Sun,
Dec 14 Mon, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 23 Wed,
Dec 24 Thu, Dec 25 Fri, Dec 27 Sun, Dec 31 Thu; 2027-01-09 Sat; 2027-03-19 Fri (MASHLE film).
All match the core's stated weekdays.

## 3. Facts re-checked against fresh web sources (browser.search, 2026-12-07)

- VIVANT: 443館 (IMAX 65), 初日 118万人/19億円, 3日間 358万人/58億円, all-time Japan
  record (興行通信社) — confirmed via Real Sound, マイナビ, シネマトゥデイ, 映画.com, natalie (all Dec 7).
- BOJ: 17–18日会合, 1.25%→1.5%方針 communicated to government, 1995年以来約31年ぶり,
  今年3回目・37年ぶり — confirmed via 共同通信 Dec 6.
- Ueda Nov 30 Nagoya speech 「依然として警戒を怠れない」 confirmed.

## 4. Simplified-leak scan and fixes (round-1 findings)

Root cause: `build_map.py` "kana ⇒ Japanese" test wrongly kept Chinese explanation strings
that quote Japanese particles or carry a Japanese head term. Four leaks found and fixed:

1. P7 A2 bridge gloss: `極大 极大` → `極大 極大`.
2. P7 error-clinic note 2: `两个动作要用「て」形连接。` → `兩個動作要用「て」形連接。`
3. P7 error-clinic note 3: `い形容词要用「て」形连接。` → `い形容詞要用「て」形連接。`
4. P7 error-clinic note 4: `表示原因时用「ので」连接。` → `表示原因時用「ので」連接。`

Fix method: position-aware (`errs`-tuple element 2 is a Chinese note; bridge gloss always
through `gloss_convert`). A strip-quotes attempt over-corrected 3 Japanese sentences and was
reverted. Map rebuilt to 212 entries; re-applying it to core reproduces the edition byte-for-byte
except exactly the 4 fixed lines. Leak scan after fix: 0.

## 5. Gates (re-run after the fix)

- run.py: TOTAL 150 (P1 10 / P2 18 / P3 18 / P4 18 / P5 18 / P6 18 / P7 12 / P8 38),
  levels A2 48 / B1 75 / B2 27; 0 FLOW OVERFLOW / 0 HEAD TOO WIDE.
- checks.py (scratch, adapted): PASS — 8 golden phrases 1× each, footer 8×, masthead `每週一期` 1×,
  no `2026-w51`/`W51`/`TODO`, TO-FILL 5 = core 5, page lines 1× each.
- ja-core-checks.py: 8 golden phrases PHRASE count 1 each; kinsoku visual-line-start hits [];
  P6 chart rects verified.
- ja-core-bandscan.py: masthead collisions ok ok; chart labels 『VIVANT』 ink end 221 < bar 338,
  『鬼滅の刃』無限城編 ink end 308 < bar 338.
- freeze.py baseline: 8/8 SVGs byte-identical; core SVGs unchanged by the run.
- freeze.py diff (edition vs core): added Latin strings 0; added CJK 872; adjudicated —
  0 unexplained added/removed strings, 0 added CJK chars outside the map.
- p8.py extract: 150/150 noted. p8.py compare (core vs edition P8): CLEAN, missing=[] extra=0
  uncertain=[] keydiff=[137, 138, 139, 140] — exactly the 4 翻譯 items, whose keys are the
  Chinese translations (Simplified in the core, Traditional here); informational per p8.py's
  own verdict rules, not a failure. All other 146 keys byte-identical.
- occlusion_audit.py --selftest: OK (all 6 planted classes fired). Audit: 0 flags; NEW vs core: 0.
- spill_sweep.py: 0 SPILL (35 boxes, 106 candidates, 106 OBSERVE).
- P8 last-baseline y: 2381.3 (last key #150); deepest key baseline overall 2514.9 (key 38, col 1);
  both inside the 2560 guide. Flow cursor y=2397 is NOT the metric.

All 8 cards read visually (re-rendered build, 2026-12-07 21:32–21:33 UTC). No
overflow, overlap, or misplaced element on any page.

- P1: masthead, VIVANT lead + Geminids deck, 數字看本週 box, 即學即練 1–6,
  今週のトレンド, 本期目錄, 本週單詞, cinema photo + caption, 快訊, 閃電問答 7–10.
  Clean. (Exercise 2's `全国 ___ 館` blank is intentional — the article states
  443 plainly; verified against core line 40/56.)
- P2: 年末のお金と宝くじ, 數字 box, 12月のことば, 說說你自己, 12月詞語 4 cards,
  第2版練習 11–24 + 25–28 配對. Clean.
- P3: 今年の漢字と紅白, Kiyomizu photo + caption, 2 TO-FILL boxes (kanji, 紅白曲目)
  boxed/unfilled, 文化カレンダー, 說說你自己, 第3版練習 29–46. Clean.
- P4: 高校駅伝 + J1 + 卓球, TO-FILL box (winners) boxed/unfilled, 卓球の結果 /
  駅伝のことば / 見どころ / 數字 boxes, 20日 section, 第4版練習 47–64. Clean.
- P5: M-1決勝, microphone photo + caption, TO-FILL box (winner) boxed/unfilled,
  若者のことば / M-1の数字 boxes, 說說你自己, 第5版練習 65–82. Clean.
- P6: 日銀、利上げへ, TO-FILL box (decision result) boxed/unfilled, 數字 /
  日銀のことば boxes, 讀圖表 bar chart (『VIVANT』 58億円 vs 『鬼滅の刃』 55.2億円 —
  bars and labels clean, no collision), 第6版練習 83–100. Clean.
- P7: all 4 round-1 fixes confirmed rendering in Traditional — bridge gloss
  `極大 極大`; error-clinic notes `兩個動作要用「て」形連接。`,
  `い形容詞要用「て」形連接。`, `表示原因時用「ので」連接。`; the 3 quoted
  Japanese sentences (`「来週、京都へ行きました」` etc.) correctly left Japanese.
  101–112, kanji box, 本週句式, 讀者園地 (editor's example + disclosure),
  本週金句 8 quotes with Traditional translations + page refs, 下期預告 VOL.9.
  Clean.
- P8: inspected from render 1 (P8 SVG byte-identical since, SHA e80ef418…) —
  clean: all 150 keys present, 4 exercise columns + answers section complete,
  no overflow/overlap visible; 翻譯 keys 137–140 in Traditional; key 150
  ✓ 範文本版 H 區（166 字） present; footer `第 8 版 / 共 8 版`.

## 7. D2 cross-script junction scan

`d2_scan.py` (scratch) on the re-rendered cards: 2,012 junctions measured.
**Swallowed spaces: 0** (space-check 1,391 normal / 621 unknown / 0 swallowed /
0 ambiguous). Minimum measured ink gap 0px at p1 y=524 (`3`|`日`) — adjudicated:
all 137 zero-gap readings sit at UNSPACED junctions (no space in the source),
i.e. normal contiguous CJK typesetting, not eaten spaces. Visually verified on
crops (p1 y=524, y=568, y=1782): glyphs clearly separated, no touching/overlap;
the 0px readings are a full-line-height-band measurement artifact (rule lines and
tall glyphs close the column gap). The 2 CJK-CJK zero-gap cases are both on p1
and both visually clean. 0/150 P8 keys contain a space, so the zh-tw-ko
`WTT香港` precedent cannot occur in the keys. No zero-width gap at any spaced
junction; no defect.

## 8. Web PDF + pdftotext gates

- `tools/webpdf.py`: 2,747,852 bytes, 8 pages, 49,854 text bytes (real text layer).
- Print PDF after slim path (jpeg passthrough + font dedup): 990,249 bytes (<1 MB).
- `pdftotext` print vs web: **plain byte-identical** (49,854 bytes each) and
  **layout byte-identical** (86,392 bytes each).

## 9. Verdict

**Verdict: FINAL — 0 issues.**
