# SYNC-LOG — W53 ja-ru fan-out from core-ja

- Source core: `/home/hatch/workspace/weekly-git/production/2026-w53/core-ja/`
  (four SHA verified at start, see WEEKLY-KIT).
- Method: copy core sources/assets → edition dir; translation map
  (`hidden_files/w53/scratch-fanout-ja-ru/map.json`, 226 entries /
  462 replacements) applied by two-phase count-verified
  `apply_map.py` (abort without writing on any count mismatch);
  `patch_libs.py` for bslib4/svglib/render (count-asserted).
  Only the Chinese explanation layer was replaced; Japanese core
  strings, exercise stems, keys (except the 4 translation keys,
  re-aimed at Russian) and the 6 TO-FILL bridges are unchanged.
- Font layer: markers off (identity seg_*/mark_reader, plain
  `Пояснение — ` gloss) as W52 ja-ru; Japanese → Noto JP face,
  Russian sans → Noto Sans (`_D5_READER=ru`), Russian serif →
  Noto Serif with Medium measurement. pdffonts confirms JP +
  Noto Sans/Serif, no SC.
- Post-map fixes (each also written back into map.json /
  make_map.py / patch_libs.py so the map reproduces the final
  sources from core; see scratch fix1.py):
  1. Footer third ideographic space → em dash (freeze --strict-cjk
     added CJK 2 → 0).
  2. P1 word-of-week gloss shortened twice (occlusion LINEX
     crossing the rule at y=1884 → 0 flags).
  3. P2 lucky-bag / hatsumode word glosses shortened
     (spill_sweep 1 SPILL → 0).
  4. Long P8 answer notes shortened (P8-keys flow 2547 > 2540 →
     2442; max answer baseline y=2530.48).
  5. P7 otoshidama note aligned with the shortened P5 form
     (отосидама) after full Russian-layer read.
- No git operation, no insert/commit/push, index.json untouched,
  core and other editions untouched (freeze baseline re-hash
  confirms core SVGs unchanged).
