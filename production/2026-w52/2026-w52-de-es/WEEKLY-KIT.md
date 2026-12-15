# WEEKLY-KIT — 2026-w52-de-es

German target, Spanish reader explanations. Die Lucerna VOL.9,
week 21–27 December 2026. Fan-out of FINAL core `core-de`
(independent proofread round 4, FINAL).

- Source core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-de/`
  Core four SHA recomputed at start, all match dispatch:
  - text `e27a13ed94e0345bae5d9cda3cc24cf24700fd57c593828e15cc60acea6688b3` 44,627 B
  - print `bd8ed9bc25dba0986ffa5af7bb1018a936f36d15c6c0adde4d206ef83833011a` 602,160 B
  - web `bdc708144bc23037cc1ee97a1b94b7b764a1b00280e4288c34c5f30a78527974` 312,986 B
  - ABSTRACT `4ba68580fa49c55ec44aacae436c970ce7bb1a26896cddce09bf80562f92cb71` 295 B
- Reference editions: W51 `2026-w51-de-es` (Spanish furniture/forms),
  W52 `2026-w52-de-en` (explanation-layer scope, 90-rule map shape).
- This edition: 8 pages, 150 exercises (by page 10/18/18/18/18/18/12/38;
  A2 69 / B1 68 / B2 13), same numbering, keys and printed notes.
- Scratch/logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-de-es/`

## Translation conventions (explanation layer only)

Frozen byte-identical: German articles, exercise prompts/options/matching
words, keys AND notes, MUSTER text, captions, heads, box titles/items,
chart labels, table rows, P7 lesson paras/examples, clinic wrong/right
sentences, `label`/`invite`/reader letter, teaser, P8 writing prompt,
`— SEITE n —` separators, P8 keys header German part.

Translated (native Spanish): bridges/glosses (German term kept,
explanation in Spanish), vocab `words` lists (term kept, gloss in
Spanish), P7 `tb` explanations after `=`, clinic notes, P7 intro,
`defer` (TO-FILL 10 marker verbatim inside), word-of-week explanation,
phrases second elements, masthead/tagline/top strip, "Más en la página 7",
"Más en las páginas 1 y 7", BLITZQUIZ caption, "Respuestas en la página 8",
"Los datos de la semana", etvous ("¿Y usted? … ¡Escriba dos frases en
alemán!"), instr + type labels, `Opciones:`.

- Type labels: Lückentext→Texto con huecos, Multiple Choice→Opción
  múltiple, Richtig oder falsch→Verdadero o falso, Satzbau→Construcción
  de oraciones, Umschreiben→Reescritura, Wortpaare→Emparejamiento,
  Dialog→Diálogo, Schreiben→Redacción.
- instr: Ergänzen→Completa, Rechnen→Calcula, Entscheiden→Decide,
  Ordnen→Ordena, Ordnen Sie zu→Relaciona, Umschreiben→Reescribe.
- Furniture: footer `Die Lucerna　SEMANARIO ALEMÁN VOL.9　TEXTOS EN ALEMÁN
  EXPLICACIONES EN ESPAÑOL` + `Página {n} de {total}`; gloss prefix
  `Nota — `; top strip `WÖCHENTLICH AUF DEUTSCH　CADA SEMANA`;
  subtitle `SEMANARIO ALEMÁN　VOL.9　ALEMANIA CANTA`;
  tagline `TEXTOS EN ALEMÁN　EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA
  LOS LECTORES HISPANOHABLANTES`; P8 band `ÜBUNGEN & ANTWORTEN　Ejercicios
  y respuestas` / `SCHLUSSTEST　Prueba final　Alle Antworten unten auf
  dieser Seite　Todas las respuestas al final de esta página`; MUSTER
  label `MUSTER　Texto modelo (100 palabras)`; ANTWORTEN header
  `ANTWORTEN　TODAS LAS RESPUESTAS CON NOTAS BREVES (PÁGINAS 1–8)`.
- FEHLERKLINIK Euro note keeps the German forms verbatim: "Tras un
  número, Euro no lleva plural con -s en alemán: ein Euro, fünf Euro.
  Pero en la lengua coloquial: die Euros." (de-en round-2 defect class
  avoided; no Spanish plural substituted for the German example).
  Deadline glosses keep inclusive semantics: "Pausa hasta el 8 de
  enero" (bis zum 8. Januar), defer "hasta el cierre de la edición"
  (bis Redaktionsschluss); no "antes de" strict-before wording.

Applied via scratch `map.json` (90 literal rules) + `apply_map.py`
(two-phase: every count verified sequentially on in-memory copies,
abort writing nothing on mismatch; applied cleanly first run).

## Build / reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-de-es
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings (run in scratch copy)
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # reg.json + 2026-w52-de-es.text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print PDF, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-fat> Die-Lucerna-VOL9-de-es.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> Die-Lucerna-VOL9-de-es.web.pdf
```

Build/verify/render were run in the scratch copy
(`scratch-fanout-de-es/build/`, verify.py BUILD repointed there);
final svg/cards/PDFs/text/reg copied into the edition dir. Render lock
claimed atomically (mkdir + owner.txt `w52-fanout-de-es`) after
contention polling (1–2 s), memory available 1,844 MB at claim
(≥500 MB gate), released after verifying own marker; foreign locks
never touched.

## Measurements / gates (final build, 2026-12-14)

- run.py: TOTAL 150, zero FLOW OVERFLOW / TOO WIDE / BOX warnings.
  Flow ends: P1-headline 1841 (rule 1844, same as core, visually clear),
  P1-quiz 2486, P2-ex 2508, P3-ex 2141, P4-ex 2347, P5-ex 2132,
  P6-main 1030, P6-ex 2352, P7 col3 1454.5, P8-battery 1227,
  P8-keys 2327 (bottom 2560).
- verify.py rc=0: TOTAL 150, numbering continuous, SVGs byte-identical
  on re-run, SOP 1.1 style audit True, P7 verbatim ≥2 each (phrase 1
  = 3 incl. MUSTER), forbidden terms none, no CJK, headline 25/56,
  Spanish footer + `Página N de 8` 8/8, top band no overlap, MUSTER
  label + 100 words, P8 min font 13.0 units = 9.75 pt.
- Registry vs core: page/level/key/note identical 150/150, frozen
  mismatches 0 (types differ legitimately by translated labels:
  Texto con huecos 55 / Opción múltiple 52 / Construcción de oraciones
  13 / Emparejamiento 12 / Verdadero o falso 8 / Diálogo 5 /
  Reescritura 4 / Redacción 1).
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged.
- freeze.py diff core→edition: rc=0; added CJK = 5 chars, all U+3000
  fullwidth furniture separators, no CJK glyphs; 249 added Latin
  strings, all explanation-layer/furniture; 209 removed strings all
  German explanations/furniture — no article text, keys or notes removed
  (reviewed string by string).
- p8.py compare: **CLEAN**, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], **keydiff=[]** (note-set equal to core).
  P8 answer min font 9.75 pt; last content bbox bottom 1916.6 pt / 2025 pt.
- occlusion_audit.py: selftest OK (6 planted classes fired), **0 flags**.
- boxtitle_check.py: 28 titles, 230 body lines, 0 DEFECT / 0 OBSERVE.
  spill_sweep.py: 32 boxes, 0 SPILL / 85 OBSERVE (adjudicated non-spill).
- pdftotext print vs web: **byte-identical, 45,679 bytes each**
  (cmp clean; 10 TO-FILL markers). Both PDFs 8 pages, 1462.5×2025 pts.
- Print PDF flate_to_jpeg q80: 3,331,171 → 608,259 B, render
  mean-abs-diff worst page 0.000087 (≤0.0005 gate).
- Web PDF webpdf.py + flate_to_jpeg q80: 929,106 → 319,129 B, render
  mean-abs-diff worst page 0.000332, mean 0.000131 (≤0.0005; q80 kept,
  no q85 needed). Text layer byte-identical to print.
- pdffonts web: Newsreader Regular/Bold/Italic + UnifrakturMaguntia +
  Noto Sans/Serif CJK SC subsets embedded (fullwidth separators only);
  reader layer Latin (Newsreader), Spanish glyphs Á/É/Í/Ó/Ú/Ñ/¿/¡
  render correctly on cards, no tofu.
- 8 cards viewed in full: no overflow/overlap/footer intrusion;
  images and credits as core (P1 four Advent flames visible).
- Weekdays re-verified (`date -d`, Europe/Berlin): 21 Dec Mon,
  23 Dec Wed, 24 Dec Thu, 27 Dec Sun, 29 Dec Tue, 31 Dec Thu,
  1 Jan Fri, 8 Jan Fri — all as printed.

## Final files (SHA-256, lowercase)

- `2026-w52-de-es.text.md` — 44,615 B —
  `5488238f7b12c491b85cf0489f92d3bb9f190bfc3a44427fa627c5636ab547b9`
- `Die-Lucerna-VOL9-de-es.pdf` (print, q80) — 608,259 B —
  `16664af5edaa7bc3d80bade09fd31b0775073577866fe20823df74d94d507221`
- `Die-Lucerna-VOL9-de-es.web.pdf` (web, q80) — 319,129 B —
  `61db11d827c6bc12e2d6ce0fd6523e8f2f89cea001888ff25bc7b134ed7c6a7f`
- `ABSTRACT.txt` (Spanish, one line, no ASCII double quotes) — 355 B —
  `9a5939aa16c2b51686989bce8e1ec83a48b231485f8a71a8113587330e84835d`

## TO-FILL (10, carried verbatim from the core, 1:1 with core KIT §5)

1. [TO-FILL 1 · fällig 18. Dezember] P6 — Bundesrat decision Haushalt/Pflegereform.
2. [TO-FILL 2 · fällig 20. Dezember] P4 — Handball-EM semi-finals + final.
3. [TO-FILL 3 · fällig 20. Dezember] P4 — Bundesliga MD14 results + Christmas table.
4. [TO-FILL 4 · fällig 19./23. Dezember] P4 — Darts-WM German results R1/R2.
5. [TO-FILL 5 · fällig 20. Dezember] P4 — Sportler des Jahres winners.
6. [TO-FILL 6 · fällig 23. Dezember] P1 — Deutschland singt / Union actual attendance.
7. [TO-FILL 7 · fällig 24. Dezember] P2 — Heiligabend actual weather.
8. [TO-FILL 8 · fällig 28. Dezember] P3 — Jumanji / Dunesday box office.
9. [TO-FILL 9 · fällig 28. Dezember] P5 — Christmas chart week #1 (GfK).
10. [TO-FILL 10 · fällig vor VOL.10] P7 — real reader letters (marker inside
    the Spanish defer line, verbatim).

Grep-verified: text.md 10 (1–10 once each, whitespace-normalized),
pdftotext 10. Nothing invented.

## Proofread

proofread-round1.md: builder self-check (not FINAL). Awaiting
independent proofread. No insert/commit/push; index.json untouched.
