# SYNC-LOG — 2026-w52-en-de (builder)

- 2026-12-14: brief received; SOP, brief-fanout-builder, trend-en, core-en
  KIT, W51 en-de KIT read in full. Core FINAL (round 3) four SHA recomputed —
  all match dispatch (text 0702756b… 55,236 B; print cdeebdc7… 802,322 B;
  web 90f8080c… 352,405 B; ABSTRACT 73979a9c… 439 B). Edition dir +
  scratch-fanout-en-de created; core copied in (core text/PDFs/proofreads
  moved to scratch core-reference/, nothing deleted).
- German explanation layer written natively via map.json (163 entries,
  count-verified two-phase apply_map.py; quoted-literal replacements only,
  so English core text/stems/keys untouched). Furniture/badge/HINWEIS
  prefix/footer/PDF naming per W51 en-de. tables.py furniture errors for
  2026-W52 (no VOL allocated in volumes.json); VOL.9 from core/dispatch.
- Build: TOTAL 150, MODEL 90, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE
  TOO WIDE on first build; P8-keys end y=2552/2560 (same as core), P1-headline
  1828/1828. Registry keydiff vs core []; noted set 75/150 = core, no
  note-length print-status flips.
- Gates: freeze baseline 8/8 byte-identical, freeze diff added CJK 20 all
  U+3000 (removed strings verified explanation-layer only), p8 compare CLEAN
  keydiff=[], occlusion 0 flags (selftest OK), boxtitle 0 DEFECT/0 OBSERVE,
  spill 0 SPILL.
- .text.md exported from build sources (German header, HINWEIS gloss prefix);
  TO-FILL = 7 markers verbatim. ABSTRACT.txt German single line, 500 B.
- Render: first driver SIGTERM-killed while polling (no lock touched);
  second driver (2 s poll) claimed lock 14:26:18Z, available 1,876 MB,
  released own lock 14:28:19Z. render.py + webpdf.py (svg/ dir) +
  flate_to_jpeg q80 both PDFs: print raw 4,406,366 → 809,526 B, web raw
  1,276,229 → 359,587 B. pdftotext print/web/raw all byte-identical
  (46,018 B). Render diff worst print 0.000187, web 0.000293 (≤0.0005, q80).
- All 8 cards viewed clean. Proofread round 1 (builder): zero issues in final
  round; not a FINAL certification.
- Core-en untouched; no insert/commit/push; index.json and weekly-direct
  untouched; no other edition touched.
