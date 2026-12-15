# SYNC-LOG — 2026-w52-ko-zh-cn

- Source: core-ko round-3 FINAL (2026-12-14). Core four SHA recomputed
  before work and matched dispatch exactly (text 39,888 B cd5d8747…;
  print 725,160 B 13fff154…; web 1,494,217 B ac66fdc6…; ABSTRACT
  320 B 491789d0…).
- Korean core layer frozen verbatim: Hangul multiset per page in SVG
  text identical core vs edition (P1 1292, P2 1362, P3 1328, P4 1080,
  P5 1287, P6 1069, P7 1023, P8 1293; diff empty every page).
- Explanation layer is Simplified Chinese in the core; this edition
  applies the defect-class sweep to that layer (57 map entries / 61
  replacements, count-verified two-phase; scratch map.json +
  apply_map.py) and rewrites ABSTRACT.txt natively. See WEEKLY-KIT.md
  "Defect-class sweep" for per-class counts.
- svglib.py: run advance and text_w now use unkerned per-char widths
  (CairoSVG draws unkerned; PIL/raqm kerned width under-advanced the
  next run at CJK boundaries). Boundary ink scan: core worst
  -2.45pt, this edition worst -0.17pt (3,050 boundaries).
- TO-FILL: 7 markers carried verbatim, same dates/order as core.
- No insert / commit / push; weekly-direct untouched.
