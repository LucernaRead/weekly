# FIX-LOG — 2026-w51-de-fr

## F1 (blocking) — P4 gloss box overflowed the P4-main flow (found on the first build)

- **Symptom:** `run.py` on the first build reported
  `!! FLOW OVERFLOW [P4-main] col 2 y=815 need 277 bottom 1080`;
  the flow ended at y=1357, past the results table at y=1140.
- **Root cause:** the P4 `Note —` gloss box is measured at the box inner
  width (386.5); the French gloss wrapped to 7 lines (total 264.6 + 12
  gap = 276.6 ≈ 277) while the German core gloss takes 5 lines and the
  Spanish sibling's 6 lines. The box starts at y=815 in all three (the
  article paragraphs are frozen German), so only the French gloss
  overflowed. The gloss itself is correct French; it was simply one line
  too long for the fixed flow bottom.
- **Fix:** `content34.py` — shortened the first gloss item from
  `der Tabellenführer : l'équipe en tête du classement` to
  `der Tabellenführer : l'équipe en tête` (the gloss stays correct:
  Tabellenführer = the team at the top). The gloss now wraps to 6 lines
  (total 234.8 + 12 gap); the box ends at 1050.05, inside the 1080
  bottom; P4-main ends 1062, identical to the core and both siblings.
  Applied to the edition sources and the scratch build copy; the
  translation map (`apply_map_fr.py`) was updated to the shortened form
  and re-run idempotently (0 replacements).
- **Re-verification:** rebuilt (`run.py` rc=0, TOTAL 150, zero
  overflows); `verify.py` rc=0; P4 card re-rendered and viewed — the
  gloss box ends cleanly above the results table. All other gates re-run
  on the fix build (see WEEKLY-KIT.md §6).

## F2 (blocking) — P2 RECHNEN rule cut through `Jahr.` (found on the first build)

- **Symptom:** the full-width RECHNEN rule on P2 was drawn at y=1507.6,
  through the feature flow's col-0 last line `Jahr.` (baseline y=1518.1,
  ink to ~1525).
- **Root cause:** the RECHNEN section's `dy` was computed from the col-3
  boxes only (`dy = sy3 + sh + 26`); the shorter French UND SIE box
  pulled box4 to 1493.6, so dy = 1519.6 and the rule at dy−12 = 1507.6.
  Same defect class as de-en and de-es this week.
- **Fix:** `content12.py:227` — `dy = max(sy3 + sh + 26, 1545)` (rule at
  1533, ~8 clear below the `Jahr.` ink bottom). A higher floor (1566)
  was already known from de-en to overflow the P2 exercises flow, so the
  floor stays at the minimum that clears.
- **Re-verification:** rebuilt (`run.py` rc=0, TOTAL 150, zero overflows;
  P2-ex ends 2270/2560, fits); `verify.py` rc=0; occlusion 0 flags
  (selftest OK); P2 card re-rendered and the fix region checked visually
  at 2× — the rule sits clearly below `Jahr.` with clean space. All
  other gates re-run on the fix build (see WEEKLY-KIT.md §6).

## R1 (incident, no product impact) — de-en registry.json overwritten and restored

- **Symptom:** the first registry dump for this edition used `dump_reg.py`
  copied from the de-en edition without repointing its hardcoded `out`
  path, so it overwrote
  `scratch-fanout-de-en-dec07/registry.json` with the de-fr registry.
- **Recovery:** the de-en registry was regenerated from the de-en build
  copy (same script, correct sources): types back to English (Cloze /
  Multiple choice / Matching / True or false / Sentence building /
  Rewrite / Dialogue / Writing), page/level/key/note identical to the
  core (keydiff []), and the de-en build SVGs verified unchanged by the
  re-run (sha256 before/after identical). This edition's `dump_reg.py`
  `out` path was then fixed to the de-fr scratch dir and the de-fr
  registry re-dumped (150, keydiff [] vs core). No de-en edition files
  were touched; the de-en edition dir and its KIT SHAs are unaffected.
