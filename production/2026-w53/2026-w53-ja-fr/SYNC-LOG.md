# SYNC-LOG — W53 ja-fr (VOL.10)

- 2026-12-21 builder: read SOP + fan-out brief + trend-ja + core-ja
  KIT (FINAL round 4) + W52 ja-fr KIT; recomputed core four SHA
  (match dispatch). Copied core-ja to
  `production/2026-w53/2026-w53-ja-fr/`; translated explanation
  layer SC→FR via scratch map.json/apply_map.py (231 pairs, 475
  replacements, two-phase count verification). SC font face
  disabled in svglib reader routing; French furniture per W52
  ja-fr precedent. Core deliverables/proofread copies removed
  from the edition dir (originals remain in core-ja).
- fix1: shortened P1 word-of-week note (occlusion LINEX).
  fix2: shortened two P2 word-box glosses (spill_sweep 2 SPILL).
  fix3 (after first render + 8-card inspection): P1 residual
  Chinese head 即学即练 → Entraînez-vous, gloss headword splits
  and P3/P5 À-vous box lines shortened; whole issue re-rendered.
- Rendered cards + print/web PDFs under the atomic render lock
  (mkdir claim, owner.txt verified self, own lock released only;
  final render MemAvailable 2,726 MB); print jpeg-passthrough +
  font-dedup (732,181 B), web flate q80 (1,393,679 B),
  pdftotext print=web 51,874 B byte-identical.
- Self-proofread round 1 complete, zero remaining issues
  (proofread-round1.md); final four SHA in WEEKLY-KIT.md.
  Core four SHA re-verified unchanged at end.
  No insert/commit/push performed.
