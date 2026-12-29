# SYNC-LOG — 2027-w01 ja-pt fan-out from core-ja

- Source core: `/home/hatch/workspace/weekly-git/production/2027-w01/core-ja/`
  (independent proofread round 3 zero new findings; four SHA verified
  at start, see WEEKLY-KIT).
- Method: copy core → edition dir; translation map
  (`hidden_files/w01/scratch-fanout-ja-pt/map.json`, 217 entries /
  468 replacements) applied by two-phase count-verified
  `apply_map.py` (abort without writing on any count mismatch).
  Only the Chinese explanation layer was replaced; Japanese core
  strings, exercise stems, keys (except the 4 translation keys,
  re-aimed at Portuguese) and the 7 TO-FILL bridges are unchanged.
  Map reproducibility verified: sources re-copied from core and the
  map re-applied after each fix, same result each time.
- Font layer: markers off (identity seg_*/mark_reader, plain
  `Nota — ` gloss) as ja-en; Japanese → Noto JP face,
  Portuguese → Newsreader. pdffonts confirms JP + Newsreader, no SC.
- Post-map fixes (each also written back into replacements.py /
  map.json so the map reproduces the final sources from core):
  1. P4 gloss shortened (FLOW OVERFLOW in P4 feature flow).
  2. Footer third ideographic space → em dash
     (freeze --strict-cjk added CJK 2 → 0).
  3. P1 numbers title and P7 pattern title shortened
     (boxtitle_check 2 DEFECT → 0).
- Core artifacts copied with the tree (core text.md, core PDFs,
  core proofread reports, FIX-LOG, core KIT/ABSTRACT) were moved to
  scratch `core-artifacts-moved/`, not deleted; edition deliverables
  are the ja-pt files listed in WEEKLY-KIT.
- Render lock: waited for the previous holder, then claimed the lock
  with owner.txt verified mine and available memory 2,920 MB;
  released only my own lock.
- No git operation, no insert/commit/push, index.json untouched,
  core and other editions untouched (freeze baseline re-hash
  confirms core SVGs unchanged).
