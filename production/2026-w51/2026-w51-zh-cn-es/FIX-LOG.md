# FIX-LOG — 2026-w51-zh-cn-es (target zh-cn, native es)

Build history: build 1 → build 2 (F1/F2/F3) → build 3 (F4) → build 4 (F5) → build 5 (F6) → build 6 (F7, final). All builds `run.py` exit 0; build 6 is the shipped build (rendered 2026-12-08 23:03–23:04 UTC).

## F1 — HEAD TOO WIDE ×2 (build 1 → build 2)

- Symptom: `run.py` build 1 warned HEAD TOO WIDE ×2, both P7, 24 pt, column width 422.5 px: A2 `Palabras nuevas` kerned 439.2 px; B2 `Una instantánea` kerned 466.1 px.
- Fix: shortened to `Palabras` (351.8 px) and `Instantánea` (414.1 px kerned, 8.3 px slack). 24 pt kept uniform — a 23 pt shrink was rejected (0.1 px slack too tight, since CairoSVG draws unkerned).
- Verification: build 2 zero warnings; `boxtitle_check.py` 0 DEFECT.

## F2 — FLOW OVERFLOW P8-keys (build 1 → build 2)

- Symptom: build 1 P8-keys ended col 3 y=2589 vs bottom 2560 (29 px over, ~2 wrapped lines). Registry dump comparison: 10 keys had gained a line; total key lines core 153 → es 163.
- Fix: 8 P8-note shortenings, each re-verified to wrap to 1 line at 13.3 pt (via `dump_reg.py` REG dumps). Shortenings recovered all 10 lines (key lines back to 153).
- Verification: build 2 P8-keys ends 2506; `p8.py compare` CLEAN.

## F3 — 3 untranslated f-strings (build 1 → build 2)

- Symptom: after build 1, 3 English f-strings found in the edition sources (Python 3.12 tokenizes f-strings as FSTRING_*, the literal extractor missed them): `content8.py:100` glossline, `:101` Q150 note, `:122` `— Page {pg} —`.
- Fix: translated in place — `Escritura — no hay una única respuesta correcta. Sigue un modelo de {NCHARS} caracteres.`; `Tarea abierta — modelo en la sección F, arriba ({NCHARS} caracteres)`; `— Página {pg} —`.
- Verification: build 2; `verify_map.py` PASS; no English f-strings remain (source scan).

## F4 — P8-note time dropped (build 2 → build 3)

- Symptom: freeze-diff adjudication caught digit runs core-only `{'06': 2, '21': 2}` — the F2 shortening had dropped the time `21:06` from the Q3/Q9 P8 note (stems keep 21:06).
- Fix: restored `La preventa superó los ¥100 millones el 5 de diciembre, 21:06.` — verified 1 line for both Q3 and Q9.
- Verification: build 3 clean; digit runs identical 1211 = 1211.

## F5 — P1 press-time paragraph spill (build 3 → build 4)

- Symptom: `spill_sweep.py` found 1 SPILL — P1 press-time paragraph last line `añadirán antes del cierre. Horas de Pekín.` 6.30 px below its box bottom (core 4 lines vs mine 5 at 18.5 pt sans, width 378.5).
- Fix: shortened to `Cierre: 7 de diciembre. Finales de esports el 13 de diciembre; apertura del Mundo de Hielo y Nieve por confirmar — los resultados se añadirán antes del cierre. Horas de Pekín.` — verified 4 lines, all facts kept.
- Verification: build 4 `spill_sweep.py` 0 SPILL (36 boxes, 102 candidates).

## F6 — P1 badge overlap (build 4 → build 5)

- Symptom: visual check of the P1 card found the masthead butterfly emblem overlapping the badge text. The tables.py badge `TEXTOS EN CHINO SIMPLIFICADO　EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA LOS LECTORES HISPANOHABLANTES` measures 936 px with PIL (Newsreader SemiBold 14 pt), ending x≈1024 — the emblem is a nested `<svg x="927.0" y="384.5" width="96" height="71.0">`, so the badge runs through x 927–1023 and the letters `ABLA` of HISPANOHABLANTES are hidden behind the butterfly (confirmed by a 3× zoom crop, `qc/p1-badge-zoom.png`). The earlier 830.9 px measurement was wrong (wrong font/weight). Core badge ends ~625, fr-es badge ends ~890 — the overlap is specific to this edition.
- Fix: badge shortened to `TEXTOS EN CHINO SIMPLIFICADO　EXPLICACIONES EN ESPAÑOL — EDICIÓN PARA HISPANOHABLANTES` (794.9 px, ends 882.9, 44 px clear of the emblem). Keeps all information. `content12.py:24`, `map.json`, and `checks.py` BADGE constant updated.
- Verification: build 5 `run.py` zero warnings; P1 card re-checked visually — badge clears the emblem (see `proofread-round1-self.md` §6).

## F7 — Untranslated `and` in Spanish prose (build 5 → build 6)

- Symptom: self-proofread full read (round 1) found one English word inside Spanish prose, P7 B1: `Dos palabras más: 不烧心 (bù shāoxīn) and 大结果 (dà jiéguǒ). …` — the English connective survived inside a mapped literal (the map value had kept it from the core's `Two more words: … and …`).
- Fix: `and` → `y` in `content7.py:43` and the matching `map.json` entry. Source-wide scan for English function words in string literals after the fix: 0 others (only Python `and` operators in code, and legitimate `China Haul` / `Photo:` / acronyms).
- Verification: build 6 `run.py` zero warnings, TOTAL 150; `verify_map.py` PASS; full gate set re-run green (freeze baseline 8/8, adjudication PASS, p8 CLEAN, boxtitle 0 DEFECT, spill 0 SPILL, occlusion 0 flags, checks PASS, three-way PASS on the final print PDF); P7 card re-checked visually — `y 大结果` renders cleanly, no reflow. Only p7 SVG changed build 5 → build 6.
