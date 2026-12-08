# Independent proofread — round 2 (W51 zh-tw-ko, VOL.8, build 6)

Date: 2026-12-08. Proofreader: independent round-2 (fresh agent, from scratch).
Scope: SOP §8 full proofread of build 6 (cascade fix). Build under test:
print `Lucerna-VOL8-zh-tw-ko.pdf` 13,537,386 B, web
`Lucerna-VOL8-zh-tw-ko-web.pdf` 2,397,619 B, text export 61,943 B,
ABSTRACT.txt 303 B. No commit, no push, no git touched, no other edition
touched. All gate runs were done in the scratch copy at
`hidden_files/w51/scratch-proof-zh-tw-ko-r2-dec08/` (build-copy); the
edition dir itself was only read, except for this report file.

NOTE: an earlier `proofread-round2-independent.md` existed in this
directory (round 2 of build 4, 2026-12-07, 1 issue — the Monet caption,
since fixed in build 6). This file replaces it: same filename, build 6
round 2.

## Verified SHAs (measured on disk)

- print: `a39f31be59ad9bec465490bbc14706d9d95f3d55b022273d3c52762e2e826057` ✓
- web: `11d5818335b20290186990ddf40049eedaddc2eda69e843278a85821db64ef74` ✓
- text.md: `a96d3cd187388994eb91d29369209949b64775ef0e01c47f9bdb1ad5614308d6` ✓
- ABSTRACT.txt: `963c73927dbd9820c4fc221eda273264ecb8bbaa9baca527091802dec7b17c08` ✓
- SVG hashes, all 8, match KIT §5 build 6 exactly (p1 `daa737b1…`,
  p2 `6e1f34d2…`, p3 `8e09223b…`, p4 `13a79f95…`, p5 `f12d37aa…`,
  p6 `95d2a4ac…`, p7 `fa6611d7…`, p8 `6ae8a1f4…`); re-verified after
  the scratch-copy run.py — unchanged.

## 1. P5 cascade dates — VERIFIED

- Chinese paras: Bocchi 《孤獨搖滾！》動畫展 **11月13日**起
  (`content56.py:28`), Leslie 張國榮紀念展展到 **2027年1月4日**
  (`content56.py:29`), Hi-Life 萊爾富福袋 **12月9日**開賣
  (`content56.py:32`). All three byte-identical to core build 7.
- Sidebars: 孤獨搖滾 11月13日 (`content56.py:114`), 開賣 12月9日
  (`content56.py:123`). ✓
- Korean glosses: 봇치 더 록! 11월 13일 (`content56.py:30`), 럭키백
  12월 9일 판매 시작 (`content56.py:34`). ✓
- No stale strings remain anywhere in the printed text: `12月4日`
  for Bocchi ×0, `12月1日開賣` ×0, `展到12月13日` ×0 (print-text
  grep). New dates present: 11月13日 ×2, 12月9日開賣 ×1,
  2027年1月4日 ×3.
- Leslie: exactly ONE mention in the whole edition
  (`content56.py:29`, Chinese para) — zero Korean mentions
  (grep 장궈룽/장국영/풍화/Leslie/레슬리: no hits besides that line). ✓
- Other Dec 1 / Dec 13 strings are genuinely different facts:
  health-coin 12月1日起兌換 (`content12.py:128,176`, P2) and WTT
  final 12월 9일부터 13일까지 (`content34.py:161,199,212`, P4/P8).
  Both verified against live sources (see §8). Left untouched, correctly.
- DoReMi 12月4日 kept in the same Korean gloss (`content56.py:30`)
  — correct, it is the DoReMi start at the same venue.

## 2. Monet caption — VERIFIED

- Caption (`content34.py:96-97`) byte-identical to core build 7:
  「莫內《睡蓮》，1906年，美國芝加哥藝術學院藏。圖中這幅並非富邦
  美術館展出的版本。」/ "Claude Monet, Water Lilies (1906), Art
  Institute of Chicago — Public domain (Wikimedia Commons)". Old
  false claim 「真跡正在富邦美術館展出」 ×0 in print text.
- Signature checked on `assets/monet.jpg` itself: bottom-right
  signature reads "Claude Monet 1906". The pictured work IS the AIC
  1906 canvas.
- The Fubon-exhibited Monet is a different painting: the Toledo
  loan's Water Lilies is dated c. 1922 (anthology-art.org,
  Fubon/Toledo II exhibition page). A "Toledo c. 1922" reading of the
  pictured work is therefore rejected — the caption's 1906 stands.
- Exhibition facts around it check out: Fubon Dec 12, 2026 –
  2027-04-13, 57 works, 53 artists, presale NT$400 / full NT$500
  (travel.taipei official listing).

## 3. D2 patch + P8 key 52 — VERIFIED

- D2 fix present in this edition's `svglib.py` at line 449
  ("D2 fix (2026-12-07, ported from core-ko svglib.py)").
- Re-measured char-level with PyMuPDF in BOTH PDFs (identical):
  key 52 line baseline y=1306.9 pt; last T ink ends 463.2 pt, space
  glyph present 463.2→465.6 pt, 홍 starts 465.6 pt — **gap 2.37 pt**.
  `pdftotext -layout`: `WTT 홍콩` ×2, `WTT홍콩` ×0.
- D2 junction scan of the full print text: exactly the 10 legitimate
  Latin+Hangul abutments (IMAX관 ×6, IMAX가 ×1, MIRROR는 ×1,
  MrBeast가 ×1, F란 ×1); T홍 gone.

## 4. Cards — all 8 viewed

p1-front, p2-life, p3-culture, p4-sport, p5-youth, p6-deep, p7-lang,
p8-test: all in frame, no overflow, no overlap, no footer contact.
P5 shows the three corrected dates in paras, sidebars and Korean
glosses. P3 shows the corrected Monet caption under the image. P8
key 52 reads `WTT 홍콩` with a normal space.

## 5. Gates — all re-run by me (scratch copy for run.py)

- `run.py` (scratch copy only): RC=0, **TOTAL 150** (A2 44 / B1 74 /
  B2 32; by page P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12,
  P8 38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 /
  寫作 1); **0 FLOW OVERFLOW / HEAD TOO WIDE**; MODEL chars 140;
  P8-keys flow ends col 3/3 y=2301 (bottom 2560). SVG hashes in the
  copy identical before/after the run.
- `checks.py`: **PASS** (RC=0) — all 8 P7 quotes exactly 2× (joined
  SVG text; the raw `pdftotext -layout` count of 1 for the Dune quote
  is a line-wrap artefact — the quote spans two `<text>` elements in
  p3, verified by joining), SIMP_ONLY_HITS [], chart dots exact
  (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5,
  977.0, 1371.5]`).
  - NOTE on the "checks.py" claim: there is **no `checks.py` in
    `tools/`** (verified: `tools/` holds `boxtitle_check.py`,
    `cover_check.py`, `head_check.py`, `keycheck_ed.py`,
    `style_check.py` — no `checks.py`). The PASS above is from the
    **edition-local** `checks.py` in the edition dir, run by me.
    `tools/gates-zh-tw.py` is a W47-specific re-fanout script, not
    applicable here.
- `freeze.py baseline`: RC=0, **8/8** byte-identical; core SVGs
  unchanged by the run.
- `freeze.py diff --strict-cjk` vs core-zh-tw: rc=1 (expected for a
  Korean-layer edition), adjudicated **PASS** — 5,039 added CJK,
  408 distinct, **0 non-Hangul** (all Hangul syllables; top 이 217,
  다 185, 일 182); 54 added Latin strings, all fragments inside
  Korean notes (LINE, NT$, TSMC, MIRROR, TPBL, HBL, INFINITY
  VISION, VOL.9, P8 key-note prefixes). Counts identical to KIT.
- `p8.py extract --total 150`: **150/150**. `p8.py compare` vs
  core: **CLEAN**, missing=[], keydiff=[].
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  **0 flags**.
- `boxtitle_check.py`: 57 titles, 1587 body lines, **0 DEFECT,
  0 OBSERVE, 0 marginal**.
- `spill_sweep.py`: 42 boxes, 214 candidates, **0 SPILL**,
  214 OBSERVE (adjudicated non-spill).
- Print vs web: `pdftotext -layout` **byte-identical** (98,932 bytes
  each). Raw extraction differs by exactly 1 blank line (sorted
  multiset otherwise identical — the standing CairoSVG-vs-reportlab
  ordering artefact). Font minima (PyMuPDF, both PDFs): per-page
  [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt;
  0 spans below 9.75 pt — identical to KIT and to the core.
- Text export re-run from SVG in the scratch copy reproduces the
  shipped `.text.md` byte-identically (SHA `a96d3cd1…`).

## 6. D2 junction scan

Done (§3): only the 10 legitimate abutments; no collapsed space.

## 7. P8 last baseline — MEASURED from PDF span origins

The KIT/FIX-LOG line "min 106.5 pt, max 1968.0 pt" is the page-wide
span min/max (masthead "Lucerna" baseline 106.5 pt; footer text
baseline 1968.0 pt) — it does not state the last key's baseline.
Measured by me from PDF span origins (print PDF; web identical):

- Key 150's own note baseline: y=**1713.8 pt**.
- Lowest key-content baseline on P8: y=**1917.5 pt** (key 117's note,
  3rd column, 9.75 pt).
- Footer rule line: y=**1947.0 pt**. Footer text baseline:
  y=**1968.0 pt**.
- Gap: lowest key baseline → footer rule = **29.5 pt**; → footer
  text baseline = **50.5 pt**. Key glyph descenders end ~1920 pt,
  still ~27 pt clear of the footer rule. **No footer intrusion.**

## 8. Facts fresh-checked against 2026-12-08 sources

All weekdays below also verified with `date -d` (Asia/Taipei).

- Bocchi the Rock! exhibition: Nov 13–Dec 13, 2026, SOGO Kai Tak,
  The Twins (Klook; thebeat.asia; GNN). ✓
- Leslie Cheung 「風華70・設計共鳴」: extended to **2027-01-04**
  (HKDI official news; iplayhk). ✓
- Hi-Life 2027 lucky bag: on sale **Dec 9**, NT$249, 100,000 bags,
  top prize 1 TSMC share (2 winners, ~NT$2.31M at Dec 3 close
  NT$2,315), 10 shares (300 winners), serial registration to
  2027-02-17, draw 2027-02-19 (WalkerLand; Gooo News). ✓
- Monet/Fubon: Dec 12, 2026–2027-04-13, 57 works, 53 artists,
  NT$400/500 (travel.taipei; 工商時報; La Vie). ✓
- WTT Finals Hong Kong: Dec 9–13, Kai Tak Arena, finals Dec 13
  (Wikipedia; Kai Tak Sports Park; news.gov.hk). ✓
- Geminids: peak Dec 14 (Mon) ~22:00, ZHR ~150, crescent moon sets
  ~21:30, radiant near zenith ~02:00 Dec 15, parent 3200 Phaethon,
  ~35 km/s, fireballs (Taipei Astronomical Museum official). ✓
- Taipei Marathon: Sun Dec 20, 06:30, City Hall Plaza, full 9,000 /
  half 19,000, ~28,000, World Athletics Gold Label, bib pickup
  Dec 17–19 Expo Dome (taiwanwhatson, citing official regulations).
  Half finish Nanjing East Road. ✓
- Dune 3 Taiwan Dec 15 / Avengers: Doomsday Taiwan Dec 16, both US
  Dec 18; Villeneuve "deeply disappointed"; Dune IMAX-exclusive in
  the US, Avengers "INFINITY VISION" (zh.wikipedia; Variety via
  BunCho; quarelia). ✓
- Dec 24 full moon: biggest since 2018 ("8年最大" ✓), full at
  09:28 Taiwan time Dec 24 (travel.taipei / Taipei Astronomical
  Museum; CWA). ✓
- 50嵐: north region Dec 30, mostly +NT$5, current prices pure tea
  35 / pearl black tea 40 / boba milk tea 50 (工商時報; BusinessNext).
  ✓
- LINE: FB-only accounts must bind a phone by Dec 31 23:59 Taiwan
  time or deletion; stickers/tokens/chat unrecoverable; bind in-app
  only; one phone per account (LINE Taiwan official via ManagerToday).
  ✓
- 健康幣: redemption from Dec 1 10:00, 1,000-coin threshold
  (ManagerToday; healthgo.hpa.gov.tw FAQ). ✓
- HK concerts: Andy Lau 20 shows Dec 18–Jan 10, exact blocks
  18–21 / 23–26 / 28–31 / Jan 2–5 / 7–10, Hong Kong Coliseum
  (zh.wikipedia; youth.gov.hk); MIRROR 14 shows Dec 11–26
  AsiaWorld-Expo (UHK); 張杰 Dec 20 Kai Tak (DCFever listing). ✓
- Weekdays: Dec 12 Sat, Dec 14 Mon, Dec 15 Tue, Dec 16 Wed,
  Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 30 Wed,
  Dec 31 Thu, Jan 4 2027 Mon, Feb 19 2027 Fri — all as printed. ✓
- Arithmetic re-checked: 249+249=498, 10×5=50, 500−400=100,
  32−17=15, 40+5=45, 9,000+19,000=28,000; Dec 15→16 = 1 day,
  Dec 14→20 = 6 days, Dec 16→20 = 4 days; Andy Lau 4+4+4+4+4=20
  shows; model essay exactly 140 chars (within 120–180). ✓
- P2 weather box TO-FILL (待補) present as specified; nothing else
  in the issue is TO-FILL. ✓
- P7 quotes: all 8 verbatim from this issue's articles (2× each in
  SVG text). P7 readers' corner is labelled 編輯範例 with the
  deferral disclosure; Korean note present. ✓

## 9. Issues

### Issue 1 — P7 VOL.9 preview: 冬至 date wrong for Taiwan (1 issue)

- Evidence: `content7.py:141` (printed P7 下期預告):
  「下週：冬至**12月21日**、平安夜8年最大滿月12月24日、HBL複賽後續，
  還有你們的來信和第8版最佳作文。下週見！」
  The same string is in the core (`core-zh-tw/content7.py:141`,
  byte-identical) — the error is inherited from the core, but it is
  printed in THIS edition.
- Fact: the December solstice instant is 2026-12-21 20:50 UTC =
  **2026-12-22 04:50 Taiwan time**. Central Weather Administration
  (cwa.gov.tw, the edition's own weather authority):
  「2026年臺灣時間12月22日4時50分為「冬至」」. Taipei Astronomical
  Museum 2026 almanac: 冬至 Dec 22 04:50. Hong Kong Observatory
  likewise Dec 22. The core's source (news.immigration.gov.tw,
  "12月21日為冬至") used the UTC/Americas date.
- For this edition's Taiwan/Hong Kong readership, the correct
  preview date is **冬至12月22日** (Tuesday; no weekday is stated
  in the preview, so only the date changes). Fix is one character
  (21→22) in `content7.py:141` — but per SOP §8 it must go through
  the fix loop (core needs the same correction; this edition must be
  re-rendered and re-proofread from scratch).

## 10. Checks-tool inventory (as run by me)

- `tools/` contains **no `checks.py`** (verified by listing).
  The "checks.py PASS" lines in KIT/FIX-LOG refer to the
  **edition-local** `checks.py` (edition dir), which I ran: PASS,
  RC=0, log in scratch dir (`checks-r2.log`).
- Tools actually run by me, each with its result: `run.py` (scratch
  copy) TOTAL 150 RC=0; edition `checks.py` PASS RC=0;
  `tools/freeze.py baseline` 8/8 RC=0; `tools/freeze.py diff
  --strict-cjk` rc=1 adjudicated PASS; `tools/p8.py extract` 150/150
  RC=0; `tools/p8.py compare` CLEAN RC=0; `tools/occlusion_audit.py`
  0 flags RC=0; `tools/boxtitle_check.py` 0 DEFECT RC=0;
  `tools/spill_sweep.py` 0 SPILL RC=0; PyMuPDF span/char measurement
  (key 52 gap, P8 last baseline, font minima); `pdftotext -layout`
  print/web byte-identical; `export_zhtw_textmd.py` reproduces
  `.text.md` byte-identically. No `tools/checks.py` was run because
  none exists.

## Scratch logs

`hidden_files/w51/scratch-proof-zh-tw-ko-r2-dec08/`: `print.txt`,
`web.txt`, `print-raw.txt`, `web-raw.txt`, `page-00`…`page-07`,
`p8-measure.log`, `p8-lastkey.log`, `run-r2.log`,
`svg-hashes-before-run.txt`, `svg-hashes-after-run.txt`,
`checks-r2.log`, `p8-extract-r2.log`, `p8-compare-r2.log`,
`occlusion-r2.log`, `boxtitle-r2.log`, `spill-r2.log`,
`freeze-baseline-r2.log`, `freeze-diff-r2.log`,
`freeze-diff-r2.json`, `freeze-baseline-r2/`, `build-copy/`,
`textmd-r2.md`, `export-r2.log`.

**Verdict: NOT FINAL — 1 issue.**
