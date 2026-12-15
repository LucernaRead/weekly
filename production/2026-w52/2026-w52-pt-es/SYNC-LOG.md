# SYNC-LOG — 2026-w52-pt-es

- 2026-12-14: fan-out built from core-pt (round-3 independent FINAL).
  Core four SHA recomputed read-only at start, all match dispatch:
  text 9becced3… 51,695 B; print ee624410… 960,965 B;
  web 19e2a549… 400,870 B; ABSTRACT 76ad746e… 407 B.
- Sources copied from core-pt (assets/svg/cards + *.py); explanation
  layer translated to Spanish via map.json (200 entries, 427
  replacements; old-string inventory mirrors the pt-fr fan-out of the
  same core, plus `_D5_READER` cjk→latin), applied two-phase (verify
  counts, then write). Same-string collisions context-scoped: Q134 key
  and P5 fact-box line stay Portuguese.
- Fix 1 (build 1): P8-keys FLOW OVERFLOW y=2589 > 2560 — 28 Spanish
  answer notes shortened in-map; rebuild y=2329, zero warnings.
- Render under shared lock tools/render.lock.d (atomic claim, owner.txt,
  1s poll, memory available ≥500 MB gate in driver; claimed attempt
  2566 at 16:16:59Z with 1,248 MB available, released by owner
  16:19:14Z); flate_to_jpeg q80 on print and web PDFs, page-level
  render diff ≤0.000025, no q85 needed.
- No insert, no commit, no push, index.json untouched (per brief).
