# FIX-LOG — 2026-w51-it-es

## 1. Missing page numbers on P3–P6 exercise headers (2026-12-07, build 1 → build 2)

- **Found by:** self proofread round 1, visual inspection of cards p3–p6.
- **Defect:** the exercise-section header printed `ESERCIZI　EJERCICIOS PÁGINA`
  with no page number on pages 3, 4, 5, 6 (P2 was correct: `PÁGINA 2`).
- **Root cause:** the fan-out script's `__SEQ__` expansion extracted the page
  number as `old.split("_")[-1].rstrip("__")` from `__SEQ_ESERCIZI_3__`,
  which yields `""` (the last element after splitting on `_` is empty).
  The script's own count assertion passed because it only checked the marker
  count, not the substituted value.
- **Fix:** `content34.py` line 60 → `PÁGINA 3`, line 187 → `PÁGINA 4`;
  `content56.py` line 60 → `PÁGINA 5`, line 191 → `PÁGINA 6`
  (sequential single-occurrence replaces, verified by grep).
  The apply script (`scratch-fanout-it-es-dec07/apply_fanout.py`) was also
  corrected for the record (`split("__SEQ_ESERCIZI_")[1].rstrip("_")`).
- **Re-verification (build 2):**
  - `run_build.py --steps run`: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE.
  - Only p3/p4/p5/p6 SVGs changed (sha256 compared per file); p1/p2/p7/p8 identical.
  - Freeze diff rc=0 (same totals: CJK 43, Latin 367); p8 compare CLEAN (keydiff=[]);
    occlusion audit 0 flags; spill 0; boxtitle 0 DEFECT; head check PASS.
  - Re-rendered under the render lock; print PDF 334,497 B; web PDF 961,990 B.
  - Text layers: print == web (plain + layout), slim == fat (plain + layout).
  - P8 last key baseline unchanged: 1911.68 pt = 2548.91 SVG units (guide 2560).
  - P3–P6 cards re-inspected: headers now read `ESERCIZI　EJERCICIOS PÁGINA 3/4/5/6`.
  - `.text.md` re-exported (50,770 B); all five headers numbered; registry keydiff
    vs core still [150] only.
- **Status:** fixed, verified, closed. No other fixes.
