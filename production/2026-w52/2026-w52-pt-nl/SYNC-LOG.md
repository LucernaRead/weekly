# SYNC-LOG — 2026-w52-pt-nl

- 2026-12-14: fan-out built from core-pt FINAL. Core four SHA recomputed
  read-only and matched the dispatch exactly (text 9becced3… 51,695 B;
  print ee624410… 960,965 B; web 19e2a549… 400,870 B; ABSTRACT
  76ad746e… 407 B). Core directory only read, never modified.
- Takeover: the first builder was drained after translation + SVG gates
  (run TOTAL 150, freeze baseline 8/8, p8 CLEAN, occlusion 0, boxtitle 0)
  but before render/KIT. This takeover re-verified everything, applied
  two Dutch fixes (below), re-ran all gates, rendered, and wrote
  KIT/proofread. Scratch: `scratch-fanout-pt-nl` (map.json, apply_map.py,
  export_text.py, render_driver_fast.sh, gate/render logs).
- Method: sources copied from core-pt; explanation layer translated to
  Dutch natively via map.json + two-phase apply_map.py (count-verified
  before writing). Portuguese core layer untouched: registry keys
  150/150 identical to core, p8 compare CLEAN keydiff=[], TO-FILL ×2
  verbatim. Same-string collisions checked: Q134 key
  `O Natal é na sexta, 25.` and the P5 fact-box line
  `Em Portugal, as aulas voltam na segunda, 4 de janeiro.` stay
  Portuguese; only the identical answer notes are Dutch.
- Dutch conventions: `feriado prolongado` glossed as `een lang weekend`
  (P1 bridge and P8 note agree); inclusive end dates as `tot en met`
  (transfer window `tot en met 2 maart`, El Niño `tot en met
  februari`); tense/modal notes use one string per form throughout
  (`tegenwoordige tijd`, `verleden tijd (pretérito perfeito)`,
  `ir + infinitief` nabije toekomst, `futuro do subjuntivo`);
  Dutch numbers (decimal comma 44,6%, `55 duizend`, `R$ 103,7 miljard`,
  `1 op 50.063.860`).
- Fixes in takeover self-proofread: (1) P1 bridge gloss
  `een feestdag die aan het weekend vastzit` → `een lang weekend`;
  (2) an attempted varejo-gloss unification overflowed P2-feature and
  was reverted (P2 short gloss `winkels voor het publiek` retained,
  full form elsewhere — recorded in proofread-round1.md).
- Not published: no insert, no commit, no push, no index.json,
  weekly-direct untouched.
- Open: independent proofreading round; TO-FILL ×2 (Intercontinental
  final result 16 Dec; Liga Portugal results 21/22/27 Dec) to fill at
  closing review from official sources.
- Takeover-2 (2026-12-14): previous takeover drained while waiting on
  the render lock; this takeover re-verified core four SHA, viewed
  all 8 cards, fixed the P4/P8 matching label
  (`Verbind woord en betekenis` → `Verbind woord–betekenis` ×3),
  rebuilt + re-ran all gates, rendered (lock claimed 22:18:42Z at
  631 MB available, released by owner), wrote WEEKLY-KIT.md with
  measured four SHA. Final: text 8f30578b… 52,005 B; print
  6a1c525b… 961,830 B; web 0fdf11fc… 401,755 B; ABSTRACT 4ca1bc28…
  428 B. Not published: no insert/commit/push/index.json.
