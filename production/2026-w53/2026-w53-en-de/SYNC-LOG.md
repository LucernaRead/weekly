# SYNC-LOG — 2026-w53-en-de (builder)

- 2026-12-21: brief received; SOP (weekly-direct), brief-fanout-builder,
  trend-en, core-en KIT + proofread-round6-independent (FINAL), W52 en-de
  KIT read in full. Core four SHA recomputed — all match KIT/dispatch
  (text b3017ca0… 52,945 B; print eeff3427… 805,937 B; web b3535452…
  355,971 B; ABSTRACT 9b8e281a… 467 B). Edition dir + scratch-fanout-en-de
  created; core copied in (core text/PDFs/proofreads/cards/svg not carried
  over; assets incl. unused wembley.jpg copied as in core).
- German explanation layer written natively via map.json (171 entries,
  341 replacements, count-verified two-phase apply_map.py; quoted-literal
  replacements only, so English core text/stems/keys untouched).
  Furniture/badge/HINWEIS prefix/footer/PDF naming per W52 en-de precedent.
- Build: TOTAL 150, MODEL 94, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE on first build; P8-keys end y=2532/2560,
  P6-main y=2555/2560. Noted set 73/150 = core, no note-length
  print-status flips.
- Gates: freeze baseline 8/8 byte-identical, freeze diff added CJK 30 all
  U+3000 (removed strings verified explanation-layer only), p8 compare
  CLEAN keydiff=[], occlusion 0 flags (selftest OK), boxtitle 0/0,
  spill 0 SPILL.
- .text.md exported from build sources (German header, HINWEIS gloss
  prefix, registry answers appended); TO-FILL = 8 boxes verbatim (T1–T8).
  ABSTRACT.txt German single line, 520 B.
- Render: driver claimed lock after 26×2 s polling (available 2,345 MB
  ≥ 500 MB), owner.txt verified own before render and before release,
  released own lock after render+webpdf+q80; no other agent's lock
  touched, no stale lock removed. render.py + webpdf.py (svg/ dir) +
  flate_to_jpeg q80 both PDFs: print raw 4,742,580 → 813,488 B,
  web raw 1,266,051 → 363,526 B. pdftotext print/web/raw all
  byte-identical (51,736 B). Render diff worst print 0.000102,
  web 0.000293 (≤0.0005, q80).
- All 8 cards viewed clean. Proofread round 1 (builder): zero issues;
  not a FINAL certification.
- Core-en untouched; no insert/commit/push/git; index.json and
  weekly-direct untouched; no other edition touched.
