# Independent proofread — round 6 (fresh, from scratch) — W51 zh-tw-ja build 9

Agent: `proof-zh-tw-ja-b9-r6-dec08` (subagent of the parent orchestrator).
Scope: SOP §8 full proofread, fresh from scratch, on **build 9** (correction
build for the two round-4 issues on build 8). I did not build this edition.
Nothing was committed, pushed, linted, or re-rendered; no other edition or
the core was touched; no Discord. Logs and scripts:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-ja-b9-r6-dec08/`.

## 1. SHA verification (all match the claimed build-9 values)

Measured with `sha256sum` + `stat` in the edition dir, before any other work:

| File | Bytes | SHA-256 | Match |
|---|---|---|---|
| Print PDF `Lucerna-VOL8-zh-tw-ja.pdf` | 14,841,656 | `5432e7ea527720975bc42bcb30966097b911745ad335fcd06fe254e4a1538dd1` | ✓ |
| Web PDF `Lucerna-VOL8-zh-tw-ja-web.pdf` | 2,596,140 | `d16483d5c17cd9d9965100780666b36d51cdafdc65784a968089d89d50e79bb6` | ✓ |
| Text `2026-w51-zh-tw-ja.text.md` | 61,302 | `cf2ab1a11b8ba0c90afcd88d499df47bdb3faf950e90f350f9057c70408acad6` | ✓ |
| `ABSTRACT.txt` | 351 | `3f0a41b7fc59a0070af9c8ed4e002a6c7c7252bce76e931a311d3d676d724267` | ✓ unchanged |

SVG hashes (measured): p1 `8c521acd…`, p2 `0c1ea715…`, p3 `9c738df0…`,
p4 `232cdf57…`, p5 `cc2f4183ec9b95b511e586ec9515e2537b1464f20e931ab083770ab66acac144`,
p6 `1f681cf4…`, p7 `49a60045…`, p8 `d32144c6…` — all 8 identical to KIT §5
build 9. Card sizes also match KIT §5 exactly (p1 871,117; p2 1,524,735;
p3 1,608,383; p4 1,181,970; p5 1,457,163; p6 917,629; p7 1,133,652;
p8 1,657,264).

## 2. Gates (all run by me, real output)

- **run.py** (scratch copy with OUT repointed to the scratch svg dir, so no
  write-through to the edition): RC=0, **TOTAL 150** (A2 44 / B1 74 / B2 32;
  by page 10/18/18/18/18/18/12/38; by type 單選 67 / 完成句子 54 / 配對 16 /
  完形單選 12 / 寫作 1); 0 FLOW OVERFLOW / HEAD TOO WIDE. Log `run-r6.log`.
  The scratch re-run reproduces the shipped build-9 SVGs **byte-identical**
  (all 8 hashes, `svg-hashes-r6.txt`).
- **checks.py** (this edition HAS one — run on the edition SVGs): **PASS**,
  RC=0. All 8 P7 quotes exactly 2×; SIMP_ONLY_HITS []; P4 chart dots
  `[188.0, 483.88, 1075.62, 1371.5]` exact; P6 chart dots
  `[188.0, 385.25, 582.5, 977.0, 1371.5]` exact. Log `checks-r6.log`.
- **p8.py extract**: 150/150. **p8.py compare vs core build 10**
  (`core-zh-tw/svg/p8-test.svg`; core FIX-LOG confirms build 10 is the
  current core, Hi-Life split, p8 compare build 9→10 CLEAN):
  **CLEAN, missing=[], keydiff=[]**. Logs `p8-extract-r6.log`,
  `p8-compare-r6.log`.
- **freeze.py diff build 8 → build 9** (build-8 SVGs taken from
  `scratch-cascade-zh-tw-ja-dec08/freeze-baseline8/svg/`, whose hashes I
  verified match KIT §5 build 8 exactly): RC=0. **Only p5 changed**
  (+30/−10 strings; +72 CJK chars, all the new split wording and reflow
  fragments — 現金/登錄/開卡立即/當場揭曉 etc.); p1–p4/p6–p8 +0/−0.
  Log `freeze-diff-b8-b9.log`, JSON `freeze-diff-b8-b9.json`.
- **freeze.py baseline** (scratch copy): 8/8 OK; core SVGs unchanged by the
  run. Log `freeze-baseline-r6.log`.
- **occlusion_audit.py**: selftest OK (6 planted classes fired), **0 flags**.
  Log `occlusion-r6.log`.
- **boxtitle_check.py**: 24 titles, 1,100 body lines, **0 DEFECT, 0 OBSERVE,
  0 marginal**. Log `boxtitle-r6.log`.
- **spill_sweep.py**: 42 boxes, 157 candidates, **0 SPILL, 157 OBSERVE**
  (same count as build 9). Log `spill-r6.log`.
- Print/web PDFs: both 8 pages, 1462.5×2025 pt; `pdftotext -layout` output
  **byte-identical** (98,120 bytes each). Font minima per page
  [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt; **0 spans
  below 9.75 pt** (measured by `p8_baseline.py`, log `p8-baseline-r6.log`).

## 3. P8 last baseline — measured from PDF span origins

Ran `p8_baseline.py` on the shipped print PDF myself: the last body span is
`い。` at **y = 1917.96 pt** (x 741.75, size 9.75 — final wrap of key 115's
note); footer baseline 1968 pt; **spare 50.04 pt**. Identical to builds 7/8/9
as claimed. (Measured from PDF span origins, never the flow cursor.)

## 4. Round-4 issue 1 — Hi-Life 10-share split: FIXED, verified from source

I re-verified the mechanism from the source myself, not from the brief:
applealmond.com/posts/334947 (2026-12-08) — TWO separate mechanisms:
第一重 登錄序號抽 = 台積電股票 1 張 (2 名) + 現金 10,000 元 (20 名),
registration 2026/12/9–2027/2/17, drawn 2027/2/19 15:00; 第二重 開卡立即抽
= 台積電股票 10 股 (300 名), revealed at card opening, no registration,
「與登錄序號抽出的整張台積電股票是不同獎項」. WalkerLand corroborates
(100元發財卡 12/9, 開卡即抽300名10股; 249元福袋 12/1, 10萬袋).
The edition now matches this in all three places:

- `content56.py:32` para: 「登錄序號抽台積電股票1張（2名，約231萬元）及現金1萬元（20名），2027年2月19日開獎；開卡立即抽台積電股票10股（300名），當場揭曉。」 — verified **byte-identical to core build 10**
  (`core-zh-tw/content56.py:32`).
- `content56.py:34` Japanese gloss: 「シリアル番号を登録すると台積電株1株（2名）と現金1万元（20名）が当たる。抽選は2027年2月19日。カードを開くとすぐに台積電株10株（300名）が当たる。」
- `content56.py:121–129` fiche (box 570): all 6 lines — 開賣：12月1日 / 限量：10萬袋 / 頭獎：台積電股票1張，2名 / **現金獎：1萬元，20名** / 二獎：台積電10股，300名，開卡立即抽 / 登錄抽開獎：2027年2月19日 — verified identical to the core fiche block. Grey line unchanged (names only the 登錄抽 top prize + Feb 19 draw, no error; core build 10 likewise).

Joined-text counts in the build-9 `.text.md`: 現金1萬元 ×1, 現金1万元 ×1,
登錄抽開獎：2027年2月19日 ×1, 開卡立即抽…當場揭曉 ×1,
カードを開くとすぐに…10株（300名）が当たる ×1; old error strings 0×
(登錄序號可以抽, 及10股（300名）, と10株（300名）が当たる).
Whole-edition grep for the mechanism in all `content*.py`: no other stale
wording — the only other carriers are ex. 70 option A (10股台積電, valid
distractor, kept), the P7 quote (title only, no mechanism claim), and the P8
福袋 keys (no mechanism claim). `12月9日開賣` 0×; `登錄序號可以抽` 0×.

Unchanged items re-verified: para `:33` (序號登錄12月9日到2027年2月17日,
2027年2月19日開獎) — matches the source registration window and draw date
exactly; **ex. 70 key C (1張)** — 10股 is a real prize but not the top prize,
so option A stays a valid distractor; **ex. 76 key 2月19日** — the
registration draw really is Feb 19. Both confirmed in the P8 key list
(70. C, 76. 2月19日) and by p8 compare CLEAN.

The 「約231萬元」 figure: TSMC 2330 closed 2310 on 2026-12-02 and 2315 on
2026-12-03 (TWSE), so 1張 (1,000股) ≈ 231萬元 at announcement time — correct.

## 5. Round-4 issue 2 — KIT §5 MCQ key balance: FIXED, recounted

Recounted from the `ex()` call sites myself (regex over all `content*.py`,
types 單選 + 完形單選 only): content12 A4/B5/C3, content34 A5/B6/C5,
content56 A6/B5/C7, content7 A2/B2/C2, content8 A10/B7/C10 —
**total A 27 / B 25 / C 27 (79 MCQs)**. KIT §5 now reads A 27 / B 25 / C 27
— matches my recount exactly. The stale A 27 / B 27 / C 25 is gone.

## 6. Facts fresh-checked (against sources, not the builder's citations)

- (a) 10-share split — verified above (applealmond + WalkerLand).
- (b) 冬至 Dec 22, 2026 for Taiwan — verified: CWA monthly astronomy page
  (2026年臺灣時間12月22日4時50分為「冬至」); multiple sources give
  2026-12-22T04:50:00+08:00 (20:50 UTC Dec 21). Edition prints 冬至12月22日
  ×1; `12月21日` 0× in all sources.
- (c) Hi-Life 249元福袋 on sale Dec 1 — verified: applealmond price table
  (羊年福袋 249元, 12/1, 10萬袋). Edition: `12月1日開賣` ×1.
- (d) Spoonbill 四分之一 — verified: HKBWS 2026 census (released Mar 20,
  2026): global 7,746, Taiwan 4,719, Tainan 2,034 → 2,034/7,746 = 26.3% ≈
  四分之一. Edition: 四分之一 ×5 content; 三分之一 ×2, both distractor
  option B (content56.py:191, content8.py:50); `3分の1` 0×; `4分の1` ×4.
- (e) 平安夜滿月 Dec 24 — verified: Taipei Astronomical Museum via
  travel.taipei (「24日（四）平安夜則有自2018年以來的最大滿月」「月球於9時28分達「望」」); CWA likewise (12月24日09時28分為望, 年度最大滿月).
  Edition prints 平安夜8年最大滿月12月24日 ×1.
- Weekday/date pairs checked with `date -d` (Asia/Taipei): 12/14 一, 12/15 二,
  12/16 三, 12/18 五, 12/19 六, 12/20 日, 12/30 三, 12/31 四, 12/12 六
  (Monet展), 2027/2/19 五 — all match the edition.
- Arithmetic re-verified: 32−17=15, 40+5=45, 500−400=100,
  249+249=498, 10×5=50, 16−15=1, 20−14=6, 12/16→12/20=4 days,
  9,000+19,000=28,000 ≈ 2.8萬. All correct.
- Model essay (ex. 150): 140 chars, within the 120–180 requirement
  (counted from the source; run.py log also prints "MODEL chars: 140").
- Earlier fixes re-verified intact: D2 legend gap (see §7); P2 widow gone
  (50嵐 para ends 「都已經漲過了。」 in col 1, viewed on card); P3 widow
  gone (concerts para ends 「年底最密集的一週。」 in col 1, viewed on
  card); Monet caption correct (Art Institute of Chicago, not Fubon);
  Bocchi 11月13日 / DoReMi 12月4日 / Leslie 展到2027年1月4日 all correct;
  TO-FILL ×1 (P2 weather box only).

## 7. D2 scan — 11 flags, all adjudicated artifacts (incl. the new P5 one)

Ran the round-4 D2 script (`d2_scan_r4.py`, same md5 as the build-9 run)
myself: 586 intended-space pairs, **11 flags** — byte-identical to round 4's
list (p1 y1841, p7 y1848.5 ×2 / 1976.5 / 2104.5 ×2 / 2232.5, p8 y780.0 /
1019.5 / 1985.5 / 2371.5), which round 4 adjudicated with crops as
measurement artifacts (space-only elements ~3 px wide; ink tails falling
into the next element's search window). I adopt that adjudication — the
flags are the same pages, y-values and texts, and the underlying text is
unchanged since round 4.

The build-9 run reported a 12th flag, P5 y=1903.5 `A. ` + `啟德雙子匯`
NOINK. It did **not** reproduce in my identical-script run on the identical
cards (same md5 script, p5 SVG hash unchanged, card byte size unchanged).
I re-measured it directly on the shipped card myself, band y 1883–1910:
`A.` ink ends x=593, `啟` ink starts x=601 — **7 px real gap at thresholds
150/180/200** (crop `crop-p5-d2-1903-r6.png`); and I viewed the crop: the
gap is clearly visible. It is a scan-fragile measurement artifact, not a
defect. The P8 legend re-measured identically: ✓ ink ends x=1716, `=` ink
starts x=1731 — ~15 px gap at thr 150, 14 px at 180/200.

## 8. Full text read (SOP §8 rule 1–2)

Read the entire build-9 text export (9,468 lines) P1–P8 in full, not a diff
sample. All 150 keys re-derived against their stems and articles — every
key matches (spot list: 1. B, 2. C, 3. A, 4. B, 23. B, 24. A, 32. A, 33. B,
34. C, 41. B, 42. A, 47. C, 48. A, 49. B, 50. C, 51. B, 52. A, 59. C, 60. B,
65. A, 66. B, 67. C, 68. B, 69. A, 70. C, 71. 周杰倫, 76. 2月19日, 77. B,
78. C, 83. A, 84. B, 85. C, 86. A, 87. B, 88. C, 89. A, 90. C, 91. C, 92. A,
96. 8, 97. 四分之一, 99. 18, 100. 20, 102. A, 104. C, 106. B, 108. A,
109. C, 111. B, 112. 金標籤, 113. A, 114. A, 115. B, 116. A, 117. A,
118. B, 119. A, 120. A, 121. B, 122. C, 123. C, 124. A, 125. C, 126. C,
127. C, 128. C, 129. 150, 130. 法厄同, 131. 15, 132. 16, 133. 四, 134. 20,
139. C, 140. C, 141. C, 142. A, 143. C, 144. B, 145. A, 146. B, 147. B,
148. A, 149. B, 150. ✓). Numbering continuous 1–150; no internal labels in
reader text; F-MAIL is the editor's example + deferral disclosure (no
fabricated reader letter); all 8 P7 quotes verbatim from this issue's
articles with correct page refs (1/3/4/2/3/3/5/6).

Diff of the `.text.md` vs build 8 (`diff-textmd-8-9-r6.txt`) shows ONLY the
intended P5 changes (para reflow, gloss reflow, fiche +現金獎行 / 二獎後綴 /
登錄抽開獎改名). No other text changed.

Notes on settled items (not defects, not re-litigated): (i) the `.text.md`
export header (week slug, "production source manuscript (build-dir
sources)", build source file names, "from the exercise registry",
"## Page P1" headings) is the shared `export_text.py` template,
byte-identical in every sibling and already in all published editions — a
systemic template observation, not a defect for this edition; (ii) ex. 71
key 周杰倫 — adjudicated in round 3 (KIT §7), not a defect.

## 9. Visual card check — all 8 viewed by me

- **P1**: clean. Masthead, dates, headlines, exercises 1–10; no overflow.
- **P2**: clean. Widow gone (50嵐 para ends in col 1); TO-FILL weather box
  fits; no overflow/overlap.
- **P3**: clean. New Monet caption present and correct; concerts para ends
  in col 1 (widow gone); no overflow/overlap.
- **P4**: clean. Timeline chart dots Dec 16/17/19/20; no overflow/overlap.
- **P5**: the split renders correctly in all three places — para
  「登錄序號抽台積電股票1張（2名，約231萬元）及現金1萬元（20名），2027年2月19日開獎；開卡立即抽台積電股票10股（300名），當場揭曉。」,
  Japanese gloss with 現金1万元 + カードを開くとすぐに10株, fiche all 6
  lines incl. 「現金獎：1萬元，20名」「二獎：台積電10股，300名，開卡立即抽」「登錄抽開獎：2027年2月19日」; enlarged fiche box fits with clear space
  below; ex. 67 `A. 啟德雙子匯` gap visible; exercises 65–82 all present.
  No overflow/overlap.
- **P6**: clean. Para/gloss/fiche read 四分之一 / 約4分の1; ex. 90 keeps
  B. 三分之一 as a distractor; timeline chart intact (dots 12/14, 12/15,
  12/16, 12/18, 12/20).
- **P7**: clean. 下期預告 reads 「冬至12月22日、平安夜8年最大滿月12月24日」;
  error clinic, sentence frame, readers' corner + deferral disclosure all
  present; 8 quotes correct.
- **P8**: clean. Legend gap clear; keys `70. C` / `76. 2月19日` /
  `90. C` / `128. C` / `97. 四分之一` read correctly; keys end well above
  the footer (measured 1917.96 pt, 50.04 pt spare).

## 10. KIT §5 cross-check

KIT §5 build-9 figures match my independent measurements exactly: SHAs and
sizes (§1), SVG hashes (§1), card sizes (§1), MCQ balance A 27 / B 25 / C 27
(§5), P8 baseline 1917.96 pt / footer 1968 pt (§3), font minima (§2),
chart dots (§2), freeze/occlusion/boxtitle/spill counts (§2). No KIT
discrepancy found.

**Verdict: FINAL — 0 issues.**
