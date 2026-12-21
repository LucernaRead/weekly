# SYNC-LOG — 2026-w53-de-fr

- 2026-12-21: Fan-out built from FINAL core-de (independent
  proofread round 4) per brief-fanout-builder.md. Core four SHA
  verified at start, all match core KIT §8.
  File-scoped literal map (scratch map.json, 133 rules / 298
  replacements, apply_map.py two-phase count-verified; counts
  derived from AST literal diff core-de vs de-en) translated the
  explanation layer to French; German core layer, keys, notes and
  10 TO-FILL markers frozen. Fixes fix1–fix4 in scratch (P7 LINEX,
  P3 gloss word-split), each count-verified, full rebuild after.
- Build/verify in edition dir; render under render.lock.d
  (atomic mkdir + owner.txt, MemAvailable 1,267,756 kB at final
  claim ≥500 MB, own lock released, foreign locks untouched);
  gates green (see WEEKLY-KIT.md / gates/).
- ABSTRACT.txt French one line, no ASCII double quotes. Stale core
  PDFs/text/KIT/proofreads/gates moved to scratch stale-core/
  (not deleted).
- Builder self-proofread round 1 done (proofread-round1.md, not
  FINAL).
- No insert, no commit, no push, index.json untouched.
  Awaiting independent proofread.
