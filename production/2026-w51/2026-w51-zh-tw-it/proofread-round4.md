# Proofread round 4 — self — 2026-w51-zh-tw-it (build 8)

- Proofreader: fix agent (self round after the D2 patch port + 冬至 fix).
- Date: 2026-12-08. Build: 8 (D2 trailing-space patch in `svglib.py` +
  `content7.py:141` 冬至12月21日 → 冬至12月22日; rendered 2026-12-08
  09:49–09:54 UTC).
- Method: SOP §8 full proofread from scratch — read all 8 pages end-to-end
  from the build-8 print-PDF text layer (verified byte-identical to the web
  PDF layer) and the `.text.md` export; re-verified all 150 keys vs stems,
  all weekdays/dates vs the calendar (`date -d`, Asia/Taipei), all
  arithmetic; re-ran every gate; D2 junction scan (adapted `d2-scan2`) +
  hand-check of all remaining letter-junctions; P8 last baseline measured
  from the PDF; 冬至 date fresh-checked against 2026-12-08 sources. Scratch
  logs: `hidden_files/w51/scratch-fix-zh-tw-it-d2-dec08/`.

## 1. SHA verification (build 8, measured from disk)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-zh-tw-it.pdf` (print) | 12,095,739 | `00e3682c4e8ae3233421e391e9882782fb1d4c72b789d6134db7813029983ea6` |
| `Lucerna-VOL8-zh-tw-it-web.pdf` (web) | 2,202,335 | `840525db1f4e717c89400cda32994c8ef702cb42f659da9ee3589c828c48071a` |
| `2026-w51-zh-tw-it.text.md` | 55,543 | `d6a163c7d8622aff732ed8b8028f3253a93c832a8af9a1a8b40619aec99c91e6` |
| `ABSTRACT.txt` | 342 | `052d3699844296b4c2891dd284c2ca5f38ac52c4db269d6feb7dd1ce2e125638` (unchanged) |

- SVG hashes (build 8, full — recorded in `FIX-LOG.md` and `WEEKLY-KIT.md`
  Gates § build 8): p1 `9a4e9693…`, p2 `4186470e…`, p3 `38cb2730…`,
  p4 `d729ad33…`, p5 `b0359270…`, p6 `00b633d5…`, p7 `83b5512d…`,
  p8 `5afbfd87…`. All 8 changed vs build 7 (D2 shifts every trailing-space
  run; p7 also carries the 冬至 fix). NOTE on the brief's "KIT §5": neither
  the core KIT nor this edition's KIT has a §5 listing SVG hashes — the
  hashes live in the KIT Gates section (build-8 paragraph, truncated) and
  in full in `FIX-LOG.md` / `scratch-fix-zh-tw-it-d2-dec08/build8-hashes.txt`.
  This is the same documentation ambiguity round 3 noted, not an edition
  defect.
- ABSTRACT.txt: Italian, one line, 0 ASCII double quotes. `.text.md` H1
  "VOL.8 · Traditional Chinese text · Italian explanations", 8 pages.

## 2. Fix verification (the reasons for build 8) — all PASS

### D2 eaten spaces — the 5 round-3 issues, all fixed
Measured with fitz char bboxes on the build-8 print PDF (same method as
round 3; controls measured the same way):

| # | Junction | Build 7 gap | Build 8 gap | Control (build 8) |
|---|---|---|---|---|
| 1 | P5 gloss `La Fiera 工展會` | 0.23 pt | **3.39 pt** (18 pt gloss) | — |
| 2 | P8 k56 `i 領航猿` | 1.36 pt | **2.34 pt** | k106 2.36 pt |
| 3 | P8 k112 `marchio 金標籤` | 0.76 pt | **2.41 pt** | k106 2.36 pt |
| 4 | P8 k114 `La busta 萊爾富` | 1.36 pt | **2.41 pt** | k106 2.36 pt |
| 5 | P8 k148 `I 健康幣` | 1.39 pt | **2.37 pt** | k15 2.36 pt |

- The 13 pt nominal space advance is 2.38 pt (PIL Newsreader 13 pt); the
  fixed P8 junctions read 2.34–2.41 pt, i.e. in the round-3 control range
  2.32–2.40 pt (k112/k114 at 2.41 pt are 0.01 pt above the range's top —
  measurement noise, identical to the controls at 2.36 pt).
- Visual: 2× crops of all 5 junctions (`crop8-*.png`) show a clearly
  visible space, indistinguishable from the k106/k15 controls.
- Raw text extraction (fitz `get_text`): glued forms 0× everywhere —
  `i領航猿` 0, `La busta萊爾富` 0, `I健康幣` 0, `marchio金標籤` 0,
  `La Fiera工展會` 0; spaced forms present (`i 領航猿` 2×,
  `La busta 萊爾富` 1×, `I 健康幣` 5×, `marchio 金標籤` 1×,
  `La Fiera 工展會` 1×).
- The patch also fixed 6 further same-class junctions (spaces now extract):
  P1 note `dicembre, 《復仇者聯盟`, P3 note `dic). 張杰`, P5 note
  `Taiwan. 周杰倫`, P8 k8/k31 `vanno a 《沙丘》`, P8 k127
  `principale 「童話奇想曲」`. No source text changed for any of them.

### 冬至 fix — P7 preview, fixed
- `content7.py:141`: 冬至12月21日 → 冬至12月22日. Verified in the render:
  冬至12月22日 1× in each PDF text layer; 冬至12月21日 0× everywhere
  (both PDFs, `.text.md`, all 8 SVGs). 平安夜8年最大滿月12月24日 1×,
  unchanged. P7 preview crop (`crop8-p7-preview.png`) shows the line fits
  on one line, no overflow.
- Fact check (fresh, 2026-12-08 web search): December solstice 2026 is
  Tue 22 Dec 04:50 Taiwan time (20:50 UTC Dec 21) — CWA calendar data,
  Taipei Astronomical Museum 2026 almanac (multiple sources agree).
  Dec 22, 2026 is a Tuesday (`date -d`, Asia/Taipei); no weekday is stated
  in the preview string, so only the date changes.

## 3. Page-by-page read (all 8 pages, build-8 text layer)

- P1: Geminidi peak Dec 14 (Mon) 22:00, 150/hr, moonset 21:33, max ~02:00
  Dec 15; Dune Dec 15 (Tue), Avengers Dec 16 (Wed), North America Dec 18;
  ex. 1–10 keys verified.
- P2: warm winter 31–32 °C, cold-air-mass threshold Taipei min <14 °C,
  30-year average first wave Dec 8, no wave as of Dec 7; LINE deadline
  Dec 31 (Thu) 23:59; 健康幣 from Dec 1, 1,000 coins, 96萬/29.9萬;
  50嵐 north Dec 30 (Wed) +5元, 珍珠紅茶 40→45; ex. 11–28 verified
  (23 → 15 °C, 24 → 45元). Weather box TO-FILL still open (CWA ~Dec 13),
  exactly 1 TO-FILL in the edition — pre-existing, out of scope for this
  fix (fill-number round owns it).
- P3: Monet exhibition Dec 12 (Sat)–Apr 13, 2027, 57 works / 53 artists,
  400/500元, 文化幣; 劉德華 20 shows Dec 18 (Fri) + date blocks
  18–21/23–26/28–31, Jan 2–5/7–10 (= 20 ✓); MIRROR 14, 張杰 Dec 20,
  陳奕迅 26 from Dec 12; Taichung Dec 14 (Mon)–Jan 3, 2027, 17 m tree;
  German market Taoyuan Dec 18–20, 中正路1188號, 73 booths / 15 local,
  11:00–20:00 Fri/Sat, Sun to 19:00, free entry; ex. 29–46 verified
  (41 → 1 day, 42 → 100元).
- P4: marathon Dec 20 (Sun) 06:30, 9,000 + 19,000 ≈ 28,000, Gold Label;
  breakfast run Dec 19; 勇士 16/19/20, TPBL 17/19/20, 4–0 first; HBL men
  Dec 14–20 Hsinchu, women Dec 19–27; WTT Dec 9–13 Kai Tak, final Dec 13;
  timeline chart "cinque giorni, sei partite" (6 matches ✓);
  ex. 47–64 verified (59 → 3 events on Dec 19, 60 → 4 days).
- P5: Wrapped Dec 2–3, 周杰倫/MrBeast; blueberry post 60,000+ likes,
  7 substitutes; all fixed dates verified (Bocchi Nov 13, DoReMi Dec 4,
  Leslie to Jan 4 2027, Hi-Life Dec 9, 工展會 Dec 12–Jan 4); ex. 65–82
  verified (77 → 498, 78 → 50).
- P6: timeline 14/15/16/18/20; 31–32 °C / 14 °C / Dec 8; spoonbills ~1/3
  in Tainan, Qigu/Xuejia; ex. 83–100 verified (84 → 1 day, 86 → 6 days,
  99 → 18, 100 → 20).
- P7: three language columns, clinic (3 corrections, all correct),
  越……越…… pattern, readers' corner (editor example + deferral
  disclosure, promise to VOL.9), 8 quotes — all verbatim from this
  issue's articles (checks.py confirms each exactly 2×). Preview:
  冬至 Dec 22 (fixed — see §2), 平安夜滿月 Dec 24 (Thu) ✓.
  Ex. 101–112 verified (102 → 3200法厄同, 106 → 249, 111 → 9,000,
  112 → 金標籤).
- P8: sections A–F, ex. 113–150, all keys verified against stems/articles
  (114 → A, 134 → 20; 118 → B; 133 → 四; 142 → A; 149 → B; model 140
  chars — recounted 140 in build 8). All 150 keys present in the answers
  list.
- Weekdays verified with `date -d` (Asia/Taipei): Dec 14 Mon, 15 Tue,
  16 Wed, 18 Fri, 19 Sat, 20 Sun, 21 Mon, 22 Tue, 24 Thu, 30 Wed, 31 Thu;
  Jan 4, 2027 Mon; Feb 19, 2027 Fri; Nov 13, 2026 Fri; Dec 9, 2026 Wed;
  Dec 13, 2026 Sun; Dec 1, 2026 Tue — all match the issue text.
- Numbering: 150 exercises, continuous 1–150, no gaps/duplicates.
- All 8 cards viewed (`view8-*.png`, 1300 px): no overflow, overlap,
  truncation, or footer intrusion on any page. P2 widow "了。" fix holds;
  P7 B1 expl is one line (no lone "."). P3 Monet caption sits under the
  image, 2 lines, no overflow. P7 preview fits on one line.
- Text diff build 7 → build 8 (`diff -b` on the pdftotext `-layout`
  layers): every content delta is expected — the 11 D2 junctions listed
  in §2 (5 round-3 issues + 6 further class fixes), the 冬至 21 → 22,
  and `-layout` column shifts from the widened gaps. No other text changed.
- No international-politics content; no reader-facing internal labels;
  F-MAIL disclosure present and correct (no reader letter invented).

## 4. Gates re-run (build 8)

- `run.py`: RC=0, TOTAL 150 (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/
  18/12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 /
  寫作 1), zero FLOW OVERFLOW / HEAD TOO WIDE. All flow ends identical to
  build 7 (P5-main 2259, P6-main 431, P6-ex 1966, P7-a2 1411, P7-b1 1517,
  P7-b2 1520, P8-ex 856, P8-keys 2344, MODEL chars 140) — the D2 patch
  moved only intra-line x positions, no reflow.
- `checks.py`: PASS (8 quotes exactly 2×, SIMP_ONLY_HITS [], chart dots
  exact: P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25,
  582.5, 977.0, 1371.5]`).
- `freeze.py baseline` (core build dir): 8/8 SVGs byte-identical. PASS.
- `freeze.py diff --strict-cjk` vs core: RC=1, TOTAL added CJK 32 — the
  SAME adjudicated set as build 6/7 (p1 義2利2語2; p2 義1利1語1;
  p3 大1義1利1語1; p4 勇1士1大1義1利1語1; p5 大1利1義1語1;
  p6 義1大1利1語1; p7 語1義1利1; p8 利1語1). No new CJK character
  introduced. (RC=1 is the --strict-cjk flag tripping on the adjudicated
  set, same as build 6/7.)
- `p8.py extract`: 150/150 noted. `p8.py compare` vs core p8: CLEAN,
  missing=[], extra_count=0, keydiff=[].
- `occlusion_audit.py svg`: selftest OK, 0 flags.
- `boxtitle_check.py .`: 49 titles, 818 body lines, 0 DEFECT, 0 OBSERVE.
- `spill_sweep.py .`: 42 boxes, 158 candidates, 0 SPILL, 158 OBSERVE
  (same adjudicated non-spill pattern as build 6/7).
- Print vs web PDF: `pdftotext -layout` byte-identical (111,655 bytes
  each). Font minima [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62,
  9.75]; 0 spans below 9.75 pt.
- P8 last baseline MEASURED (not flow cursor): SVG text y = 2328.24 px
  for the `150. ✓Tema aperto…` key line (unchanged from build 7); PDF span
  origin y = 1746.18 pt (= 2328.24 × 0.75, exact match). Lowest key
  baseline overall is key 116 at 1917.96 pt, 29.04 pt above the footer
  rule (SVG y=2596 px = 1947 pt). No footer intrusion.

## 5. D2 junction sweep — whole edition (build 8)

- Full-edition Latin↔CJK scan (adapted `d2-scan2`, fitz char bboxes on
  the print PDF): 1,374 small-gap (<2 pt) adjacencies (build 7: 1,379 —
  exactly the 5 fixed junctions dropped out of the <2 pt set); 814
  NOSPACE, 560 UNMATCHED, 0 SPACE-verdict.
- Of the 19 remaining UNMATCHED letter-junctions, all 19 are the same
  NOSPACE-intended brand names round 3 hand-checked in build 7
  (不在IMAX放映, 台灣IMAX廳, LINE倒數/帳號/App裡, Threads上/發文,
  PTT電影板, 和YouTube, MrBeast分別, ETtoday全站/熱門,
  小魔女DoReMi ×2, LINE刪帳號) — Chinese text with embedded Latin brand
  names, no space in the source; sources unchanged for these strings.
- No UNMATCHED non-letter junction has gap > 0.5 pt (all digit↔CJK
  adjacencies are 0.0 or negative — normal CJK typesetting, no space
  intended).
- Build-7→build-8 scan diff: the only dropped entries are the 5 fixed
  junctions, the 9 P7 冬至-line adjacencies (ctx 21 → 22), and 5 P8-line
  adjacencies whose extracted context gained the fixed space; the only
  new entries are the same lines with the corrected context; 3 verdict
  flips UNMATCHED → NOSPACE are digit↔CJK adjacencies inside Chinese
  text (400元, 500元, 2月17日 — genuinely NOSPACE). No new glued
  boundary anywhere. **The class is fixed, not just the 5.**

## 6. Observations (not defects)

- Ex. 71 key `周杰倫`: the article names both 周杰倫 and MrBeast as
  topping the local charts, so the single-blank stem admits MrBeast as
  well. Core-inherited, already adjudicated NOT a defect by a prior
  round-3 proofreader (KIT); changing it would break the core-vs-edition
  p8 compare (CLEAN). Recorded, not counted.
- P2 weather box TO-FILL (Dec 14–20 daily temperatures) still open (CWA
  forecast ~Dec 13), exactly 1 TO-FILL in the edition — pre-existing,
  out of scope for this fix (fill-number round owns it).

## 7. Issues (0)

None.

**Verdict: 0 issues — READY FOR INDEPENDENT PROOFREAD.**
