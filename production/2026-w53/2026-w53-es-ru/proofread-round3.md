# proofread-round3 — 2026-w53-es-ru (independent re-proofread, full round)

Verdict: **NOT FINAL** — 3 findings (all one class: serif Cyrillic seam,
rendered cards zoom-verified; source strings are correct in every case).
One full independent round was done on the rendered edition: all visible
text page by page (exported text + all 8 cards, plus zoomed crops of every
Cyrillic parenthetical box on P1–P6, the P7 right column, Q137–140 and the
full P8 answer block), all 150 keys against prompts/body/charts, Russian
explanation layer, freeze, TO-FILL, ABSTRACT, excerpt, furniture, dates,
and the mechanical gates re-run by me. Round-2 fixes were re-verified, not
taken on trust: the six flagged closing parentheses now close tight
(P2 «(виноград; 1 января праздник)», «(шествие и Три короля)»;
P3 «(первая волна забега)», «(удары колокола и виноград)»;
P5 «(маленькое и конкретное)»; P6 «(обычный пенсионный возраст)»),
Q139 reads «Минимальная зарплата растёт до 1 286 евро» against key
«El salario mínimo sube a 1.286 euros.», Q140 reads «Предварительный
показатель — не окончательный.» against key «Adelantado no es
definitivo.», and answer 79 reads «хороший розыгрыш — не касается
здоровья, аварий и денег». Those four are fixed. The seam class is not
fully fixed, in the other directions:

## Findings

1. **Space after opening parenthesis in P8 answer notes 16–20 and 56**
   (rendered, zoom-verified). Printed: «voy a + infinitivo ( я
   собираюсь)», likewise «( ты собираешься)», «( мы собираемся)»,
   «( они собираются)», «( она собирается)», and note 56 «más + famosa
   ( самый известный забег)». Source strings have no space after «(».
   Other parentheticals on the same page are tight both sides
   («abrirá (откроется)», «(цена на 20 декабря)», «(настоящее время)»),
   so this is the same run-advance seam as round 2, on the opening side:
   the «(» run is placed by the PIL Medium advance while the preceding
   Latin run renders narrower. Fix in edition `svglib.py` run placement
   (opening bracket before a Cyrillic run / after a Latin run), re-render,
   re-check P8 notes at zoom.

2. **Word gluing at Cyrillic seams (space eaten)**, zoom-verified,
   source strings all carry the space:
   - P2 LAS UVAS box: «(Aledoв одной сети)» for «(Aledo в одной сети)».
   - P8 note 30: «поэтому 2027-й– Святой год» (dash glued to «й»,
     source «2027-й — Святой год»).
   - P8 note 67: «за предыдущие30 дней».
   - P8 note 84: «то есть на5,3 %».
   - P8 note 85: «за год18 004 (1 286 × 14)».
   - P8 note 94: «базовая инфляция2,6 %».
   Pattern: a long Cyrillic serif run followed by a digit/dash/Latin
   run — the following run is placed at the PIL Medium advance of the
   Cyrillic run, which under-runs the rendered Regular width here, so
   the intervening space disappears. (Checked and clean, spaces present:
   notes 36 «credencial ставят», 38 «площадь Obradoiro», 66 «rebajas
   нет», 104 «tener неправильное», 112 «cuando о будущем», 141
   «колокола b»; P1–P6 boxes otherwise tight and unglued.) Fix in
   `svglib.py` seam placement generally — not per-string — then re-render
   and re-zoom the full P8 answer block plus P2 box.

3. **P8 Q139 sentence period swallowed by the seam.** Source prompt:
   «Минимальная зарплата растёт до 1 286 евро. → ___». Rendered card:
   «Минимальная зарплата растёт до 1 286 евро→ ___» — no visible period
   (SVG: Cyrillic run ends «евро», the «. » run sits at x=1342.9 and the
   arrow at x=1350.5; the period ink falls under the «о»/arrow gap).
   Q140's period renders fine. Same seam fix as findings 1–2; verify
   Q139 shows «евро. →» after re-render.

## Four SHA-256 recomputed (match the assigned post-fix values exactly)

- text `2026-w53-es-ru.text.md`, 61,586 B:
  `4543eec9392cdec2518292d41ac911e3dc349eb5cf5f624aca26ae202542fea7`
- print `La-Lucerna-VOL10-es-ru.pdf`, 866,056 B:
  `efd80c6b11ed9391e7fa2dcd46b853f58034a3d26097c66311330c9ab093bf83`
- web `La-Lucerna-VOL10-es-ru-web.pdf`, 614,763 B:
  `f03ebd8de3da103f0a026d9f38ba3d319f4bf36c90d396cc3870efc6045cf027`
- ABSTRACT `ABSTRACT.txt`, 673 B:
  `d3c0065e75c3133d8d1e7805237d0b61ef5484c7ad7fbd77a00943211c5c83bb`

## Mechanical gates re-run by me (scratch-reproof-es-ru)

- occlusion_audit (with `--core`): selftest OK, **0 flags**, NEW vs core 0.
- boxtitle_check: 48 titles, 350 body lines, **0 DEFECT**, 0 OBSERVE.
- spill_sweep: 38 boxes, **0 SPILL** (153 OBSERVE, neighbouring
  furniture/box text on the cards).
- style_check: rc=0, 8 pages, P8 min font 10.12 pt, CJK visible 0,
  badges 141 (A2 40 / B1 76 / B2 25) mismatches none, paper #fbfaf6.
- pdf_edge_scan: 8 pages, **0 TOUCH, 0 NEAR**.
- p8 extract: noted set **150/150**; p8 compare vs core (`--total 150`):
  **CLEAN**, missing=[], extra=0, keydiff=[137, 138] only.
- freeze diff vs core: added CJK = 8 × U+3000 only (one per page);
  no CJK ideographs in the edition text.
- pdftotext print/web: 62,637 B each, byte-identical (`cmp` clean, raw
  and `-layout`); both PDFs 8 pages, 1462.5 × 2025 pt.

## Checked with no findings

- Spanish frozen: Marta example letter verbatim in source incl.
  fullwidth parentheses «（ejemplo, escrito por la redacción）»
  (rendered P7 as such); the 8 sentences of the week each occur exactly
  twice in the edition text (body + P7), verbatim; excerpt seed
  «El jueves 31 de diciembre, España come doce uvas a medianoche. Una
  uva por cada campanada, un deseo por cada mes.» occurs verbatim;
  exercises=150.
- All 150 keys verified against prompt/body/charts, incl. arithmetic:
  1.286−1.221=65, 65/1.221=5,3 %; 1.286×14=18.004; 1,29/0,045=28,67;
  40.000+2.000=hasta 42.000; model text recount = 83 words (80–100).
  Keys 137 «По одной виноградине на удар колокола.» and 138 «В четверг
  открывается Святая дверь.» correct Russian; 139/140 Spanish keys
  unchanged and now matched by their prompts (finding 3 is rendering
  only).
- Russian layer: cases/aspect/prepositions read clean apart from the
  seam findings; Russian date/time style, decimal commas and space
  thousands separators («1 286 евро», «42 000 бегунов», «5,3 %»,
  «28,67 евро», «200 000 евро»); no Spanish explanation residue, no
  Chinese residue; gloss terms all occur in the body; furniture matches
  published W52 es-ru strings with VOL.9→VOL.10 (top line «НАСТОЯЩИЙ
  ИСПАНСКИЙ КАЖДУЮ НЕДЕЛЮ», masthead subline, pairing badge, footer,
  «Страница n из 8», gloss prefix «Прим. — »); writing bridge reads
  «Письменное задание (нет единственно верного ответа); образец —
  ниже.».
- TO-FILL: 11 spots, same values and order as core (P1×1, P3×2, P4×6,
  P6×2), none pre-written, no answer depends on a TO-FILL value.
- ABSTRACT: Russian, one line, no ASCII double quote, exercise-framed
  («150 упражнений по испанскому языку для уровней A2–B2 …»), facts true
  to the issue, masthead/dates/VOL.10 correct; no internal semantics on
  reader-facing pages (TO-FILL slots are the by-design core ones).
- Dates/weekdays re-verified with `date -d` (Europe/Madrid):
  2026-12-28 Mon, 12-30 Wed, 12-31 Thu; 2027-01-01 Fri, 01-02 Sat,
  01-03 Sun, 01-05 Tue, 01-06 Wed, 01-07 Thu, 01-14 Thu;
  2027-07-25 Sun — all as printed.
- 8 cards inspected: no overflow, overlap, footer intrusion or clipped
  text; images match captions/credits (P1 Paret 1773 PD, P3 August
  Dominus CC0 closed Puerta Santa, P5 editorial microphone labelled
  not a photograph, P7 medieval manuscript PD, P8 swan pen PD).

Fix findings 1–3 (one seam fix in `svglib.py`), re-render, and a fresh
full independent round is required before FINAL.
