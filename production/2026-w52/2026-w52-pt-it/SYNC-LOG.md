# SYNC-LOG — 2026-w52-pt-it

- 2026-12-14/15: fan-out built from core-pt (round-3 independent FINAL,
  zero findings). Core four SHA recomputed read-only, all match core KIT:
  text 9becced3… 51,695 B; print ee624410… 960,965 B;
  web 19e2a549… 400,870 B; ABSTRACT 76ad746e… 407 B.
- Sources copied from core-pt (assets/svg/cards + *.py); explanation
  layer rewritten natively in Italian via map.json (199 entries, 426
  replacements; old-string inventory identical to the pt-fr/pt-en
  fan-outs of the same core), applied two-phase (verify counts on
  in-memory copies, then write). Portuguese core layer frozen.
- Takeover 2026-12-15: prior builders were lost to runtime restarts
  while waiting on the shared render lock; content, SVG, text.md and
  all mechanical gates were already complete and green (takeover3 logs
  in scratch). Takeover re-verified core SHA, dates/weekdays, TO-FILL
  count and gate logs, then rendered under the shared lock
  tools/render.lock.d (atomic mkdir claim, owner.txt, released only by
  owner; memory available ≥500 MB gate in driver) with
  flate_to_jpeg q80 on print and web PDFs.
- No insert, no commit, no push, index.json untouched (per brief).
