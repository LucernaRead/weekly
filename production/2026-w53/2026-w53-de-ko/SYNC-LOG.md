# SYNC-LOG — 2026-w53-de-ko

- 2026-12-21: copied core-de (FINAL, proofread-round4; four SHA verified
  against core KIT §8) to 2026-w53-de-ko; stale core PDFs/text/proofread
  rounds/KIT/ABSTRACT moved to scratch stale-core/ (not deleted).
- Explanation layer rewritten natively in Korean via scratch map.json
  (89 rules / 283 replacements, two-phase count-verified apply;
  furniture verbatim from W52 de-ko, VOL.9→10, topic swapped). German
  core layer frozen byte-identical; svglib verbatim from W52 de-ko
  (KR face, kern-off CJK measurement, D2c/D2d junction guard,
  _D5_READER="cjk").
- Rendered under render.lock.d (own lock pid=32968, MemAvailable
  1,017,452 kB, released after marker check). Web PDF via
  tools/webpdf.py; print flate_to_jpeg q80 + font_dedup; web q80.
- Gates: run TOTAL 150 zero warnings; verify rc=0; freeze baseline 8/8,
  diff added CJK 1,821 (Korean layer), added Latin 78 adjudicated
  fragments; p8 compare CLEAN keydiff=[]; occlusion 0; boxtitle 0
  DEFECT; spill 0 SPILL; style rc=0; edge 0 TOUCH; seam scan 285
  junctions min gap 1.14 units; pdftotext print=web byte-identical
  47,057 B; 8 cards viewed; P8 answers crop in scratch qc/.
- TO-FILL: 10 markers carried verbatim from core, same order.
- Not published: no insert/commit/push, index.json untouched.
  Awaiting independent proofread (builder round 1 only, not FINAL).
