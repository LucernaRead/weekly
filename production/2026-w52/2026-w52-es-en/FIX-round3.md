# FIX-round3 — W52 es-en (VOL.9), after PROOFREAD-round2 (NOT FINAL, 2 issues)

Fixer round 3, 2026-12-14. Not self-certified FINAL; a fresh full
independent proofread round is still required. No insert/commit/push;
weekly-direct untouched. Spanish core layer byte-identical (edits are
English explanation substrings only, count-verified before writing);
TO-FILL 10 spots verbatim identical to core (source list compared);
29-N proclamation wording unchanged; 150 exercises.

## Fixes
1. P5 fact box + P8 answer notes 65/79/128: "56% would give
   second-hand" -> "56% are considering giving second-hand presents"
   (box: "(Milanuncios/Appinio; considering second-hand presents)"),
   matching Spanish "se plantea regalar algo de segunda mano".
   Locations: content56.py box + notes 65, 79; content8.py note 128.
2. P3 gloss: "el presentimiento, a foreboding" -> "el presentimiento,
   a premonition (a feeling)" (content34.py), neutral as in the
   article's corazonada example.

## Same-class sweep (modality/strength, gloss-vs-example)
- All English modal strings swept (would/will/might/may/must/plan/
  consider/intend/hope/want/should/could): remaining "would" is only
  "me gustaría = I would like" (polite conditional, correct); "will"
  only future-simple glosses (sorteará/cenaré/escribiremos, correct);
  "must" only hay que / "you must negotiate" (correct strength).
- All percentage/survey notes swept vs Spanish: 8.6% OCU rise, 42.7%
  18-24s look on social media, 31% uses AI, 73% still goes to a real
  shop, 70.4% clothes or accessories — all match source strength.
- All gloss/bridge lines diffed vs core Chinese layer: no other
  negative-connotation or example-contradicting gloss (la ilusión
  excitement, colapsar to crash, agotado sold out all match context).

## Rebuild and gates
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE; by page
  10/18/18/18/18/18/12/38; A2 48 / B1 74 / B2 28; model 89 words.
  P5-main flow 1293/1560, P3-main 1495/1560, P8-keys 2534/2560
  (was 2502). P8 entry 150 baseline PDF y=1888.61pt (SVG 2518.1);
  lowest answer baseline entry 75, PDF y=1914.03pt (SVG 2552.0),
  footer rule SVG 2596, clearance 44.0px.
- p8.py compare: CLEAN, core 150 / edition 150 noted, missing=[],
  extra_count=0, keydiff=[137, 138] — note set equal.
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 47 titles, 332 body lines, 0 DEFECT, 0 OBSERVE,
  1 marginal (same P5 "Presents in figures" title as round 2).
  spill_sweep: 38 boxes, 168 candidates, 0 SPILL.
- freeze.py diff: 473 added Latin strings (English layer + re-wraps),
  added CJK 9, all U+3000; 0 CJK ideographs visible.
- Render: lock claimed 2026-12-14T16:46:22Z, available 1071MB
  (>=500MB gate), own lock released, rc=0. Cards P3/P5/P8 viewed:
  fixed lines clean, no overflow/overlap/footer intrusion.
- Print/web PDFs 8 pages each; pdftotext plain and -layout
  byte-identical print vs web, 54,991 B plain. Web text layer present.
- flate_to_jpeg q80 both PDFs (raw print 1,043,122 -> 466,233;
  raw web 420,349 -> 283,078); render diff (100dpi mean abs,
  raw vs q80): print 0.000015, web 0.000037 — both <= 0.0005, q85
  not needed. Text layer byte-identical (pdftotext above).
- style_check rc=0 (8 pages, paper #fbfaf6, badges 138 mismatch 0,
  CJK visible 0, P8 min font 10.12pt). pdf_edge_scan: 8 pages,
  0 TOUCH, 0 NEAR. checks.py PASS (TO-FILL 10, ABSTRACT English
  single line, no ASCII double quotes, unchanged).

## New four SHA-256
- text 2026-w52-es-en.text.md: 54,073 B,
  a86ca6ba5be57cb4b670a29a0ca1337d7a983084a5a85e87d14910f3577631f9
- print La-Lucerna-VOL9-es-en.pdf: 466,233 B,
  3cd2defc848804b8d105c9759f75995348838eef9aaa56000c2c3dc99a19c393
- web La-Lucerna-VOL9-es-en-web.pdf: 283,078 B,
  59be7487f5533ea59d9bf8dbf30495abb3055145de1dcf6117272bba36e61e6c
- ABSTRACT.txt: 287 B (unchanged),
  31198af336af790f87f4e4f818b2bc02514efd0b3fd7c229b737a23b6308b1c2

Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fix-es-en-r3/
(apply_fix.py, run/render/gate logs, raw+q80 PDFs, pdftotext dumps).
