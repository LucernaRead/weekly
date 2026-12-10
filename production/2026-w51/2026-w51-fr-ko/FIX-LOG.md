# FIX-LOG — 2026-w51-fr-ko (fix round, 2026-12-10)

Fix agent for independent proofread round 2 (verdict NOT FINAL — 1 issue,
coordinator-verified). The one issue is fixed, the whole edition re-rendered,
all mechanical gates re-run green. Ready for a fresh full proofread round
(round 3) before any publish. No insert, no commit, no push, no index.json
change. Core-fr untouched (read-only).

Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-fr-ko-dec09/`
(all render intermediates there; never /tmp. Pre-fix SHAs + pre-fix SVGs in
`scratch-fix-fr-ko-dec09/pre-fix/`; unslimmed web PDF kept as
`scratch-fix-fr-ko-dec09/build/La-Lucerna-VOL8-fr-ko-web.tmp.pdf`.)

## The issue (proofread-round2.md §1)

P5, right column, "LE CINÉMA DU MERCREDI" box — the Korean gloss
(`expl.py:136`, `cine_note`):

> `12월 16일 수요일 개봉; « Avengers : Doomsday »와 « Dune : troisième partie ».`

wrapped so the closing `».` sat alone on its own line (2× crop confirmed).
Same defect class the builder already fixed three times in this edition's P8
keys (r2→r5: lone `.` / `)` line-starts). Korean-layer only; no French text
involved.

## Root cause

The renderer's `wrap()` tokenizes `».` as one token (both chars are Latin,
ord < 0x2E80, so they accumulate into one word buffer). Line 2 filled to
365.6 / 378.5 px with `… troisième partie`, leaving only 12.9 px — the 15.6 px
`».` token did not fit and wrapped alone to line 3. Simulation with the
edition's own `wrap()` reproduces the shipped layout exactly (3 lines,
widths [313.1, 365.6, 15.6]).

## The fix (in-map rewording, same method as the builder's three P8 fixes)

`expl.py:136` `cine_note` reworded — titles first, date last, so the note ends
with a Korean word and the closing guillemet stays attached to its title:

> `« Avengers : Doomsday »와 « Dune : troisième partie », 12월 16일 수요일 개봉.`

Meaning preserved: both films, Wednesday 16 December opening. All facts kept
(both titles verbatim with French ` : ` spacing, date, weekday); only the
order changed. Simulation-first with the renderer's own `wrap()` (kind
"sans", size 20, max_w 378.5 = CW − 44): **2 lines, no orphan**,
widths [330.2, 367.8], slack 10.7 px. Rejected alternatives, all simulated:
dropping 수요일 (keeps 2 lines but loses the weekday), em-dash variants
(strand a lone `.`), `12월 16일(수)` (still orphans `».`). No renderer change;
the note was fixed in-map, never by changing the renderer.

## Rebuild (build r6, 2026-12-10 ~06:36–06:47 UTC)

- `run.py` in the scratch build copy: exit 0, TOTAL 150 (A2 51 / B1 76 / B2 23),
  zero overflow warnings. SVG diff vs r5: **only `svg/p5-jeunesse.svg`
  changed** (all other 7 pages byte-identical).
- New p5 SVG note lines (extracted from the shipped SVG, y 1845.75 /
  1873.75): `« Avengers : Doomsday »와 « Dune :` /
  `troisième partie », 12월 16일 수요일 개봉.` — exactly the simulation.
- `render.py` under the shared render lock (claimed 06:38:22Z as
  `w51-fix-fr-ko`, released after the render). One misstep, no harm: the
  first render ran with the build copy's `render.py` still carrying the
  edition-dir hardcoded `BASE`, so it re-rendered the r5 SVGs into the
  edition dir — the print PDF came back byte-identical (SHA 3331ddb6…) and
  all 8 cards byte-identical to the builder's r5 cards, verified by hash
  comparison; the builder's own workflow patches `BASE` to the build dir
  (their `build/render.py:9`), which I then did too and re-ran. Second
  render: only `cards/p5-jeunesse.png` differs from r5; p1–p4, p6–p8
  byte-identical. Pixel diff of the p5 card is confined to the note area
  (bbox x 1461–1829, y 1828–1902).
- Memory gate: held (≥500 MB available) for the render; one dip to ~190 MB
  while other agents worked forced a wait — the render started only after
  available memory recovered to 572 MB.
- `.text.md` re-exported with the core exporter
  (`scratch-core-fr-dec07/export_fr_w51.py`): exit 0, 550 entries, 150
  exercises; diff vs r5 `.text.md` is exactly one line (675, the cine_note);
  item 150 intact.
- Web PDF: `webpdf.py` → tmp 1,625,093 B (52,037 text bytes) →
  `flate_to_jpeg.py --quality 80` → slimmed 686,203 B. No tmp web PDF
  shipped into the edition dir.

## New 4 SHAs (re-verified in the edition dir after shipping)

- text `6ca403423b2c71aca10256e12448dde8b7e2c4be6c41e3c086d95d3d442004be` —
  51,714 B (byte count unchanged: the rewording only moves the same
  characters; separators total the same 5 bytes)
- print `1185efa4a3d5162acb16e0cc727d3ee9bfc95e91ed5d966d7e13f8366e704cb7` —
  17,079,854 B, 8 pages, 1462.5 × 2025 pts
- web `5139851aff448e3bde12d67ee39b4f089b85acc546c8c9f9239c5c8bfc72f563` —
  686,203 B, 8 pages
- ABSTRACT `7ad939e396b8dc675a386b1e98fd056090b60694fbc0a972b25cf4d2eae49eea` —
  343 B (unchanged)

Pre-fix SHAs (r5): text `f9d3c981…` / print `3331ddb6…` / web `37dbc5b8…` /
ABSTRACT `7ad939e3…` (unchanged).

## Gates re-run — all green (on the r6 build)

- `run.py`: exit 0, TOTAL 150, 0 overflow/too-wide; flow ends identical to r5
  (P5-main 1369/2560; P8-keys 1921/2560).
- `freeze.py diff` vs core-fr: TOTAL added CJK **2,687** / Latin **268** —
  identical to r5.
- `p8.py compare`: **CLEAN** (121/150 noted both sides, missing=[],
  extra_count=0, keydiff=[150]).
- `occlusion_audit.py`: selftest 6/6, real audit **0 flags**.
- `checks.py`: **PASS**.
- Three-way check (registry vs core / vs printed P8 / key-in-article):
  **THREE_WAY PASS** ((a) 149/150, #150 translated writing label only; (b)
  149/150, #150 short label only; (c) 28 checked, 0 missing; ex. 71 key
  `Dune` unchanged).
- Print/web text layer: **byte-identical** (52,037 B each).
- Web slim: 7/7 JPEG (pdfimages), 7/7 DCTDecode, 0 Flate (pikepdf); render
  diff (PyMuPDF 100 dpi, pre-slim vs slimmed) worst MAE **0.000206** (P1),
  all ≤ 0.0005; P8 min font **11.25 pt** print and web.
- Korean fonts (`pdffonts`, print + web): **24 CJKkr faces each, 0 SC/JP/TC**.
- Hanja scan (all 8 new SVGs' rendered `<text>` + new `.text.md`):
  **0 Hanja**. Only known non-defects: `三色蛾` in the moth brand SVG
  `<title>` (1× in p1 raw SVG, 0× in rendered text — same adjudication as
  W50 fr-ko), `九` in the `expl.py` docstring only.
- P8 keys wrap scan: unchanged from r5 (0 bad line-starts on all 8 groups;
  the fix touched only the P5 note).

## P5 visual check

2× crop of the cinema box (`scratch-fix-fr-ko-dec09/p5-cinema-box-2x.png`):
the note now reads on two lines — `« Avengers : Doomsday »와 « Dune :` /
`troisième partie », 12월 16일 수요일 개봉.` — no orphan, no overflow, box
layout intact, the French film list above untouched.

## Unresolved items

1. **Fresh full round-3 proofread still required before any publish** (this
   fix is NOT FINAL by itself).
2. `append_answers.py` fullwidth-`（` bug: NOT re-run in this round (the
   `.text.md` was exported with the core exporter, which writes the whole
   file; item 150 verified intact). The warning stands for any future
   re-export.
3. No insert/commit/push done; index.json untouched; core-fr untouched.
