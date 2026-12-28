FINAL

# Independent proofread round 2 — 2027-w01 ru-fr (VOL.11)

Independent proofreader, fresh/sceptical pass. No files changed except this
report; nothing published; no git. Build rerun only in a scratch copy
(`hidden_files/w01/scratch-proof-ru-fr-r2/build-copy/`, OUT is copy-relative;
`run.py` never run in the edition directory).

## Scope covered in full

- SOP (`weekly-direct/SOP.md`), proofreader brief, edition WEEKLY-KIT +
  builder round-1 report + SYNC-LOG, `trend-ru.md`, and W53 promises
  (ru + general) read in full. Core `../core-ru/` is FINAL
  (proofread-round2-independent.md, zero findings); core four SHA recomputed
  and matched its KIT exactly; edition assets identical to core (`diff -rq`).
- All visible text read page by page (text.md 922 lines plus card-only
  dialogue/box/matching-option text): Russian spelling, agreement,
  conjugation, punctuation, repeated/truncated words; French explanation
  layer (masthead badge, bylines, Note glosses, word boxes, captions/credits,
  instructions, type labels, all 150 answer notes, clinic notes, reader-letter
  disclosure, golden-phrase comments, footer) checked against the Russian
  core — every glossed word occurs in the body (check_core gloss fails 0),
  no Russian explanation residue («Пояснение» ×0 in PDF text), French
  accents/agreement clean, transliteration consistent (Vologda, Vassilievski,
  Bolotnaïa, Tchebourachka, Koliadki, Sotchivo, Macha, Bilibine, Sotchelnik,
  Sviatki). Russian side-box bodies/titles, dialogue, tables and chart labels
  retained as frozen core layer per W53 precedent.
- All 150 answer keys re-checked against stems, articles, tables and chart,
  including the five matching sets' printed a–d options on the cards
  (25–28 c/b/d/a, 39–42 b/a/d/c, 57–60 b/c/d/a, 75–78 b/d/a/c,
  141–144 b/a/d/c — all match their keys). Numbering continuous 1–150;
  by page 10/18/18/18/18/18/12/38, by level A2 41 / B1 84 / B2 25, by type
  Compléter 54 / Choix 55 / Appariement 20 / Phrases 12 / Transformer 4 /
  Reformuler 4 / Rédaction 1. Registry vs core (dump_reg in scratch copies):
  page/level 150/150 identical, keys identical except the essay label
  translated. Model essay 81 whitespace tokens (house count, as core),
  within the asked 80–100. Arithmetic re-done: 28 935 − 27 093 = 1 842
  (+6.8%); January 15 workdays + 16 days off = 31; chart order/values match.
- Dates/weekdays re-verified with `date -d` (Europe/Moscow): 31 Dec 2026 Thu,
  4 Jan Mon, 5 Tue, 6 Wed, 7 Thu (Рождество), 8 Fri, 9 Sat, 10 Sun,
  11 Mon, 13 Wed, 14 Thu, 15 Feb Mon, 21 Feb Sun. All weekday mentions
  (incl. P6 calendar strip пн–вс, P8 Masha text and model essay) agree.
- Facts re-checked against fresh sources, not the KIT: 11-day holidays
  31 Dec–10 Jan, back Mon 11 Jan, January 15/16 work/rest days (mk.ru,
  jsprav.ru); Vologda closing 9 Jan, youth tree 12:00, Vanya Dmitrienko
  concert 19:00 free entry (gorbilet.ru, dsbw.ru); «Путешествие в Рождество»
  to 10 Jan, VDNKh night skating 6–7 Jan 00:00–03:00 at 1000 ₽ without
  rental, 7 Jan sessions 14:30/19:00 no morning session, Gorky Park
  1200/1500 ₽ (otello.ru, 7holmov-moscow.ru, mos.ru); four 1 Jan family
  films 6+, «Грузовички» 4 Jan, «Ночной гость» drama-comedy 7 Jan
  (metaratings, riamo.ru); МРОТ 28 935 ₽ (+1 842, +6.8%) and прожиточный
  минимум 20 227 ₽ (22 047 / 17 395 / 19 620) from 1 Jan by law, pensions
  +6.8% 1 Feb / +3.3% 1 Apr planned (vedomosti.ru, zaim.com); KHL
  Динамо–Динамо Минск 8 Jan and Динамо–ЦСКА 10 Jan at VTB Arena
  (eliteprospects.com). No international politics; source qualifiers
  retained («По российским СМИ, январь 2027 г.», P6 federal-figures line,
  note 146 «jusqu'au 10 janvier inclus»).
- All 8 cards viewed full-page: no overflow, overlap, footer intrusion or
  clipped French line; three photos match captions/credits (Red Square CC0,
  Bolotnaya rink pavilion CC0, Bilibin «Морозко» 1932 public domain, P7+P8).
- Golden phrases: 8, each verbatim ×2 (check_core GOLDEN 8 / BAD 0 /
  orphan line-starts [] / same-baseline collisions 0), French comments with
  (Page 1)–(Page 7) sources correct.
- TO-FILL: exactly 6 markers in text.md and PDF, matching the KIT list one
  for one (P2 transport night 6–7 Jan; P3 box office 1–10 Jan; P4 scores ×3
  and weather/ice 9–10 Jan). None filled or invented.
- W53 promises (ru + general) fulfilled: Рождество 7 Jan, Vologda closing
  9 Jan, holidays to 10 Jan, back to work/school 11 Jan, Старый Новый год
  14 Jan preview; skating and games/«Алиса» collections renewed for VOL.12
  (P2, P5) with two labelled editorial examples and the French disclosure
  «Aucune vraie lettre ni rédaction reçue» on P7; best-essay promise carried
  forward the same way.
- ABSTRACT.txt: single French line, no ASCII double quotes, real topics,
  A2–B2, 150 exercices framed «à partir des thèmes de cette semaine».

## Mechanical gates (rerun by proofreader)

- Scratch-copy build rerun: rc 0, TOTAL 150, ALL DONE, no FLOW OVERFLOW /
  HEAD TOO WIDE, all 8 regenerated SVGs byte-identical to edition `svg/`.
- occlusion_audit.py svg: selftest OK (all six classes incl. LINEX fired),
  0 flags.
- boxtitle_check.py: 76 titles, 820 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep.py: 34 boxes, 169 candidates, 0 SPILL, 169 OBSERVE.
- p8.py compare vs core: core 150 noted, edition 150 noted, CLEAN
  missing=[] extra_count=0 uncertain=[] keydiff=[].
- freeze.py diff vs core: added CJK only U+3000 ×47; added Latin strings 431
  (French layer); removals adjudicated as Russian explanation layer +
  rewrapped core lines.
- check_core.py: GOLDEN 8, BAD 0, gloss fails 0, orphan [], collisions 0,
  P8 svg text chars 8948.
- PDFs: print and web both 8 pages, 1462.5×2025 pts; pdftotext print vs web
  byte-identical, 61,777 B each; footer `Page N sur 8` ×8,
  `HEBDOMADAIRE RUSSE VOL.11` ×8, TO-FILL ×6.
- pdffonts: print 53 subsets, web 58 subsets; Cyrillic Noto Serif/Sans,
  Latin Newsreader/Noto Sans, UnifrakturMaguntia masthead; no explosion.

## Four SHA (recomputed at start and end, all match dispatch and KIT)

- text `2027-w01-ru-fr.text.md` 66,620 B
  `5cb57d77629826dc9ee2c53ec225d3894f0ffd9040ec552339061346e716e5dd`
- print `Lucerna-VOL11-ru-fr.pdf` 571,123 B
  `4b374eb7b8414cf5403d9e13d63d6d43aeda5b77d44cacdbb72979da3025979d`
- web `Lucerna-VOL11-ru-fr.web.pdf` 596,763 B
  `68b3da9e9dccef6b87da1dfd3b47e75bf5d7e4e02c085192acbbb626e24879bb`
- `ABSTRACT.txt` 581 B
  `5081e394d14ad29472bcdd8cd0d805b368c9f4c75c254b0b357087afc8c8a986`

Zero findings in a full independent round. FINAL.
