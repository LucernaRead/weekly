# FIX-LOG — W51 pt-de fan-out

## Fix 1 — Q150 Escreva branch printed the key instead of ✓ (found in visual check, 2026-12-08 ~21:10 UTC)

- **Symptom:** P8 keys line 150 printed `150. Texto modelo abaixo — Modelltext unten (100 Wörter)`.
  The core prints `150. ✓ Texto modelo abaixo (100 palavras)`; the RESPOSTAS
  subtitle promises `Das ✓ markiert die offene Frage.` — the ✓ was missing.
- **Cause:** the map translated the exercise type `Escreva` → `Schreiben` in the
  `f.ex(...)` call, so the registry type became `Schreiben`; but the keys-flow
  branch in content8.py still tested `e_["type"] == "Escreva"`, which never
  matched, so the generic `N. key — note` branch ran instead of the
  `N. ✓ note` branch. (ko-de has the same branch as `== "Schreiben"`.)
- **Fix (via the map, not a hand-edit):** added map entry
  `e_["type"] == "Escreva"` → `e_["type"] == "Schreiben"` (count 1).
  Edition sources were restored from core-pt, the map regenerated (207 entries),
  re-applied, and the edition rebuilt from scratch.
- **Verification:** P8 SVG now has `150. ` + `✓` + ` Modelltext unten (100 Wörter)`
  at y=2283.3; `p8.py compare` went from `keydiff=[150]` to `CLEAN, keydiff=[]`;
  three-way check (b) now shows the documented by-design exception only
  (registry key `Texto modelo abaixo` vs printed `✓`). All other gates re-run
  green after the rebuild (freeze diff, occlusion 0, boxtitle 0, spill 0).
- **Scope check:** `grep` for other code-string type tests in content*.py /
  bslib4.py found no other `["type"] == ...` comparisons — this was the only one.

## No other fixes

- No overflow / HEAD TOO WIDE / BOX TITLE TOO WIDE in either build (run.py
  TOTAL 150 both times; P8-keys ended col 3 y=2299 both times).
- No other defects found in the visual check of all 8 pages.
