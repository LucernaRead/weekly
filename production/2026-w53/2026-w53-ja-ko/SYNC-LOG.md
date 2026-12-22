# SYNC-LOG — W53 ja-ko fan-out from core-ja

- Source core: `/home/hatch/workspace/weekly-git/production/2026-w53/core-ja/`
  (proofread round 4 FINAL; four SHA verified at start, see WEEKLY-KIT).
- Method: copy core → edition dir; translation map
  (`hidden_files/w53/scratch-ja-ko/map.json`, 262 entries / 465
  replacements from translations.json 224 entries) applied by
  two-phase count-verified `apply_map.py` (abort without writing on
  any count mismatch). Only the Chinese explanation layer was
  replaced; Japanese core strings, exercise stems, keys (except the
  4 translation keys, re-aimed at Korean) and the 6 TO-FILL bridges
  are unchanged. Explanation strings were identified against the
  published ja-en sibling's changed-literal set (465/465 covered).
- Font layer: core svglib reader face SC → KR (JP=0 core / KR=1
  reader, dual layer, `_D5_READER="cjk"`), core wrap layer-carry
  fix kept, Hangul word-token wrap + NO_START `.,!?%)`, KR kern-off
  measurement, D2 trailing-space fix kept, D2c KR per-glyph rounded
  advance, D2d Hangul junction guard (de-ko precedent).
  pdffonts confirms JP + KR, no SC/TC, emb/sub/uni yes/yes/yes.
- Post-map fixes (each also written back into translations.json so
  the map reproduces the final sources from core):
  1. P1 sources line shortened (boxtitle DEFECT +30.3 px → 0).
  2. P2 lucky-bag word gloss shortened (spill_sweep 1 SPILL → 0).
- Core artifacts copied with the tree (core text.md, core PDFs,
  core proofread reports, core KIT/ABSTRACT) were removed from the
  edition dir before building; edition deliverables are the ja-ko
  files listed in WEEKLY-KIT. Scratch holds fat/raw PDFs and logs.
- No git operation, no insert/commit/push, index.json untouched,
  core and other editions untouched (freeze baseline re-hash
  confirms core SVGs unchanged).
