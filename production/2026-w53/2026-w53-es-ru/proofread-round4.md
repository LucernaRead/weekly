# proofread-round4 — 2026-w53-es-ru (independent re-proofread, full round)

Verdict: **FINAL** — zero findings in one full independent round on the
rendered edition. All visible text was read page by page (exported text
+ all 8 cards + zoomed crops of the Cyrillic parenthetical boxes on
P1–P6, Q137–140, the P8 answer block and the P7 Marta letter), all 150
keys were rechecked against prompts, body and charts, the Russian
explanation layer, freeze, TO-FILL, ABSTRACT, excerpt, furniture and
dates were verified, and the mechanical gates were re-run by me.
Builder/fixer self-reports were not taken on trust; the round-2 and
round-3 findings were re-verified on the rendered cards.

## Four SHA-256 recomputed (match the assigned post-fix values exactly)

- text `2026-w53-es-ru.text.md`, 61,557 B:
  `fde17ec91c751ef3f857374835597eb8d8dc5c4762a328e93dafd5992305ba53`
- print `La-Lucerna-VOL10-es-ru.pdf`, 868,170 B:
  `3b0792dce19be78971c7f72d13f092d239a62ba09c555752067db0d1bf736dcd`
- web `La-Lucerna-VOL10-es-ru-web.pdf`, 616,879 B:
  `5163acc167fdbf122b9c92055c35fd7f51e93e1a230e2a0e9535587ea7fe7bc9`
- ABSTRACT `ABSTRACT.txt`, 673 B:
  `d3c0065e75c3133d8d1e7805237d0b61ef5484c7ad7fbd77a00943211c5c83bb`

## Mechanical gates re-run by me (scratch-reproof2-es-ru)

- occlusion_audit (with `--core`): selftest OK, **0 flags**, NEW vs core 0.
- boxtitle_check: 48 titles, 338 body lines, **0 DEFECT**, 0 OBSERVE.
- spill_sweep: 38 boxes, **0 SPILL** (153 OBSERVE, neighbouring
  furniture/box text on the cards).
- style_check: rc=0, 8 pages, P8 min font 10.12 pt, CJK visible 0,
  badges 141 (A2 40 / B1 76 / B2 25) mismatches none, paper #fbfaf6.
- pdf_edge_scan: 8 pages, **0 TOUCH, 0 NEAR**.
- p8 extract: noted set **150/150**; p8 compare vs core (`--total 150`):
  **CLEAN**, missing=[], extra=0, keydiff=[137, 138] only.
- freeze diff vs core: added CJK = 8 × U+3000 only (one per page);
  no CJK ideographs in the edition text.
- pdftotext print/web: 62,637 B each, byte-identical (`cmp` clean);
  both PDFs 8 pages, 1462.5 × 2025 pt.

## Cyrillic seam, whole book (my own scan + zoom crops)

Character-geometry scan of the print PDF (PyMuPDF char origins + PIL
glyph ink widths, every line containing Cyrillic, all adjacent pairs
in both directions — closing/opening brackets, word spaces, digits,
dashes, sentence period before the arrow): 9,233 no-space pairs, ink
gap max 0.101 em and that only in the letter-spaced P1 kicker
«НАСТОЯЩИЙ ИСПАНСКИЙ КАЖДУЮ НЕДЕЛЮ» (next: 0.029 em, the masthead
subline letter-spacing); 1,857 space pairs, ink gap min 0.203 em
(a Latin `a` before `jornada` in a gloss line), median 0.259 em.
The two distributions do not overlap: zero glued, zero extra-space.
Line-text pattern scan: no Latin↔Cyrillic direct adjacency, no
Cyrillic↔digit direct adjacency, no space before `)`, no space after
`(`. Zoom-verified on the cards: round-2 closing parentheses tight
(P2 «(виноград; 1 января праздник)», «(шествие и Три короля)»;
P3 «(первая волна забега)», «(удары колокола и виноград)»;
P5 «(маленькое и конкретное)»; P6 «(обычный пенсионный возраст)»);
round-3 opening parentheses tight (P8 notes 16–20 «(я собираюсь)» …
«(она собирается)», note 56 «(самый известный забег)»); P2
«(Aledo в одной сети)» space present; P8 notes 30 «2027-й — Святой
год», 67 «предыдущие 30 дней», 84 «на 5,3 %», 85 «год 18 004»,
94 «инфляция 2,6 %» spaces present; Q139 «евро. → ___» period
visible (period/space/arrow origins measured). The full P8 note set
was read at zoom; no seam defect in any note.

## Content fixes re-verified

- Q139 prompt «Минимальная зарплата растёт до 1 286 евро. → ___»
  (present) against frozen key «El salario mínimo sube a 1.286 euros.»;
  Q140 prompt «Предварительный показатель — не окончательный. → ___»
  (masculine singular) against «Adelantado no es definitivo.»;
  answer 79 «хороший розыгрыш — не касается здоровья, аварий и денег»
  against body «no toca la salud, los accidentes ni el dinero».
  The three pre-fix strings are absent from source and text.

## Checked with no findings

- Spanish frozen: source-literal comparison (AST string literals,
  content12/34/56/7/8) — every core literal missing from the edition
  contains Chinese (the core explanation layer); the only added
  non-Cyrillic literals are two layout strings and three grammar-note
  fragments. Marta example letter verbatim in source incl. fullwidth
  parentheses «（ejemplo, escrito por la redacción）» (rendered as
  such on P7); the 8 sentences of the week each occur exactly twice
  in the edition text (body + P7), verbatim; excerpt seed «El jueves
  31 de diciembre, España come doce uvas a medianoche. Una uva por
  cada campanada, un deseo por cada mes.» occurs verbatim;
  exercises=150.
- All 150 keys verified against prompt/body/charts (answer numbering
  1–150 continuous), incl. arithmetic: 1.286−1.221=65,
  65/1.221=5,3 %; 1.286×14=18.004; 1,29/0,045=28,67;
  40.000+2.000=hasta 42.000; model text recount = 83 words (80–100).
  Keys 137 «По одной виноградине на удар колокола.» and 138 «В четверг
  открывается Святая дверь.» correct Russian; 139/140 Spanish keys
  unchanged from core.
- Russian layer: cases/aspect/prepositions read clean page by page;
  Russian date/time style, decimal commas and space thousands
  separators («1 286 евро», «42 000 бегунов», «5,3 %», «28,67 евро»,
  «200 000 евро»); no Spanish explanation residue, no Chinese
  residue; gloss terms all occur in the body; furniture matches the
  published W52 es-ru strings with VOL.9→VOL.10 (top line «НАСТОЯЩИЙ
  ИСПАНСКИЙ КАЖДУЮ НЕДЕЛЮ», masthead subline, pairing badge, footer,
  «Страница n из 8», gloss prefix «Прим. — »); writing bridge reads
  «Письменное задание (нет единственно верного ответа); образец —
  ниже.».
- TO-FILL: 11 spots, same values and order as core (P1×1, P3×2, P4×6,
  P6×2; bracket contents compared equal in order), none pre-written,
  no answer depends on a TO-FILL value.
- ABSTRACT: Russian, one line, no ASCII double quote, exercise-framed
  («150 упражнений по испанскому языку для уровней A2–B2 …»), facts
  true to the issue, masthead/dates/VOL.10 correct; no internal
  semantics on reader-facing pages (TO-FILL slots are the by-design
  core ones).
- Dates/weekdays re-verified with `date -d` (Europe/Madrid):
  2026-12-28 Mon, 12-30 Wed, 12-31 Thu; 2027-01-01 Fri, 01-02 Sat,
  01-03 Sun, 01-04 Mon, 01-05 Tue, 01-06 Wed, 01-07 Thu, 01-14 Thu;
  2027-07-25 Sun, 2027-12-31 Fri — all as printed.
- 8 cards inspected: no overflow, overlap, footer intrusion or clipped
  text; images match captions/credits (P1 Paret 1773 PD, P3 August
  Dominus CC0 closed Puerta Santa, P5 editorial microphone labelled
  not a photograph, P7 medieval manuscript PD, P8 swan pen PD).
