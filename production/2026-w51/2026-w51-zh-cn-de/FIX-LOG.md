# FIX-LOG — 2026-w51-zh-cn-de

## Fix 1 — P1 press-time note spills out of its tinted panel (found by spill_sweep, build 1)

- Symptom: `spill_sweep.py` reported 1 SPILL on P1 (core: 0 SPILL).
  Box `(1439.5, 588.0, 422.5, 770.0)` is the tinted `#f0eee5` panel behind the
  P1 col-4 contents area; its bottom is y=1358.0. The German press-time
  paragraph wrapped to 5 lines (core: 4), so its last line
  "Alle Zeiten Pekinger Zeit." landed at baseline y=1364.3, 6.3 px below the
  panel's bottom edge.
- Cause: the German translation was 45 characters longer than the English
  ("Drucklegung: 7. Dez. Die E-Sport-Finals enden am 13. Dez.;
  Eröffnungsdatum der Eis- und Schneewelt noch offen — Ergebnisse vor
  Drucklegung einzutragen. Alle Zeiten Pekinger Zeit.", 199 chars vs 154).
- Fix: shortened the German to 4 wrapped lines, keeping every fact
  (press time Dec 7; E-Sport-Finals end Dec 13; ice-world opening still
  open; results to be filled before press time; all times Beijing time):
  "Drucklegung: 7. Dez. E-Sport-Finals enden 13. Dez.; Eiswelt-Eröffnung
  noch offen — Ergebnisse vor Drucklegung einzutragen. Alle Zeiten
  Pekinger Zeit." (149 chars; measured with `svglib.wrap`: 4 lines, last
  line "Alle Zeiten Pekinger Zeit."). "Eiswelt" is the short form of
  "Eis- und Schneewelt", unambiguous in context. Applied to
  `content12.py` line 96 via a Python replacement script.
- Re-verified: rebuild (TOTAL 150, no overflow), re-render, `spill_sweep`
  now 0 SPILL / 98 OBSERVE; `.text.md` re-exported (49,171 B).
  All other gates re-run green on the final render (see WEEKLY-KIT.md).

## D2 fix (mandatory, brief §9) — ported, not a defect fix

- Ported the core-ko D2 fix into this edition's `svglib.py` (trailing-space
  runs advance by the unkerned width, sum of per-char advances). Same
  position as core-ko / zh-tw-pt (after the D1 leading-space block, before
  the run is emitted). Verified: 258 trailing-space CJK↔Latin junctions in
  the final SVGs, 0 under-advanced (`d2_check.py` in scratch).
