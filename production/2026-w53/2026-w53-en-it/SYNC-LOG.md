# SYNC-LOG — 2026-w53-en-it (builder)

- 2026-12-21: brief received; SOP (weekly-direct), brief-fanout-builder,
  trend-en, core-en KIT, en-fr KIT (same family, published) and it-en KIT
  (Italian furniture) read in full; W52 en-it KIT/sources consulted for
  Italian furniture/badge/Nota prefix/type names, tables.py furniture it
  --target en checked. Core four SHA recomputed — all match KIT/dispatch
  (text b3017ca0… 52,945 B; print eeff3427… 805,937 B; web b3535452…
  355,971 B; ABSTRACT 9b8e281a… 467 B). Edition dir +
  scratch-fanout-en-it created; core sources + assets copied in (core
  text/PDFs/proofreads not carried over; assets incl. unused wembley.jpg
  copied as in core).
- Italian explanation layer written natively via map.json (173 entries,
  345 replacements, count-verified two-phase apply_map.py; quoted-literal
  replacements only, so English core text/stems/keys untouched).
  Furniture/badge/Nota — prefix/footer/PDF naming per tables + W52 en-it
  precedent; translation scope mirrors en-fr.
- Build: TOTAL 150, MODEL 94, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE on first build; P8-keys end y=2552/2560,
  P6-main y=2526/2560. Noted set 73/150 = core, no note-length
  print-status flips.
- Gates: freeze baseline 8/8 byte-identical, freeze diff added Latin 332
  (Italian layer), added CJK 15 all U+3000 (removed strings verified
  explanation-layer only), p8 compare CLEAN keydiff=[], occlusion
  0 flags (selftest OK), boxtitle 0/0, spill 0 SPILL.
- .text.md exported from build sources (Italian header, registry answers
  appended); TO-FILL = 8 boxes verbatim (T1–T8). ABSTRACT.txt Italian
  single line, no ASCII double quotes, 437 B.
- Render: one render under the atomic lock, owner.txt verified own
  before render and before release, own lock released after
  render+webpdf+q80; no other agent's lock touched, no stale lock
  removed. Claimed with 0 waits, available 2,507 MB ≥ 500 MB.
  render.py + webpdf.py (svg/ dir) + flate_to_jpeg q80 both PDFs:
  print raw 4,739,788 → 810,696 B, web raw 1,263,272 → 360,747 B.
  pdftotext print/web/raw all byte-identical (51,494 B). Render diff
  worst print 0.000102, web 0.000293 (≤0.0005, q80).
- Self-proofread round 1: zero issues found, no fix round; all 8 cards
  viewed clean. Not a FINAL certification.
- Core-en untouched; no insert/commit/push/git; index.json and
  weekly-direct untouched; no other edition touched.
