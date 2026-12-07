# Proofread — Round 1 (2026-w51-de-es)

Visual proofread of the rendered product: all 8 cards (`cards/*.png`, final
build after the P2 fix + re-render), the P8 keys at 2× (both halves), and the
P2 fix region at 2×. Read on 2026-12-07.

## Per page

- **P1** — Masthead, subtitle `SEMANARIO ALEMÁN VOL.8 CUARTO ADVIENTO Y FINAL
  DE BALONMANO`, tagline `TEXTOS EN ALEMÁN EXPLICACIONES EN ESPAÑOL — LA
  EDICIÓN PARA LOS LECTORES HISPANOHABLANTES`, headline, Spanish gloss,
  BLITZQUIZ 7–10 (`Lee la primera página y elige la respuesta correcta /
  Respuestas en la página 8`), word of the week with Spanish explanation,
  `Más en la página 3`, `Más en las páginas 3 y 7.`, footer `Página 1 de 8`.
  Times `20.30 Uhr` / `18.30 Uhr` (round-2 core fix preserved). Clean; no
  overlap, no cut text.
- **P2** — Feature, gloss box `Nota — der Fahrplanwechsel: …`, col-3 boxes,
  `UND SIE?` in Spanish, RECHNEN WIR MAL (`Los datos de la semana`),
  exercises 11–28. The fix region (`Jahr.` line + RECHNEN rule) checked at
  2×: the rule sits clearly below the `Jahr.` line with clean space. Footer
  `Página 2 de 8`.
- **P3** — Article, gloss box, FESTWÖRTER (Spanish glosses), `UND SIE?`,
  DER TIPP, 1930 market image + caption, exercises 29–46. Clean. (The
  exercise-B word bank splits across columns — inherited core cosmetic N1,
  recorded in the core KIT, not repaired.)
- **P4** — Article, results table (12. Spieltag & DFB-Pokal, all rows
  legible), gloss box, `UND SIE?`, exercises 47–64. `Alle Zeiten in MEZ`;
  the remaining `17.30` is the correct MD13 table time (So 13.12.
  Hoffenheim–Bayern). Clean.
- **P5** — Article, Bitcoin chart (bars + values), gloss box,
  JUGENDWÖRTER, `UND SIE?`, exercises 65–82. Ex. 71 reads
  `Am 2. Dezember erschien das Spotify ___.` (key `Wrapped`, unchanged).
  Clean.
- **P6** — Article, comparison box, bar chart, DIE ZAHLEN, DIE DEBATTE,
  gloss box, exercises 83–100. Ex. 98 bank carries `Kurzzeitpflege`
  (round-3 core fix preserved); zero `Verhinderungspflege` in print. Clean.
- **P7** — Three lessons (A2/B1/B2), WERKZEUGKASTEN with Spanish glosses,
  LESERBRIEFE (editor's example + disclosure in Spanish: no real letters had
  arrived by press time, they will appear in VOL.9), NOCH EIN WORT,
  SÄTZE DER WOCHE with Spanish explanations, FEHLERKLINIK with Spanish
  notes, VOL.9 teaser band. Clean.
- **P8** — Battery A–H (113–150), MUSTER `Texto modelo (100 palabras)`,
  ANTWORTEN `TODAS LAS RESPUESTAS CON NOTAS BREVES (PÁGINAS 1–8)`. Keys
  checked at 2×, both halves: legible throughout. Spot checks: 11. 13.
  Dezember, 16. 50 (2 × 25 = 50), 51. C (Zweiter im Sprint), 57. später
  (18.30 > 15.30), 71. Wrapped (Jahresrückblick), 98. Kurzzeitpflege,
  101. leuchtet (3. Person), 116. B (schaut 3. Person — stem `Am Freitag`,
  round-4 fix preserved), 141–144 matching keys, 145–149 dialogue keys,
  150. offene Aufgabe. All match the registry. Footer `Página 8 de 8`.
  Last baseline on the rendered card: y=2559.1 (`— SEITE 6 —` separator;
  last keys-text baseline 2551.96) — inside the 2560 guide, footer rule at
  2596 gives 36.9 clearance; identical to the core and to de-en.

## Weekday check (re-verified after translation, `date -d`, Europe/Berlin)

All weekday+date pairs correct: Sonntag 20 Dec, Freitag 18 Dec, Mittwoch
2 Dec, Dienstag 8 Dec, Montag 21 Dec, Freitag 11 Dec, Samstag 19 Dec,
Dienstag 15 Dec, Donnerstag 24 Dec, Donnerstag 17 Dec, Sonntag 13 Dec,
Samstag 5 Dec, Mittwoch 9 Dec, Mittwoch 16 Dec; short forms Di 01.12.,
Fr 04.12., Mi 02.12., Mo 07.12., Sa 05.12., So 06.12., So 13.12. P8 cloze
ex. 116 `Am Freitag … Martin Schindler gegen Vandenbogaerde` = Friday
18 Dec ✓; ex. 118 Samstag (Leipzig–Dortmund, 19 Dec) ✓; dialogue
Samstagabend ✓; passage Samstag 19 Dec Pietreczko–Klose ✓; MUSTER
Dienstag 8 Dec / Freitag 11 Dec / Samstag 19 Dec / Sonntag 20 Dec /
Mittwoch 2 Dec ✓. The four remaining `Am Dienstag` are all the correct
dated Tuesday 8 Dec mentions (Sachsen-Anhalt / Champions League).

## Junction-spacing check (German↔Latin junctions)

Measured on the P1 footer segments: the U+3000 separator is itself a
17-unit-wide blank glyph, so the visible gap between `Die Lucerna` and
`SEMANARIO ALEMÁN VOL.8` (and between the other footer segments) is a full
12.75pt blank — a clear visible gap, not glyph touching. Gloss lines mix
the kept German term and the Spanish explanation inside one text node with
`·`/`:`/`—` separators; every junction viewed on the 8 cards shows a clear
gap. The occlusion audit's TEXTX check (true ink boxes) reports 0 flags,
which covers cross-node glyph touching. No 0-gap / touching junction found;
nothing fixed on the render path, no source note edited.

## Defect found and fixed during the gates (before this visual round)

One defect, found by the occlusion audit on the first build: the full-width
RECHNEN rule on P2 cut through the article's last line `Jahr.`
(`[LINEX] p2-leben.svg 'Jahr.'`). Root cause: the RECHNEN section's `dy`
was computed from the col-3 boxes only; the shorter Spanish UND SIE box
pulled dy to 1519.6, rule at 1507.6, through the feature flow's col-0
last line (baseline y=1518.1, ink to ~1525). Fix in `content12.py`:
`dy = max(sy3 + sh + 26, 1545)` (rule at 1533, ~8 clear of the ink). A
higher floor (1566) was already known from de-en to overflow the P2
exercises flow, so the floor stays at the minimum that clears. Rebuilt,
re-rendered P2 + both PDFs, re-ran all gates, and confirmed the fix
visually at 2×. Full record in `FIX-LOG.md`. The visual round on the final
product found no further issues.

## Gates (final build)

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / TOO WIDE; P8-keys flow end 2327
  (inside the 2560 guide); last baseline on the rendered P8 card 2559.1.
- `verify.py`: rc=0 — TOTAL 150, numbering continuous, SVGs byte-identical
  after verify run, style audit clean, P7 verbatim 2× each, no forbidden
  terms, no CJK, Spanish footer + `Página N de 8` on all 8 pages, MUSTER
  label + 100 words, P8 floor 9.75pt, registry freeze OK 150/150.
- `freeze.py baseline` (core re-render): 8/8 SVGs byte-identical.
- `freeze.py diff` core vs edition: rc=0; added CJK only U+3000
  separators (6); 256 added Latin strings, all explanation-layer /
  furniture, reviewed string by string; removed strings all German
  furniture / explanations — no article text, no keys, no notes removed.
- `p8.py extract`: 150/150 noted. `p8.py compare`: CLEAN, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- `occlusion_audit.py`: 0 flags (selftest OK).
- `pdftotext` print vs web: byte-identical (46,936 bytes each; layout
  104,488 bytes each).
- Registry vs core: page/level/key/note identical 150/150.
- `.text.md` export: 49,901 bytes, 150 exercises, registry keydiff [].
- Weekday re-check after translation: all pairs correct (see above).

**Verdict: FINAL — 0 issues.**
