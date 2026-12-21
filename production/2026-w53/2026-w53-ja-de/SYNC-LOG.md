# SYNC-LOG — W53 ja-de (VOL.10)

- 2026-12-21 builder: verified core-ja FINAL + four SHA against
  dispatch; copied core sources/assets/svg/cards to edition dir;
  translated explanation layer SC→DE via map.json/apply_map.py
  (231 entries, 478 replacements, two-phase count-verified,
  scratch-fanout-ja-de); SC font routing disabled, German furniture
  (footer/page line/Anm. prefix) per W52 ja-de precedent.
- Gates: run.py TOTAL 150 zero warnings; freeze baseline 8/8;
  freeze diff added CJK = 6×U+3000 + 予/測 citation; p8 CLEAN
  150/150 keydiff [137–140]; occlusion 0; boxtitle 0 DEFECT;
  spill first run 2 SPILL (P2 word boxes) → glosses shortened →
  re-run 0 SPILL; ja-core-checks clean, TO-FILL=6.
- Render: atomic lock claimed (owner verified, MemAvailable
  1,825 MB); render.py wrote 8 cards then was SIGTERM-killed under
  CPU contention before the print PDF, leaving its own stale lock
  (pid dead, >30 min) — removed after ownership verification.
  Print PDF built from the same SVGs (render.py second half) and
  web-raw via tools/webpdf.py under a fresh atomic lock
  (MemAvailable 1,325 MB), own lock released.
- Compression: print jpeg-passthrough + font-dedup 735,845 B;
  web flate q80 1,369,181 B, render diff mean 0.000049;
  pdftotext print=web 50,259 B byte-identical.
- text.md + ABSTRACT.txt (German) exported/written; 8 cards
  visually inspected clean; self-proofread round 1 clean.
- Final four SHA recorded in WEEKLY-KIT.md. No insert/commit/push
  performed.
