# SYNC-LOG — W52 zh-tw-fr

- Built from frozen core-zh-tw (four SHA in WEEKLY-KIT.md, verified
  byte-for-byte against dispatch).
- Explanation layer only: map.json 254 count-verified pairs + 24
  takeover-audit fixes (jour férié officiel, jours de congé, tu-address,
  trains supplémentaires, grande vitesse not TGV, French photo
  credits); Traditional Chinese core text, stems, options, keys,
  numbers, dates and 19 TO-FILL markers unchanged.
- Gates: run TOTAL 150 zero warnings; checks PASS; occlusion 0;
  boxtitle 0/0/0; spill 0 SPILL; freeze baseline 8/8, diff added CJK
  only 法語 furniture; p8 CLEAN 150/150 keydiff []; print/web
  pdftotext byte-identical 110,801 B; q80 render diff print 0.00014 /
  web 0.000204.
- No insert/commit/push; weekly-direct untouched.
- Round-2 fix takeover 2026-12-15: Billets-examen head, Huit
  équipes restantes, clôture (not finale) x2, ABSTRACT HK 25+27,
  environ 28 000 coureurs; full re-render print+web+8 cards, q80
  diff print 0.00014 / web 0.000204, gates re-run green, new four
  SHA in WEEKLY-KIT.md. Not FINAL; fresh independent round needed.
