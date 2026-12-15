# SYNC-LOG — W52 ja-fr (VOL.9)

- 2026-12-14 builder: read SOP + fan-out brief + core-ja KIT (FINAL
  round 4) + W51 ja-fr KIT; recomputed core four SHA (match
  dispatch). Copied core-ja sources/assets to
  `production/2026-w52/2026-w52-ja-fr/`; translated explanation
  layer SC→FR via scratch map.json/apply_map.py (231 pairs, 473
  replacements, two-phase count verification). SC font face
  disabled in svglib reader routing; French furniture per W51
  ja-fr precedent.
- fix1 (scratch/fix1.py): shortened P1 word-of-week note (occlusion
  LINEX) and 3 French box titles (boxtitle DEFECT); re-ran run.py
  (TOTAL 150, zero warnings) and all gates green.
- Rendered cards + print/web PDFs under the atomic render lock
  (2 s tight poll, claimed after 136 polls, MemAvailable
  1,970 MB, own lock released); print jpeg-passthrough +
  font-dedup (707,484 B), web flate q80 (1,353,622 B),
  pdftotext print=web 53,421 B byte-identical.
- Self-proofread round 1 complete, zero remaining issues
  (proofread-round1.md); final four SHA in WEEKLY-KIT.md.
  Core four SHA re-verified unchanged at end.
  No insert/commit/push performed.
