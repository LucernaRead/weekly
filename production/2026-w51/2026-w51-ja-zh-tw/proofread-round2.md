# Proofread Round 2 — 2026-w51-ja-zh-tw (independent, 2026-12-07)

Edition: Japanese target, Traditional Chinese reader. Source: core-ja (round-3
FINAL; caption fixed to 外観 in core round 4/5 — see §1). Method: skeptical
fresh-eyes read of the rendered product (all 8 cards viewed, full .text.md
read), facts re-checked against fresh web sources, dates verified with
`TZ='Asia/Tokyo' date -d`, all 150 keys checked programmatically (printed P8
keys vs .text.md answers) and by hand against the articles, gates re-run
with `tools/venv/bin/python`. Builder's round-1 claims were NOT trusted;
every number below is my own measurement.

SHA verification (task-supplied SHAs = files on disk = KIT §9):
print `3d8ee3b4…c466bb` (990,249 B, <1 MB), web `d2026481…45af4f`
(2,747,852 B), text `ee10ac8f…761f9` (52,063 B), ABSTRACT `2d0fe442…5c29dd`
(299 B). All four match.

## 1. Issue list — exactly 1 issue (the known pending caption)

### Issue 1 (KNOWN PENDING — independently confirmed): P1 photo caption
does not describe the photo
- Page: P1. Caption (rendered card + SVG + content12.py:122):
  `映画館の客席。『VIVANT』は、全国443館で公開されました。（1面）`
  ("cinema auditorium seats").
- Photo: `assets/cinema-opera.jpg`, viewed directly — it is the EXTERIOR
  facade of the Opéra cinema in Reims (ornate pink stone facade, arched
  windows, street view). No seats are visible; nothing in the frame is an
  auditorium interior.
- Evidence: freeze diff (edition vs core) shows this is the ONLY
  Japanese-content divergence in the whole edition: added
  `映画館の客席。『` / removed `映画館の外観。『` (added-CJK 客:1, 席:1).
  The core already reads `映画館の外観。` (core-ja content12.py:122;
  core FIX-LOG round 4/5) — this fan-out was built from a pre-fix core
  snapshot, so the caption is stale, not a core bug. Fix is the planned
  core-fix cascade (caption → 映画館の外観) + fresh full round.
- Nothing else in the edition was found wrong. This is my ONLY finding.

## 2. Facts re-checked against fresh sources (all confirmed)

- VIVANT: 443館 (IMAX 65), 初日 118万人/19億円, 3日間 358万人/58億円,
  all-time Japan record (興行通信社; Real Sound / マイナビ / 映画.com /
  natalie, Dec 7). 鬼滅 3-day 55.2億円. Drama S2 finale 21.8% (Video
  Research, Kanto, Nov 8).
- Geminids: peak Dec 14 ~23:00, moon sets ~21:00, 35–40/hr at 21:00,
  ~60/hr 0–2am, dark-sky counts (国立天文台 via Weathernews).
- BOJ: 17–18日会合, 1.25%→1.5%方針 communicated to government,
  1995年以来約31年ぶり, 今年3回目・37年ぶり (共同通信 Dec 6).
  Ueda Nov 30 Nagoya speech confirmed (upside-risk warning; see caveat §7
  on the exact quoted wording).
- M-1: record 12,663 entries; Dec 3 semi; 9 finalists exactly as listed
  (真空ジェシカ, ヤーレンズ, 豪快キャプテン, しんみ, ダンビラムーチョ,
  ミキ, ジョックロック, 空前メテオ, アインシュタイン); final Dec 20
  18:30, 敗者復活戦 15:00, prize ¥10M; しんみ結成約4カ月.
- Kōhaku: Dec 31 19:20–23:45, 紅20組・白組21組 + 特別企画1組 = 42;
  hosts 芦田愛菜/堺雅人/二宮和也/鈴木奈穂子; 7 first-timers as listed;
  B'z 稲葉浩志 solo 「タッチ」.
- Ekiden: Dec 20, 男子第77回/女子第38回, 58 schools each, women 10:20 /
  men 12:30, 21.0975/42.195 km, たけびしスタジアム京都; 佐久長聖
  29年連続, 前回10位, 2年ぶりの王座奪還.
- 流行語大賞: りくりゅう grand prize (Dec 1; Milan-Cortina pair gold,
  first for Japan); top 10 incl. 言語化, 酷暑日, ちいかわ（現象）;
  モナキ in the 30 nominees (Nov 5).
- Chii-kawa: 136 days, 1326万人, 193.6億円, 12th all-time, weekend #4
  (Oricon, Dec 7). 7月24日 + 136日 = Dec 7, consistent.
- Table tennis: ITTF mixed-team WC Nov 29–Dec 6 Chengdu, Japan 1–8,
  2nd straight silver, China 4th straight, Harimoto 11–6 game 3 vs
  王楚欽, Miwa vs 孫穎莎; quote 「一生負けない、絶対負けない！」
  confirmed (THE ANSWER, Dec 6 broadcast).
- J1: Dec 16 19:00 Kashima–Machida, Gamba–Kashiwa (postponed MW16);
  Dec 19 MW20 10 matches incl. Vissel–Yokohama FM, Kawasaki–Kashiwa,
  Nagasaki–Urawa, Kashima–Tokyo V (jleague.jp).
- MASHLE film Mar 19 2027 (Fri), Maeda Mackenyu, Fukuda Yuichi,
  16 extra cast Dec 1; anime S3 Jan 9 2027 (Sat).
- Lawson 詰めすぎ福袋 Dec 1 (Tue) 7:00, ¥2,160 tax-incl, official X
  preview 1M impressions.
- 年末ジャンボ: Nov 24–Dec 25, ¥300, 1等・前後賞 10億円, draw Dec 31,
  4等 100万円 1,380本 = 前年 920本 × 1.5.
- 年末調整 3万〜6万円 (Katayama, Oct 16 Diet committee; 10%→3万,
  20%→6万 — see caveat §7 on the "首相" attribution).
- 年賀状:受付 Dec 20, 元日 deadline Dec 27, ¥85 (2027-use cards).
- 天皇杯 QF Dec 23 (JFA); 全日本フィギュア Dec 24–27; supermoon Dec 24
  (closest full moon of 2026).
- Dates (`TZ='Asia/Tokyo' date -d`): Dec 1 Tue, Dec 3 Thu, Dec 4 Fri,
  Dec 7 Mon, Dec 9 Wed, Dec 12 Sat, Dec 13 Sun, Dec 14 Mon, Dec 16 Wed,
  Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 23 Wed, Dec 24 Thu,
  Dec 25 Fri, Dec 27 Sun, Dec 31 Thu; 2027-01-09 Sat; 2027-03-19 Fri.
  All match the edition's stated weekdays, incl. weekday-cloze keys
  113–120 (14 Mon A, 16 Wed B, 17 Thu A, 18 Fri B, 19 Sat A, 20 Sun B,
  23 Wed A, 24 Thu B).

## 3. Language / keys — all 150 checked

- Printed P8 keys (p8.py extract, 150/150 noted) compared
  programmatically against the .text.md registry answers: **0 mismatches**
  (incl. 翻譯 keys 137–140 in Traditional, key 150 ✓).
- All 150 stems/options read against the articles; keys verified by hand:
  判斷對錯 61 ×, 62 ○, 63 ○, 64 ×; 75 ○, 76 ×, 77 ○, 78 ×; 98 ×
  (hike is policy communicated, not decided); match sets 25–28, 43–46,
  141–144 all consistent; dialogue cloze 145–149 (見/始まり/ありません/
  見上げ/どういたしまして) consistent with the ます-form frame.
- Model text (H 區) counted independently: **166 chars** ✓.
- P8 compare (core vs edition): CLEAN, keydiff=[137, 138, 139, 140] —
  exactly the 4 翻譯 items (Chinese translations, Traditional here).
- Golden phrases (quoted form, ja-core-checks.py): all 8 count 1.
  Kinsoku visual-line-start hits: [].
- The P3 MCQ option `東京會舘` is byte-identical to core-ja
  (core content34.py:72) — core content, not a fan-out change.

## 4. Simplified-leak scan (independent, OpenCC s2t)

Method: every CJK char in the edition SVGs and in .text.md + ABSTRACT.txt
was tested with OpenCC s2t; a char counts as a leak candidate only if
s2t changes it AND it never occurs in the core's Japanese text (so
Japanese kanji like 国/会/対/発 are correctly excluded).
- Result: **0 candidates in the SVGs, 0 in .text.md + ABSTRACT.txt.**
- All 4 round-1 fixes confirmed rendering in Traditional in the SVG text
  (1× each; old Simplified forms 0): bridge gloss `極大 極大`;
  `兩個動作要用「て」形連接。`; `い形容詞要用「て」形連接。`;
  `表示原因時用「ので」連接。`.
- Freeze diff (edition vs core): added Latin strings 0; added CJK 874
  (KIT §8 says 872 — the +2 is exactly 客/席 from the caption in §1;
  every other added char is a Traditional explanation-layer character).
  No unexplained added/removed strings.

## 5. Layout / geometry — all 8 cards viewed

- No overflow, overlap, spill, cut glyphs, widows, or occlusion on any
  page. P1 masthead, VIVANT lead, 數字看本週 box, quiz 7–10, photo +
  caption, Geminids deck — clean apart from §1. P2–P8 clean as read
  (P3 two TO-FILL boxes, P4/P5/P6 one each — all boxed and unfilled;
  P6 chart bars/labels clean, no collision).
- Occlusion audit: selftest OK (6 planted classes fired), audit **0 flags**.
- Boxtitle check: 32 titles, 438 body lines, **0 DEFECT**, 0 OBSERVE.
- Bandscan: P1 top-strip collisions ok ok; P6 chart labels ink end 221 /
  308 < bar 338.
- P8 baselines (measured myself from p8-tesuto.svg `<text y>`, NOT flow
  cursor, NOT bbox bottom): last key #150 baseline **y=2381.3**;
  deepest key baseline **y=2514.9** (key 38 col 1; key 115 ties at the
  same y); both inside the 2560 guide (45.1 px margin). All 150 keys
  present in the answers block, none missing. (Footer baseline 2624 is
  exempt by design.)
- D2 spot check: p1 y=524 `3`|`日` junction cropped at 2× and viewed —
  glyphs clearly separated, no touching/overlap; the 0px reading is a
  full-line-height-band measurement artifact (headline band), not eaten
  spaces. Swallowed spaces: 0 (builder's d2 scan re-confirmed by the crop).
- Print vs web: `pdftotext` plain byte-identical (49,854 B each) and
  layout byte-identical (86,392 B each); web PDF has a real text layer;
  print PDF 990,249 B (<1 MB); both 8 pages.

## 6. Gates re-run (tools/venv/bin/python, read-only on the product)

- run.py totals (scratch copy, `runcopy/`): TOTAL 150 (P1 10 / P2 18 /
  P3 18 / P4 18 / P5 18 / P6 18 / P7 12 / P8 38), levels A2 48 / B1 75 /
  B2 27; types 完成句子 50 / 單選 51 / 詞彙配對 12 / 造句 8 /
  判斷對錯 11 / 完形單選 13 / 翻譯 4 / 寫作 1; model chars 166.
  Scratch rebuild reproduces all 8 shipped SVGs **byte-identical**
  (freeze baseline 8/8).
- p8.py extract: 150/150 noted. p8.py compare: CLEAN,
  keydiff=[137, 138, 139, 140].
- occlusion_audit.py: selftest OK, **0 flags**.
- boxtitle_check.py: **0 DEFECT**.
- freeze.py diff: added Latin 0 (unexpected 0); added CJK 874, all
  adjudicated (see §4; +2 vs KIT is the caption).
- ja-core-checks.py / ja-core-bandscan.py (read-only): PHRASE 1× each,
  kinsoku [], chart rects verified, collisions ok ok.
- Hygiene (joined SVG text): footer
  `Lucerna　日語週報 VOL.8　正文日語　講解繁體中文` 8×; page lines
  `第 {n} 版 / 共 8 版` 1× each; masthead `每週一期` 1×; no
  `2026-w51` / `W51` / `TODO` in rendered text (raw `W51` hits sit
  inside base64 image blobs, not text); TO-FILL 5.
- Abstract: Traditional Chinese, practice framing, single line, no
  news framing, no masthead name in the title line.

## 7. Caveats (not issues — not counted in the verdict)

- Ueda quote: the edition quotes 「依然として警戒を怠れない」 from the
  Nov 30 Nagoya speech. The substance (Nov 30, Nagoya, upside-inflation-
  risk warning) is confirmed, but I could not find that exact string
  verbatim in the published speech text (BOJ原文 phrases the point as
  the upside-risk view becoming "より重要"); it may come from the
  post-speech Q&A. Core content, not a fan-out change; not a defect on
  the evidence available.
- P2 "首相は、そう説明しました" for the 3–6万円 year-end-adjustment
  figure: the figure is confirmed (Katayama, Oct 16 Diet committee); I
  did not find the PM herself stating that figure. Plausible
  simplification in core A2 text; not a defect on the evidence available.
- Excerpt (shared Japanese excerpt in cover.json): no `covers/2026-w51/`
  exists yet, so the shared-excerpt item cannot be verified from this
  edition dir — it belongs to the cover step, not this edition.

## 8. Verdict

The caption in §1 is my ONLY finding. Everything else — facts, all 150
keys, Traditional layer, geometry, gates, hygiene — verified clean from
scratch. The edition goes FINAL after the core-fix cascade (caption →
映画館の外観) + a fresh full round.

**Verdict: NOT FINAL — 1 issues.**
