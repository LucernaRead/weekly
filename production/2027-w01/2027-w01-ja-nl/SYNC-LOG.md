# SYNC-LOG — 2027-w01 ja-nl fan-out from core-ja

- Source core: `/home/hatch/workspace/weekly-git/production/2027-w01/core-ja/`
  (independent proofread round 3 zero new findings; four SHA verified
  at start, see WEEKLY-KIT).
- Method: copy core → edition dir; translation map
  (`hidden_files/w01/scratch-fanout-ja-nl/map.json`, 218 entries /
  469 replacements) applied by two-phase count-verified
  `apply_map.py` (abort without writing on any count mismatch).
  Only the Chinese explanation layer was replaced; Japanese core
  strings, exercise stems, keys (except the 4 translation keys,
  re-aimed at Dutch) and the 7 TO-FILL bridges are unchanged.
  Map reproducibility verified: sources re-copied from core and the
  map re-applied after every fix, same result each time.
- Font layer: markers off (identity seg_*/mark_reader, plain
  `Uitleg — ` gloss) as W53 ja-nl; Japanese → Noto JP face,
  Dutch → Newsreader. pdffonts confirms JP + Newsreader, no SC.
- Post-map fixes (each also written back into replacements.py /
  map.json so the map reproduces the final sources from core):
  1. P4 gloss shortened twice (FLOW OVERFLOW: numbers box over the
     feature bottom; the 挑む and 準々決勝 pairs dropped, their
     meanings are in the P4 word box / answer notes).
  2. P2 word-box gloss shortened (spill_sweep 1 SPILL → 0).
  3. P7 pattern title shortened (boxtitle_check 1 DEFECT → 0).
  4. Four ideographic spaces in Dutch furniture/glosses → em dash
     (freeze --strict-cjk added CJK 4 → 0).
- Core artifacts copied with the tree (core text.md, core PDFs,
  core proofread reports, FIX-LOG, core KIT) were moved to scratch
  `core-artifacts-moved/`, not deleted; edition deliverables are
  the ja-nl files listed in WEEKLY-KIT.
- Render lock: first waiter timed out after 1800 tries under heavy
  contention; tightened to 0.2 s polling, claimed the lock with
  owner.txt verified mine and available memory 1,519 MB; released
  only my own lock.
- No git operation, no insert/commit/push, index.json untouched,
  core and other editions untouched (freeze baseline re-hash
  confirms core SVGs unchanged).
