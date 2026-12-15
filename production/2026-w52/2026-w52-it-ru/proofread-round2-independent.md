NOT FINAL — 1 finding (Russian grammar error, P1 IN BREVE). All mechanical gates pass; fix the one string, re-render, and re-proofread.

# Independent proofread round 2 — 2026-w52-it-ru (VOL.9)

Fresh-eyes independent round, 2026-12-14. Read in full before starting:
`/home/hatch/workspace/weekly-direct/SOP.md`,
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/brief-proofreader.md`,
edition `WEEKLY-KIT.md` + `proofread-round1.md` (builder self-check) +
`SYNC-LOG.md`. No files modified except this report; no insert/commit/push.
Scratch (gate logs, registry dumps):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-proof-it-ru-r2/`.

## Finding (blocking)

1. **P1, IN BREVE / SANREMO brief — Russian grammar error.**
   Printed: «Primogenito и Santamarea **победили у Giovani**; Campioni — 25
   (стр. 3).» (source: `content12.py:123`).
   «Победить у + genitive» means "to defeat someone"; Giovani is the
   competition category, not an opponent, so the sentence reads as if the
   two singers defeated the Giovani. The edition itself says it correctly
   three times elsewhere: P7 «Два победителя **среди Giovani**: сюрприз»,
   P8 note 31 «**Среди Giovani победили** Primogenito и Santamarea», note 69
   «Primogenito и Santamarea побеждают **среди Giovani**».
   Should be: «Primogenito и Santamarea победили среди Giovani; Campioni —
   25 (стр. 3).» (or «в категории Giovani»).

## Observations (non-blocking, adjudicated / ambiguity for the coordinator)

- P7 FRASI DELLA SETTIMANA glosses keep Italian «(Pagina 1)» … «(Pagina 6)»
  (8×) inside otherwise Russian gloss lines, while page references elsewhere
  in this edition are Russian («стр. 3», «страница 6», «смотрите страницу
  1», «Ответы на странице 8»). The same «(Pagina n)» retention appears in
  the it-de / it-en / it-fr / it-ko / it-nl / it-zh-cn siblings, i.e. a
  family-wide convention, so not counted as a defect here; flagged only as
  an inconsistency the coordinator may want to settle family-wide.
- P7 bridge note «se + имперфект congiuntivo → настоящее время condizionale;
  после «se» condizionale никогда не употребляется» is word-for-word the
  W51 it-ru note (`2026-w51/2026-w51-it-ru/content7.py:51`), i.e. carried
  precedent; the word order «настоящее время condizionale» is awkward
  Russian for condizionale presente but comprehensible as formula shorthand.
  Not counted; same precedent basis as the 31 retained formula notes.
- P7 LETTERE DEI LETTORI «настоящее письмо не пришло вовремя» for core
  «nessuna lettera vera è arrivata in tempo»: «настоящее» can be read as
  "this (letter)" rather than "a real (letter)"; context («Пример
  редакции:») disambiguates. Ambiguity noted, not counted.
- P2–P6 «Примечание — <Italian word list>» notes (e.g. P2 «la Vigilia ·
  gli avanzi · il potere d'acquisto · la tregua · irrinunciabile») print
  the core's bare vocabulary list with only «Примечание» translated. This
  mirrors the core design (the core note is the same bare list) and the
  words are target-language vocabulary, several of them glossed in Russian
  in the matching exercise / P8 notes. Adjudicated retained, not a defect.

## Four SHA — recomputed at start, all match dispatch

Edition (`/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-it-ru/`):
- text `2026-w52-it-ru.text.md` 55,735 B
  `11dd1e172d0fab16e309fee43b577d2f7b14ee43a2c3e448f4c15b0d037e175b` ✓
- print `Lucerna-VOL9-it-ru.pdf` 781,986 B
  `20c110593533c2712f46e52686ac0120202a025eaf5ace64b953aa43498d25c5` ✓
- web `Lucerna-VOL9-it-ru.web.pdf` 625,657 B
  `e0492798d199cd052c8cd48b2df715c9042fed330eb19f773a4f039261bb6bee` ✓
- `ABSTRACT.txt` 484 B
  `121015622a60a235bdc7e2347c68cf228d0f8ba1b55580f2ae4b64a72604eb93` ✓

Core (`/home/hatch/workspace/weekly-git/production/2026-w52/core-it/`, FINAL round 3):
- text 47,151 B `ea4a36942ae634ad2b442d0d15a8a26e2c95fb589307e03daf3531b82a97332b` ✓
- print 428,296 B `83c8c4cae54be971976a5b1046be33df8517908ad6e1e517acbc2e14ff1440c4` ✓
- web 358,207 B `59f8a14f653346fd7db5ae845ee3247192fb099557a2f8818fde989a9be2d32f` ✓
- ABSTRACT 263 B `1e8f85c09390575be82e24333fce366715d6af0dec6cf3f1f0833a2de79aed07` ✓

## Italian core frozen / Russian explanation layer

- `freeze.py diff` (core svg vs edition svg) re-run by me: added CJK is
  only U+3000 ×35 (bilingual-head separator; per page 6/4/4/5/4/3/6/3).
  Every removed string adjudicated line by line (330 entries): all are
  explanation layer — furniture, captions + photo credits, exercise
  instructions and type labels («Completa» ×56 etc.), match definitions,
  P1 IN BREVE briefs, P7 frasi glosses, P8 answer notes, page lines.
  No article/headline/exercise-stem text removed; the two apparent
  exceptions are re-splits of preserved Italian (P4 classifica footnote
  «*Juventus con una partita in meno: lunedì 14 dicembre Juventus–Monza
  (TO-FILL).», P6 «PROPOSTA ≠ LEGGE: …» and subtitle «La legge di
  bilancio e i numeri»).
- Full visible text read page by page (edition `.text.md`, 2,690 lines,
  against the core): Italian articles, headlines, stems, options, chart
  and model text identical to core; explanation layer (furniture, band
  glosses, captions, instructions, match definitions, E TU prompts, P7
  bridge/error/frasi glosses, P8 notes) is native Russian throughout,
  apart from the adjudicated items above and target-language terms quoted
  inside Russian sentences. Glossed words all occur on their page
  (finale secca / sosta natalizia P1; irrinunciabile / avanzi P2; word
  lists P2–P6). No residual Italian explanation prose found.
- Registry regenerated from scratch copies of core and edition (never in
  the edition dir): both TOTAL 150, by page 10/18/18/18/18/18/12/38, by
  level A2 46 / B1 71 / B2 33; n/page/level identical for all 150; type
  labels all translated (Дополните предложение 62, Выберите ответ 61,
  Соотнесите слова 12, Составьте предложения 7, Найдите ошибку 4, Верно
  или неверно 3, Письмо 1); keys identical except ex. 150 parenthetical
  («открытая тема, текст-образец ниже»); build logs free of FLOW OVERFLOW
  / HEAD TOO WIDE / NOSPACE.
- P8 notes: 119 translated into Russian, read one by one against the
  Italian core notes — faithful, no fact changed (numbers, dates, names
  all carried over; 6.558 → «6 558» Russian grouping). 31 retained in
  Italian, each adjudicated as grammar-formula / arithmetic per the W51
  it-ru precedent: ex. 16–20 (present-tense verb formulas), 40–43, 60–64
  (passato prossimo formulas), 76–79, 101–103 (futuro formulas), 85–86
  (39 − 34 = 5; 34 + 34 = 68), 93–96, 105–107, 111 (congiuntivo
  formulas). None of the 31 is factual prose.

## Answers 1–150 rechecked against stems / text / chart

All 150 keys verified against the printed stems and articles: P1 1–10
(22 / San Siro / Lazio / Riad / 21 / rigori / B / A / C / A), P2 11–28
(42,0 / 38,8 / 181,60 / 25 / 26; scegliamo / costa / chiude / viaggiano /
comincia; B / A / B / A; match b/a/d/c), P3 29–46 (B / C / B / A / C;
botteghino / figuranti / prenotazione / presenze / Campioni / loggia;
sono usciti / ha svelato / hanno vinto / è stato; three reordered
sentences), P4 47–64 (B / B / A / B / A; match b/a/d/c; più / meno /
più bella / meglio; ha vinto / ha pareggiato / ha perso / sono arrivati /
abbiamo guardato), P5 65–82 (A / C / A / A / B; tormentone / classifica /
taglia / palco / ricerche / regalo; vedremo / ci saranno / canteranno /
durerà; Vero / Falso / Falso), P6 83–100 (B / A / C=5 / B=68 / B / A /
B / A / A / B; cambi / voti / trovi / decida; manovra / copertura /
scaglione / esercizio provvisorio), P7 101–112 (andremo / vedremo /
vincerà / B; porti / vinca / sia / B; cambierebbero / leggeremmo /
avessi / B), P8 113–150 (A / A / A / A / A / B / A / A; B / A / A / B /
B / B / B / A; B / A / A / A; four reordered sentences; Martedì /
La manovra / Venerdì / 39 punti; match b/d/c/a; A / A / B / A / A;
150 ✓ model text, 95 words). Chart values (Lazio 39, Inter 34, Milan 34,
Roma 33, Como 32, Frosinone 27, Juventus 24) match P4 classifica and the
arithmetic in ex. 85–86. Numbering continuous 1–150, level badges and
P1 contents page references (Pag. 2–8) correct.

## Dates / weekdays (date -d, Europe/Rome)

2026-12-19 Sat, 20 Sun, 21 Mon, 22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat,
27 Sun, 31 Thu; 2027-01-02 Sat, 2027-02-16 Tue, 2027-02-20 Sat; also
2026-12-03 Thu, 07 Mon, 08 Tue, 09 Wed, 11 Fri, 13 Sun, 14 Mon, 16 Wed,
17 Thu, 18 Fri; 2027-01-06 Wed, 07 Thu, 08 Fri. Every weekday printed in
the Russian layer (вторник 22, понедельник 21, среда 23, пятница 25,
суббота 26, суббота 2 января) and in the frozen Italian matches.

## TO-FILL — 11, verbatim, matching core count and KIT §7

P1 CHI VINCE? (1), P1 cinema mini-feature (1), P3 main text (1),
P3 «IL BILANCIO (TO-FILL)» head (1) + box text (1), P4 MD15 results (1),
P4 MD16 results (1), P4 ski results (1), P4 classifica footnote (1),
P5 Ballando winner (1), P6 manovra votes (1). Total 11 in edition text
and 11 in core text; `checks.py` TO-FILL == 11 PASS.

## Mechanical gates re-run by me (tools/venv python)

- `occlusion_audit.py` edition svg: selftest OK, **0 flags**.
- `boxtitle_check.py`: 24 titles, 289 body lines, **0 DEFECT / 0 OBSERVE /
  0 marginal**.
- `spill_sweep.py`: 29 boxes, 90 candidates, **0 SPILL** (90 OBSERVE,
  head/band texts near box edges, geometry as core).
- `p8.py extract`: noted set **150/150**. `p8.py compare` core vs edition:
  **CLEAN, missing=[] extra=0 uncertain=[] keydiff=[]**.
- `freeze.py baseline` (scratch copy): **8/8 SVGs byte-identical**,
  shipped SVGs unchanged by the run. `freeze.py diff`: see above.
- `checks.py`: PASS (8 golden FRASI quotes with expected counts, footer
  fragments ×8, page lines 1–8 ×1, TO-FILL 11, forbidden 2026-w52 / W52 /
  TODO all 0).
- pdftotext print vs web: plain **byte-identical** (56,657 B each),
  `-layout` **byte-identical** (118,172 B each); text layer present.
- pdfinfo: both 8 pages, 1462.5 × 2025 pt; print 781,986 B (< 1 MB),
  web 625,657 B.
- pdffonts print + web: every font emb=yes sub=yes uni=yes. Cyrillic is
  set in embedded Noto Sans (Medium/Bold, explanation sans) and Noto
  Serif CJK SC (serif caption/P8-note runs, as W51 it-ru); no missing-
  glyph boxes on any card; no U+FFFD in text or notes.

## Cards — 8/8 viewed

P1–P8 PNGs inspected individually: no overlap, overflow, clipped text,
footer intrusion or tofu; Russian furniture/glosses/notes legible;
images match captions and credits (San Siro postcard P1, panettone P2,
Mina 1960 P3, Stadio Olimpico P4, singer P5, standings chart P6,
Manzoni portrait P7, Vermeer letter P8); P8 answer block ends well above
the footer line.

## ABSTRACT

One line, Russian, no ASCII double quotes (197 Cyrillic vs 11 Latin
chars, the Latin being «La Lucerna» + A2–B2): Supercoppa Inter–Lazio at
San Siro, panettone/pandoro, Christmas and Santo Stefano, 25 December
cinema, night skiing, budget bill — 8 pages, A2–B2, 150 exercises with
answers. All facts present in the issue; masthead, target language,
levels and exercise count included.

## Verdict

NOT FINAL — 1 blocking finding (P1 IN BREVE «победили у Giovani» →
«победили среди Giovani»). Everything else in this round is clean:
frozen Italian, Russian explanation layer, 150/150 answers and P8 note
set, TO-FILL 11, geometry zero flags, 8/8 cards, fonts embedded,
print/web text identical, four SHA match. Fix the one string, re-render,
and a fresh full round must come back zero before FINAL.
