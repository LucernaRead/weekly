# SYNC-LOG — 2027-w01-zh-tw-pt

- 2026-12-28: fan-out from core-zh-tw (core text
  233cceba56ff2805a7a392db3280131826e235ab9359cf6a8be0bf6f03ef5e34);
  explanation layer translated to European Portuguese via scratch
  map.json (255 entries / 355 replacements) + apply_map.py two-phase
  count-verified; Traditional Chinese core untouched, zh-cn not
  consulted.
- Continuation (previous builder stopped mid-webpdf): audited the
  tree — sources/assets/8 SVG/8 cards/print PDF/text/ABSTRACT
  present and consistent (scratch re-run reproduces the 8 SVG
  byte-identically); web PDF was still the core English copy and
  WEEKLY-KIT.md still the core copy, proofread-round1.md and this
  log missing. Rebuilt web PDF from this edition's SVG under render
  lock + memory gate (available ≥500 MB, own lock only), rewrote
  KIT, wrote proofread-round1.md; one stale source comment
  ("Explanation layer in English") corrected, SVG unchanged.
- Gates green (see WEEKLY-KIT.md); TO-FILL 31 preserved verbatim.
- Builder self-proofread round 1 done; independent proofread
  pending. No insert/commit/push/index change.
