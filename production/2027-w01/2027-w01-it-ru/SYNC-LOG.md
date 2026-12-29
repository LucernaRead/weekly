# SYNC-LOG — 2027-w01-it-ru

- 2026-12-28: fan-out built from core-it (core text SHA
  575fa8f75f267a6ce8988241d8f33d84426c72351a03288a77dac60560ce266b verified).
  Explanation layer translated to Russian via count-verified map
  (272 entries / 519 replacements) + layout fixes; svglib.py ported from
  W53 it-ru (serif Cyrillic Noto Serif + seam widening, _D5_READER="ru").
- Build in scratch-fanout-it-ru/build (run.py not run in edition dir);
  artifacts copied in. Gates: run TOTAL 150 zero warnings, freeze baseline
  8/8 + diff (added CJK 34 = U+3000 only), p8 CLEAN 150/150, occlusion 0,
  boxtitle 0 DEFECT, spill 0, pdftotext print=web byte-identical.
- TO-FILL 8 markers / 6 groups preserved verbatim, none filled.
- Not published, no git. Awaiting independent proofread (not FINAL).
- 2026-12-28 round2 fix: P3 gloss Russian glosses added + box moved after
  para 4 (content34.py only; core unchanged). Rebuilt in
  scratch-fix-it-ru-r2/build, artifacts copied in. Gates: run TOTAL 150 zero
  warnings, occlusion 0, boxtitle 0 DEFECT, spill 0 SPILL, p8 CLEAN 150/150,
  freeze diff added CJK 34 = U+3000 only, pdftotext print=web 120,753 B
  identical, TO-FILL 8/8/8. Not published, no git, not FINAL; awaiting
  independent re-proofread.
