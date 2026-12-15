# SYNC-LOG — 2026-w52-fr-zh-cn
- 2026-12-14 builder (predecessor, drained): copied core-fr (FINAL round 3) to edition dir;
  expl.py replaced via map.json + apply_map.py (two-phase, count-verified); svglib.py
  -kern CJK measurement + Chinese kinsoku port (SC faces, _D5_READER cjk); render.py PDF
  name fr-zh-cn. content*.py byte-identical to core. run/freeze/occlusion/boxtitle/spill/
  p8 gates run; text.md + ABSTRACT.txt written. Render lock never claimed (LOCK-TIMEOUT).
- 2026-12-14 takeover builder: verified core four SHA + predecessor gates (p8/occlusion
  re-run), proofread all 309 expl keys against core, rendered under lock (tight poll,
  available 1,502 MB), webpdf, print flate q80 + font_dedup, web flate q85 (q80 diff
  0.000524 > 0.0005 gate; see KIT), viewed 8 cards, wrote KIT/SYNC/proofread-round1.
- Own scratch (scratch-fanout-fr-zh-cn) cleaned after delivery per dispatch.
- Not published: no insert/commit/push, index.json untouched, weekly-direct untouched.
