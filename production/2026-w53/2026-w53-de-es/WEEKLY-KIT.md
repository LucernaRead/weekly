# WEEKLY-KIT — 2026-w53-de-es

German target, Spanish reader explanations. Die Lucerna VOL.10,
week 28 December 2026–3 January 2027. Fan-out of FINAL core `core-de`
(independent proofread round 4, FINAL).

- Source core: `/home/hatch/workspace/weekly-git/production/2026-w53/core-de/`
  Core four SHA recomputed at start, all match core KIT §8:
  - text `4a2d001aa25a089023b79f84dbe7ff300118ce18c1c34dcfe34705ca25e76cea` 45,249 B
  - print `1fd0321b740509c5484196a0be937334e4f797861cdfb6c418ea6128c1834fcb` 642,022 B
  - web `bcec307289b085da0109e4fe798c421e0589bd4ccfac2b99dddf592f6e744c44` 328,233 B
  - ABSTRACT `f70b5c26f4d0eae1411c6328e20c1c2c03839838436d8902195c03f2586457e2` 314 B
- Reference editions: W53 `2026-w53-de-en` (explanation-layer scope,
  Build/repro + Measurements shape; de excerpt seed set by de-en,
  exercises=150 at insert), W53 `2026-w53-ja-es` + W52 `2026-w52-de-es`
  (Spanish furniture/badge conventions).
- This edition: 8 pages, 150 exercises (by page 10/18/18/18/18/18/12/38;
  A2 69 / B1 68 / B2 13), same numbering, keys and printed notes.
- Scratch/logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-de-es/`

## Translation conventions (explanation layer only)

Frozen byte-identical: German articles, exercise prompts/options/matching
words, keys AND notes, MUSTER text, captions, heads, box titles/items,
chart labels, table rows, P7 lesson paras/examples, clinic wrong/right
sentences, `label`/`invite`/reader letter, teaser, P8 writing prompt,
`— SEITE n —` separators, P8 keys header German part.

Translated (native Spanish): bridges/glosses (German term kept,
explanation in Spanish), vocab `words` lists (term kept, gloss in
Spanish), P7 `tb` explanations after `=`, clinic notes, P7 intro at
y=262, `defer` (TO-FILL 8 marker verbatim inside), word-of-week
explanation, phrases second elements, masthead/tagline/top strip,
"Más en la página 3", "Más en la página 2.", BLITZQUIZ caption,
"Respuestas en la página 8", "Los datos de la semana", etvous
("¿Y usted? … ¡Escriba dos frases en alemán!"), instr + type labels,
`Opciones:`.

- Type labels: Lückentext→Texto con huecos, Multiple Choice→Opción
  múltiple, Richtig oder falsch→Verdadero o falso, Satzbau→Construcción
  de oraciones, Umschreiben→Reescritura, Wortpaare→Emparejamiento,
  Dialog→Diálogo, Schreiben→Redacción.
- instr: Ergänzen→Completa, Rechnen→Calcula, Entscheiden→Decide,
  Ordnen→Ordena, Ordnen Sie zu→Relaciona, Umschreiben→Reescribe.
- Furniture: footer `Die Lucerna　SEMANARIO ALEMÁN VOL.10　TEXTOS EN
  ALEMÁN　EXPLICACIONES EN ESPAÑOL` + `Página {n} de {total}`; gloss
  prefix `Nota — `; top strip `WÖCHENTLICH AUF DEUTSCH　CADA SEMANA`;
  subtitle `SEMANARIO ALEMÁN　VOL.10　MUJERES EN EL TRAMPOLÍN`;
  tagline `TEXTOS EN ALEMÁN　EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA
  LOS LECTORES HISPANOHABLANTES`; P8 band `ÜBUNGEN & ANTWORTEN
  Ejercicios y respuestas` / `SCHLUSSTEST　Prueba final　Alle Antworten
  unten auf dieser Seite　Todas las respuestas al final de esta
  página`; MUSTER label `MUSTER　Texto modelo (100 palabras)`;
  ANTWORTEN header `ANTWORTEN　TODAS LAS RESPUESTAS CON NOTAS BREVES
  (PÁGINAS 1–8)`.

Applied via scratch `map.json` (98 literal rules, 297 replacements) +
`apply_map.py` (two-phase: every count verified sequentially on
in-memory copies, abort writing nothing on mismatch; applied cleanly
first run). Build sources edited only via exec Python scripts.
One post-map layout fix (P7 col3 ended y=1572.5, into the SÄTZE DER
WOCHE rule at 1548): shortened two `tb` glosses and the `defer` line
(count-asserted replace); P7 col3 then ends y=1484.0. Stale core
PDFs/text/KIT/proofreads copied with the core were moved (not deleted)
to scratch `stale-core/`.

## Build / reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-de-es
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # reg.json + 2026-w53-de-es.text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print PDF, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-fat> Die-Lucerna-VOL10-de-es.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> Die-Lucerna-VOL10-de-es.web.pdf
```

Render lock claimed atomically (mkdir + owner.txt `w53-de-es-builder`,
2026-12-21T16:42:43Z), memory available 1,161,148 kB at claim
(≥500 MB gate), released 16:43:50Z after verifying own marker;
foreign locks never touched.

## Measurements / gates (final build, 2026-12-21)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  Flow ends: P1-headline 1713, P1-quiz 2486, P2-ex 2247, P3-ex 2141,
  P4-ex 2347, P5-ex 2132 (col 2/3), P6-ex 2220, P7 col3 1484,
  P8-battery 1260, P8-keys 2171 (bottom 2560).
- verify.py rc=0: TOTAL 150, numbering continuous, SVGs byte-identical
  on re-run, SOP 1.1 style audit True, P7 verbatim ≥2 each (phrase 1
  = 3 incl. MUSTER), forbidden terms none, no CJK, headline 30/56,
  Spanish footer + `Página N de 8` 8/8, top band no overlap
  (765..1185), edition line width 1133.125, MUSTER label + 100 words,
  P8 min font 13.0 units = 9.75 pt.
- Registry vs core: n/page/level/key/note identical 150/150;
  **keydiff = []** (types differ legitimately by translated labels:
  Texto con huecos 55 / Opción múltiple 52 / Construcción de
  oraciones 13 / Verdadero o falso 8 / Emparejamiento 12 / Diálogo 5 /
  Reescritura 4 / Redacción 1).
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged.
- freeze.py diff core→edition: rc=0; added CJK = 6 chars, all U+3000
  fullwidth furniture separators, no CJK glyphs; 256 added Latin
  strings, all explanation-layer/furniture (bridges, glosses, instr
  labels, furniture), removed strings all German explanations/furniture.
- p8.py compare: **CLEAN**, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], **keydiff=[]** (note-set equal to core).
  P8 answer min font 9.75 pt; last answer baseline y=2553.86 SVG units
  (footer 2624), same as core.
- occlusion_audit.py: selftest OK (6 planted classes fired), **0 flags**,
  NEW vs core 0.
- boxtitle_check.py: 28 titles, 226 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. spill_sweep.py: 32 boxes, 0 SPILL / 88 OBSERVE
  (adjudicated non-spill).
- pdftotext print vs web: **byte-identical, 46,365 bytes each**
  (unchanged by JPEG passthrough; 10 TO-FILL markers).
  Both PDFs 8 pages, 1462.5×2025 pts.
- Print PDF flate_to_jpeg q80: 3,523,306 → 648,113 B, render
  mean-abs-diff at 72 dpi worst page 0.000081, mean 0.000032
  (≤0.0005 gate).
- Web PDF webpdf.py + flate_to_jpeg q80: 944,075 → 334,347 B, render
  mean-abs-diff worst page 0.000370, mean 0.000112 (≤0.0005).
  Text layer byte-identical to print.
- pdffonts print+web: all embedded/subset/unicode; Newsreader
  Regular/Bold/Italic + UnifrakturMaguntia + Noto Sans/Serif CJK SC
  subsets (fullwidth separators only); reader layer Latin
  (Newsreader), no tofu seen on cards.
- 8 cards viewed in full: no overflow/overlap/footer intrusion;
  images and credits as core (P1 Berlin fireworks, P3 Sternsinger,
  P4 1907 ski jump, P7 reading room, P8 darts).
- Weekdays re-verified (`date -d`, Europe/Berlin): 28 Dec Mon,
  29 Dec Tue, 31 Dec Thu, 1 Jan Fri, 2 Jan Sat, 3 Jan Sun,
  5 Jan Tue, 6 Jan Wed, 8 Jan Fri — all as printed.

## Final files (SHA-256, lowercase)

- `2026-w53-de-es.text.md` — 45,276 B —
  `5083bff3322fb60feb627d52781e768a1b091887c2f05ad16b4d37623fa222c0`
- `Die-Lucerna-VOL10-de-es.pdf` (print, q80) — 648,113 B —
  `bb08be93ee00f3640f14ed56e0d5fb03157341d914e8bf153b7ef3bcce1d5bd9`
- `Die-Lucerna-VOL10-de-es.web.pdf` (web, q80) — 334,347 B —
  `0cea61773934e2b3c6eb2660826c2a0546b7e4d767456cb2a47be38b81f30672`
- `ABSTRACT.txt` (Spanish, one line, no ASCII double quotes) — 434 B —
  `e5a03a6366837126bdf06b617169dac505bb285d742e0d4dd1852d578a6e6ad6`

## TO-FILL (10 literal markers, carried verbatim from the core, 1:1 with core KIT §5)

1. [TO-FILL 1 · fällig 28. Dezember bis 3. Januar] P4 — Vierschanzentournee results.
2. [TO-FILL 2 · fällig 29. Dezember] P3 — Sternsinger actual participation.
3. [TO-FILL 3 · fällig 31. Dezember] P1 — Berlin "Yeah 27!" attendance.
4. [TO-FILL 4 · fällig 27. Dezember] P4 — darts German round-3 results;
   [TO-FILL 4 · fällig 3. Januar] P4 — darts final result (two markers).
5. [TO-FILL 5 · fällig 3. Januar] P3 — NEINhorn opening audience.
6. [TO-FILL 6 · fällig 31. Dezember] P4 — Silvesterlauf results.
7. [TO-FILL 7 · fällig 31. Dezember] P3 — Dinner for One ratings.
8. [TO-FILL 8 · fällig vor VOL.11] P7 — real reader letters (marker inside
   the Spanish defer line, verbatim).
9. [TO-FILL 9 · fällig 1. Januar] P6 — fireworks sales/PM values.

Grep-verified: text.md 10, pdftotext 10 (1,2,3,5,6,7,8,9 once each,
4 twice). Nothing invented, no results pre-written.

## Proofread

proofread-round1.md: builder self-check (not FINAL).
proofread-round2-independent.md: NOT FINAL — 1 defect class, 21 places
(Spanish tú/usted register mix) + 2 adjudication items.
Fix round 3 (2026-12-21, coordinator adjudication; detail fix-round3.md):
19 exercise-block instructions usted→tú (Lea→Lee, elija→elige,
Complete→Completa, Calcule→Calcula, Elija→Elige, Decida→Decide,
¡Ordene→¡Ordena, Reescriba→Reescribe, Fíjese→Fíjate), P7 FEHLERKLINIK
intro → "corrígelos primero tú y luego compara", ABSTRACT
"aprenda alemán leyendo" → "aprende alemán leyendo", P7 toolbox
"zwischen den Jahren = los días entre Navidad y Año Nuevo" (was
"los días después de Navidad"; same 2-line wrap, P7 col3 still ends
y=1484.0, no layout give-back needed). Kept unchanged per adjudication:
the four "¿Y usted? … ¡Escriba dos frases en alemán!" boxes (mirror
German UND SIE?), P3 "die Kreide — se escribe con ella en la puerta",
P7 "sinken significa: bajar." German core layer untouched.
Rebuilt whole edition (run.py TOTAL 150 zero warnings → dump_reg →
render under render.lock.d owner w53-de-es-fix3, MemAvailable
778,220 kB at claim → webpdf → flate_to_jpeg q80 both PDFs).
All gates re-run clean (proofread-round3-self.md; logs in scratch
gates-round3/): verify rc=0; freeze diff rc=0, added CJK 6 all
U+3000; p8 compare CLEAN 150/150 keydiff=[]; occlusion 0 flags NEW 0;
boxtitle 28 titles/226 lines 0/0/0; spill 32 boxes 0 SPILL/88 OBSERVE;
pdftotext print=web=fat=raw byte-identical 46,365 B; both PDFs
8 pages 1462.5×2025 pts; pdffonts all emb/sub/uni; render diff
print worst 0.000081, web worst 0.000370 (≤0.0005); usted grep residual
only the four ¿Y usted? boxes; 8 cards viewed in full, clean.
proofread-round3-self.md: fixer self-check (not FINAL). Fresh full
independent round still required before FINAL (SOP §8.4).
No insert/commit/push; index.json untouched.
