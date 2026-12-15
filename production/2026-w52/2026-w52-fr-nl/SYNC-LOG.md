# SYNC-LOG — 2026-w52-fr-nl
- 2026-12-14 builder: copied core-fr (FINAL round 3) to edition dir; core artifacts
  (fr-fr text/PDFs, FIX-LOG, core proofreads, core KIT) moved to
  scratch-fanout-fr-nl/core-artifacts. Core four SHA verified before and after.
- expl.py replaced via map.json + apply_map.py (292 entries, two-phase, count-verified);
  svglib _D5_READER latin; render.py PDF name fr-nl. content*.py byte-identical to core.
- Build fixes: head_outils → BOÎTE À OUTILS (HEAD TOO WIDE); agenda_sub + mots_photo
  séance line shortened (boxtitle DEFECT ×2 → 0).
- Built, gated, rendered under lock (1 s poll after one 20-min timeout; available
  2,827 MB), compressed print q80 / web q85 (q80 web diff 0.000524 > 0.0005 gate).
- Not published: no insert/commit/push, index.json untouched, weekly-direct untouched.
