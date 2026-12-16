# SYNC-LOG — W52 zh-tw-es

- Built from frozen core-zh-tw (four SHA in WEEKLY-KIT.md, verified
  byte-for-byte against dispatch).
- Explanation layer only: map.json 246 count-verified pairs + 6
  missed-variant/head fixes; Traditional Chinese core text, stems,
  options, keys, numbers, dates and 19 TO-FILL markers unchanged.
- Gates: run TOTAL 150 zero warnings; checks PASS; occlusion 0;
  boxtitle 0/0/0; spill 0 SPILL; freeze baseline 8/8, diff added CJK
  only 西班牙語 furniture; p8 CLEAN 150/150 keydiff []; print/web
  pdftotext byte-identical 109,378 B; q80 render diff print 0.00014 /
  web 0.000204.
- No insert/commit/push; weekly-direct untouched.
- Fix round (PROOFREAD-round2 takeover): 6 items + zh-tw family sweep
  fixed in Spanish layer only (see FIX-LOG.md); SVG/text/cards/print/
  web rebuilt under render lock; all gates re-run green (run TOTAL
  150, occlusion 0, boxtitle 0/0/0, spill 0, p8 CLEAN, freeze added
  CJK only 西班牙語, pdftotext print=web 108,853 B, q80 diff print
  0.000140 / web 0.000204). New SHA in FIX-LOG.md / WEEKLY-KIT.md.
  Not self-certified FINAL; no insert/commit/push.
