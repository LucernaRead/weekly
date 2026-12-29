# SYNC-LOG — 2027-w01-de-ja

- 2026-12-28: copied core-de to 2027-w01-de-ja (core four SHA verified
  against core KIT §8, text 1da8cb8e…); stale core PDFs/text/proofread
  rounds/KIT/gates removed from the copy (core originals untouched).
- Explanation layer rewritten natively in Japanese via scratch
  map.json (168 rules / 399 replacements, two-phase count-verified
  apply; furniture verbatim from W53 de-ja, VOL.10→11) + fix1 note
  shortenings + fix2 P6 chart-label restore. German core layer frozen;
  svglib.py verbatim from W53 de-ja (JP face index 0, kern-off CJK
  measurement, kinsoku, D2 advance), _D5_READER="cjk".
- Built in scratch copy (scratch-fanout-de-ja/build/), outputs copied
  back; rendered under render.lock.d (own lock, avail ≥2804 MB,
  released after marker check). Web PDF via tools/webpdf.py; print
  flate_to_jpeg q80 + font_dedup; web q80. One quota-killed render
  attempt re-run clean after freeing own scratch raws.
- Gates: run TOTAL 150 zero warnings; verify rc=0; freeze baseline
  8/8, diff added CJK 2,403 (Japanese layer); p8 CLEAN keydiff=[150];
  occlusion 0; boxtitle 0 DEFECT; spill 0 SPILL; pdftotext print=web
  byte-identical 46,765 B; pdffonts JP only, no SC; 8 cards viewed.
- TO-FILL: 12 items / 18 markers carried verbatim from core.
- Not published: no insert/commit/push, index.json untouched.
  Awaiting independent proofread (builder round 1 only, not FINAL).
