# SYNC-LOG — 2026-w52-fr-ja
- 2026-12-14 predecessor builder: copied core-fr (FINAL round 3), translated expl.py
  (309 keys, ja_layer.py + map.json + regen_expl.py), svglib JP face + -kern + kinsoku,
  gated clean (build3, boxtitle 0, occlusion 0); killed by restart drain before render —
  cards/PDFs left as core copies, KIT/proofreads still core files.
- 2026-12-14 takeover: core four SHA verified start+end; layer verified key-by-key vs
  core French; fixed n_photo3 mistranslation (au départ: 出発時→最初は); rebuilt
  (TOTAL 150, zero warnings), re-exported text.md, re-ran all gates; core artifacts
  moved to scratch-fanout-fr-ja/core-artifacts.
- Rendered under render.lock.d (atomic claim + owner.txt, 0.2 s tight poll, memory
  1,296 MB; one earlier 900-poll timeout touched no lock), webpdf, print flate q80 +
  font_dedup, web flate q85 (q80 diff 0.000524 > 0.0005 gate; q85 0.000141, see KIT).
- Not published: no insert/commit/push, index.json untouched, weekly-direct untouched.
