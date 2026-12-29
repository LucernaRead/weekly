# FIX-LOG — 2027-w01-it-ru

## 2026-12-28 — proofread-round2 issue 1 (P3 gloss untranslated)
- Problem: P3 gloss box listed la custode · il cimitero · la trincea ·
  l'anteprima · smontare l'albero with no Russian glosses.
- Fix (content34.py only, core Italian untouched): added Russian glosses in
  the other boxes' format — la custode (смотрительница) · il cimitero
  (кладбище) · la trincea (траншея) · l'anteprima (предпоказ) · smontare
  l'albero (разбирать ёлку). Longer box no longer fit its column (jumped to
  col 3, last para crossed the exercises rule at y=1608), so the box moved to
  after P3 para 4, where all five terms have appeared; P3-main ends y=1485/1560.
- Same-class sweep: all other gloss boxes (P2/P4/P5/P6) and bridge notes carry
  Russian; P3/P6 exercise word lists are fill-in prompts under Russian
  instructions. No other missing gloss / untranslated residue found.
- Rebuild: scratch copy scratch-fix-it-ru-r2/build (run.py not run in edition
  dir); render under render.lock.d (claimed 2026-12-28T19:04:22Z avail=3684MB,
  released 19:06:03Z) + webpdf + flate_to_jpeg q80 both PDFs; artifacts copied in.
- Gates: run TOTAL 150, zero FLOW OVERFLOW/HEAD TOO WIDE/NOSPACE;
  occlusion_audit 0 flags (selftest 6 classes); boxtitle 26 titles/297 body
  0 DEFECT; spill 29 boxes 0 SPILL/100 OBSERVE; p8 compare CLEAN 150/150;
  freeze diff core→edition added CJK 34 all U+3000; pdftotext -layout
  print=web byte-identical 120,753 B; TO-FILL 8 in text/print/web; P3 card
  viewed clean. Registry unchanged (reg.json identical).
- New SHA: text 0b3dd3ec…0f84 / 57,314 B; print 200e1b3a…7d1e5 / 749,344 B;
  web f3fc7b0b…ba06 / 640,908 B; ABSTRACT e78819fd…8193 / 600 B (unchanged).
- Not published, no git, not FINAL. Awaiting independent re-proofread.
