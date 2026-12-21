# SYNC-LOG — W53 ja-en fan-out from core-ja

- Source core: `/home/hatch/workspace/weekly-git/production/2026-w53/core-ja/`
  (proofread round 4 FINAL; four SHA verified at start, see WEEKLY-KIT).
- Method: copy core → edition dir; translation map
  (`hidden_files/w53/scratch-fanout-ja-en/map.json`, 229 entries /
  468 replacements) applied by two-phase count-verified
  `apply_map.py` (abort without writing on any count mismatch).
  Only the Chinese explanation layer was replaced; Japanese core
  strings, exercise stems, keys (except the 4 translation keys,
  re-aimed at English) and the 6 TO-FILL bridges are unchanged.
- Font layer: markers off (identity seg_*/mark_reader, plain
  `Note — ` gloss) as W52 ja-en; Japanese → Noto JP face,
  English → Newsreader. pdffonts confirms JP + Newsreader, no SC.
- Post-map fixes (each also written back into map.json /
  replacements.py so the map reproduces the final sources from core):
  1. Footer third ideographic space → em dash (freeze --strict-cjk
     added CJK 2 → 0).
  2. P1 sources line shortened (boxtitle DEFECT +42.5 px → 0).
  3. P2 lucky-bag / hatsumode word glosses shortened
     (spill_sweep 1 SPILL → 0).
- Core artifacts copied with the tree (core text.md, core PDFs,
  core proofread reports) were moved to scratch
  `core-artifacts-moved/`, not deleted; edition deliverables are
  the ja-en files listed in WEEKLY-KIT.
- No git operation, no insert/commit/push, index.json untouched,
  core and other editions untouched (freeze baseline re-hash
  confirms core SVGs unchanged).
