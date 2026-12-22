# SYNC-LOG — 2026-w53-de-ja

- 2026-12-21: copied core-de (FINAL, proofread-round4; four SHA verified
  against core KIT §8) to 2026-w53-de-ja; stale core PDFs/text/proofread
  rounds/KIT/gates moved to scratch stale-core/ (not deleted).
- Explanation layer rewritten natively in Japanese via scratch map.json
  (142 rules / 311 replacements, two-phase count-verified apply;
  furniture verbatim from W52 de-ja, VOL.9→10). German core layer frozen
  byte-identical; svglib JP face + kern-off CJK measurement + kinsoku
  small-kana NO_START (W52 de-ja), _D5_READER="cjk".
- Rendered under render.lock.d (own lock, attempt 16 tight poll,
  MemAvailable 1,524,732 kB, released after marker check). Web PDF via
  tools/webpdf.py; print flate_to_jpeg q80 + font_dedup; web q80.
- Gates: run TOTAL 150 zero warnings; verify rc=0; freeze baseline 8/8,
  diff added CJK 2,006 (Japanese layer), added Latin 75 adjudicated
  fragments; p8 compare CLEAN keydiff=[]; occlusion 0; boxtitle 0
  DEFECT; spill 0 SPILL; style rc=0; edge 0 TOUCH; pdftotext print=web
  byte-identical 47,123 B; 8 cards viewed; P7 tb seam crop in scratch qc/.
- TO-FILL: 10 markers carried verbatim from core, same order.
- Not published: no insert/commit/push, index.json untouched.
  Awaiting independent proofread (builder round 1 only, not FINAL).
