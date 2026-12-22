FINAL — independent proofread round 3, 2026-w53-pt-ru (VOL.10)

Fresh skeptical whole round, zero findings. Read SOP.md
(weekly-direct) in full, brief-proofreader.md, WEEKLY-KIT.md,
proofread-round2.md (NOT FINAL, 2 classes), FIX-LOG.md, trend-pt.md;
core-pt as frozen reference. Text.md read P1–P8 in full, all 150
stems/keys/notes re-derived against articles/chart, 8 cards viewed
in full, P8 answer columns enlarged in 8 crops covering every
printed note, named seam spots enlarged. No file changed except
this report; no git/insert/publish; index.json untouched. Scratch:
hidden_files/w53/scratch-reproof-pt-ru/ (gate logs, scan, qc/ crops,
buildcopy/).

## Round-2 fix 1: Cyrillic seam geometry, both directions — fixed

Own char-geometry scan of the print PDF (PyMuPDF rawdict, space
advance / font size): 1,290 Cyrillic-involved spaces; median
0.260em, min 0.253em, max 0.460em. **9 spaces > 0.45em, all on the
letter-spaced P1 head lines at 0.460em** (ДЕСЯТЫЙ ВЫПУСК / ТЕКСТЫ НА
ПОРТУГАЛЬСКОМ / ОБЪЯСНЕНИЯ НА РУССКОМ / date line). Next widest
0.383em: 32 bracket-space extras at 0.376–0.383em («время (он/она/
они/мы)», «забега (a)», «чисел (sena)» etc.), acceptable per brief.
Every other Cyrillic-involved space 0.253–0.267em (~0.26em normal).
Zero spaces < 0.15em; zero Cyrillic↔Latin/digit adjacencies without
a space; «( они)» extracts 0 times from print text (was 2).

Enlarged crops verified visually: P8 notes 6, 16–20, 30, 40–43, 48,
60–64, 78, 81, 83, 91, 93–96, 107, 122 and in fact all 150 printed
notes (8 column crops, qc/qc-p8-col1–4-{1,2}.png) — bracket/dash/
digit seams normal both directions, «(они)» tight inside, «время
(они)» spaced, no detachment, no gluing. P8 header «Знак ✓ отмечает
открытое задание» spaced both sides of ✓; P8 caption «между 1927 и
1933 годами» normal; P2 «в рубрике «Cartas dos leitores»», P3
caption «Terreiro do Paço в Лиссабоне…», P5 caption «кинотеатра
Washoe Theater в Монтане…», P7 «тексты VOL.9 не пришли» all clean
enlarged.

## Round-2 fix 2: ABSTRACT — fixed

«Сальвадора,» is gone. ABSTRACT (805 B) reads «…бесшумные фейерверки
Форталезы и Сан-Паулу…», matching the issue (P1/P3, Q31 key A).
Every other item verified against the issue: Copacabana in white on
the sand, «VIVA 2027!» Lisbon, Mega da Virada, São Silvestre,
Copinha, cinema and BBB 27, new minimum wage and 42-hour week,
VOL.10, 28 December 2026 — 3 January 2027, Russian single line
(one trailing newline), no ASCII double quote, «150 упражнений по
темам этой недели со всеми ответами», levels A2–B2.

## Four SHA-256 recomputed (all match dispatch + KIT exactly)

- text `2026-w53-pt-ru.text.md` — 60,197 B —
  `8e36d3092d8bff2a1c5c6b69f5edb5b49085282456ea6b835c5d7e801d25642a`
- print `A-Lucerna-VOL10.pdf` — 1,176,946 B —
  `8b8e1661d991e17a06582a710191b86365a94e895330924d6f080b7b7712475c`
- web `2026-w53-pt-ru.web.pdf` — 675,232 B —
  `bde43b8ff694b34a9e31d9bde7b23eea0fa57fce5ef37f6c1f6e34c2349728c4`
- ABSTRACT `ABSTRACT.txt` — 805 B —
  `947eb3886362c99385088f10a6d8a44e5761e6350fd3d12f0f1d3cd34d99bad0`

## Mechanical gates re-run by me (logs in scratch)

- freeze.py diff vs core-pt: rc 0; added CJK = 2 × U+3000 only
  (P1 head-line separators); removed strings are Portuguese
  explanation originals.
- run.py in scratch buildcopy only: rc 0, zero warnings, TOTAL 150
  (A2 47 / B1 72 / B2 31; by page 10/18/18/18/18/18/12/38; types
  74/49/12/7/3/4/1), model words 90, flow ends as KIT (P8 keys
  y=2493/2560); rebuilt 8 SVGs byte-identical to edition svg/
  (sha256 all 8 match).
- p8.py compare (--total 150): **CLEAN**, noted 150/150 both,
  missing=[], extra_count=0, uncertain=[], **keydiff=[]**.
- occlusion_audit.py (--core): selftest OK (6 classes fired),
  **0 flags**, NEW vs core 0.
- boxtitle_check.py: 20 titles, 243 body lines, **0 DEFECT**,
  0 OBSERVE. spill_sweep.py: 31 boxes, **0 SPILL**, 61 OBSERVE
  (same as core).
- style_check.py: rc 0, 8 pages, P8 min font 9.75 pt (SOP §1.1
  floor), paper #fbfaf6 present, CJK visible 0, badges 141
  (A2 44 / B1 69 / B2 28), mismatches none.
- pdf_edge_scan.py: 8 pages, **0 TOUCH, 0 NEAR**.
- pdftotext print vs web byte-identical: plain 61,141 B each,
  -layout 120,091 B each; both PDFs 8 pages, 1462.5×2025 pt;
  TO-FILL in print text exactly 14; pdffonts web all embedded/
  subset/ToUnicode (Newsreader, UnifrakturMaguntia, Noto Sans,
  Noto Serif, Noto Sans/Serif CJK SC).

## Checked with no findings

- Portuguese freeze: stems/options/match sides/keys identical to
  core (p8 keydiff=[], freeze diff above, scratch rebuild identical);
  excerpt seed verbatim in the P1 lead paragraph (content12.py):
  «Na quinta, 31, o Brasil vira o ano de branco, na areia. Em
  Copacabana, no Rio, são 13 palcos e mais de 70 shows gratuitos
  pela cidade.»; exercises=150, numbering continuous 1–150.
- All 150 answers re-derived against prompts/articles/chart:
  dates/times (31 Dec Thu, 1 Jan Fri 11:00, derby 29 Dec 20:45,
  Copinha 2 Jan, transfer window 4 Jan–2 Mar), arithmetic
  (49+32=81, 49−32=17, R$ 1.621→1.743, 1 из 50 063 860, 15,80,
  51,79 %), comparatives 56–59, verb forms (present/preterite/
  ir+infinitive/future subjunctive chegar, ganhar, tiver),
  matching 25–28, 52–55, 141–144, true/false 80–82 all Falso as
  keyed, rewrites 137–140, model text 90 words (Q150 ✓ note as
  printed). No answer depends on a TO-FILL value.
- Russian layer read page by page: cases/aspect/prepositions clean
  (в четверг, 31 декабря; по 3 января / по 2 марта включительно;
  с 30 декабря по 3 января включительно; в белом, на песке;
  обратный отсчёт до полуночи; занятия возобновляются в
  понедельник, 4 января; приз уходит в quina; «единственно
  верного ответа нет» in the settled form on P8). Russian
  date/time/number style throughout (31 декабря, 11:00, 20:45,
  15,80, 51,79 %, R$ 1743, 50 063 860). No Portuguese explanation
  residue (P7 Portuguese teaching paragraphs are the frozen core
  layer; bridges/glosses/instructions all Russian); gloss headwords
  27/27 occur in the body; captions match images/credits
  (Copacabana CC0, Ipanema/Leblon CC0, Terreiro do Paço 1662 PD,
  Washoe Theater PD, Copacabana night CC0, Copacabana 1927–1933 PD).
- Furniture vs shipped W52 pt-ru: ТЕКСТЫ НА ПОРТУГАЛЬСКОМ
  ОБЪЯСНЕНИЯ НА РУССКОМ (— ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ),
  ПОРТУГАЛЬСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.10, footer pairing line ×8,
  «Страница n из 8» 8/8, gloss prefix «Пояснение — », «Ответы — на
  странице 8» — verbatim apart from VOL.9→10 and this week's
  date/subtitle lines.
- TO-FILL: 14 markers, source strings identical to core in
  identical order (content*.py diff empty), same printed positions,
  nothing pre-written, no answer depends on them.
- No internal semantics on reader surfaces (SOP/proofread/core-pt/
  placeholder/TODO absent from printed text; VOL.9 only in the P7
  reader-letter disclosure, VOL.11 only in the disclosure promise
  and next-week strip).
- Dates/weekdays re-verified with `date -d`: 2026-12-28 Mon,
  12-29 Tue, 12-30 Wed, 12-31 Thu; 2027-01-01 Fri, 01-02 Sat,
  01-03 Sun, 01-04 Mon, 01-05 Tue, 01-06 Wed, 03-02 Tue — all as
  printed.
- 8 cards: no overflow, overlap, truncation or footer intrusion;
  images and Russian captions agree.

Whole round zero findings: FINAL (SOP §8.4).
