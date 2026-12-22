# SYNC-LOG — W53 fr-pt

- 2026-12-22: fan-out built from core-fr FINAL round 4 (core four SHA verified at
  start/end, unchanged). Only expl.py (European Portuguese, 309 keys, map 315 entries
  incl. 3 fixes) + svglib _D5_READER latin + render.py PDF name differ from core;
  content*.py identical.
- Gates green: run TOTAL 150 zero warnings; freeze baseline 8/8, diff added CJK
  26×U+3000; p8 CLEAN 121/150 keydiff=[150]; occlusion 0; boxtitle 0 DEFECT
  (2 fixes + P1 agenda subtitle shortened after card view); spill 0 SPILL;
  pdftotext print/web identical 48,958 B.
- Render under render.lock.d twice (available 1,413 / 1,707 MB, released by builder).
  Print flate q80 → 572,125 B (diff worst 0.000023); web flate q80 → 319,183 B
  (worst 0.000240).
- TO-FILL 14 markers preserved verbatim, same values/order as core. French colon
  spacing checked page by page; no new wrap-eaten space. Builder self-check
  proofread-round1.md (not FINAL). No insert/commit/push; index.json untouched.
