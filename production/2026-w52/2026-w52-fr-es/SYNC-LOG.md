# SYNC-LOG — W52 fr-es

- 2026-12-14: fan-out built from core-fr FINAL round 3 (core four SHA verified at
  start/end). Only expl.py (Spanish, 309 keys, map 299 entries) + svglib
  _D5_READER latin + render.py PDF name differ from core; content*.py identical.
- Gates green: run TOTAL 150 zero warnings; freeze baseline 8/8, diff added CJK
  17×U+3000; p8 CLEAN 121/150 keydiff=[150]; occlusion 0; boxtitle 0 DEFECT
  (2 fixes); spill 0 SPILL; pdftotext print/web identical 48,879 B.
- Render under render.lock.d (claimed after 16×5 s polls, available 987 MB,
  released by builder). Print flate q80 → 833,979 B (diff worst 0.000137);
  web q80 diff 0.000524 over gate → q85 → 411,672 B (worst 0.000141), in KIT.
- TO-FILL 10 markers preserved verbatim. Builder self-check proofread-round1.md
  (not FINAL). No insert/commit/push; index.json untouched.
