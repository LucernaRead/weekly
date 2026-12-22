# SYNC-LOG — 2026-w53-ru-de

- 2026-12-22: core-ru FINAL verified (round4 independent, zero
  issues); core four SHA re-verified identical to core KIT.
- Copied core-ru to `2026-w53-ru-de/` (no .git/__pycache__/cards/svg/
  PDFs/text.md/proofreads/KIT/ABSTRACT carried over).
- Explanation-layer locations taken from the W53 ru-en fan-out diff
  against core (154 replace groups); German furniture from W52 ru-de.
- Translation map: scratch `map.json`, 323 entries / 328
  replacements, applied by `apply_map.py` (two-phase line-sequence
  verification, abort-on-mismatch, then write). Matching answer notes
  kept Russian verbatim; matching/cloze stems frozen.
- Layout fixes after first gates: P1 head 25→22 pt (HEAD TOO WIDE);
  P1 badge shortened (TEXTX overlap with date line); P7 error-clinic
  and disclosure lines shortened (LINEX at golden-phrases rule,
  col3 1843.4 → 1759.8); P8 answers head shortened (TEXTX overlap);
  P2 word-card example shortened (1 SPILL); P7 word-box title
  shortened to DAS WORT (past box edge, crop-verified).
- Gates final: run TOTAL 150 zero warnings; check_core golden 8/BAD
  0/gloss 0; occlusion 0; boxtitle 0/0/0; spill 0; p8 CLEAN 150/150;
  freeze baseline 8/8, diff adjudicated (added CJK = U+3000 only);
  seam scan 247 junctions, 1 core-identical flag crop-cleared.
- Render under shared lock (claim 2026-12-22T14:43:36Z, avail
  1,424 MB; own lock released): cards + print raw → jpeg_passthrough
  → font_dedup (573,883 B) → webpdf → flate q80 (599,595 B);
  pdftotext print = web byte-identical (64,940 B); web render diff
  max 0.000363.
- TO-FILL ×10 carried verbatim, none filled. No insert/commit/push;
  index.json untouched. Ready for independent proofread.
