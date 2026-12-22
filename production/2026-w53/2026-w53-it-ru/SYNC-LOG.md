# SYNC-LOG — 2026-w53-it-ru

- 2026-12-21: fan-out built from core-it (round-6 independent
  proofread FINAL). Core four SHA verified at start (see
  WEEKLY-KIT §1). Explanation layer written natively in Russian;
  Italian core text, keys, layout, images and TO-FILL markers
  (11, same order) frozen from the core.
- Russian furniture inherited verbatim from shipped W52 it-ru
  (VOL.9→VOL.10); tables.py has no ru column. Type/instr
  vocabulary from W52 it-ru; cross-checked vs W53 de-ru/en-ru KITs.
- Translation via scratch map.json (242 entries, 473
  replacements, two-phase count-verified) + count-verified fix
  scripts. Font routing _D5_READER="ru" + Noto Serif Cyrillic
  serif routing (en-ru) + D2 unkerned advance; bslib4 P8-keys
  lh clamp 1.08 + match instr wrap (W52 it-ru).
- Renders under render.lock.d (atomic mkdir + owner.txt, memory
  gate ≥500 MB, own lock released each time): 605 MB / 974 MB /
  1034 MB / 1101 MB available at claim.
- Final gates green: run TOTAL 150 zero warnings, checks PASS,
  freeze baseline 8/8, freeze diff adjudicated (added CJK only
  U+3000 ×35), p8 compare CLEAN keydiff=[], occlusion 0,
  boxtitle 0, spill 0, style rc=0, pdftotext print==web plain
  and -layout, q80 render diff ≤0.000267.
- Not published: no insert/commit/push, index.json untouched.
  Awaiting independent proofread.
