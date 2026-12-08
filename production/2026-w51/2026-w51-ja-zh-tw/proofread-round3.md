# Proofread Round 3 — 2026-w51-ja-zh-tw (independent, 2026-12-08)

Edition: Japanese target, Traditional Chinese reader. Source: core-ja
(round-7 FINAL, 0 issues). Method: skeptical fresh-eyes read of the
rendered product (all 8 cards viewed, full .text.md read), the two
round-2 defects re-verified from scratch (caption in rendered text,
watermark at 2×/3× on the rendered card and on the raw asset), facts
re-checked against fresh web sources, dates verified with
`TZ='Asia/Tokyo' date -d`, all 150 keys checked programmatically
(printed P8 keys vs .text.md registry) and by hand against the
articles, gates re-run with `tools/venv/bin/python`. The builder's
self-check (`proofread-selfcheck-fix5.md`) was read only for context;
none of its conclusions were trusted — every number below is my own
measurement.

SHA verification (task-supplied SHAs = files on disk = KIT §9):
print `b7cc5827…58118` (988,564 B, <1 MB), web `22d240f5…512c`
(2,735,065 B), text `fe7251a6…0922` (52,063 B), ABSTRACT
`2d0fe442…29dd` (299 B). All four match.

## 1. The two round-2 defects — both fixed, verified independently

### 1a. P1 caption — FIXED
- Rendered P1 card (viewed full-page + 2× crop of the caption line
  y=2252): `映画館の外観。『VIVANT』は、全国443館で公開されました。（1面）`
  under the facade photo (ornate pink-stone exterior, arched windows,
  street view — no seats anywhere in frame). The caption now describes
  the photo.
- `客席` 0× in all 8 SVGs, in `.text.md`, in `content12.py`, and in
  both PDF text layers. `外観` 1× in the p1 SVG, `.text.md:147`,
  `content12.py:122`, and in each PDF text layer (1× each).
- `assets/CREDITS.md` reads "Cinema facade (exterior)".

### 1b. P3 Kiyomizu watermark — GONE
- Asset on disk: `assets/kiyomizu-red-house.jpg`, 960×668,
  189,926 B, SHA-256
  `4c0b0aced0fc008934e85a0247b26436d5964127341d8da27adcbc0d7266b7e6`
  — byte-identical to core-ja's cropped asset. The pre-fix
  960×720 file (SHA `651cb3de…`) is not present.
- The P3 SVG embeds exactly that file (single JPEG data URI,
  189,926 B, SHA `4c0b0ace…`); placement unchanged
  (x=1439.5 y=200 w=422.5 h=290).
- Viewed: full P3 photo at 2×, bottom strip at 2×, bottom corners
  at 3×, and the raw asset's bottom strip (y 568–668) at 2× —
  vermilion temple gate, composition intact, **no watermark text
  anywhere**: no "REDMI NOTE 13 PRO", no "2026.06.18 06:49", no
  remnant, no smudge where the text was.
- P3 text diff vs the old SVG (excl. data URIs): 0 lines (confirmed
  via freeze diff: only the image bytes changed on P3).

## 2. Facts re-checked against fresh sources (all confirmed)

- VIVANT: 443館 (IMAX 65), 初日 118万人/19億円, 3日間 358万人/
  58億円, all-time Japan record (興行通信社; Real Sound / 映画.com /
  日刊スポーツ, Dec 7–8). 鬼滅 3-day 55.2億円. Drama S2 finale
  21.8% (Video Research, Kanto, Nov 8).
- Geminids: peak Dec 14 ~23:00, moon sets ~21:00, 35–40/hr at
  21:00, ~60/hr 0–2am, dark-sky counts (国立天文台, via Weathernews
  + NAOJ directly). Supermoon Dec 24 = closest full moon of 2026
  (NAOJ).
- BOJ: 17–18日会合, 1.25%→1.5%方針 communicated to government,
  1995年以来約31年ぶり, 今年3回目・37年ぶり (共同通信 Dec 6).
  Ueda Nov 30 Nagoya speech confirmed (upside-risk warning; see
  caveat §7 on the exact quoted wording).
- M-1: record 12,663 entries; Dec 3 semi (31組 incl. wildcard);
  9 finalists exactly as listed (真空ジェシカ, ヤーレンズ,
  豪快キャプテン, しんみ, ダンビラムーチョ, ミキ, ジョックロック,
  空前メテオ, アインシュタイン); final Dec 20 18:30, 敗者復活戦
  15:00, prize ¥10M; しんみ/空前メテオ/アインシュタイン first
  finals.
- Kōhaku: Dec 31 19:20–23:45, 紅20組・白組21組 + 特別企画1組 =
  42; hosts 芦田愛菜/堺雅人/二宮和也/鈴木奈穂子; 7 first-timers
  as listed; B'z 稲葉浩志 solo 「タッチ」.
- Ekiden: Dec 20, 男子第77回/女子第38回, 58 schools each, women
  10:20 / men 12:30, 21.0975/42.195 km, たけびしスタジアム京都;
  佐久長聖 29年連続.
- 流行語大賞: りくりゅう grand prize (Dec 1; Milan-Cortina pair
  gold, first for Japan); top 10 incl. 言語化, 酷暑日,
  ちいかわ（現象）; モナキ in the 30 nominees.
- Chii-kawa: 136 days, 1326万人, 193.6億円, 12th all-time, weekend
  #4, 特典 re-distribution (Oricon, Dec 7). 7月24日 + 136日 = Dec 7,
  consistent.
- Table tennis: ITTF mixed-team WC Nov 29–Dec 6 Chengdu, Japan
  1–8, 2nd straight silver, China 4th straight, Harimoto 11–6 game
  3 vs 王楚欽, Miwa vs 孫穎莎; quote 「一生負けない、絶対負けない！」
  confirmed verbatim (THE ANSWER, Dec 6 — said to Miwa at the
  timeout in the women's singles).
- 年末ジャンボ: Nov 24–Dec 25, ¥300, 1等・前後賞 10億円, draw
  Dec 31, 4等 100万円 1,380本 = 前年 920本 × 1.5 (official
  takarakuji site).
- 年末調整 3万〜6万円 (Katayama, Oct 16 Diet committee — see
  caveat §7 on the "首相" attribution). 支援金 年最大2万5000円
  (government explanation, confirmed via 共同通信 Dec 2).
- 御堂筋イルミネーション Nov 3–Dec 31; OSAKA光のルネサンス
  Dec 11–25 (Osaka City official release).
- J1, MASHLE (film Mar 19 2027 Fri; anime S3 Jan 9 2027 Sat),
  Lawson 福袋 Dec 1 ¥2,160, 天皇杯 QF Dec 23, 全日本フィギュア
  Dec 24–27: carried from core-ja round-7 FINAL and round-2
  verification (Dec 7); no change in this edition, no new
  contradiction found in this round's read.
- Dates (`TZ='Asia/Tokyo' date -d`): Dec 1 Tue, Dec 3 Thu, Dec 4
  Fri, Dec 7 Mon, Dec 9 Wed, Dec 12 Sat, Dec 13 Sun, Dec 14 Mon,
  Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun,
  Dec 23 Wed, Dec 24 Thu, Dec 25 Fri, Dec 27 Sun, Dec 31 Thu;
  2027-01-09 Sat; 2027-03-19 Fri; 2026-07-24 Fri. All match the
  edition's stated weekdays, incl. weekday-cloze keys 113–120.

## 3. Language / keys — all 150 checked

- Printed P8 keys (p8.py extract, 150/150 noted) compared
  programmatically against the .text.md registry answers with a
  fresh script (`keycheck_r3.py` in the scratch dir):
  **0 mismatches** (incl. 翻譯 keys 137–140 in Traditional, key
  150 ✓ open-writing checkmark).
- All 150 stems/options read against the articles; keys verified by
  hand: 判斷對錯 61 ×, 62 ○, 63 ○, 64 ×; 75 ○, 76 ×, 77 ○,
  78 ×; 98 × (hike is policy communicated, not decided); match
  sets 25–28, 43–46, 141–144 all consistent; dialogue cloze
  145–149 (見/始まり/ありません/見上げ/どういたしまして)
  consistent with the ます-form frame.
- Model text (H 區) counted independently: **166 chars** ✓
  (169 incl. the "例： " prefix).
- P8 compare (core vs edition): CLEAN, keydiff=[137, 138, 139,
  140] — exactly the 4 翻譯 items (Chinese translations,
  Traditional here).
- Golden phrases (quoted form, ja-core-checks.py): all 8 count 1.
  Kinsoku visual-line-start hits: [].
- The P3 MCQ option `東京會舘` is byte-identical to core-ja
  (core content34.py:72) — core content, not a fan-out change.

## 4. Simplified-leak scan (independent, OpenCC s2t)

Method: every CJK char in the edition SVGs and in .text.md +
ABSTRACT.txt was tested with OpenCC s2t; a char counts as a leak
candidate only if s2t changes it AND it never occurs in the core's
Japanese text (so Japanese kanji like 国/会/対/発 are correctly
excluded).
- Result: **0 candidates in the SVGs, 0 in .text.md + ABSTRACT.txt.**
- All 4 round-1 fixes confirmed rendering in Traditional
  (`兩個動作要用「て」形連接。`,
  `い形容詞要用「て」形連接。`,
  `表示原因時用「ので」連接。`; bridge gloss `極大 極大` present
  as rendered text on the P7 card; old Simplified forms 0).
- Freeze diff (edition vs core): added Latin 0; added CJK **872**
  — exactly the KIT §8 number (round 2's 874 included the +2
  客/席 from the stale caption, now gone). The single 客 in the
  diff JSON is `不客氣` (key 149, Traditional conversion of
  不客气), not the caption. Every other added char is a
  Traditional explanation-layer character.

## 5. Layout / geometry — all 8 cards viewed

- No overflow, overlap, spill, cut glyphs, widows, or occlusion on
  any page. P1 masthead, VIVANT lead, 數字看本週 box, quiz 7–10,
  facade photo + fixed caption, Geminids deck — clean. P2–P8 clean
  as read (P3 two TO-FILL boxes, P4/P5/P6 one each — all boxed and
  unfilled; P6 chart bars/labels clean, VIVANT bar correctly longer
  than 鬼滅; P5 microphone photo's "Blue" logo is the product in
  the CC0 photo, not a watermark).
- Occlusion audit: selftest OK (6 planted classes fired), audit
  **0 flags**, 0 new vs core.
- Boxtitle check: 32 titles, 438 body lines, **0 DEFECT**,
  0 OBSERVE.
- Spill sweep: 35 boxes, 106 candidates, **0 SPILL**.
- Bandscan: P1 top-strip collisions ok ok; P6 chart labels ink
  end 221 / 308 < bar 338.
- P8 baselines (measured myself from p8-tesuto.svg `<text y>`,
  NOT flow cursor, NOT bbox bottom): last key #150 baseline
  **y=2381.3**; deepest key baseline **y=2514.9** (key 38 col 1;
  key 115 ties at the same y); both inside the 2560 guide
  (45.1 px margin). All 150 keys present in the answers block,
  none missing. (Footer baseline 2624 is exempt by design.)
- D2: 2,012 junctions measured, **swallowed spaces 0**; log
  byte-identical to the fix agent's log. The 137 zero-gap readings
  are all at unspaced junctions (normal contiguous CJK
  typesetting); I visually verified the p1 y=524 `3`|`日` headline
  junction at 2× — glyphs clearly separated, no touching/overlap.
  The P1 y=2252 caption junction (`映画館の外観。『` → `VIVANT`)
  also viewed at 2× — clean.
- SVG scope of the fix confirmed by hash: only p1 and p3 SVGs
  differ from the pre-fix build; p2/p4–p8 byte-identical; all 8
  match the post-fix hashes.
- Print vs web: `pdftotext` plain byte-identical (49,854 B each)
  and layout byte-identical; web PDF has a real text layer; print
  PDF 988,564 B (<1 MB); both 8 pages.

## 6. Gates re-run (tools/venv/bin/python, read-only on the product)

- run.py totals (scratch copy, `runcopy/`): TOTAL 150 (P1 10 / P2
  18 / P3 18 / P4 18 / P5 18 / P6 18 / P7 12 / P8 38), levels A2
  48 / B1 75 / B2 27; types 完成句子 50 / 單選 51 / 詞彙配對 12 /
  造句 8 / 判斷對錯 11 / 完形單選 13 / 翻譯 4 / 寫作 1; model
  chars 166. No overflow/warning lines in the run log.
- Freeze baseline: scratch rebuild reproduces all 8 shipped SVGs
  **byte-identical (8/8)**; shipped core SVGs unchanged by the run.
- p8.py extract: 150/150 noted. p8.py compare: CLEAN,
  keydiff=[137, 138, 139, 140].
- occlusion_audit.py: selftest OK, **0 flags**, 0 new vs core.
- boxtitle_check.py: **0 DEFECT**. spill_sweep.py: **0 SPILL**.
- freeze.py diff: added Latin 0 (unexpected 0); added CJK 872,
  all adjudicated (see §4); `客席` 0×.
- ja-core-checks.py / ja-core-bandscan.py (read-only): PHRASE 1×
  each, kinsoku [], chart rects verified, collisions ok ok.
- Hygiene (joined SVG text, per page): footer
  `Lucerna　日語週報 VOL.8　正文日語　講解繁體中文` 1× per page
  (8× total); page lines `第 {n} 版 / 共 8 版` 1× each; masthead
  `每週一期` 1×; no `2026-w51` / `W51` / `TODO` in rendered text;
  TO-FILL 5.
- Abstract: Traditional Chinese, practice framing
  ("以150道A2–B2練習讀日語"), single line, 299 B, SHA unchanged
  — NOT Japanese, NOT news-framed. Title/headline contains no
  masthead name. No international politics anywhere in the edition
  (domestic Japanese news + culture/sport only).

## 7. Caveats (not issues — not counted in the verdict)

- Ueda quote: the edition quotes 「依然として警戒を怠れない」
  from the Nov 30 Nagoya speech. The substance (Nov 30, Nagoya,
  upside-inflation-risk warning) is confirmed, and fresh reporting
  paraphrases it as "警戒を緩められない", but I could not find
  that exact string verbatim in the published speech text; it may
  come from the post-speech Q&A. Core content, not a fan-out
  change; not a defect on the evidence available. (Same caveat as
  round 2.)
- P2 "首相は、そう説明しました" for the 3–6万円 year-end-
  adjustment figure: the figure is confirmed (Katayama, Oct 16
  Diet committee, Diet record cited); I did not find the PM
  herself stating that figure. Plausible simplification in core
  A2 text; core-ja is FINAL with this text; not a defect on the
  evidence available. (Same caveat as round 2.)
- Excerpt (shared Japanese excerpt in cover.json): no
  `covers/2026-w51/` exists yet, so the shared-excerpt item cannot
  be verified from this edition dir — it belongs to the cover step,
  not this edition. (Same as round 2.)

## 8. Verdict

Both round-2 defects are fixed and verified in the rendered
product from scratch: the P1 caption reads 映画館の外観 (客席 0×
everywhere) and the Kiyomizu watermark is gone (correct 960×668
asset on disk, embedded in the P3 SVG, photo and bottom strip
clean at 2×/3×). Everything else — facts, all 150 keys,
Traditional layer, geometry, gates, hygiene — verified clean from
scratch. Zero issues found.

**Verdict: FINAL — 0 issues.**
