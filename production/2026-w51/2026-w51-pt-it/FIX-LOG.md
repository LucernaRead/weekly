# FIX-LOG — W51 pt-it fan-out

## Fix 1 — P8 match-set instruction overran into column 3 (found by the occlusion gate, 2026-12-08 ~21:40 UTC)

- **Symptom:** `occlusion_audit.py` flagged 2 TEXTX overlaps on P8: the
  instruction `Abbina la parola alla definizione` (19.5 pt at x=1185,
  col 2) overran into col 3 by 34.8 px, overlapping the model-text
  lines at y≈744–763.
- **Cause:** `match_set` draws the instruction at x+196; the Portuguese
  original (29 chars) ends just before x=1439.5, but the Italian
  translation (34 chars) crossed it.
- **Fix (via the map, not a hand-edit):** shortened the instruction to
  `Abbina parola e definizione` in `gen_map.py`. Edition sources were
  restored from core-pt, the map regenerated (206 entries), re-applied,
  and the edition rebuilt from scratch (same restore → regenerate →
  re-apply → rebuild pattern as pt-de's F1 in its FIX-LOG.md).
- **Verification:** occlusion audit after the rebuild: **0 flags**.
  All other gates re-run green after the rebuild (run.py TOTAL 150,
  freeze diff, p8 compare CLEAN, boxtitle 0, spill 0, text layer
  byte-identical). P8 card viewed: the instruction fits on one line,
  no overlap.
- **Scope check:** the other P8 `match_set` instruction (F section,
  141–144) is the same shortened string and fits; no other
  `match_set` / long-instruction overflow exists on P8.

## No other fixes

- No overflow / HEAD TOO WIDE / BOX TITLE TOO WIDE in either build
  (run.py TOTAL 150 both times; P8-keys ended col 3 y=2299 both times).
- No other defects found in the visual check of all 8 pages.
