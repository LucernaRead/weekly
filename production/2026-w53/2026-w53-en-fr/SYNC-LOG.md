# SYNC-LOG — 2026-w53-en-fr (builder)

- 2026-12-21: brief received; SOP (weekly-direct), brief-fanout-builder,
  trend-en, core-en KIT, en-de KIT (same family, FINAL) and ja-fr KIT
  (French furniture) read in full; W52 en-fr KIT consulted for French
  furniture/badge/Note prefix. Core four SHA recomputed — all match
  KIT/dispatch (text b3017ca0… 52,945 B; print eeff3427… 805,937 B;
  web b3535452… 355,971 B; ABSTRACT 9b8e281a… 467 B). Edition dir +
  scratch-fanout-en-fr created; core copied in (core text/PDFs/proofreads
  not carried over; assets incl. unused wembley.jpg copied as in core).
- French explanation layer written natively via map.json (172 entries,
  342 replacements, count-verified two-phase apply_map.py; quoted-literal
  replacements only, so English core text/stems/keys untouched).
  Furniture/badge/Note — prefix/footer/PDF naming per W52 en-fr precedent.
- Build: TOTAL 150, MODEL 94, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE on first build; P8-keys end y=2552/2560,
  P6-main y=2555/2560. Noted set 73/150 = core, no note-length
  print-status flips.
- Gates: freeze baseline 8/8 byte-identical, freeze diff added Latin 336
  (French layer), added CJK 16 all U+3000 (removed strings verified
  explanation-layer only), p8 compare CLEAN keydiff=[], occlusion
  0 flags (selftest OK), boxtitle 0/0, spill 0 SPILL.
- .text.md exported from build sources (French header, Note — gloss
  prefix, registry answers appended); TO-FILL = 8 boxes verbatim (T1–T8).
  ABSTRACT.txt French single line, no ASCII double quotes, 436 B.
- Render: two renders under the atomic lock, owner.txt verified own
  before render and before release, own lock released after
  render+webpdf+q80; no other agent's lock touched, no stale lock
  removed. Second render claimed with 0 waits, available 1,768 MB
  ≥ 500 MB. render.py + webpdf.py (svg/ dir) + flate_to_jpeg q80 both
  PDFs: print raw 4,743,197 → 814,105 B, web raw 1,266,665 → 364,140 B.
  pdftotext print/web/raw all byte-identical (51,882 B). Render diff
  worst print 0.000102, web 0.000293 (≤0.0005, q80).
- Self-proofread round 1 found one defect (P8 Q128 note in English,
  outside the map), fixed, rebuilt, re-rendered, gates re-run green;
  zero issues remaining. All 8 cards viewed clean. Not a FINAL
  certification.
- Core-en untouched; no insert/commit/push/git; index.json and
  weekly-direct untouched; no other edition touched.
