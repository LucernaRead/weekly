# proofread-round2 — 2026-w53-es-ru (independent proofread)

Verdict: **NOT FINAL** — 4 findings below. One full independent round was
done on the rendered edition: all visible text page by page (exported
text + all 8 cards, plus zoomed crops), all 150 keys against prompts,
body and charts, Russian explanation layer, freeze, TO-FILL, ABSTRACT,
excerpt, furniture, dates, and the mechanical gates re-run by me.
Builder self-proof (round 1) was not counted.

## Findings

1. **Serif Cyrillic seam still visible: space before closing parenthesis**
   (rendered cards, zoom-verified; source strings have no such space).
   Examples: P2 EN CASA «(виноград; 1 января праздник )» and
   «(шествие и Три короля )»; P3 EL JUEVES 31 «(первая волна забега )»
   and «(удары колокола и виноград )»; P5 TRES PROPÓSITOS
   «(маленькое и конкретное )»; P6 EL 1 DE ENERO
   «(обычный пенсионный возраст )». Other parentheticals on the same
   pages close tight («(со сроком)», «(на виду)», «(репетиция)»), so this
   is the run-advance seam, not source text. Russian typography takes no
   space before «)». Fix in edition `svglib.py` run measurement (closing
   punctuation after a Cyrillic run), re-render, and re-check the boxes
   on P1–P6 at zoom. The earlier word-gluing (`Минимальнаязарплата`)
   is indeed gone — P8 «Минимальная зарплата вырастет до 1 286 евро»
   and «четверг, 31 декабря» (answers) render with correct spaces.

2. **P8 Q139 prompt/key tense mismatch.** Prompt: «Минимальная зарплата
   вырастет до 1 286 евро» (future). Printed key: «El salario mínimo
   sube a 1.286 euros» (present, frozen from core; keydiff confirms
   139/140 Spanish keys unchanged). A learner translating the prompt
   faithfully writes «subirá» and does not match the key. Fix the
   Russian prompt to present: «Минимальная зарплата растёт до 1 286
   евро» (Spanish key untouched).

3. **P8 Q140 prompt/key number mismatch.** Prompt: «Предварительная
   оценка — не окончательные данные» (feminine singular subject, plural
   predicate). Printed key: «Adelantado no es definitivo» (masculine
   singular). Literal back-translation gives «…no son datos
   definitivos», not the key. Fix the Russian prompt to match the key,
   e.g. «Предварительный показатель — не окончательный» (Spanish key
   untouched).

4. **P8 answer 79 note says the opposite of the text.** Printed:
   «хороший розыгрыш — без здоровья, аварий и денег» («without health,
   accidents and money»). Body (P5): «una broma buena … no toca la
   salud, los accidentes ni el dinero». Fix note to e.g. «хороший
   розыгрыш не касается здоровья, аварий и денег».

## Four SHA-256 recomputed (match builder/KIT exactly)

- text `2026-w53-es-ru.text.md`, 61,627 B:
  `8c8a40ba8504017a8f5d7018af9478ab51b887a57de70761f88cb5d721cd830c`
- print `La-Lucerna-VOL10-es-ru.pdf`, 858,461 B:
  `84a1d989052f9f578b9f66d015d610051a77ebe47cab4148a43c709e8f327bfc`
- web `La-Lucerna-VOL10-es-ru-web.pdf`, 607,231 B:
  `e38a42062f834044574da2608f186785f0bbc5f754cd2e679ffb23b0557a2961`
- ABSTRACT `ABSTRACT.txt`, 673 B:
  `d3c0065e75c3133d8d1e7805237d0b61ef5484c7ad7fbd77a00943211c5c83bb`
- Core four SHA also recomputed and match core KIT (text 51,241 B
  `d4e937a0…`, print 2,087,228 B `27a784aa…`, web 675,636 B
  `aef7041d…`, ABSTRACT 270 B `14518432…`).

## Mechanical gates re-run by me (scratch-proof-es-ru)

- occlusion_audit: selftest OK, **0 flags**.
- boxtitle_check: 48 titles, 382 body lines, **0 DEFECT**, 0 OBSERVE.
- spill_sweep: 38 boxes, **0 SPILL** (155 OBSERVE, all adjudicated as
  neighbouring furniture/box text on the cards).
- style_check: rc=0, 8 pages, P8 min font 10.12 pt, CJK visible 0,
  badges 141 (A2 40 / B1 76 / B2 25) mismatches none, paper #fbfaf6.
- pdf_edge_scan: 8 pages, **0 TOUCH, 0 NEAR**.
- p8 extract: noted set **150/150**; p8 compare vs core: **CLEAN**,
  missing=[], extra=0, keydiff=[137, 138] only.
- freeze diff vs core: added CJK = 8 × U+3000 only (one per page);
  no CJK ideographs in the edition text.
- pdftotext print/web: 62,631 B each, byte-identical (`cmp` clean);
  both PDFs 8 pages, 1462.5 × 2025 pt.

## Checked with no findings

- Spanish frozen: source-literal comparison shows every non-Chinese
  core string preserved except the accounted `_D5_READER`/filename
  items (all other missing literals are the core's Chinese explanation
  layer); Marta example letter verbatim incl. fullwidth parentheses
  (rendered P7 «（ejemplo, escrito por la redacción）»); the 8 sentences
  of the week each occur exactly twice (body + P7), verbatim.
- All 150 keys verified against prompt/body/charts, incl. arithmetic:
  1.286−1.221=65, 65/1.221=5,3 %; 1.286×14=18.004; 1,29/0,045=28,67;
  40.000+2.000=hasta 42.000; model text recount = 83 words (80–100).
  Keys 137 «По одной виноградине на удар колокола» and 138 «В четверг
  открывается Святая дверь» correct Russian; 139/140 Spanish keys
  unchanged (findings 2–3 are prompt-side only).
- Russian layer: cases/aspect/prepositions read clean apart from
  findings; decimal commas and space thousands separators in Russian
  («1 286 евро», «42 000 бегунов», «5,3 %», «28,67 евро»); no Spanish
  explanation residue, no Chinese residue; gloss terms all occur in
  the body; furniture matches published W52 es-ru strings with
  VOL.9→VOL.10 (top line, masthead subline, pairing badge, footer,
  «Страница n из 8», «Прим. — »); writing bridge reads «Письменное
  задание (нет единственно верного ответа); образец — ниже».
- TO-FILL: 11 spots (P1×1, P3×2, P4×6, P6×2), same values/order as
  core, none pre-written, no answer depends on a TO-FILL value.
- ABSTRACT: Russian, one line, no ASCII double quote, exercise-framed
  («150 упражнений … для уровней A2–B2»), facts true to the issue,
  masthead/dates/VOL.10 correct; excerpt seed occurs verbatim in the
  edition text; exercises=150; no internal semantics on reader-facing
  pages (TO-FILL slots are the by-design core ones).
- Dates/weekdays re-verified with `date -d` (Europe/Madrid):
  2026-12-28 Mon, 12-30 Wed, 12-31 Thu; 2027-01-01 Fri, 01-02 Sat,
  01-03 Sun, 01-05 Tue, 01-06 Wed, 01-07 Thu, 01-14 Thu;
  2027-07-25 Sun — all as printed.
- 8 cards inspected: no overflow, overlap, footer intrusion or clipped
  text; images match captions/credits (P1 Paret 1773 PD, P3 August
  Dominus CC0 closed Puerta Santa, P5 editorial microphone labelled
  not a photograph, P7 medieval manuscript PD, P8 swan pen PD).

Fix findings 1–4, re-render, and a fresh full independent round is
required before FINAL.
