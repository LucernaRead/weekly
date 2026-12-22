# SYNC-LOG — 2026-w53-ko-zh-cn

- 2026-12-22: built from core-ko (round-4 independent FINAL,
  four SHA recomputed and matched). Core explanation layer is
  Simplified Chinese; carried verbatim, Korean body frozen.
- Edition-local path repoints (content12/34/56/7/8, render,
  check_core, check_gloss): core-ko → 2026-w53-ko-zh-cn,
  count-asserted replace script in scratch.
- One builder fix: svglib serif Han routing to Noto Serif
  CJK SC (Q140 stem was on KR serif face). No text change.
- Rebuilt run.py TOTAL 150 zero warnings; textmd regen
  byte-identical; rendered under render.lock.d (own lock,
  MemAvailable ≥500 MB), webpdf + flate q80 + font_dedup.
- Gates all green (see WEEKLY-KIT.md). TO-FILL 14 carried.
- Not inserted/committed/pushed; index.json untouched.
  Awaiting independent proofread.
