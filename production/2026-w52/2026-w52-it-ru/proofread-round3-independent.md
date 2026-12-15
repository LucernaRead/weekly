FINAL — complete fresh independent round, zero findings. The round-2
blocking error is fixed in the rendered product and the whole edition
re-proofreads clean.

# Independent proofread round 3 — 2026-w52-it-ru (VOL.9)

Fresh-eyes independent round after the round-2 fix, 2026-12-14. Read in
full before starting: `/home/hatch/workspace/weekly-direct/SOP.md`,
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/brief-proofreader.md`,
`proofread-round2-independent.md` and `FIX-LOG.md` in the edition
directory, plus the edition `WEEKLY-KIT.md`. This is a complete new
round (all 8 cards viewed, `.text.md` read in full, all 150 answers
rechecked), not a fix-only check. No files modified except this report;
no insert/commit/push. Scratch (gate logs, registry copies, crops):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-proof-it-ru-r3/`.

## Round-2 fix verified in the rendered product

P1 IN BREVE / SANREMO now prints «Primogenito и Santamarea победили
среди Giovani; Campioni — 25 (стр. 3).» (card P1 viewed, pdftotext
line confirmed). Same-class sweep of the whole Russian layer
(`content12/34/56/7/8.py`, `bslib4.py`, `svglib.py`, `.text.md`) for
победить/побеждать/выиграть/обыграть/проиграть + «у»: zero hits.
«среди Giovani» now appears 4× (P1 brief, P7 frasi gloss, P8 notes 31
and 69), all correct. The four non-blocking observations from round 2
(P7 FRASI «(Pagina 1…6)» family convention, condizionale bridge note
W51 precedent, LETTERE «настоящее письмо», P2–P6 bare vocabulary lists
as core design) remain as adjudicated by the coordinator and are not
findings.

## Four SHA — recomputed, all match dispatch

Edition (`/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-it-ru/`):
- text `2026-w52-it-ru.text.md` 55,743 B
  `8ff72505850adbc0daa2aeb29e9c00fdb3b4e1abb6e86859258455d9858e5076` ✓
- print `Lucerna-VOL9-it-ru.pdf` 781,986 B
  `0970bdc2440e3be673419fde0112b66b7edffd9aedf33c36d4b344a6ada55cda` ✓
- web `Lucerna-VOL9-it-ru.web.pdf` 625,664 B
  `b3b8138558b6e2b2b45f8ab29ce089a6ab01ef5f456f3edda71033d51433da27` ✓
- `ABSTRACT.txt` 484 B
  `121015622a60a235bdc7e2347c68cf228d0f8ba1b55580f2ae4b64a72604eb93` ✓

Core (`/home/hatch/workspace/weekly-git/production/2026-w52/core-it/`):
- text 47,151 B `ea4a36942ae634ad2b442d0d15a8a26e2c95fb589307e03daf3531b82a97332b` ✓
- print 428,296 B `83c8c4cae54be971976a5b1046be33df8517908ad6e1e517acbc2e14ff1440c4` ✓
- web 358,207 B `59f8a14f653346fd7db5ae845ee3247192fb099557a2f8818fde989a9be2d32f` ✓
- ABSTRACT 263 B `1e8f85c09390575be82e24333fce366715d6af0dec6cf3f1f0833a2de79aed07` ✓

## Italian core frozen / Russian explanation layer

- `freeze.py diff` (core svg vs edition svg) re-run by me: added CJK
  is only U+3000 ×35 (bilingual-head separator; per page
  6/4/4/5/4/3/6/3). All 330 removed-string entries adjudicated line by
  line: every one is explanation layer — furniture, captions + photo
  credits, exercise instructions and type labels, match definitions,
  P1 IN BREVE briefs, P7 frasi glosses, P8 answer notes, page lines.
  No article/headline/exercise-stem text removed; the apparent
  exceptions are re-splits of preserved Italian (P4 classifica
  footnote, P6 «PROPOSTA ≠ LEGGE: …» and subtitle).
- Full visible text read page by page (edition `.text.md`, 2,690
  lines, against the core): Italian articles, headlines, stems,
  options, chart and model text identical to core. Explanation layer
  (furniture, band glosses, captions, instructions, match
  definitions, E TU prompts, P7 bridge/error/frasi glosses, P8 notes)
  is native Russian throughout, apart from the adjudicated items
  above and target-language terms quoted inside Russian sentences.
  Deadline and first/earliest semantics checked against the core
  («entro il 31 dicembre» → «до 31 декабря», notes 89/100/125;
  commission «entro … 16 dicembre» → note 91; P6 at-press note
  faithful to «a stampa i voti finali non sono ancora conclusi»).
  Glossed words all occur on their page. No residual Italian
  explanation prose, no mistranslation found.
- Registry regenerated from scratch copies of core and edition (never
  in the edition dir): both TOTAL 150, by page 10/18/18/18/18/18/12/38,
  by level A2 46 / B1 71 / B2 33; type labels all translated
  (Дополните предложение 62, Выберите ответ 61, Соотнесите слова 12,
  Составьте предложения 7, Найдите ошибку 4, Верно или неверно 3,
  Письмо 1); build logs free of FLOW OVERFLOW / HEAD TOO WIDE /
  NOSPACE; scratch-rebuilt edition SVGs byte-identical to shipped
  8/8.
- P8 notes: 119 in Russian, read one by one against the Italian core
  notes — faithful, no fact changed (numbers, dates, names carried
  over; 6.558 → «6 558» Russian grouping). 31 retained in Italian,
  each a grammar-formula / arithmetic note per the W51 it-ru
  precedent (ex. 16–20, 40–43, 60–64, 76–79, 85–86, 93–96, 101–103,
  105–107, 111); none is factual prose.

## Answers 1–150 rechecked against stems / text / chart

All 150 keys verified against the printed stems and articles: P1 1–10
(22 / San Siro / Lazio / Riad / 21 / rigori / B / A / C / A), P2 11–28
(42,0 / 38,8 / 181,60 / 25 / 26; scegliamo / costa / chiude /
viaggiano / comincia; B / A / B / A; match b/a/d/c), P3 29–46
(B / C / B / A / C; botteghino / figuranti / prenotazione / presenze /
Campioni / loggia; sono usciti / ha svelato / hanno vinto / è stato;
three reordered sentences), P4 47–64 (B / B / A / B / A; match
b/a/d/c; più / meno / più bella / meglio; ha vinto / ha pareggiato /
ha perso / sono arrivati / abbiamo guardato), P5 65–82 (A / C / A / A /
B; tormentone / classifica / taglia / palco / ricerche / regalo;
vedremo / ci saranno / canteranno / durerà; Vero / Falso / Falso),
P6 83–100 (B / A / C=5 / B=68 / B / A / B / A / A / B; cambi / voti /
trovi / decida; manovra / copertura / scaglione / esercizio
provvisorio), P7 101–112 (andremo / vedremo / vincerà / B; porti /
vinca / sia / B; cambierebbero / leggeremmo / avessi / B), P8 113–150
(A / A / A / A / A / B / A / A; B / A / A / B / B / B / B / A;
B / A / A / A; four reordered sentences; Martedì / La manovra /
Venerdì / 39 punti; match b/d/c/a; A / A / B / A / A; 150 ✓ model
text, 95 words recounted). Chart values (Lazio 39, Inter 34, Milan 34,
Roma 33, Como 32, Frosinone 27, Juventus 24) match the P4 classifica
and the arithmetic in ex. 85–86 (39 − 34 = 5; 34 + 34 = 68).
Numbering continuous 1–150, level badges and P1 contents page
references (Pag. 2–8) correct.

## Dates / weekdays (date -d, Europe/Rome)

2026-12-19 Sat, 20 Sun, 21 Mon, 22 Tue, 23 Wed, 24 Thu, 25 Fri,
26 Sat, 27 Sun, 31 Thu; 2027-01-02 Sat, 2027-02-16 Tue, 2027-02-20
Sat; also 2026-12-03 Thu, 07 Mon, 08 Tue, 09 Wed, 11 Fri, 13 Sun,
14 Mon, 16 Wed, 17 Thu, 18 Fri; 2027-01-06 Wed, 07 Thu, 08 Fri.
Every weekday printed in the Russian layer (вторник 22, понедельник
21, среда 23, пятница 25, суббота 26, суббота 2 января) and in the
frozen Italian matches.

## TO-FILL — 11, verbatim, matching core count and KIT §7

P1 CHI VINCE? (1), P1 cinema mini-feature (1), P3 main text (1),
P3 «IL BILANCIO (TO-FILL)» head (1) + box text (1), P4 MD15 results
(1), P4 MD16 results (1), P4 ski results (1), P4 classifica footnote
(1), P5 Ballando winner (1), P6 manovra votes (1). Total 11 in edition
text and 11 in core text, byte-identical markers; `checks.py`
TO-FILL == 11 PASS.

## Mechanical gates re-run by me (tools/venv python)

- `occlusion_audit.py` edition svg: selftest OK, **0 flags**.
- `boxtitle_check.py`: 24 titles, 289 body lines, **0 DEFECT / 0
  OBSERVE / 0 marginal**.
- `spill_sweep.py`: 29 boxes, 90 candidates, **0 SPILL** (90 OBSERVE,
  head/band texts near box edges, geometry as core).
- `p8.py extract`: noted set **150/150**. `p8.py compare` core vs
  edition: **CLEAN, missing=[] extra_count=0 uncertain=[]
  keydiff=[]** (note-set equal).
- `freeze.py diff`: see above (added CJK only U+3000 ×35).
- `checks.py`: PASS (8 golden FRASI quotes with expected counts,
  footer fragments ×8, page lines 1–8 ×1, TO-FILL 11, forbidden
  2026-w52 / W52 / TODO all 0).
- Cyrillic↔Latin boundary gluing scan on `.text.md` and pdftotext
  output: **0** glued pairs; no U+FFFD. The narrow word spacing in
  Cyrillic serif runs (e.g. P4 E TU «предложения по-итальянски») was
  measured: the gap contains a full space width (≈5.6 units at
  21.5 pt), i.e. font ink characteristics, not gluing.
- pdftotext print vs web: plain **byte-identical** (56,665 B each),
  `-layout` **byte-identical** (118,180 B each); text layer present.
- pdfinfo: both 8 pages, 1462.5 × 2025 pt; print 781,986 B (< 1 MB),
  web 625,664 B.
- pdffonts print + web: every font emb=yes sub=yes uni=yes. Cyrillic
  in embedded Noto Sans (Medium/Bold, explanation sans) and Noto
  Serif CJK SC (serif caption/P8-note runs, as W51 it-ru); no
  missing-glyph boxes on any card.

## Cards — 8/8 viewed

P1–P8 PNGs inspected individually: no overlap, overflow, clipped
text, footer intrusion or tofu; Russian furniture/glosses/notes
legible; images match captions and credits (San Siro postcard P1,
panettone P2, Mina 1960 P3, Stadio Olimpico P4, singer P5, standings
chart P6, Manzoni portrait P7, Vermeer letter P8); P8 answer block
ends well above the footer line.

## ABSTRACT

One line, Russian, no ASCII double quotes (197 Cyrillic vs 11 Latin
chars, the Latin being «La Lucerna» + A2–B2): Supercoppa Inter–Lazio
at San Siro, panettone/pandoro, Christmas and Santo Stefano,
25 December cinema, night skiing, budget bill — 8 pages, A2–B2, 150
exercises with answers. All facts present in the issue; masthead,
target language, levels and exercise count included.

## Verdict

FINAL — one complete independent round with zero findings: frozen
Italian core, native Russian explanation layer, 150/150 answers and
P8 note set (keydiff=[]), TO-FILL 11 verbatim, dates/weekdays
verified, geometry zero flags, boxtitle no DEFECT, 8/8 cards clean,
no Cyrillic↔Latin gluing, fonts embedded, print/web pdftotext
byte-identical over 8 pages, ABSTRACT one Russian line with no ASCII
double quotes, four SHA match dispatch (edition and core).
