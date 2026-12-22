# SYNC-LOG — 2026-w53-en-nl (builder)

- 2026-12-21: brief received; SOP (weekly-direct), brief-fanout-builder,
  core-en KIT, W53 en-de KIT (sibling precedent), W52 en-nl KIT and
  tools/tables.py furniture nl output read in full. Core four SHA
  recomputed — all match KIT/dispatch (text b3017ca0… 52,945 B; print
  eeff3427… 805,937 B; web b3535452… 355,971 B; ABSTRACT 9b8e281a…
  467 B). Edition dir + scratch-fanout-en-nl created; core copied in
  (core text/PDFs/KIT moved to scratch core-copies/, core proofreads not
  carried over; assets incl. unused wembley.jpg copied as in core).
- Dutch explanation layer written natively via map.json (175 entries,
  345 replacements, count-verified two-phase apply_map.py; quoted-literal
  replacements only, so English core text/stems/keys untouched).
  Furniture/badge/Uitleg prefix/footer/PDF naming per tables.py furniture
  nl + W52 en-nl precedent.
- Build: TOTAL 150, MODEL 94, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE; P8-keys end y=2552/2560, P6-main y=2555/2560.
  Noted set 73/150 = core, no note-length print-status flips.
- Gates: freeze baseline 8/8 byte-identical, freeze diff added Latin 339
  (all Dutch), added CJK 16 all U+3000 (removed strings verified
  explanation-layer only), p8 compare CLEAN keydiff=[], boxtitle 0/0,
  spill 0 SPILL, style_check rc=0, pdf_edge_scan 0 TOUCH/0 NEAR.
  Occlusion first build 1 TEXTX (P1 top strip overlap) — week line
  shortened, rebuilt, re-audited 0 flags (selftest OK).
- .text.md exported from build sources (Dutch header, Uitleg gloss
  prefix, registry answers appended); TO-FILL = 8 boxes verbatim (T1–T8),
  marker order identical to core. ABSTRACT.txt Dutch single line, 497 B.
  Excerpt seed (en family) recorded in KIT; not published by this builder.
- Render ×2 (initial + after three Dutch wording fixes): lock claimed by
  atomic mkdir after 0 waits both times (available 1,316 MB, then
  2,397 MB, both ≥ 500 MB), owner.txt verified own before render and
  before release, own lock released after render+webpdf+q80; no other
  agent's lock touched, no stale lock removed. Final: print raw
  4,739,164 → 810,072 B, web raw 1,262,639 → 360,114 B. pdftotext
  print/web/raw all byte-identical (51,565 B). Render diff worst print
  0.000102, web 0.000293 (≤0.0005, q80).
- All 8 cards viewed clean (P2/P7 re-viewed after wording fixes).
  Proofread round 1 (builder): issues found and fixed as above, zero
  issues in the final round; not a FINAL certification.
- Core-en untouched; no insert/commit/push/git; index.json and
  weekly-direct untouched; no other edition touched.
