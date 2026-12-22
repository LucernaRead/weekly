# WEEKLY-KIT — 2026-w53-es-ru

## 1. Spec
- Edition: W53, VOL.10, target Spanish (`es`), explanation layer Russian (`ru`).
- Issue dates: 2026-12-28 to 2027-01-03. Masthead: La Lucerna. 8 pages.
- Exercises: 150 (A2 43 / B1 79 / B2 28; by page 10/18/18/18/18/18/12/38).
  By type: complete-sentence 51, multiple-choice 52, matching 12,
  transformation 9, true/false 4, cloze-choice 13, sentence-building 4,
  translation 4, writing 1. P8 model text: 83 words.
- Spanish core text frozen verbatim; only the explanation layer and
  furniture are natively rewritten in Russian (cases/aspect/prepositions,
  Russian date/time style, decimal comma, space thousands separator).
  The Marta editor-example letter, including its fullwidth parentheses
  `（ejemplo, escrito por la redacción）`, is core-verbatim in source.
- Week word: `campanada`. Images and licences unchanged from core KIT §5.
- Status: builder self-proof complete; independent proofread round 2
  NOT FINAL (4 findings), all 4 fixed 2026-12-21; independent
  round 3 NOT FINAL (3 seam findings), fixed 2026-12-21 by the
  general Cyrillic seam fix below (see FIX-LOG.md); NOT
  self-certified FINAL. Fresh independent proofread still required.

## 2. Core (read-only) and its four SHA-256
Core: `production/2026-w53/core-es/`, verdict FINAL
(`proofread-round6-independent.md`, full independent proofread, zero
findings; TO-FILL by design). Recomputed 2026-12-21, match core KIT:
- text `2026-w53-es-es.text.md`, 51,241 B:
  `d4e937a0a0d109f972ad16dbed5f4562b83ccd6772f33c363b5b2b6a3cb8d58f`
- print `La-Lucerna-VOL10.pdf`, 2,087,228 B:
  `27a784aaa089b18b1f5bc589abf5a64b8174de3803c0899ca9fa7722c671d361`
- web `La-Lucerna-VOL10-web.pdf`, 675,636 B:
  `aef7041d6d0e9ff646b8a7f5885e02b9e8e43cdbfb518fb2dc1e8b08e5de13cd`
- ABSTRACT, 270 B:
  `14518432373d90e7f7579b2b70b1462fc87e3d977d214b808955f297cd6361ac`

## 3. Excerpt seed (Spanish family, verbatim) and exercises
- excerpt: `El jueves 31 de diciembre, España come doce uvas a medianoche. Una uva por cada campanada, un deseo por cada mes.`
- exercises: 150

## 4. Furniture provenance
`tables.py` has no Russian furniture column (verified 2026-12-21:
`no established furniture column for native 'ru' (established: _note, de,
es, fr, it, nl, pt)`). Furniture strings are therefore the published
W52 es-ru strings, checked against
`weekly-direct/issues/2026-w52/2026-w52-es-ru/2026-w52-es-ru.text.md`
and `.md`, with VOL.9 changed to VOL.10:
- top middle: `НАСТОЯЩИЙ ИСПАНСКИЙ КАЖДУЮ НЕДЕЛЮ`
- masthead subline: `ИСПАНСКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.10　LAS UVAS　LA PUERTA SANTA　LA LIGA`
- pairing badge (y=614): `ТЕКСТ НА ИСПАНСКОМ　ПОЯСНЕНИЯ НА РУССКОМ — ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ`
- footer: `La Lucerna　ИСПАНСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.10　ТЕКСТЫ НА ИСПАНСКОМ　ОБЪЯСНЕНИЯ НА РУССКОМ`,
  right: `Страница {n} из {total}`
- gloss prefix: `Прим. — `
- writing bridge: `Письменное задание (нет единственно верного ответа); образец — ниже.`

## 5. Translation exercises (P8 E, 137–140) and keydiff
- 137 key (es→ru): `По одной виноградине на удар колокола.`
- 138 key (es→ru): `В четверг открывается Святая дверь.`
- 139 prompt (ru→es): `Минимальная зарплата растёт до 1 286 евро. → ___`
  (Spanish key unchanged from core)
- 140 prompt (ru→es): `Предварительный показатель — не окончательный. → ___`
  (Spanish key unchanged from core)
- p8 compare keydiff: `[137, 138]` only.

## 6. TO-FILL (11 spots, 5 groups; same values/order as core, not pre-written)
1. P1 campanadas audience, channels/share, data 1–2 Jan — 1 spot.
2. P3 Puerta Santa opening ceremony as it happened, 31 Dec 11:30,
   cathedral source — 1 spot.
3. P3 New Year opening-weekend box office, 1–3 Jan, distributor — 1 spot.
4. P4 San Silvestre results and LaLiga matchday 18 scores, 2–3 Jan —
   5 spots (article ×2, results boxes, schedule table, table note);
   organiser/LaLiga official sources.
5. P6 December IPC adelantado — 2 spots (article, timeline);
   30 Dec 9:00 INE, labelled preliminary, final 14 Jan.

## 7. Build / reproduce
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
```sh
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-es-ru
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # SVG + registry, TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py <scratch>/reg.tsv
# text export: scratch export_text.py <edition> 2026-w53-es-ru 2026-w53-es-ru.text.md
# render ONLY under memory gate (>=500 MB available) + atomic render lock
# (tools/render.lock.d + owner.txt, release own lock only); render.py
# writes cards/, print PDF, web PDF (tools/webpdf.py), then JPEG
# passthrough recompression (flate_to_jpeg.py --quality 80) on both.
```
Edition-local `svglib.py` changes vs core: `_D5_READER = "ru"` (sans
Latin+Cyrillic → Noto Sans), serif Cyrillic → Noto Serif / Italic
(measured Medium/MediumItalic, bold Bold/BoldItalic), D2 unkerned-advance
for runs ending in space or followed by another run, and a serif seam
fix: spaces/punctuation/digits flanked by Cyrillic stay in the Noto
Serif run (isolated Newsreader space runs rendered glued on the P8 card,
e.g. `Минимальнаязарплата`; Spanish-only text is unaffected).
Round-2/3 seam fix (general, `Page.text` render time only): every
maximal segment of spaces/punctuation/digits/symbols touching
Cyrillic on either side joins the Noto Serif run -- opening and
closing brackets, sentence period, dash/arrow-adjacent punctuation,
digits after a Russian word, the space between a Latin and a
Russian word. As separate thin Newsreader runs these glyphs read as
glued to the Medium Cyrillic on one side and as an extra space on
the other; inside the Cyrillic run CairoSVG positions them with
the Russian advances and weight. Latin letters stay Newsreader
(Spanish-only strings byte-identical); characters Noto Serif lacks
(arrow, check, ideographic space) keep their class. `_runs`/
`text_w` untouched, so wrap geometry and the run log are
unchanged; anchored seam lines total by the unkerned advance
CairoSVG actually renders (probe-verified).

## 8. Measurements (final build after round-3 seam fix, 2026-12-21)
- run.py: zero `FLOW OVERFLOW` / `HEAD TOO WIDE` / `BOX TITLE TOO WIDE`,
  TOTAL 150, MODELO 83 words. Tightest flows: P2-feature ends y=1537
  (bottom 1540), P4-main y=1073 (bottom 1080), P8-keys y=2472 (bottom 2560).
- P8 answer minimum font 10.12 pt; lowest answer baseline y=2552.04 px,
  footer rule y=2596, clearance 43.96 px.
- Render lock claimed attempt 1; available memory at render
  1,092 MB (>= 500 MB gate); own lock released.
- Print PDF 868,170 B; web PDF 616,879 B; both 8 pages, 1462.5 × 2025 pt.
- Whole-book seam geometry scan (PyMuPDF char origins + glyph ink
  boxes, scratch-fix2-es-ru/gaps-after.txt): 7,241 Cyrillic-seam
  no-space pairs, ink gap median 0.089 em, max 0.291 em (the 10
  flags are all the letter-spaced P1 kicker, by design); 1,384
  space pairs, ink gap min 0.255 em, median 0.352 em -- zero
  glued, zero extra-space at Cyrillic seams.
  pdftotext print/web: 62,637 B each, byte-identical (`cmp` clean).

## 9. Edition four SHA-256 (final build)
- text `2026-w53-es-ru.text.md`, 61,557 B:
  `fde17ec91c751ef3f857374835597eb8d8dc5c4762a328e93dafd5992305ba53`
- print `La-Lucerna-VOL10-es-ru.pdf`, 868,170 B:
  `3b0792dce19be78971c7f72d13f092d239a62ba09c555752067db0d1bf736dcd`
- web `La-Lucerna-VOL10-es-ru-web.pdf`, 616,879 B:
  `5163acc167fdbf122b9c92055c35fd7f51e93e1a230e2a0e9535587ea7fe7bc9`
- ABSTRACT `ABSTRACT.txt`, 673 B:
  `d3c0065e75c3133d8d1e7805237d0b61ef5484c7ad7fbd77a00943211c5c83bb`

## 10. Proofread record
Builder self-check: `proofread-round1.md` (not FINAL). Independent
round 2: `proofread-round2.md` (NOT FINAL, 4 findings); independent
round 3: `proofread-round3.md` (NOT FINAL, 3 seam findings); fixes
logged in `FIX-LOG.md`. Sync notes: `SYNC-LOG.md`. ABSTRACT is Russian, one line, no ASCII double quote,
exercise-framed.
