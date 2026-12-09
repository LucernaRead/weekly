# FIX2-LOG — W51 nl-en, P1 top-strip WEEK/WEEK overlap fix

- Agent: `fix-nl-en-r2-dec08`
- Time: 2026-12-09 01:46–02:05 UTC
- Defect: R2 Issue 1 (`proofread-round2-independent.md` §5) — P1 top strip,
  baseline y=69.0 pt (SVG y=92): the middle gloss `REAL DUTCH, EVERY WEEK`
  collided with `WEEK VAN 14 DECEMBER TOT EN MET 20 DECEMBER 2026`
  (22.3 pt horizontal overlap; the K of the first WEEK and the W of the
  second WEEK overstruck). Real en-reader fan-out defect, NOT inherited:
  the core is clean here (its Chinese gloss `每周一期` ends 74.8 px before
  `WEEK VAN`). Root cause: fixed x positions inherited from the core, but
  the English gloss is far wider than the Chinese gloss it replaced; the
  middle element is centered at x=975, so the extra width ate the gap on
  both sides.
- Core: `core-nl`, untouched. Verified: core SVG hashes byte-identical to
  the KIT record (p1 `27735b43…`, p2 `26584c5c…`, p3 `02d6929e…`,
  p4 `4366f750…`, p5 `c52310e9…`, p6 `7c73db94…`, p7 `5e38be21…`,
  p8 `bf19aa8e…`); freeze baseline 8/8 identical.
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-en-r2-dec08/`
  (`fix_topstrip.py`, `fix_topstrip.log`, `fix_map.log`, `run.log`,
  `dump_reg.log`, `checks.log`, `export.log`, `render.log`,
  `render_driver.sh`, `freeze-base.log`, `freeze-diff.json`,
  `freeze-diff.log`, `p8-extract.log`, `p8-compare.log`,
  `occlusion.log`, `boxtitle.log`, `spill.log`, `style.log`, `edge.log`,
  `d2.log`, `d2v2-*.json`, `keycheck_fix2.py`, `keycheck.log`,
  `p8baseline.log`, `span_overlap_scan.py`, `span-overlap-before.log`,
  `span-overlap-after.log`, `raw-print.pdf`, `raw-web.pdf`,
  `raw-print.txt`, `raw-web.txt`, `print-jpeg.pdf`, `print-slim.pdf`,
  `web-slim.pdf`, `slim-print.txt`, `slim-web.txt`, `card-web-*.png`,
  `crop-p1-topstrip.png`, `text-before-fix2.md`).
- Method: all `.py` edits via exec-Python replacement scripts, each
  asserted exact 1× and compile-checked; never edited `.py` sources
  with write/edit tools. No git, no publish, no commit.

## The fix (content12.py:15, in-map, edition only)

`REAL DUTCH, EVERY WEEK` → `REAL DUTCH WEEKLY`, AND the middle element
re-centered from x=975 to x=950.

Shortening alone is NOT enough: the element is `anchor="middle"`, so
cutting 53.8 px of width only moves the right end left by 26.9 px — at
center 975 the advance gap to `WEEK VAN` would be 0.1 px (measured with
the edition's own `text_w`). Re-centering at 950 restores a healthy gap
while keeping every word of masthead information (the gloss still says
the same thing; `WEEKLY` replaces `EVERY WEEK`; the Dutch
`ELKE WEEK IN HET NEDERLANDS` and the full date line are untouched).

Geometry (SVG arithmetic, edition `text_w`, 17 pt Newsreader,
letter-spacing 1.7):
- Before: middle strip width 638.3, spans 655.9..1294.1; `WEEK VAN`
  starts 1267.3 → overlap 26.8 px.
- After: middle strip width 584.5, spans 657.8..1242.2; `WEEK VAN`
  starts 1267.3 → **gap 25.1 px** (advance). PDF span measurement
  (PyMuPDF, both PDFs): `WEEKLY` ends x=934.1 pt, `WEEK` starts
  x=950.6 pt → **16.5 pt clear ink gap** on baseline y=69.0 pt,
  identical in print and web.
- 2× crop `crop-p1-topstrip.png` (rendered from the new web PDF):
  the strip reads `VOL.8 … ELKE WEEK IN HET NEDERLANDS REAL DUTCH
  WEEKLY WEEK VAN 14 DECEMBER TOT EN MET 20 DECEMBER 2026` with clear
  daylight between the two WEEKs; nothing touches.
- `checks.py` updated: TOPSTRIP string updated, plus a hard gate —
  `TOPSTRIP gap to WEEK VAN 25.1 min 20` — so any future gloss change
  that closes the gap fails `checks.py` instead of shipping silently.
  (This is the local form of R2's tool-gap suggestion: `occlusion_audit`
  measures advance widths WITHOUT letter-spacing and cannot see this
  class of overlap; the new checks.py assertion + the PDF span-overlap
  scan below cover it.)
- Builder translation map updated to match (`map.json` entry 14:
  `…REAL DUTCH, EVERY WEEK` → `…REAL DUTCH WEEKLY`), so a
  re-application of the map reproduces the fix.

## Files changed (edition dir only)

- `content12.py:15` — gloss + center (the fix).
- `checks.py` — TOPSTRIP string + gap assertion (gate).
- `svg/p1-voorpagina.svg` — regenerated (only p1 changed; p2–p8 hashes
  identical to build 2: p2 `91e762d5…`, p3 `4753fdc6…`, p4 `99dc1664…`,
  p5 `e33a24be…`, p6 `273c5ad6…`, p7 `64155462…`, p8 `a6180366…`).
  New p1 hash `e4972416b4163c924da88403a06d33fb7c7ba7ca6d09cfc5d3b325924a31c6c4`.
- `2026-w51-nl-en.text.md` — re-exported; diff vs pre-fix is exactly
  one line (line 13, the gloss). 1,355 lines.
- `Lucerna-VOL8.pdf` / `Lucerna-VOL8.web.pdf` — re-rendered + re-slimmed
  (see below).
- `FIX2-LOG.md` (this file). `FIX-LOG.md` untouched. `ABSTRACT.txt`
  unchanged (SHA identical to build 2).

## Span-overlap scan (the critical gate — whole document, both PDFs)

New script `span_overlap_scan.py` (PyMuPDF spans; same page, same
baseline band, horizontal overlap > 0.5 pt). Validated on the pre-fix
PDFs first: it reproduces R2 exactly — **1 pair, 22.34 pt**,
`WEEK` (928.8–973.0) vs `WEEK` (950.6–994.8), p1, in both PDFs.
On the fixed PDFs: **0 overlapping pairs in the whole document,
print and web**. `occlusion_audit.py` (0 flags) is NOT relied on for
this class — it cannot see letter-spacing overlaps.

## Gates re-run (all on the final render)

| gate | result |
|---|---|
| run.py | TOTAL 150, 0 overflow (0 `OVERFLOW`/`TOO WIDE`) |
| checks.py | PASS — incl. new `TOPSTRIP gap to WEEK VAN 25.1 min 20` |
| freeze.py baseline (core self-reproduction) | 8/8 SVGs byte-identical; core integrity intact |
| freeze.py diff core vs edition, `--strict-cjk` | rc=1 (tool fails on ANY added CJK); added CJK = 9, all U+3000 (2 on p1, 1 each other page); added Latin = 446 — identical to build 2 |
| p8.py extract (edition P8) | noted set 150/150 |
| p8.py compare vs core | CLEAN, missing=[], extra_count=0, keydiff=[137, 138] exactly as sanctioned |
| occlusion_audit.py | selftest OK (all 6 planted classes fired), **0 flags**; core 0; NEW vs core 0 |
| boxtitle_check.py | 25 titles, 233 body lines, **0 DEFECT, 1 OBSERVE** (P4 `SPEELRONDE 16: NOG ONBEKEND` +40.5 px, inherited from core, core=40.5 — not fixed, per adjudication) |
| spill_sweep.py | 26 boxes, **0 SPILL, 73 OBSERVE** |
| style_check.py (print PDF + svg/) | rc=0; min font p1–p7 11.62 pt, p8 10.12 pt; badges 144 (A2 44 / B1 71 / B2 29), 0 mismatches; CJK in visible text 0 |
| pdf_edge_scan.py (edition dir) | 8 pages, **0 TOUCH, 0 NEAR** |
| D2 scan (`d2-scan.py`) | print **0**, web **0** adjacencies, 0 SPACE verdicts; core-print 69 (reference only, the core's Chinese layer) |
| Full 150-key token-aware check (R2's `keycheck_r2.py`, re-run) | log **byte-identical to R2's** — 100/149 fully grounded strict + 3 loose + adjudicated classes + Q150 DESIGN = 150/150 accounted for, 0 ungrounded |
| P8 last baseline (measured, SVG max non-footer text y) | **2551.30** (`38. stembus — stembus = ballot bus`), unchanged from build 2; footer clearance 44.70 px |
| Printed keys in print PDF (pdftotext, answers block) | answer numbers 1–150 all present, missing=[] |
| pdfinfo | both PDFs 8 pages, 1462.5 × 2025 pt |

## Slimming (builder's method re-applied, FIX-LOG.md §Measurements)

- Raw render: print 20,271,996 B, web 1,558,548 B.
- Print: `jpeg_passthrough.py` (A4×150 q80) → 437,727 B, then
  `font_dedup.py` → **406,548 B**.
- Web: `flate_to_jpeg.py` q80 only (never font_dedup on web) →
  **431,967 B** (27.7% of raw).
- Verification before installing: pdftotext raw vs slimmed
  byte-identical for BOTH PDFs, plain AND `-layout`; slimmed print vs
  web byte-identical, **52,861 B** (build 2 was 52,865 B — 4 B fewer
  from the shorter gloss, as expected).
- Web PDF thoroughly verified (the shipped artifact): text layer
  byte-identical to print; all 8 cards rendered from the WEB PDF at
  144 dpi and viewed clean (`card-web-*.png`); photos render properly
  with no visible compression degradation (Binnenhof, Westertoren,
  canal boat, Oranje 1912, bay, cyclists, books, pen); answers 1–150
  present. Card-by-card: P1 fixed strip, rest of page clean; P2 WIST
  JE DAT? box contains its last line, EN JIJ? box, four key words,
  exercises 11–28 fit; P3 articles, Dickens box, TOP 2000 IN CIJFERS
  box, photo, exercises 29–46 fit (word-box `stembus` wrap is a normal
  wrap); P4 clean apart from the inherited adjudicated title overflow
  (past the box edge onto blank paper, no overlap); P5 Serious
  Request / Wrapped / Robinson, ZO DOE JE MEE, EN JIJ?, bay photo,
  exercises 65–82 fit; P6 chart bars 41/29/18/12 with practice-data
  disclaimer in both languages, fatbike box, photo, exercises 83–100
  fit; P7 three level columns, PAS OP!, HET WOORD, BRIEVEN VAN LEZERS
  (Joris example + disclosure), photo, 8 golden sentences, VOL.9 band
  fit; P8 sections A–H, Lisa passage, model text (98 words), photo,
  all 150 answers in four columns ending 44.70 px above the footer
  rule; Q150 shows only its note by design.

## Render lock (protocol note)

Render driver `render_driver.sh` (agent `fix-nl-en-r2-dec08`, 5 s tight
foreground poll, 480 attempts) started 01:46:23Z behind zh-cn-ja /
nl-ko / nl-de / nl-zh-cn / nl-ru renders; at ~01:55:35Z the lock dir
existed EMPTY (no `owner.txt`, no `render.py`/`webpdf.py` running
anywhere, two drivers polling) — an orphaned lock, no live holder.
Verified no live holder, then removed the empty dir at 01:56:54Z
(rmdir only; never touched a live holder's lock); my driver claimed
the lock 01:56:55Z, render.py rc=0, webpdf.py rc=0, lock released
01:58:06Z. Raw renders kept in scratch (`raw-print.pdf`,
`raw-web.pdf`).

## New SHAs (final, slimmed)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-nl-en.text.md` | 55,676 | `b093de3534f8fdee865aed9087122d7f18e97b66369d1e11ed07b0c1437526da` |
| `Lucerna-VOL8.pdf` (print, slimmed) | 406,548 | `c5849f3e3073f758c8154cb82f405ddc3526731f5be2eb2473a5543c3fcd7a4e` |
| `Lucerna-VOL8.web.pdf` (web, slimmed) | 431,967 | `4a2c8888e0f39923ae1e8b5daa4e0c24484b81733f4d648b5190f3d232a3f557` |
| `ABSTRACT.txt` | 485 | `acc823761c375c5d9f7d88a43778cca71102632374908fc050b4594d495cbf24` (unchanged) |

## Handoff for R3

Fix is in-map and minimal (one line of source + one gate assertion).
R3 should re-verify: the P1 top strip (crop + span scan), the new SHAs
above, and that no other page changed (p2–p8 SVG hashes identical to
build 2). Nothing published, committed, or pushed.
