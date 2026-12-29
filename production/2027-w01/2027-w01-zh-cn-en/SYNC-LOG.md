# SYNC-LOG — 2027-w01-zh-cn-en

- 2026-12-28: fan-out from core-zh-cn round-3 independent FINAL
  (zero findings, TO-FILL by design not blocking). Core four SHA
  recomputed and matched dispatch before work (text 9a90fed8…,
  print 27bd7c64…, web 0f2c9aa2…, ABSTRACT 56b3993b…).
- Core explanation layer was already English, so no translation was
  applied: identity map (0 content entries, scratch map.json; only
  build-path repoints via apply_map.py with exact count checks);
  Simplified Chinese core layer byte-identical, zh-tw not consulted,
  no Simplified/Traditional conversion.
- Copied core sources/assets/svg/cards/PDFs/ABSTRACT to the edition
  dir, text export renamed 2027-w01-zh-cn-en.text.md (byte-identical);
  core KIT/FIX-LOG/proofreads to scratch core-copies/. Edition
  run.py rebuild reproduces all 8 SVG byte-identical to core;
  dump_reg.py --textmd reproduces the text SHA; all gates green
  (see WEEKLY-KIT.md). TO-FILL 8 markers preserved verbatim.
  PDFs copied byte-for-byte from core FINAL (no re-render; render
  lock held by another agent at build time).
- Builder self-proofread round 1 done (proofread-round1.md);
  independent proofread pending. No insert/commit/push/index change.
