# FIX-LOG — W51 zh-tw-pt, Issue 1 (round-1 independent proofread)

- Date: 2026-12-07, fix agent `w51-fix-zh-tw-pt-d2`.
- Issue: P5 gloss, 5th line — space between `feira` and `工展會` missing on the
  rendered card (1 px ink gap vs 5–7 px normal word spaces; glyphs touch at 4×).
  Source `content56.py` line 30, SVG `svg/p5-youth.svg` y=400.6.
- No commit, no push. A FRESH independent proofreader follows — this log is not
  a FINAL certification.

## Fix applied (render path, no content change)

**File:** `production/2026-w51/2026-w51-zh-tw-pt/svglib.py`, `Page.text()`,
inserted 17 lines after line 448 (after the D1 block), i.e. new lines 449–465.

**What:** ported the D2 fix from `core-ko/svglib.py` (2026-12-07) verbatim in
mechanism, with the comment re-anchored to this edition's numbers:

```python
# D2 fix (2026-12-07, ported from core-ko same day): CairoSVG
# also strips the TRAILING whitespace of a <text> element,
# and draws without the raqm kerning PIL measured with. For
# a run ending with a space, PIL's kerned width
# under-measures what CairoSVG draws (e.g. Newsreader 18pt
# "Towers de Kai Tak. A feira ": kerned 219.98 vs unkerned
# 226.67), so the next run starts ~6.7 units too far left
# and the space collapses ("feira工展會"). Advance by the
# unkerned width (sum of per-char advances), which equals
# the drawn visible width plus a full space advance for the
# stripped trailing space(s). Only runs ending with a space
# are affected; all others keep kerned advance, so no other
# line reflows.
trail = len(t) - len(t.rstrip(" "))
if trail and t.strip(" "):
    _f = _pil(kind, bold, cls, size)
    w = sum(_f.getlength(ch) for ch in t)
```

**Before / after (the junction):**

| | Latin run `Towers de Kai Tak. A feira ` | CJK run `工展會` x | card ink gap |
|---|---|---|---|
| Before | kerned advance 219.98, x=556.5 | 776.5 | **1 px** |
| After | unkerned advance 226.67 (+6.69), x=556.5 | **783.2** | **8 px** |

**Not changed:** no content file touched (`content56.py` line 30 byte-identical;
the gloss string, facts, keys, and all other text are unchanged). `core-zh-tw/`
untouched (FINAL). `.text.md` unchanged (SHA below). Only `svglib.py` changed in
the edition dir, plus the regenerated `svg/`, `cards/`, and the two PDFs.

**Blast radius (measured before rebuilding, old vs new SVGs):** 639 run
x-shifts total across 8 pages (P1 17, P2 34, P3 47, P4 43, P5 26, P6 27,
P7 90, P8 355), all rightward, max +7.80 (P1). Element counts, y positions,
and text content identical per page — no reflow, no line-break change.
No element starts past x=1862; max right edge unchanged (footer, 1862.0).

## Rebuild

- `run.py`: rc=0, TOTAL 150 (A2 44 / B1 74 / B2 32), 0 FLOW OVERFLOW /
  HEAD TOO WIDE. All 8 rebuilt SVGs byte-identical to the freeze-baseline
  scratch copy.
- Render lock: acquired 16:26:19Z as `w51-fix-zh-tw-pt-d2`, released 16:38:24Z
  (after `render.py` + `webpdf.py`; no other holder's lock touched).
- `render.py`: rc=0, 8 cards + print PDF.
- `tools/webpdf.py`: rc=0, 52,058 text bytes.

## New products

| Product | Bytes | SHA-256 |
|---|---|---|
| print `Lucerna-VOL8-zh-tw-pt.pdf` | 11,687,303 | `f084fee1daa37fea41edee11faf022166241cd67e21aea70ed9798c22b8bade1` |
| web `Lucerna-VOL8-zh-tw-pt-web.pdf` | 2,089,208 | `e51be0f855ca89a3a5bcc92ee90eaf6021b1db6b8456c379c8032b3435f5e11b` |
| text `2026-w51-zh-tw-pt.text.md` | 56,769 (unchanged) | `b2083462df2a21bd9a5005b9c54b77a2b716757d1b7e11d6dfea0f4852e305f8` |

Old SHAs (for reference): print `36386cf5…1decf` (11,687,323 B),
web `223d1a9a…547f7c` (2,089,229 B).

## Gates (all re-run after the fix)

- `checks.py`: **PASS** (8 quotes exactly 2×, SIMP_ONLY_HITS [], P4/P6 chart
  dots identical to core).
- `freeze.py baseline`: **8/8 SVGs byte-identical**, rc=0.
- `freeze.py diff --strict-cjk`: rc=1, exactly as before the fix — only
  葡萄牙語 furniture added (29 CJK total; per-page counts identical to the
  round-1 proofread run). Adjudicated, same as W50.
- `p8.py extract`: **150/150**, rc=0.
- `p8.py compare` core-vs-edition: **CLEAN**, missing=[] extra_count=0
  keydiff=[], rc=0. (First attempt rc=2 was my missing `--total 150` flag,
  not a gate failure; re-ran with the flag.)
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired), **0 flags**.
- `boxtitle_check.py`: **0 DEFECT** (49 titles, 810 body lines).
- `spill_sweep.py`: **0 SPILL** (42 boxes, 171 candidates, 171 OBSERVE —
  same tool noise as build 4).
- Print vs web PDF: `pdftotext -layout` output **byte-identical**
  (115,389 bytes each).
- Old-vs-new extracted text: character multiset identical. The only
  differences are (a) spaces now extracted at junctions that previously
  collapsed in extraction (`feira 工展會`, `de 七股`, `26. 張杰`,
  `com 《沙丘》`, …) and (b) a pdftotext `-layout` emission-order swap of
  two adjacent P6 blocks (gloss line vs file-box line) caused by the +2.7
  shift — no content changed.

## Card verification (ink-gap measurement, threshold 128)

Measured on the re-rendered cards with the proofreader's method
(`measure_gap.py` in this scratch dir):

| Junction | Before | After |
|---|---|---|
| **TARGET P5 `feira` → `工展會`** | **1 px** | **8 px** (last Latin ink 776, first CJK ink 785) |
| Control P2 `As` → `健康幣` | 6 px | 6 px |
| Control P6 `de` → `七股` | 7 px | 10 px |
| Control P1 `com` → `《沙丘》` | 17 px | 19 px |
| Control P3 `26.` → `張杰` | 3 px | 7 px |
| Control P7 `aprende` → `漲價` | 10 px | 10 px |
| Control P8 key note `feira` → `工展會` (13 pt) | 2 px | 4 px |

- 4× crop `crop-p5-feira-4x.png`: `A feira 工展會 é de` shows a clear space,
  matching the spaces around `A feira` and `會 é` on the same line.
- All 8 cards viewed full-page (`cards/p1-front.png` … `p8-test.png`):
  no overflow, overlap, clipping, footer intrusion, or missing credit.
  Timeline dots align on P4/P6; P8 keys end well above the footer.

## Logs / scripts (this scratch dir)

`run-fix.log`, `render-fix.log`, `webpdf-fix.log`, `wait-and-render.log`,
`checks-fix.log`, `freeze-baseline-fix.log`, `freeze-diff-fix.log`,
`p8-extract-fix.log`, `p8-compare-fix.log`, `occlusion-fix.log`,
`occlusion-selftest-fix.log`, `boxtitle-fix.log`, `spill-fix.log`,
`print-fix.txt`, `web-fix.txt`, `gap-fix.log`, `measure_gap.py`,
`diff_svg.py`, `right_edge.py`, `wait_and_render_fix.sh`,
`before-fix/` (pre-fix SVGs + both PDFs + `.text.md`),
`freeze-baseline-new/` (pre-rebuild blast-radius copy),
`svglib.py.before-d2` (pre-fix `svglib.py`).

---

# FIX-LOG — W51 zh-tw-pt, Issue 1 (round-2 independent proofread)

- Date: 2026-12-07, fix agent `w51-fix-zh-tw-pt-r2`.
- Issue: three P8 key-note junctions (13 pt) still have no space on the
  rendered card — same defect class as round-1 Issue 1, but the D2 fix
  widened them by only +0.7 to +3.2 px, insufficient at 13 pt. Round-2
  independent proofread verdict: NOT FINAL — 1 issue. The round-1 D2 fix
  on the P5 gloss is VERIFIED FIXED (8 px, unchanged by this round).
- No commit, no push. A FRESH independent proofreader follows — this log
  is not a FINAL certification.

## Fix applied (render path, no content change)

**File:** `production/2026-w51/2026-w51-zh-tw-pt/svglib.py` — the D3 fix,
extending the D2 fix in `Page.text()`. No content file touched, no note
re-worded, no re-flow: the three notes keep their text, line breaks, and
line counts.

**Root cause (measured, not guessed):** D2 assumes the unkerned advance
equals drawn visible width plus a full space advance. That holds at
18 pt (P5 gloss: 8 px) but not at 13 pt for LONG Latin runs: Pango /
CairoSVG kerns Newsreader less tightly than PIL/raqm, so the drawn ink
of a ~35–43-char Latin run ends ~5 px further right than raqm predicts,
and the trailing space is eaten anyway. A PIL-only gap prediction was
built and validated against the rendered card before patching: the
midpoint of the raqm-ink-end and basic-(no-kerning)-ink-end predicts
the rendered gap to ~±1 px (0.86/1.81/2.14 predicted vs 0/1/1 measured
for the three defects; 2.97 vs 3 for the marginal; 8.17 vs 8 for the
P5 gloss at 18 pt). A plain midpoint rule alone cannot select the
defects — it also fires on healthy short runs (e.g. `contra ` → 4 px)
— so D3 fires only on the combined signature: midpoint model says the
gap is < 2.5 px **while** the raqm model still claims a healthy
≥ 5.0 px space (a long heavily-kerned run whose space the kerning
ate). The top-up brings the predicted gap to 6.0 px (rendered ~5 px).

**What (exact change):** in `svglib.py` (691 lines):
- Line 3: `from PIL import Image, ImageDraw, ImageFont` + `import math`.
- Lines 194–265: module-level D3 helpers `_basic_font()`,
  `_run_last_ink()`, `_glyph_first_ink()`, `_junction_gap()` (returns
  `(mid_pred, raqm_pred)` for a spaced Latin→CJK junction).
- Lines 539–553: D3 block inside `Page.text()`, immediately after the
  D2 block:
  `if trail and t.strip(" ") and sp == 0 and i < len(runs) - 1 and runs[i + 1][1] in ("serif", "sans"):`
  `_gp = _junction_gap(kind, bold, cls, size, t, runs[i + 1][0][0], runs[i + 1][1])`
  `if _gp is not None and _gp[0] < 2.5 and _gp[1] > 5.0: w += 6.0 - _gp[0]`
  Only runs ending with a space, followed by a CJK run, with no
  letter-spacing, are considered. Predicted gaps computed by the helper
  for the three runs: (0.86, 5.86), (1.81, 7.81), (2.14, 5.64) →
  top-ups +5.14, +4.19, +3.86. The helper was verified to reproduce
  these numbers exactly before the rebuild.

**Before / after (rendered card, 4×, threshold 128):**

| Junction (P8 key note, 13 pt) | Before | After |
|---|---|---|
| (a) key 103 `muitas vezes 火流星`, y=2271.1 | **0 px** (proofreader; 1 px on my re-measure — ±1 px method noise) | **6 px** (last Latin ink 1292, first CJK ink 1299) |
| (b) key 56 `defrontam os 領航猿`, y=1986.1 | **1 px** | **6 px** (873 → 880) |
| (c) key 141 `de dezembro, 小美`, y=2214.0 | **1 px** | **5 px** (1678 → 1684) |
| Marginal key 79 `de dezembro; 周杰倫`, y=1514.0 | 3 px | **3 px — untouched** |
| Control P5 gloss `A feira 工展會`, y=400.6, 18 pt | 8 px | **8 px — untouched** |

- 4× crops `crop-p8-a-4x.png`, `crop-p8-b-4x.png`, `crop-p8-c-4x.png`,
  `crop-p8-marginal-4x.png` (this scratch dir): all three junctions now
  show a clear space matching the surrounding word spaces; the marginal
  still shows its small visible gap, unchanged.
- Full P8 card viewed (`cards/p8-test.png`): no overflow, overlap,
  clipping, footer intrusion, or missing credit. Keys end well above
  the footer.

**Not changed:** no content file touched (`content*.py`, `bslib4.py`,
`render.py`, `run.py`, `checks.py` mtimes all pre-task; only `svglib.py`
17:22 is new). `core-zh-tw/` untouched (the separate core-fix agent's
P5 date fix stands; the edition still carries the OLD P5 dates —
Bocchi 12月4日, Leslie 12月13日, Hi-Life 12月1日 — awaiting the
re-fan-out cascade, deliberately NOT fixed here). `.text.md` unchanged
(SHA below). P1–P7 SVGs byte-identical to before the fix.

**Blast radius (measured old vs new SVGs):** exactly **8 run x-shifts,
all on P8, all rightward** — the three CJK runs (+5.20 / +4.20 / +3.90;
the +0.06 over the computed top-ups is SVG 1-decimal rounding) plus
the runs following them on the same lines (`brilhantes.`, `.`,
`vê a maratona arrancar.` and their D1 space elements, same shifts).
Element counts, y positions, and text content identical on all pages.
No element starts past x=1862; max right edge unchanged (footer,
1862.0). The D3 rule fired on exactly 3 junctions edition-wide (the
helper was run over all 484 spaced junctions before patching: only
the three defects satisfy mid < 2.5 AND raqm > 5.0).

## Rebuild

- `run.py` (scratch copy `r2-edition-copy`): rc=0, TOTAL **150**
  (A2 44 / B1 74 / B2 32), 0 FLOW OVERFLOW / HEAD TOO WIDE.
- Render lock: acquired 17:35:26Z as `w51-fix-zh-tw-pt-r2` (after
  waiting out `fanout-de-en-dec07` then `fix-zh-tw-nl-dec07`; 120 s
  polls, then foreground 5 s tight poll per AGENTS.md), released
  17:41:40Z (after `render.py` + `webpdf.py`; no other holder's lock
  touched).
- `render.py`: rc=0, 8 cards + print PDF.
- `tools/webpdf.py`: rc=0, 52,058 text bytes.

## New products

| Product | Bytes | SHA-256 |
|---|---|---|
| print `Lucerna-VOL8-zh-tw-pt.pdf` | 11,687,310 | `627821cc01e40769992fa5a19e357e17e2856084c2b4fc118d1d548ffd487868` |
| web `Lucerna-VOL8-zh-tw-pt-web.pdf` | 2,089,224 | `9699e08908c5f421ec8f5cceb3a38a047faa2d24135f4b92eeb9e2e516359c33` |
| text `2026-w51-zh-tw-pt.text.md` | 56,769 (unchanged) | `b2083462df2a21bd9a5005b9c54b77a2b716757d1b7e11d6dfea0f4852e305f8` |

Old SHAs (for reference): print `f084fee1…8bade1` (11,687,303 B),
web `e51be0f8…f5e11b` (2,089,208 B).

## Gates (all re-run after the fix)

- `checks.py` (scratch copy): **PASS** (8 quotes exactly 2×,
  SIMP_ONLY_HITS [], P4/P6 chart dots identical to core).
- `freeze.py baseline`: **8/8 SVGs byte-identical**, rc=0.
- `freeze.py diff --strict-cjk`: rc=1, exactly as round 2 — only
  葡萄牙語 furniture added (29 CJK total; per-page counts identical to
  round 2: P5 still just 牙/語). Adjudicated, same as W50.
- `p8.py extract`: **150/150**, rc=0.
- `p8.py compare` core-vs-edition: **CLEAN**, missing=[] extra_count=0
  keydiff=[], rc=0. (Note: the compare call needs `--total 150`; without
  it the current `tools/p8.py` exits rc=2 with a usage error — that was
  the first attempt here, not a gate failure; re-ran with the flag.)
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  **0 flags**.
- `boxtitle_check.py`: **0 DEFECT** (49 titles, 810 body lines).
- `spill_sweep.py`: **0 SPILL** (42 boxes, 171 candidates, 171 OBSERVE —
  same tool noise as build 4 / round 1 / round 2).
- Print vs web PDF: `pdftotext -layout` output **byte-identical**
  (115,389 bytes each).
- Old-vs-new extracted text: non-whitespace character multiset identical
  (27,868 chars each); space and newline counts identical too — no
  re-columnisation drift this time.
- Full junction re-scan (proofreader's `gap_measure_r2.py`, all 484
  spaced junctions): **min 3 px, below-4px: 1** — the marginal 3 px
  junction only. The three defects measure 6 / 6 / 5 px; P5 gloss 8 px.

## Logs / scripts (this scratch dir)

`run-r2fix.log`, `render-r2fix.log`, `webpdf-r2fix.log`,
`wait-and-render-r2fix.log`, `wait_and_render_r2fix.sh`,
`checks-r2fix.log`, `freeze-baseline-r2fix.log`,
`freeze-diff-r2fix.log/.json`, `p8-extract-r2fix.log/.json`,
`p8-compare-r2fix.log/.json`, `occlusion-r2fix.log`,
`occlusion-selftest-r2fix.log`, `occlusion-r2fix.json`,
`boxtitle-r2fix.log`, `spill-r2fix.log`, `print-r2fix.txt`,
`web-r2fix.txt`, `gap-r2fix.log`, `predict_all.py`,
`predict_all.log`, `predict_v2.py`, `predict_v2.log`,
`predict_v3.py`, `predict_v3.log`, `apply_d3.py`,
`verify_gaps.py`, `crop-p8-a-4x.png`, `crop-p8-b-4x.png`,
`crop-p8-c-4x.png`, `crop-p8-marginal-4x.png`,
`before-fix/` (pre-fix SVGs + cards + both PDFs + `.text.md`),
`r2-edition-copy/` (scratch build copy), `svglib.py.before-d3`.

## ⚠ CASCADE CARRYOVER — READ BEFORE RE-FAN-OUT ⚠

The coming P5 cascade re-fan-outs this edition from the fixed core
(P5 dates: Bocchi 11月13日, Leslie 2027年1月4日, Hi-Life 12月9日).
**The fan-out copies `svglib.py` from the core, and the core's
`svglib.py` has NEITHER the D2 fix NOR this D3 fix.** If the cascade
re-renders from the core's `svglib.py` as-is, the P5 gloss collapses
again (1 px) AND the three P8 junctions collapse again (0/1/1 px).
**The cascade MUST re-apply BOTH fixes to the edition's `svglib.py`
after copying it from the core:**
1. **D2** (round 1, `Page.text()`, after the D1 block): the trailing-space
   unkerned-advance block — `trail = len(t) - len(t.rstrip(" "))` /
   `if trail and t.strip(" "): w = sum(_f.getlength(ch) for ch in t)`.
   (In the current edition file this is the block starting at the
   `# D2 fix` comment; the pre-D2 file is `svglib.py.before-d2` in the
   round-1 scratch dir.)
2. **D3** (this round): (a) line 3 import change
   (`from PIL import Image, ImageDraw, ImageFont` + `import math`);
   (b) the module-level helper block lines 194–265
   (`_basic_font`, `_run_last_ink`, `_glyph_first_ink`,
   `_junction_gap`); (c) the D3 block lines 539–553 inside
   `Page.text()`, immediately after the D2 block
   (`if trail and t.strip(" ") and sp == 0 and ...: w += 6.0 - _gp[0]`).
   The authoritative copy of the fixed file is the edition's current
   `svglib.py` itself — simplest correct carryover: **copy the
   edition's current `svglib.py` over the freshly fan-out one** (it
   differs from the core's only by D2 + D3; verify with
   `diff core-zh-tw/svglib.py <edition>/svglib.py` — the diff must
   show ONLY the D2 and D3 additions), then re-render and re-measure
   the three junctions (must be ≥ 4 px: key 103 `muitas vezes 火流星`
   y=2271.1, key 56 `defrontam os 領航猿` y=1986.1, key 141
   `de dezembro, 小美` y=2214.0) and the P5 gloss (8 px, y=400.6).
   The D3 rule is measurement-based, not string-matched, so it
   survives the P5 date changes (the P8 notes are unchanged by the
   cascade) — but only if the code is present.

---

# FIX-LOG — W51 zh-tw-pt, cascade build 5 (core build 7)

- Date: 2026-12-08, fix agent `cascade-zh-tw-pt-dec08`.
- Source: core build 6 (P5 dates) + build 7 (Monet caption), plus two
  coordinator scope additions during this cascade: (a) Portuguese
  notes/gloss dates for the same three P5 facts (the zh-tw-fr cascade
  showed French notes still printing the old dates after the Chinese
  text was corrected); (b) P7 VOL.9 preview 冬至12月21日 → 12月22日
  (ko independent proofread; solstice instant 2026-12-21 20:50 UTC =
  2026-12-22 04:50 Taiwan time, CWA + Taipei Astronomical Museum).
- No commit, no push. A FRESH independent proofreader follows — this
  log is not a FINAL certification.

## Fixes applied (content only, no render-path change)

### 1. P5 dates — `content56.py` (target strings copied verbatim from core build 6/7)

| File:line | Before | After |
|---|---|---|
| `content56.py:28` (para) | 《孤獨搖滾！》動畫展12月4日起在啟德雙子匯 | 《孤獨搖滾！》動畫展**11月13日**起在啟德雙子匯 |
| `content56.py:29` (para) | 張國榮紀念展「風華70・設計共鳴」展到12月13日 | …展到**2027年1月4日** |
| `content56.py:32` (para) | 萊爾富2027羊年福袋12月1日開賣 | 萊爾富2027羊年福袋**12月9日**開賣 |
| `content56.py:114` (anime file) | 孤獨搖滾：12月4日起，啟德雙子匯 | 孤獨搖滾：**11月13日**起，啟德雙子匯 |
| `content56.py:123` (lucky-bag file) | 開賣：12月1日，一袋249元 | 開賣：**12月9日**，一袋249元 |

DoReMi 12月4日起 untouched (correct — same date, different exhibition).
No exercise key depends on any of the three dates (core build 6
grep-verified; this edition's keys 65–82 re-checked in the round-4
self-proofread).

### 2. Portuguese notes — `content56.py:30, :34` (coordinator correction)

The original task scope said not to touch the Portuguese explanations;
the coordinator's correction superseded that for these date strings
only (target-language strings stay as copied from core build 7).

| File:line | Before | After |
|---|---|---|
| `content56.py:30` (gloss) | a de Bocchi, a partir de **4 de dezembro**, no Twin Towers de Kai Tak | a de Bocchi, a partir de **13 de novembro**, no Twin Towers de Kai Tak |
| `content56.py:34` (gloss) | Os sacos da sorte … vendem-se desde **1 de dezembro** | … vendem-se desde **9 de dezembro** |

Sweep of all `content*.py` after the fix: no Portuguese string still
carries a stale Bocchi / lucky-bag date. No Portuguese string mentions
the Leslie exhibition end date, so nothing was needed there. Other
"4 de dezembro" (DoReMi), "1 de dezembro" (健康幣 redemption),
"13 de dezembro" (WTT final day) are different, correct facts —
verified against the core and left alone.

### 3. Monet caption — `content34.py:96-97` (verbatim from core build 7)

- Before: 「莫內《睡蓮》，1906年。真跡正在富邦美術館展出，展到2027年4月13日。」
  / "Claude Monet, Water Lilies (1906) — Public domain (Wikimedia Commons)"
- After: 「莫內《睡蓮》，1906年，美國芝加哥藝術學院藏。圖中這幅並非富邦美術館展出的版本。」
  / "Claude Monet, Water Lilies (1906), Art Institute of Chicago — Public domain (Wikimedia Commons)"
- Year kept at **1906**: the pictured work IS the Art Institute of
  Chicago 1906 canvas (signature "Claude Monet 1906" on the image;
  artic.edu record 16568). A previous proofreader's "Toledo c. 1922"
  reading was WRONG and its suggested year-change fix was NOT applied.
  Only the false "on display at Fubon" claim is removed. The exhibited
  Toledo canvas (c. 1922, on loan) is a different painting.
- P8 key 37 note 「《睡蓮》 de Monet está no Museu de Arte Fubon」
  stays true (the Toledo *Water Lilies* IS exhibited at Fubon) and is
  unchanged, per the core build-7 adjudication.

### 4. 冬至 — `content7.py:141` (coordinator scope addition)

- Before: 「下週：冬至12月21日、平安夜8年最大滿月12月24日、……」
- After: 「下週：冬至**12月22日**、平安夜8年最大滿月12月24日、……」
- No weekday is stated, so only the date changes. The adjacent
  「平安夜8年最大滿月12月24日」 is correct and untouched.

## svglib.py — PRESERVED, not overwritten

- The edition's `svglib.py` (D2 + D3 fixes) was NEVER overwritten with
  the core's unpatched version. SHA unchanged through the whole cascade:
  `af4ba6c13197c6f03023222ec6a0b8e0470ec88fc4c3fad203eb52a43572b7c1`
  (pre-fix = post-fix). `diff core-zh-tw/svglib.py <edition>/svglib.py`
  shows ONLY the D2 + D3 additions, as required by the round-2
  carryover warning.
- D3 junctions re-measured on the rebuilt card (full 484-junction scan):
  key 103 `muitas vezes 火流星` y=2271.1 **6 px**, key 56
  `defrontam os 領航猿` y=1986.1 **6 px**, key 141 `de dezembro, 小美`
  y=2214.0 **5 px**; P5 gloss `A feira 工展會` y=400.6 **8 px**;
  marginal key 79 unchanged at 3 px; scan min 3 px, below-4px count
  exactly 1 (the marginal). All match the round-2/3 values — no
  regression.

## Rebuild

- `run.py` (three runs: zh-tw dates + caption; then PT glosses; then
  冬至): final run rc=0, TOTAL **150** (A2 44 / B1 74 / B2 32),
  0 FLOW OVERFLOW / HEAD TOO WIDE. Blast radius vs pre-fix SVGs:
  only `p3-culture.svg`, `p5-youth.svg`, `p7-lang.svg` changed;
  P8 SVG byte-identical.
- Render lock: two waiters. Waiter 1 (07:52–08:18Z) timed out after
  30 min of contention and was killed by me before it ever held the
  lock (no lock touched). Waiter 2 (08:22–08:52Z) also timed out at
  30 min. Waiter 3 claimed the lock 09:40:05Z; `render.py` rc=0
  (8 cards + print PDF 11,689,946 B) but the session was SIGTERM'd
  during `webpdf.py` — the stale lock (owner `cascade-zh-tw-pt-dec08`
  pid 45547, process dead) was released by the runtime before I
  touched it; I verified the owner had changed to another agent
  before doing anything. Stage-2 waiter claimed the lock 09:53:33Z,
  ran `webpdf.py` rc=0 + text.md export rc=0, released the lock
  09:55Z (verified gone). Memory at claim 1740 MB available (>500 MB).
- `tools/webpdf.py`: rc=0, 52,115 text bytes.
- `export_zhtw_textmd.py`: rc=0, 56,818 bytes (was 56,769).

## New products (build 5)

| Product | Bytes | SHA-256 |
|---|---|---|
| print `Lucerna-VOL8-zh-tw-pt.pdf` | 11,689,946 | `d9a39a44eef7a37223bfef36ac4b09db96d21b23d7d5820406f4624d3587f4df` |
| web `Lucerna-VOL8-zh-tw-pt-web.pdf` | 2,092,331 | `38cdd3b8725cf2a3e337acef81378fc2765392a88bb7e70e548c0a9e6a31f050` |
| text `2026-w51-zh-tw-pt.text.md` | 56,818 | `09fd1639412ec6162af7532788424a0bd2213262478cb3907f2b65e514d559a0` |

Old SHAs (build 4 / round 2): print `627821cc…868` (11,687,310 B),
web `9699e089…359c33` (2,089,224 B), text `b2083462…305f8` (56,769 B).

## Gates (all re-run after the final fix)

- `checks.py`: **PASS** (8 quotes exactly 2×, SIMP_ONLY_HITS [], P4/P6 chart dots identical to core).
- `freeze.py baseline`: **8/8 SVGs byte-identical**, rc=0 (repointed files: content12/34/56/7/8).
- `freeze.py diff --strict-cjk`: rc=1, exactly as rounds 1–2 — only
  Portuguese furniture CJK added (29 total; per-page counts identical
  to round 2: P5 still just 牙/語). Adjudicated, same as W50.
- `p8.py extract`: **150/150**, rc=0.
- `p8.py compare` core-vs-edition: **CLEAN**, missing=[] extra_count=0 keydiff=[], rc=0.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired), **0 flags**.
- `boxtitle_check.py`: **0 DEFECT** (49 titles, 810 body lines).
- `spill_sweep.py`: **0 SPILL** (42 boxes, 171 candidates, 171 OBSERVE — same tool noise as build 4 / rounds 1–2).
- Print vs web PDF: `pdftotext -layout` output **byte-identical** (115,473 bytes each).
- P8 last baseline MEASURED (not flow cursor): SVG text y=2543.8
  (`Kok.` wrap tail; key-112 main run y=2542.7); PDF span origin
  y=1907.9 pt from top (page 2025 pt; footer at 1968.0) — keys end
  ~60 pt above the footer, inside the 2560 flow bottom.
- Old-vs-new extracted text: only the fixed strings differ
  (Bocchi 11月13日 / Leslie 2027年1月4日 / Hi-Life 12月9日 /
  Monet caption / 冬至12月22日 / PT glosses 13 de novembro /
  9 de dezembro); all other text identical.

## Self-proofread (round 4, cascade agent — NOT independent)

- Full 915-line read of the rebuilt print-PDF text + all 8 cards
  viewed + all stated weekdays verified with `date -d`
  (Dec 12 Sat, 14 Mon, 15 Tue, 16 Wed, 18 Fri, 19 Sat, 20 Sun,
  31 Thu — all as printed). **0 findings.** See
  `proofread-round4-cascade.md`. A fresh independent proofreader
  follows.

## Logs / scripts (cascade scratch dir)

`run-cascade.log`, `run-cascade2.log`, `run-cascade3.log`,
`render-cascade.log`, `webpdf-cascade.log`, `export-cascade.log`,
`wait-and-render.log`, `wait-and-render2.log`, `wait-and-render3.log`,
`wait-and-render4.log`, `wait-and-render-stage2.log`,
`wait_and_render.sh`, `wait_and_render_stage2.sh`, `run_gates.sh`,
`gates-cascade.log`, `checks-cascade.log`, `freeze-baseline-cascade.log`,
`freeze-diff-cascade.log/.json`, `p8-extract-cascade.log/.json`,
`p8-compare-cascade.log/.json`, `occlusion-cascade.log/.json`,
`occlusion-selftest-cascade.log`, `boxtitle-cascade.log`,
`spill-cascade.log`, `print-cascade.txt`, `web-cascade.txt`,
`gap-cascade.log`, `gap_measure_cascade.py`, `pre-fix-sha.txt`,
`pre-fix-svg-sha.txt`, `post-fix-sha.txt`, `before-fix/` (pre-fix SVGs
+ both PDFs + `.text.md`), `view-p*.png` (downscaled card views),
`freeze-baseline/` (freeze reproduction copy).

## Cascade build 6 (2026-12-08, fix agent `cascade-zh-tw-pt-b6-dec08`) — Hi-Life 12月1日 + spoonbill 四分之一

Core `core-zh-tw` build 9 just passed independent proofread round 6 FINAL
(0 issues). This cascade applies the two core build-9 fixes in-edition
only; the core was never touched. Values verified against the fixed core
build 9 sources (`content56.py` :32/:34/:123/:147/:149/:190/:210/:231,
`content8.py` P8 key) — not copied verbatim: the Portuguese notes/glosses
were corrected to match (`um quarto` / `desde 1 de dezembro`).

### 1. Hi-Life 福袋 — `content56.py` (build 5 had REGRESSED this by copying core build 6/7 text verbatim)

- Before: 「萊爾富2027羊年福袋12月9日開賣」 (para :32), gloss
  「vendem-se desde 9 de dezembro」 (:34), fiche 「開賣：12月9日，一袋249元」
  (:123). The 9th is the 發財卡 date (100元, 12/9), not the 福袋.
- After: **12月1日開賣** / 「vendem-se desde 1 de dezembro」 /
  「開賣：12月1日，一袋249元」 — restoring the 12月1日 this edition had
  before build 5. Facts: applealmond.com table (福袋 249元 12/1 開賣;
  發財卡 100元 12/9), CTEE 2026-12-03, vocus unboxing, Dcard.
- NOT changed: :33 registration 「序號登錄12月9日到2027年2月17日」 and
  the 2027年2月19日 draw — both correct as printed.

### 2. Spoonbill 黑面琵鷺 — `content56.py` + `content8.py` (all 6 locations)

- Before: 「全球約三分之一的黑面琵鷺選擇在台南過冬」 — the superseded
  2025 census figure. 2026 census (HKBWS, released Mar 20, 2026):
  global 7,746, Taiwan 4,719, Tainan 2,034 → 26.3% ≈ 四分之一.
- After — **四分之一** in all 6 locations: para :147, gloss :149
  (「Cerca de um quarto das colhereiras-de-cara-preta…」), P6 B2 單選
  key **B→C** (:190, note 「Um quarto das colhereiras do mundo inverna
  em Tainan.」), P6 B2 完成句子 key **三分之一→四分之一** (:210, same
  note), fiche :231 (「黑琵：全球約四分之一在台南過冬」), P8 B2 單選
  key **B→C** (`content8.py` :49, same note). The distractor option B
  (三分之一) in both MCQs STAYS — only the keys changed.

### 冬至 — verified intact, not regressed

- 「冬至12月22日」 1× (`content7.py` :141), 「冬至12月21日」 0×,
  「12月21日」 0× anywhere in the edition sources. Adjacent
  「平安夜8年最大滿月12月24日」 correct, untouched.

### Counts after the fix (edition sources)

- 12月1日開賣 1× / 12月9日開賣 0×; 「desde 1 de dezembro」 1× for the
  福袋 (+1 unrelated 健康幣 fiche); 開賣：12月1日 1×.
- 四分之一 5× (para, P6 opts C, P6 完成句子 key, fiche, P8 opts C);
  三分之一 2× — exactly the two MCQ distractor options (P6 opts B,
  P8 inline B). Um quarto 3× (ex notes) + um quarto 1× (gloss);
  Um/um terço 0×.

### svglib.py — PRESERVED, not overwritten

- SHA unchanged through build 6:
  `af4ba6c13197c6f03023222ec6a0b8e0470ec88fc4c3fad203eb52a43572b7c1`
  (pre-fix = post-fix). D2 + D3 fixes intact.
- D3 junctions re-measured on the rebuilt cards (full 484-junction scan):
  key 103 `muitas vezes 火流星` y=2285.7 **7 px** (was 6 px — the line
  moved after the key-97 re-wrap, see below), key 56
  `defrontam os 領航猿` y=1986.1 **6 px**, key 141 `de dezembro, 小美`
  y=2214.0 **5 px**; P5 gloss `A feira 工展會` y=400.6 **8 px**;
  marginal key 79 (`e dezembro; ` → `周杰倫`, y=1514.0) unchanged at
  **3 px**; scan min 3 px, below-4px count exactly 1 (the marginal).
  No regression.

### P8 reflow (expected side effect, not a defect)

- Key 97's note 「Um quarto…」 is one character longer than 「Um terço…」,
  so it now wraps to two lines (「— Um quarto das colhereiras do mundo
  inverna em」 / 「Tainan.」), pushing P8 keys 98–112 in that column down
  one line. All key texts unchanged; flow still fits
  (P8-keys cursor 2487/2560). P8 last baseline moved 2543.8 → **2557.3**
  SVG y (金標籤 key-112 line), still inside the 2560 flow bottom.

## Rebuild (build 6)

- `run.py`: rc=0, TOTAL **150** (A2 44 / B1 74 / B2 32),
  0 FLOW OVERFLOW / HEAD TOO WIDE. Flow ends identical to build 5.
  Blast radius vs pre-fix SVGs: only `p5-youth.svg`, `p6-deep.svg`,
  `p8-test.svg` changed; p1–p4, p7 byte-identical.
- Render lock: waiter `cascade-zh-tw-pt-b6-dec08` started 11:19:56Z,
  queued behind `fix-es-ko-note14-dec08` then `cascade-zh-tw-it-dec08`
  then `es-zh-tw-stranger-fix-dec08`; claimed 11:27:36Z (PID 60767,
  2340 MB available), ran `run.py` + `render.py` + `webpdf.py` +
  text.md export, released ~11:29Z after rc=0 throughout (verified gone;
  no other holder's lock touched).
- `render.py`: rc=0, 8 cards + print PDF 11,689,926 B.
- `tools/webpdf.py`: rc=0, 2,092,315 bytes, 52,110 text bytes.
- `export_zhtw_textmd.py`: rc=0, 56,819 bytes (was 56,818; the .text.md
  wraps mid-phrase at fixed width, so 「冬至12月22日」 /
  「12月1日開賣」 span line breaks there, as in build 5 — content
  verified present).

## New products (build 6)

| Product | Bytes | SHA-256 |
|---|---|---|
| print `Lucerna-VOL8-zh-tw-pt.pdf` | 11,689,926 | `4e30508a70b72922ffb449898f72fd7d4f77cdcfbbf100410ff8ee2da55a8877` |
| web `Lucerna-VOL8-zh-tw-pt-web.pdf` | 2,092,315 | `4eef4f29b02dd9c6df450f5e39f7c85ca85f15014a8bf086a4af46ad56eddc4d` |
| text `2026-w51-zh-tw-pt.text.md` | 56,819 | `44e53b68a0ca8ac9329cc2ba18310591cedcb55cc951d288591d2f7555aab111` |
| ABSTRACT.txt (unchanged) | 299 | `80f9b41c18422cc0d7062147ac0fc0139bd6cbdc8f7bff09bb1b0273b9de4cc1` |

Old SHAs (build 5): print `d9a39a44…87f4df` (11,689,946 B),
web `38cdd3b8…1f050` (2,092,331 B), text `09fd1639…559a0` (56,818 B).

8 SVG hashes (build 6; full hashes in WEEKLY-KIT.md).

## Gates (all re-run after the final fix)

- `checks.py`: **PASS** (8 quotes exactly 2×, SIMP_ONLY_HITS [], P4/P6 chart dots identical to core).
- `freeze.py baseline`: **8/8 SVGs byte-identical**, rc=0 (repointed files: content12/34/56/7/8).
- `freeze.py diff --strict-cjk` (core-vs-edition): rc=1, exactly as build 5 — only Portuguese furniture CJK added (29 total; per-page counts identical to build 5: P5 still just 牙/語). Adjudicated, same as W50.
- `freeze.py diff` build 5 → build 6: p1–p4, p7 +0/−0; p5 +3/−3, p6 +3/−3, p8 +5/−4. Added/removed strings are exactly the fixed items (the p8 +1 is the key-97 note re-wrap). `--strict-latin` rc=1 only because the corrected PT notes are new Latin strings — adjudicated.
- `p8.py extract`: **150/150**, rc=0.
- `p8.py compare` core-vs-edition: **CLEAN**, missing=[] extra_count=0 keydiff=[], rc=0.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired), **0 flags**.
- `boxtitle_check.py`: **0 DEFECT** (49 titles, 810 body lines).
- `spill_sweep.py`: **0 SPILL** (42 boxes, 171 candidates, 171 OBSERVE — same tool noise as build 5).
- Print vs web PDF: `pdftotext -layout` output **byte-identical** (116,001 bytes each).
- P8 last baseline MEASURED (not flow cursor): SVG text y=2557.3
  (金標籤 key-112 line; was 2543.8 Kok. tail — the key-97 note wrap
  pushed column-2 keys down one line); PDF span origin
  y=1918.0 pt from top (page 2025 pt; footer at 1968.0) — keys end
  50.0 pt above the footer, inside the 2560 flow bottom.
- Old-vs-new extracted text: only the fixed strings differ, plus the
  key-97 re-wrap reflow of P8 keys 98–112 within column 2 (same text,
  one line lower). No other text changed.

## Self-proofread (build 6, cascade agent — NOT independent)

- No full re-read: build 6 changes exactly 9 source strings, all
  verified by counts + the freeze diff + the old-vs-new extracted-text
  diff above (only the fixed strings differ). The core build-9 fixes
  passed independent proofread round 6 FINAL (0 issues). A fresh
  independent proofreader follows — this log is not a FINAL certification.

## Logs / scripts (build-6 scratch dir)

`scratch-cascade-zh-tw-pt-dec08/build6/`: `pre-fix-sha.txt`,
`post-fix-sha.txt`, `before-fix/` (pre-fix SVGs + both PDFs + `.text.md`
+ ABSTRACT.txt), `render_driver_b6.sh`, `run-b6.log`, `render-b6.log`,
`webpdf-b6.log`, `export-b6.log`, `run_gates_b6.sh`, `checks-b6.log`,
`freeze-baseline/` (freeze reproduction copy),
`freeze-baseline-b6.log`, `freeze-diff-core-b6.log/.json`,
`freeze-diff-b5b6.log/.json`, `p8-extract-b6.log/.json`,
`p8-compare-b6.log/.json`, `occlusion-b6.log/.json`,
`occlusion-selftest-b6.log`, `boxtitle-b6.log`, `spill-b6.log`,
`print-b6.txt`, `web-b6.txt`, `before-fix-print.txt`,
`print-old-new-b6.diff`, `gap-b6.log`, `gap_measure_b6.py`,
`p8-baseline-b6.log`, `p8_baseline_b6.py`.

## Cascade build 7 (2026-12-08, fix agent `cascade-zh-tw-pt-b7-dec08`) — Hi-Life 10-share mechanism split

Core `core-zh-tw` build 10 just passed its round-7 self-check (0 open findings;
independent proofread still follows there too). This cascade applies the core
build-10 fix in-edition only; the core was never touched. Values verified
against the fixed core build 10 sources (`content56.py` :32/:34/:126–128) —
not copied verbatim: the Portuguese gloss was split to match, and the fiche
Chinese lines are byte-identical to the core.

Build-6 SHAs verified before touching anything (all matched the brief):
print `4e30508a…` 11,689,926 B; web `4eef4f29…`; text `44e53b68…`;
ABSTRACT `80f9b41c…` 299 B.

### 1. The fix — `content56.py` (5 edits, all via exec Python replacements)

- Truth re-verified by THIS agent from the primary source (not trusted from
  the brief): applealmond.com/posts/334947, crawled 2026-12-08 12:45 UTC —
  L42 「抽獎分為『序號登錄抽大獎』及『開卡立即抽』兩種方式」; L44–56 第一
  重：台積電1張 (2名) + 現金10,000元 (20名), registration Dec 9–Feb 17,
  2027, drawn Feb 19, 2027 15:00; L58–76 第二重：開卡立即抽，台積電10股
  (300名), L76 「與登錄序號抽出的整張台積電股票是不同獎項」. Corroborated
  by WalkerLand 2026-12-04, CTEE 2026-12-03, blocktempo, vocus unboxing.
  The 249元福袋 shares both mechanisms (its 抽獎券: WalkerLand 「同享登錄
  序號抽股票與開卡立即抽」).
- Before: para :32 「登錄序號可以抽台積電股票1張（2名，約231萬元）及10股
  （300名）。」; PT gloss :34 attached the Feb 19 draw to both prizes;
  fiche :126–127 「二獎：台積電10股，300名」 / 「開獎：2027年2月19日」.
- After:
  1. para :32 → core build-10 verbatim: 「登錄序號抽台積電股票1張（2名，
     約231萬元）及現金1萬元（20名），2027年2月19日開獎；開卡立即抽台積
     電股票10股（300名），當場揭曉。」
  2. PT gloss :34 → same split in Portuguese: 「Com o código sorteia-se 1
     ação da TSMC (2 prémios) e 10 000 dólares em dinheiro (20 prémios); o
     sorteio é a 19 de fevereiro de 2027. Abrir o cartão dá logo a hipótese
     de ganhar 10 ações (300 prémios); o resultado sai na hora.」
  3. fiche: new line 「現金獎：1萬元，20名」 between 頭獎 and 二獎; 二獎 →
     「二獎：台積電10股，300名，開卡立即抽」; draw line → 「登錄抽開獎：
     2027年2月19日」.
  4. fiche box 470 → 570 (same as core build 10; the added line + the
     wrapped 二獎 line cost ~123 units; spill_sweep confirms 0 SPILL).
- NOT changed: para :33 (registration Dec 9–Feb 17, Feb 19 draw — correct);
  ex. 70 (registry, 「福袋頭獎是什麼？」 key C 台積電股票1張 — 頭獎 is
  still 1張; distractors A. 10股台積電 / B. 10萬元 stay valid: 10股 is a
  real instant-draw prize, the cash prize is 1萬元 not 10萬元); ex. 76
  fill-in 「2月19日」 (registration draw date, correct). PT grey fiche line
  unchanged, per the core's reasoning: it names only the top prize and its
  Feb 19 draw (「Grande prémio: 1 ação da TSMC. Sorteio: 19 de fevereiro de
  2027.」), which stays true. No key changed.

### 2. P5 cascade lesson — Portuguese notes swept for the same facts

Whole-edition grep of the PT explanation layer (content56/7/8.py, content12/
34.py): the 10-share mechanism lived only in content56.py :32/:34/:126–128
(all fixed above). content8.py P8 notes carry no mechanism claim (key 70 note
is price/limit only; key 76 note states the registration draw date, correct).
No stale wording on Hi-Life dates, 冬至, or spoonbill in any PT note/gloss.
No self-contradiction remains between the Chinese text and the PT layer.

### 3. KIT §5 MCQ key balance — recounted, was missing (not stale)

The edition KIT had no MCQ-balance line at all. Recounted from the registry
in this build (script `mcq_balance.py` in scratch, runpy over all 5 content
files): 79 MCQs (單選 67 + 完形單選 12), **A 27 / B 25 / C 27** — balanced,
matches core build 9/10 (ex. 90 + ex. 128 B→C from build 6, ex. 114 B→A from
core build 5, all reflected). Line added to KIT "Measured totals".

### 4. Earlier core fixes verified intact, not regressed

- 冬至12月22日 1× (`content7.py:141`), 「12月21日」 0× anywhere; 平安夜8年
  最大滿月12月24日 correct, untouched. NOTE: this edition's KIT "Promises"
  line still said 「冬至 Dec 21」 on disk (the publish agent's fix evidently
  landed in the core KIT / published md, not here) — corrected to Dec 22 in
  this build's KIT update; not reintroduced.
- Hi-Life 福袋 12月1日開賣 intact (para :32, fiche 「開賣：12月1日」);
  「12月9日開賣」 0×. Remaining 「12月9日」 only WTT finals Dec 9–13 +
  registration Dec 9–Feb 17, 2027 (both correct).
- Spoonbill 四分之一 intact in all 5 locations (para, PT gloss 「um
  quarto」, P6 B2 單選 key C, P6 B2 完成句子 key, fiche); 「三分之一」 only
  the 2 MCQ distractor options.

### 5. Fiche box overflow — pre-empted, verified 0 SPILL

Box enlarged 470 → 570 in the same edit round (core build 10 measured 61.7
units/line, 2 added lines ≈ 123). spill_sweep on the rebuilt SVGs: 0 SPILL.
Box bottom 2411.6, footer baseline 2624.0 — no conflict. Wording kept
verbatim; the box is the last box in its column with empty space below it.

## Rebuild (build 7)

- `run.py`: rc=0, TOTAL **150** (A2 44 / B1 74 / B2 32), 0 FLOW OVERFLOW /
  HEAD TOO WIDE. Flow ends identical to build 6 except P5-main 2259 → 2507
  (bottom 2560; the longer para/gloss). Blast radius vs pre-fix SVGs: only
  `p5-youth.svg` changed; p1–p4, p6–p8 byte-identical. Pre-fix reproduction
  confirmed first (8/8 SVGs re-ran byte-identical to build 6).
- Render lock: waiter `cascade-zh-tw-pt-b7-dec08` started 12:55:26Z, queued
  behind `cascade-fix-zh-tw-ko-10share-dec08` (claimed 12:56:08Z, pid 38534
  verified alive — `sleep 3600`, webpdf running; not touched), claimed
  12:58:12Z (PID 38197, 1257 MB available), ran `run.py` + `render.py` +
  `webpdf.py` + text.md export, released ~13:00Z after rc=0 throughout
  (verified gone; no other holder's lock touched).
- `render.py`: rc=0, 8 cards + print PDF 11,691,777 B.
- `tools/webpdf.py`: rc=0, 2,100,963 bytes, 52,370 text bytes.
- `export_zhtw_textmd.py`: rc=0, 57,115 bytes (was 56,819; the script's
  printed byte count — 39,339 — is its pre-wrap count, same quirk as build
  6's 39,131 vs 56,819; the file on disk is what counts, and its diff vs
  build 6 is exactly the fixed strings).

## New products (build 7)

| Product | Bytes | SHA-256 |
|---|---|---|
| print `Lucerna-VOL8-zh-tw-pt.pdf` | 11,691,777 | `d5c432063d9340f724728eba4237ea56f21b175399d9895f8940742b33a4ae3d` |
| web `Lucerna-VOL8-zh-tw-pt-web.pdf` | 2,100,963 | `880e53711e7100331285c781933ad033ecb18a9d3b215720d35e5965660c2305` |
| text `2026-w51-zh-tw-pt.text.md` | 57,115 | `7b008b5ee5550d6d85ed8d8b0cf63addee84ed374b562eb05db75c3d4d007e0a` |
| ABSTRACT.txt (unchanged) | 299 | `80f9b41c18422cc0d7062147ac0fc0139bd6cbdc8f7bff09bb1b0273b9de4cc1` |

Old SHAs (build 6): print `4e30508a…` (11,689,926 B), web `4eef4f29…`
(2,092,315 B), text `44e53b68…` (56,819 B).

8 SVG hashes (build 7; only p5 changed vs build 6).

## Gates (all re-run after the final fix)

- `checks.py`: **PASS** (8 quotes exactly 2×, SIMP_ONLY_HITS [], P4/P6 chart dots identical to core).
- `freeze.py baseline`: **8/8 SVGs byte-identical**, rc=0 (repointed files: content12/34/56/7/8).
- `freeze.py diff --strict-cjk` (core-vs-edition): rc=1, exactly as build 6 — only Portuguese furniture CJK added (29 total; per-page counts identical to build 6: P5 still just 牙/語). Adjudicated, same as W50.
- `freeze.py diff` build 6 → build 7: p1–p4, p6–p8 +0/−0; p5 +27/−8. Added/removed strings are exactly the fixed items (the 4 added Latin strings are the new PT gloss fragments — expected for a content fix, adjudicated as in build 6).
- `p8.py extract`: **150/150**, rc=0.
- `p8.py compare` core-vs-edition: **CLEAN**, missing=[] extra_count=0 keydiff=[], rc=0.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired), **0 flags**.
- `boxtitle_check.py`: **0 DEFECT** (49 titles, 818 body lines).
- `spill_sweep.py`: **0 SPILL** (42 boxes, 175 candidates, 175 OBSERVE — was 171; the +4 are the same P5 OBSERVE entries shifted down by the reflow, no fiche-box candidates; adjudicated non-spill).
- D2 eaten-space scan: byte-identical space-run sets build 6 vs build 7 (314 leading / 586 trailing in each — tspan-split artifacts; no new run introduced).
- Print vs web PDF: `pdftotext -layout` output **byte-identical** (116,474 bytes each).
- Old-vs-new extracted text: only P5 differs (fixed strings + P5 flow reflow — same exercise texts at lower y positions); P6–P8 print text byte-identical to build 6.
- Junction re-measure (rendered cards): key 103 `muitas vezes 火流星` 7 px, key 56 `defrontam os 領航猿` 6 px, key 141 `de dezembro, 小美` 5 px; P5 gloss `A feira 工展會` 8 px; marginal key 79 unchanged at 3 px. Full scan: 484 spaced junctions, min 3 px, below-4px count exactly 1 (the marginal). Non-P5 junctions identical to build 6. No regression.
- Font minima per page (PyMuPDF, print and web PDFs identical): [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt; 0 spans below 9.75 pt. Identical to build 6.
- P8 last baseline MEASURED (not flow cursor): SVG text y=2557.3 (金標籤 key-112 line); PDF span origin y=1918.0 pt from top (page 2025 pt; footer at 1968.0) — keys end 50.0 pt above the footer, inside the 2560 flow bottom. Identical to build 6.
- Visual check: all 8 cards viewed — P5 para/gloss/fiche read the split wording with the 現金獎 line, the wrapped 二獎 line inside the taller cream box with clean bottom padding, ex. 70 stem + options intact, ex. 76 fill-in intact; P6 spoonbill 四分之一 intact; P7 VOL.9 preview 冬至12月22日 intact; P8 keys 70. C / 76. 2月19日 / 90. C / 97. 四分之一 / 114. A / 128. C correct; no overflow/overlap/footer intrusion on any page.

## Self-proofread (build 7, cascade agent — NOT independent)

- `proofread-round6-self.md` (NEW filename): whole print-text grep + flattened SVG verification + all 8 cards viewed — 0× 「及10股」, 0× 「全球約三分之一」, 0× 「12月21日」, 0× 「12月9日開賣」; split wording verified verbatim in SVG; P8 keys 70. C / 76. 2月19日 / 90. C / 97. 四分之一 / 114. A / 128. C re-verified in print text. **Build 7 self-check: 0 open findings.** A fresh independent proofreader follows — this log is not a FINAL certification.

## Logs / scripts (build-7 scratch dir)

`scratch-fix-zh-tw-pt-10share-dec08/`: `pre-fix-sha.txt`, `post-fix-sha.txt`,
`build6/` (pre-fix SVGs + both PDFs + `.text.md` + ABSTRACT.txt + cards),
`mcq_balance.py`, `run-b7.log`, `run-b7-render.log`, `render_driver_b7.sh`,
`wait-and-render-b7.log`, `render-b7.log`, `webpdf-b7.log`, `export-b7.log`,
`checks-b7.log`, `freeze-baseline/` (freeze reproduction copy),
`freeze-baseline-b7.log`, `freeze-diff-core-b7.log/.json`,
`freeze-diff-b6b7.log/.json`, `p8-extract-b7.log/.json`,
`p8-compare-b7.log/.json`, `occlusion-b7.log/.json`,
`occlusion-selftest-b7.log`, `boxtitle-b7.log`, `spill-b7.log`, `print-b7.txt`,
`web-b7.txt`, `before-fix-print.txt`, `print-old-new-b7.diff`, `gap-b7.log`,
`gap_measure_b7.py`, `p8-baseline-b7.log`, `p8_baseline_b7.py`,
`d2-scan.py`, `d2-scan-b6.log`, `d2-scan-b7.log`, `b6svg/` (D2 baseline copy).
