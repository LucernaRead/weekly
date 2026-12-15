# SYNC-LOG — W52 ja-de (VOL.9)

- 2026-12-14 first builder: copied core-ja, translated explanation
  layer SC→DE via map.json/apply_map.py (scratch-fanout-ja-de),
  built 8 SVGs, ran gates (freeze baseline 8/8, p8 CLEAN,
  occlusion 0, boxtitle 0 DEFECT, spill 0), exported text.md +
  ABSTRACT.txt. Interrupted by runtime restart while waiting for
  the render lock; no PDFs produced.
- 2026-12-14 resumed builder: re-verified core four SHA; audited
  existing edition state (kept, not rebuilt); re-ran run.py
  (TOTAL 150, 8/8 SVG byte-identical) and all gates fresh;
  full German-layer self-proofread (proofread-round1.md, clean);
  rendered cards + print/web PDFs under render lock
  (MemAvailable 1,146 MB), print jpeg-passthrough + font-dedup,
  web flate q80; pdftotext print=web 51,692 B byte-identical.
- Final four SHA recorded in WEEKLY-KIT.md. No insert/commit/push
  performed by builders.
