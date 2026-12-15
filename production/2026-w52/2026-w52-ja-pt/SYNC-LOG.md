# SYNC-LOG — 2026-w52-ja-pt

- 2026-12-14: core-ja FINAL round4 four SHA verified on disk against
  dispatch (text 2350bdcd…, print 26867896…, web 74f12d2b…,
  ABSTRACT 6552c768…; byte counts match). TO-FILL 5, Kōhaku
  red 21 + white 21 + 2 specials, Q31 key A = 42.
- Copied core sources/assets/cards/svg; Portuguese explanation layer
  applied by count-verified string map
  (scratch-fanout-ja-pt/map.json, 254 entries / 495 replacements,
  longest-old-first, two-phase verify-then-write). Japanese target
  text untouched; every fix cycle re-applied from fresh core sources
  through the map, never hand-edited in place.
- Furniture follows W51 ja-pt: footer `Lucerna　SEMANÁRIO JAPONÊS
  VOL.9　Texto em japonês — explicações em português` (two U+3000
  separators, so freeze --strict-cjk adds 0), `Página {n} de 8`,
  gloss prefix `Nota — `, PDF names `Lucerna-VOL9-JA-PT.pdf` /
  `Lucerna-VOL9-JA-PT-web.pdf`. Layer markers off (identity
  overrides in bslib4.py): Japanese Han routes to the JP face,
  Portuguese to Newsreader; no SC face.
- Portuguese conventions: tu imperatives (`Escreve… envia-as`),
  dates `20 de dezembro`, Portuguese number format in the
  explanation layer (45.473 / 20,8% / 2,7 vezes / 21,0975 km),
  corresponding to the frozen answer keys printed in core format
  (45,473 / 20.8 / 21.0975). Japanese terms quoted with 「…」;
  «…» only around Latin text (no «+CJK ink overlap).
- Fix cycles during self-proofread:
  1. P1 quiz instruction U+3000 separator replaced with a full stop
     (freeze added-CJK 2 → 1).
  2. P7 gloss bridge shortened (`冬至 solstício`) so the bridge wrap
     no longer splits 見上げる / leaves a bare separator.
  3. Footer third U+3000 replaced with an em dash (freeze
     added-CJK 1 → 0, strict pass).
- TO-FILL 5 preserved verbatim, same order; no facts invented.
- No insert/commit/push performed by the builder; weekly-direct
  untouched.
- Render: first lock claim 2026-12-14T19:07:20Z (available
  1704 MB) killed by a tool timeout during render.py, own lock
  released; final claim 21:15:29Z (available 811 MB), chain
  render.py → webpdf → jpeg_passthrough → font_dedup →
  flate_to_jpeg q80 done 21:28:34Z, lock released. Print
  709,733 B, web q80 1,352,241 B (render diff 0.000076, q80 kept).
- Gates green: freeze baseline 8/8, freeze --strict-cjk added
  CJK 0, p8 CLEAN keydiff [137,138,139,140], occlusion 0,
  boxtitle 0, spill 0, head PASS, pdftotext print=web
  53,304 B, 8 pages each, JP faces only (no SC), 8 cards viewed.
- Scratch large intermediates deleted after build; map, scripts
  and gate logs kept in scratch-fanout-ja-pt.

- 2026-12-15 takeover fix: round2's 8 defects verified fixed in source
  + map (make_map_pt.py/map.json), SVG byte-identical on rebuild,
  text re-export identical (38,769 B). Same-class sweep clean.
  Re-rendered 8 cards + print (709,865 B) + web q80 (1,352,371 B,
  diff 0.000076) under lock 18:18:16Z avail 1663 MB, released
  18:24:28Z. Gates all green (freeze CJK 0, p8 CLEAN keydiff
  [137-140], occlusion/boxtitle/spill 0, pdftotext print=web
  53,537 B, JP faces only, TO-FILL 5). No insert/commit/push;
  not self-certified FINAL — fresh independent round required.
