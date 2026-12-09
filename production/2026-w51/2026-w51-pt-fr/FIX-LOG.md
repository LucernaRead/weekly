# FIX-LOG — W51 pt-fr fan-out (target pt, reader fr)

## Fix 1 — P4 gloss overflow (found in build 1, 2026-12-08 ~21:26 UTC)

- **Symptom:** `run.py` build 1 reported 1 FLOW OVERFLOW:
  `!! FLOW OVERFLOW [P4-main] col 2 y=852 need 247 bottom 1080`.
  The P4 gloss box needed 247 px but only 228 px remained in the
  P4-main flow; the gloss would have drawn past the region bottom.
- **Cause:** the French P4 gloss was one line longer than the core's:
  « artilheiro — celui qui marque le plus de buts » and
  « goleou — a gagné par beaucoup de buts » (plus
  « rodada — les matchs d'une semaine du championnat ») wrapped the
  « Note — … » box to 6 lines. The core ends P4-main at y≈1069/1080
  (pt-de: 1069); the French gloss pushed it 19 px past the bottom.
- **Fix (via the map, not a hand-edit):** shortened the gloss pair in
  `gen_map.py` to
  « penta — cinq fois champion · artilheiro — le meilleur buteur ·
  cair — descendre en Série B · rodada — les matchs de la semaine ·
  goleou — une large victoire. »
  (definitions now match the P8 answer notes Q52–Q55 verbatim in
  meaning: « meilleur buteur », « large victoire »). Edition sources
  were restored from core-pt, the map regenerated (207 entries),
  re-applied, and the edition rebuilt from scratch (pt-de Fix-1
  procedure).
- **Verification:** build 2 `run.py` rc=0, 0 FLOW OVERFLOW /
  0 HEAD TOO WIDE / 0 BOX TITLE TOO WIDE, TOTAL 150;
  `flow[P4-main] ended col 2/2 y=1069 (bottom 1080)` — identical to
  pt-de. All other gates re-run green after the rebuild (freeze diff,
  p8 extract 150/150, compare CLEAN, occlusion 0, boxtitle 0,
  spill 0).

## No other fixes

- No overflow / HEAD TOO WIDE / BOX TITLE TOO WIDE in build 2.
- No other defects found in the text-level proofread (see
  proofread-round1-self.md); visual check of all 8 cards follows
  the render.
