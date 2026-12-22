NOT FINAL — independent proofread round 2, 2026-w53-pt-ru (VOL.10)

Fresh skeptical full round on the rendered product (8 cards viewed in
full, P8 answer columns and seam crops enlarged, text.md read P1–P8,
all 150 keys/notes read against stems/articles/chart). Read SOP.md
(weekly-direct) in full, brief-proofreader.md, WEEKLY-KIT.md,
SYNC-LOG.md, proofread-round1.md (builder self-check, not taken as
evidence); core-pt as frozen reference. No file changed except this
report; no git/insert; index.json untouched. Scratch:
hidden_files/w53/scratch-proof-pt-ru/ (gate logs, qc/ seam scan + crops).

## Findings (2 classes)

### 1. Cyrillic seam geometry still defective in both directions (rendered; source strings correct)

Own char-geometry scan of the print PDF (PyMuPDF rawdict, space-char
advance / font size): 1,286 Cyrillic-involved spaces; normal Cyrillic
space = 0.259–0.260 em, Latin–Latin median 0.244 em. **131 spaces
measure > 0.45 em** (9 are the letter-spaced P1 head lines; the other
122 are seam spaces, 114 of them on P8), max 0.778 em — about 3× a
normal space. Enlarged crops (qc/qc-p8-col1–4.png) confirm visually;
the ×1.028 seam compensation in edition svglib.py over-corrects in
proportion to the preceding Cyrillic run length. Examples, P8 notes:

- 6/85 «Минимальная зарплата вырастет до␣␣R$ 1743» (0.768/0.769 em)
- 30/125 «Обратный отсчёт в Сальвадоре ведёт␣␣Ivete Sangalo» (0.770/0.778 em)
- 48 «…длится по␣␣2 марта включительно» (digit detached at line end)
- 81 «Португалия возобновляет занятия␣␣4 января»
- 83 «вероятность␣␣49 %», 90 «набрал␣␣51,79 %»
- 91/123 «приз уходит в␣␣quina», 122 «праздник называется␣␣passagem de ano»
- 52–55, 88, 141–144 «…забега␣␣(a)», «чисел␣␣(sena)», «полночь␣␣(b)»
  (opening bracket detached from the preceding Russian word)
- 44–46, 133–140 «—␣␣подлежащее + глагол…», «—␣␣В прошедшем времени…»
  (dash detached from the following Russian word)
- also outside P8: P2 «в рубрике␣␣«Cartas dos leitores»» (0.561 em),
  P3 caption «Terreiro do Paço␣в Лиссабоне…», P5 caption «кинотеатра␣␣Washoe
  Theater в Монтане», P7 «тексты␣␣VOL.9 не пришли», P8 caption
  «между 1927 и␣␣1933 годами» (0.700 em), P8 header «Знак✓␣отмечает»
  (✓ glued to «Знак», wide space after it).

Collapse direction, same page: the space before «(» after a Cyrillic
word is eaten — notes 16–20, 40–43, 60–64, 93–96 print
«настоящее/прошедшее время(он/она/они/мы):» with no visible space
before the bracket (crops qc-p8-col1/2/3.png), while the bracketed
letter notes above show the opposite, detached bracket. And notes
78 and 107 print «vão + voltar ( они): vão voltar» — a visible space
after the opening parenthesis (crop qc/qc-p8-107.png; pdftotext also
extracts «( они)», the only two «( » extractions in the edition);
source strings in content56.py/content7.py read «(они)» with no space.

Closing sentence periods after Cyrillic are tight (checked, e.g.
«31 декабря.» throughout P8) — that direction is fixed; the
word/bracket/dash spacing is not. Fix in edition `svglib.py` seam
run placement generally (not per-string, and not a flat ×1.028 on the
whole run advance), re-render, and re-scan: Cyrillic-involved spaces
should sit at the normal ~0.26 em, «время (они)» spaced, «(они)»
tight inside, in both directions on all pages, P8 notes in full.

### 2. ABSTRACT.txt states a fact the issue does not contain

ABSTRACT: «…бесшумные фейерверки Сальвадора, Форталезы и Сан-Паулу…»
The issue's silent fireworks are Fortaleza and São Paulo only
(P1: «Fortaleza e São Paulo trocam o barulho por luz»; P3 likewise;
Q31 key A on that basis). Salvador's Festival Virada is five nights
of concerts; nothing in the edition calls its fireworks silent.
Remove «Сальвадора,» (or rephrase to the two cities) and re-measure
ABSTRACT size/SHA. Everything else in the ABSTRACT checks out:
Russian, single line, no ASCII double quote, exercise frame
«150 упражнений…», levels A2–B2, VOL.10, dates, other topics true
to the issue.

## Four SHA-256 recomputed (all match dispatch + KIT exactly)

- text `2026-w53-pt-ru.text.md` — 60,129 B —
  `980899317f1920d29d22bb0dda8f0202bbef3bdeada0a634be0c3646455a67b6`
- print `A-Lucerna-VOL10.pdf` — 1,175,775 B —
  `89cec18b14d46a1608f6eedf89775aad7e430194fdb1a008e6301e13efb0db03`
- web `2026-w53-pt-ru.web.pdf` — 674,057 B —
  `8c148fb79fd02747e9b0b41b2e46ecb4cff0e628e09880f3fcea912f7f936739`
- ABSTRACT `ABSTRACT.txt` — 827 B —
  `7fd8a019551f7fe73415f68f9796c3e7ad9ac388c5f73524c347216ab9208f69`

## Mechanical gates re-run by me (logs in scratch)

- freeze.py diff vs core-pt: rc 0; added CJK = 2 × U+3000 only
  (P1 head-line separators); removed strings are Portuguese
  explanation originals.
- p8.py compare (--total 150): **CLEAN**, noted 150/150 both,
  missing=[], extra_count=0, uncertain=[], **keydiff=[]** —
  P8 note-set equality with core.
- occlusion_audit.py (--core): selftest OK (6 classes fired),
  **0 flags**, NEW vs core 0.
- boxtitle_check.py: 20 titles, 245 body lines, **0 DEFECT**,
  0 OBSERVE. spill_sweep.py: 31 boxes, **0 SPILL**, 61 OBSERVE
  (same count as core).
- style_check.py: rc 0, 8 pages, P8 min font 9.75 pt (SOP floor),
  paper #fbfaf6 present, CJK visible 0, badges 141
  (A2 44 / B1 69 / B2 28) mismatches none.
- pdf_edge_scan.py: 8 pages, **0 TOUCH, 0 NEAR**.
- pdftotext print vs web: 61,142 B each byte-identical (plain),
  120,140 B each byte-identical (-layout); both PDFs 8 pages;
  TO-FILL in print text exactly 14; pdffonts web all embedded/
  subset/ToUnicode (Newsreader, UnifrakturMaguntia, Noto Sans,
  Noto Serif, Noto Sans/Serif CJK SC).

## Checked with no findings (apart from the two classes above)

- Portuguese freeze: stems/options/match sides/keys identical to
  core (p8 keydiff=[], freeze diff above); excerpt seed verbatim in
  the P1 lead: «Na quinta, 31, o Brasil vira o ano de branco, na
  areia. Em Copacabana, no Rio, são 13 palcos e mais de 70 shows
  gratuitos pela cidade.»; exercises=150 (A2 47 / B1 72 / B2 31;
  by page 10/18/18/18/18/18/12/38), numbering continuous.
- All 150 answers re-derived against prompts/articles/chart:
  dates/times (31 Dec Thu, 1 Jan Fri 11:00, derby 29 Dec 20:45,
  Copinha 2 Jan), arithmetic (49+32=81, 49−32=17, R$ 1.621→1.743,
  1 из 50 063 860, 15,80), comparatives 56–59, verb forms
  (present/preterite/ir+infinitive/future subjunctive chegar,
  ganhar, tiver), matching 25–28, 52–55, 141–144, true/false
  80–82 all Falso as keyed, rewrites 137–140, model text 90 words
  (Q150 ✓ note as printed). No answer depends on a TO-FILL value.
- Russian layer read page by page: cases/aspect/prepositions clean
  (в четверг, 31 декабря; по 3 января / по 2 марта включительно;
  с 30 декабря по 3 января включительно; в белом, на песке;
  обратный отсчёт до полуночи; занятия возобновляются в понедельник,
  4 января; приз уходит в quina; единственно верного ответа нет —
  P8 open-task bridge in the settled form). Russian date/time/number
  style throughout (31 декабря, 11:00, 20:45, 15,80, 51,79 %,
  R$ 1743, 50 063 860). No Portuguese explanation residue; gloss
  headwords 27/27 occur in the body; captions match images/credits
  (Copacabana CC0, Ipanema/Leblon CC0, Terreiro do Paço 1662 PD,
  Washoe Theater PD, Copacabana night CC0, Copacabana 1927–1933 PD).
- Furniture vs shipped W52 pt-ru: VOL. 10 ДЕСЯТЫЙ ВЫПУСК /
  ТЕКСТЫ НА ПОРТУГАЛЬСКОМ ОБЪЯСНЕНИЯ НА РУССКОМ /
  ПОРТУГАЛЬСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.10 / ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ
  ЧИТАТЕЛЕЙ, footer pairing line ×8, «Страница n из 8» 8/8,
  gloss prefix «Пояснение — », «Ответы — на странице 8» — verbatim
  apart from VOL.9→10 and this week's date/subtitle lines.
- TO-FILL: 14 markers / 13 items, identical strings in identical
  source order to core (content*.py), same printed positions,
  nothing pre-written, no answer depends on them.
- No internal semantics on reader surfaces (SOP/proofread/core-pt/
  placeholder/TODO absent from printed text; VOL.9 only in the P7
  reader-letter disclosure, VOL.11 only in the next-week strip).
- Dates/weekdays re-verified with `date -d`: 2026-12-28 Mon,
  12-29 Tue, 12-31 Thu; 2027-01-01 Fri, 01-02 Sat, 01-03 Sun,
  01-05 Tue, 03-02 Tue — all as printed.
- 8 cards: no overflow, overlap, truncation or footer intrusion;
  images and Russian captions agree.

Fix findings 1–2, re-render, and a fresh full independent round is
required before FINAL (SOP §8.4).
