# Independent proofread round 3 — 2026-w53-it-ru

Verdict: FINAL

Fresh full independent round (SOP + proofreader brief, skeptical
stance; fixer/builder claims not taken on trust): all visible text
P1–P8 read on the rendered cards and text export, Russian layer read
in full, all 150 answers rechecked against stems/articles/chart,
8 cards visually inspected, P8 answers additionally read at 2×
enlargement in 8 column crops, mechanical gates re-run by the
proofreader, Cyrillic seams re-measured independently from the SVG
geometry. Zero findings.

## Four SHA recomputed — all match the dispatch/KIT

- text `2026-w53-it-ru.text.md`: 58,742 B
  `252df2c4dd140cdd92e8c13565e9b1b8472c223b6926df94297ba7d29a8ce7f0`
- print `Lucerna-VOL10-it-ru.pdf`: 756,630 B
  `9924ba55f23b1756b315119a213bd2328023b10dfdac8dfe11d85ae8c116002b`
- web `Lucerna-VOL10-it-ru.web.pdf`: 675,703 B
  `f113c7753ef3be2a309743c636653dce0d426fe22f4073b1079cc16180f1ad5f`
- `ABSTRACT.txt`: 621 B
  `74ae8c33ab58fef23b89775bd873e5fed5fdf8a2640c7a2bc0e2243b4cc6c525`

## Cyrillic seam audit (round-2 defect class, independently re-measured)

Method (proofreader's own, scratch-reproof-it-ru/seam_svg.py): parse
every SVG text node on all 8 pages, reconstruct each line's character
stream with node x-positions, and compute true ink gaps
(fontTools glyph xMin/xMax of the actual faces: Newsreader for Latin
runs, Noto Serif Medium for Cyrillic serif, Noto Sans Medium/Bold for
the sans layer) for every space cluster. 7,065 space clusters
measured book-wide; run boundaries with no space and letter–letter
adjacency: 0 glued pairs.

- P8 answer size (13 px), single-space clusters touching Cyrillic:
  ink gap min/median/max 5.04 / 5.91 / 6.74 px — no collapsed seam
  anywhere in the 150 notes (round-2 collapsed class gone).
- The 16 double-space match/dialogue compensations are the only
  multi-space clusters in the whole issue; ink gaps 7.16–7.91 px
  (median 7.73) — visibly a dash-space, not an extra-wide hole, and
  no seam widening stacked on top of them.
- Round-2 flagged/tight spots, ink gaps now: ex. 55
  «возобновляется (c)» 5.66, ex. 59 «bene: неправильная» 6.08,
  ex. 86 «сумма двух» 5.61, ex. 90 «одобрения вступает» 5.33,
  ex. 103 «mezzanotte, без» 6.34, ex. 133 «— День» 5.88,
  ex. 135 «— Вопрос начинается» 6.17 / 5.73,
  ex. 136 «— Подлежащее» 6.17, ex. 101 «Для дат: il» 6.26,
  ex. 138 «род: la» 5.96 px. Closing brackets/«» sit tight
  (ex. 86 «…средних)», ex. 55 «(c)») with no gap traded for the fix.
- Visual: all 150 answers read at 2× in 8 column crops
  (scratch-reproof-it-ru/qc/ans-col{1..4}-{1,2}.png) — no glued
  words, no swallowed punctuation, no extra-wide seams. Captions
  and gloss notes on P1–P7 likewise clean at card scale; the
  tightest non-answer Cyrillic spaces are the sans page separators
  «— СТРАНИЦА n —» (normal sans space, clearly legible).

## Mechanical gates re-run by proofreader (all pass)

- `occlusion_audit.py svg`: selftest OK (all 6 planted classes
  fired, clean controls silent), **0 flags**.
- `boxtitle_check.py`: 24 titles, 280 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal.
- `spill_sweep.py`: 29 boxes, **0 SPILL** (101 OBSERVE, adjudicated
  head/band geometry as core).
- `style_check.py` rc=0: 8 pages, P8 min font 9.75 pt, paper
  #fbfaf6, badges 141 (A2 43 / B1 68 / B2 30), mismatches none,
  CJK visible 0.
- `pdf_edge_scan.py`: 8 pages, 0 TOUCH, 0 NEAR (bottom margin
  53.6 pt every page).
- `p8.py extract`: noted set **150/150**. `p8.py compare` vs core:
  **CLEAN, missing=[] extra_count=0 uncertain=[] keydiff=[]**.
- `freeze.py diff` core-vs-edition: added CJK only U+3000 ×35
  (bilingual-head separator); every removed string >40 chars
  adjudicated — explanation layer only (captions, gloss notes,
  instructions, P8 answer notes) plus the P6 «PROPOSTA ≠ LEGGE»
  line re-split by the ≠ run (text intact on the card). No Italian
  article text, headline, stem or key removed: Italian core frozen.
- Registry rebuilt in scratch copies of both trees (edition dir
  untouched): 150 exercises, by page 10/18/18/18/18/18/12/38, by
  level A2 46 / B1 71 / B2 33, model text 88 words; keys identical
  to core for 1–149, ex. 150 open-task label in Russian; exactly
  26 notes identical to core — ex. 16–20, 40–43, 60–64, 76–79,
  93–96, 105–107, 111, all verb-formula notes (e.g. «mangiare: noi
  mangiamo le lenticchie», «è probabile che + congiuntivo: cambi»),
  the W52 it-ru exception; the other 124 notes are Russian.
- `checks.py`: PASS (8 golden FRASI quotes counts [1,1,2,2,1,1,1,1],
  footer ×8, TO-FILL == 11, forbidden 2026-w53/W53/TODO/cover all 0,
  page lines 1–8 ×1).
- pdftotext print vs web: plain **byte-identical** (59,908 B),
  `-layout` **byte-identical** (122,218 B); both 8 pages,
  1462.5×2025 pt; web fonts all embedded/subset/ToUnicode.

## Verified with no findings

- Russian layer read in full, page by page: case/aspect/preposition
  usage correct; Russian date/time/number forms throughout
  («31 декабря», «в четверг, 31 декабря», «11:15» in Russian notes
  vs Italian «11.15» in core text, «20 000», «3 442», «1 388»,
  decimal comma «57,78», «по 31 декабря включительно»,
  «с 16 по 20 февраля включительно», «единственно верного ответа
  нет» in P8 H). No Italian explanation residue: remaining Italian
  is frozen core text, quoted terms, gloss word lists (each gloss
  word occurs in its article) and the 26 verb-formula notes above.
  Furniture matches the shipped W52 it-ru edition (checked against
  `issues/2026-w52/2026-w52-it-ru` text) with VOL.9→VOL.10:
  masthead, top strip, footer «…ТЕКСТЫ НА ИТАЛЬЯНСКОМ　ОБЪЯСНЕНИЯ
  НА РУССКОМ» + «Страница n из 8», band names, «Примечание — »,
  «УПРАЖНЕНИЯ СТР. n», «Ответы на странице 8 · Ищите упражнение по
  номеру», type labels (Дополните / Выберите ответ / Соотнесите
  слова / Составьте предложения / Верно или неверно / Найдите
  ошибку / Письмо).
- Answers 1–150 all rechecked against stems, articles and the P6
  chart: numbering continuous in questions and in the P8 key, page
  separators «— СТРАНИЦА 1..8 —» correct and in order; match sets
  P2 25b/26a/27d/28c, P4 52b/53d/54a/55c, P8 141b/142d/143a/144c
  correct against the Russian definitions; arithmetic
  57,78−33,27=24,51 and 582+679=1 261 correct; verb forms
  (presente/futuro/congiuntivo/condizionale) all correct; model
  text 88 words (80–100).
- TO-FILL: 11 occurrences, same contexts and same order as core
  (P1 ×2, P3, P4 ×5, P5, P6 ×2), nothing pre-written — no cast,
  crowd, rating, box-office, ski/volleyball/Serie A result, vote
  outcome or presidential words anywhere; no answer depends on a
  TO-FILL value.
- ABSTRACT.txt: single line, Russian, no ASCII double quotes,
  practice framing («150 упражнений по темам этой недели с
  ответами и пояснениями на русском»), VOL.10, dates, A2–B2,
  8 страниц, facts true to the issue. Excerpt seed verbatim in the
  P1 lead: «Giovedì 31 dicembre l'Italia festeggia il Capodanno in
  piazza. A Palermo la Rai trasmette in diretta «L'anno che
  verrà», con Marco Liorni.» exercises=150. No internal semantics
  on reader pages (no week code/TODO/cover/SOP language).
- Dates/weekdays re-verified with `date -d` (Europe/Rome):
  28 Mon, 29 Tue, 30 Wed, 31 Thu Dec 2026; 1 Fri, 2 Sat, 3 Sun,
  5 Tue, 6 Wed Jan 2027; 16 Tue, 20 Sat Feb 2027 — all as printed,
  including P7 ERRORI TIPICI and the 4 Oct 2027 Monday ponte.
- 8 cards visually inspected page by page: no overflow, overlap,
  badge or caption/credit mismatch; pictures match captions
  (Politeama, Asti spumante, Fenice/Capecki, Bormio tribune,
  Mina 1960, Manzoni/Hayez, Vermeer) with printed credits. P8
  answer block bottom: last answer baseline y≈2534 px, footer rule
  at y=2596 px — ≈62 px clear, no footer intrusion.

This round is a FINAL certification: one full independent
proofreading round with zero findings. Nothing was modified except
this report; no git/insert/publish performed.
