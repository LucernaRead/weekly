# SYNC-LOG — 2027-w01-fr-ja
- 2026-12-28 builder: copied core-fr (FINAL round 3) to edition dir; core artifacts
  (fr-fr text/PDFs, KIT, FIX-LOG, core proofreads) moved to scratch-fanout-fr-ja/core-artifacts.
- expl.py replaced via map.json + apply_map.py (289 entries, 311 occurrences, two-phase);
  svglib.py = 2026-w53-fr-ja JP file verbatim; render.py PDF name fr-ja.
  content*.py/bslib4/run/dump_reg byte-identical to core.
- One fix during gates: P3 gloss 薄く焼き色のパイ生地→薄いパイ生地 (boxtitle +3px), map
  regenerated, expl re-applied from core copy, rebuilt, gates rerun green.
- Built, gated, rendered under lock (avail 1,582 MB at claim; first queue attempt
  timed out ~63 min, second claimed), print flate q80 + font_dedup, web flate q80.
- Not published: no insert/commit/push, index.json untouched.
