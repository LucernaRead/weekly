# SYNC-LOG — 2027-w01 ja-ru fan-out from core-ja

- Source core: `/home/hatch/workspace/weekly-git/production/2027-w01/core-ja/`
  (independent proofread round 3 zero new findings; four SHA verified
  at start, see WEEKLY-KIT; core text SHA
  `1848326c40886be3561bbbfce7aaac926a919a437b09ba22e19cbae69d8cc804`).
- Method: copy core → edition dir; translation map
  (`hidden_files/w01/scratch-fanout-ja-ru/map.json`, 217 entries /
  468 replacements) applied by two-phase count-verified
  `apply_map.py` (abort without writing on any count mismatch).
  Only the Chinese explanation layer was replaced; Japanese core
  strings, exercise stems, keys (except the 4 translation keys,
  re-aimed at Russian) and the 7 TO-FILL bridges are unchanged.
  Russian furniture/terminology follows W53 ja-ru settled forms.
- Font layer: markers off (identity seg_*/mark_reader, plain
  `Пояснение — ` gloss) as W53 ja-ru; `patch_libs.py` ports the
  W53 ja-ru svglib Cyrillic serif routing (`_D5_READER=ru`, Noto
  Serif Medium measurement). pdffonts confirms JP + Noto
  Sans/Serif + Newsreader, no SC.
- Post-map fix (also written back into replacements.py / map.json
  so the map reproduces the final sources from core): P4 gloss
  shortened to two lines (FLOW OVERFLOW: numbers box over the
  feature bottom; the 連覇 pair dropped, its meaning is in the
  P4 side box and the #57 answer note).
- Core artifacts copied with the tree (core text.md, core PDFs,
  core proofread reports, FIX-LOG, core KIT, core ABSTRACT) were
  moved to scratch `core-artifacts-moved/`, not deleted; edition
  deliverables are the ja-ru files listed in WEEKLY-KIT.
- Build ran in a scratch copy (run.py not run in the edition dir);
  SVG copied back. Render lock claimed with owner.txt verified
  mine, MemAvailable 2,680 MB; released only my own lock.
- No git operation, no insert/commit/push, index.json untouched,
  core and other editions untouched (freeze baseline re-hash
  confirms core SVGs unchanged).
