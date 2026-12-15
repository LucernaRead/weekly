# SYNC-LOG — 2026-w52-pt-fr

- 2026-12-14: fan-out built from core-pt (round-3 independent FINAL).
  Core four SHA recomputed read-only at start, all match dispatch:
  text 9becced3… 51,695 B; print ee624410… 960,965 B;
  web 19e2a549… 400,870 B; ABSTRACT 76ad746e… 407 B.
- Sources copied from core-pt (assets/svg/cards + *.py); explanation
  layer translated to French via map.json (199 entries, 426
  replacements; old-string inventory identical to the pt-en fan-out of
  the same core), applied two-phase (verify counts, then write).
- Fix 1 (build 1): P8-keys FLOW OVERFLOW y=2589 > 2560 — 24 French
  answer notes shortened in-map; rebuild y=2476, zero warnings.
- Fix 2: P2 « Et vous ? » colon wrapped to line start — prompt
  shortened in-map; rebuilt and re-rendered.
- Render under shared lock tools/render.lock.d (atomic claim, owner.txt,
  released by owner; memory available ≥500 MB gate in driver);
  flate_to_jpeg q80 on print and web PDFs.
- No insert, no commit, no push, index.json untouched (per brief).
