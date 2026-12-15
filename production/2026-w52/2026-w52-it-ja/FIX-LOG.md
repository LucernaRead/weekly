# FIX-LOG — 2026-w52-it-ja

## 2026-12-14 — D-1 fix (round-2 independent proofread, NOT FINAL -> fixed)

Defect: P1 IN BREVE / SCI, `（4ページ）` — the digit 4 overlapped the
ink of `（` (origin advance 10.50 pt at 15 pt = 0.70 em, bbox gap
-4.5 pt), while `（3ページ）` / `（6ページ）` in the same box were
full-width (15.00 pt).

Root cause (not kinsoku): measurement/renderer kern mismatch in
`svglib.py`. PIL/raqm applies the CJK faces' OpenType kern pairs
(small kana, punctuation) in `getlength`, compressing a CJK run by
up to ~0.3 em (the SCI line's CJK run measured 294.02 instead of
300.00 SVG units). CairoSVG does not kern: it advances every CJK
glyph a full 1.0 em (verified in the pre-fix print PDF: 3,375
CJK->CJK advances at exactly 1.0 em; the `（` itself sat on the
full-width grid). The following Latin run was therefore placed at
the kern-compressed x, on top of the last CJK glyph. The same
under-measurement fed `wrap()` line widths. The builder's D2 scan
(bbox gap > 1 pt) could not see the negative-gap junction.

Fix: `svglib.py` gains `_measure()` — CJK-face runs (`serif`/`sans`
classes) are measured with `features=["-kern"]` so measurement
matches the renderer; Latin classes keep the existing measurement
(core layout parity). All four `getlength` call sites (`text_w`,
`Page.text` total/run/leading-space widths) go through it. No
content strings changed; Italian core layer untouched.

Side effect (correct reflow): P1 SANREMO item rebreaks one char
earlier (`...とサ` / `ンタマレーア...`) because its first line's
true width (19 x 20 = 380) exceeds the 378.5 inner width; it had
previously fit only under kern-compressed measurement (377.19) and
rendered 1.5 units over. Line count unchanged. All other pages:
text-node sequence identical to pre-fix, only run x positions after
CJK runs shift right to the true grid.

Verification (logs in scratch-fix-it-ja-d1/):
- Junction scan (print PDF, origin advance / size, negative gaps
  included): 268 CJK->Latin junctions, min 1.000 em (pre-fix min
  0.700 em, next 0.846 em); `（`->`4` now 15.00 pt = 1.000 em, same
  as `（3` / `（6`; 0 junctions < 0.95 em.
- `run.py` + `dump_reg.py`: TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO
  WIDE / NOSPACE; head_check PASS; kinsoku scan 0 flags.
- Render under render.lock.d (claimed 2026-12-14T15:25:30Z,
  available 1569 MB, released 15:27:52Z, own lock only). 8 pages,
  1462.5 x 2025 pt. Print fat 5,037,576 B -> flate_to_jpeg q80
  4,086,951 B -> font_dedup 669,248 B. Web fat 1,512,198 B ->
  flate_to_jpeg q80 809,533 B. Render mean-abs-diff worst page:
  print 0.000044, web 0.000311 (gate <= 0.0005, q80, no q85).
- pdftotext print == web byte-identical (plain 51,545 B, layout
  107,011 B); fat == slim byte-identical both modes.
- occlusion_audit: 0 flags, NEW vs core 0 (selftest OK).
  boxtitle_check: 25 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
  spill_sweep: 29 boxes, 0 SPILL, 99 OBSERVE.
  p8.py compare: CLEAN, 150 = 150, missing=[], extra_count=0,
  keydiff=[].
  freeze.py diff rc=0: added CJK 4,059, added Latin 233 (unchanged
  totals vs pre-fix).
- pdffonts print/web: CJKjp subsets only, 0 CJKsc.
- P8 min answer font 9.75 pt; last answer baseline 1910.68 pt =
  2547.58 SVG units (unchanged).
- P1 IN BREVE card crop inspected at 3x: `（4ページ）` cleanly
  separated, matching `（3ページ）` / `（6ページ）`
  (scratch-fix-it-ja-d1/crop-inbreve-after.png).
- Core-it four SHA re-verified unchanged; TO-FILL 11 markers
  byte-identical to core sites; ABSTRACT unchanged (Japanese,
  single line, no ASCII double quote).

New four SHA (see WEEKLY-KIT.md): text
`74488a60cad191aee749b6535a2e8370d3e4ebd85d9e0eb981026c4c05d86d80`
50,837 B; print
`9c9abf3d24a6651eac8ee18188320eea3957733f41c64505511c85ffa216f5d8`
669,248 B; web
`fb83f42c7b47d1fa6747052e8d1f420f12f92325f420c50744e71b4e9e9916bb`
809,533 B; ABSTRACT
`b8a80ea15ff737f4629d0ea3fd7f2a6d3b3f498a428159f009b3b862ccd80396`
399 B (unchanged).

No insert/commit/push. Awaiting a fresh full independent proofread
round.
