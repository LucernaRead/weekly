FINAL

# Proofread round 2 (independent) — 2026-w53-ru-it

Independent full-round proofread (fresh, sceptical), 2026-12-21.
Russian target × Italian reader, VOL.10, week 28 Dec 2026 – 3 Jan 2027.
Read in full: SOP (`weekly-direct/SOP.md`), proofreader brief, edition
WEEKLY-KIT.md, core-ru WEEKLY-KIT.md, builder proofread-round1.md, and
the exported `2026-w53-ru-it.text.md` line by line (922 lines).
No source changed, no git, no publish. Scratch:
`hidden_files/w53/scratch-proof-ru-it-ind/` (gate logs, pdftotext
outputs, registry dumps from scratch copies; run.py not run in the
edition directory).

## Four SHA — start and end, identical

- text `2026-w53-ru-it.text.md` 70,728 B
  `e6fd927a2abaab69cd0e84b9308a8c7add3d018f8b5090d9da58479fb8aff8b9`
- print `Lucerna-VOL10-ru-it.pdf` 569,185 B
  `649ecc29e46b16ecfb1a33e381a2363a91870baac0eec4742bc77fd056bff4e8`
- web `Lucerna-VOL10-ru-it.web.pdf` 594,829 B
  `d11a806f25596ea13c1ec0578a5bb5b30e0f9304b86be4941aa0e5ef2d79a015`
- `ABSTRACT.txt` 544 B
  `7633d887540357b31d5b207bc2dbed3a08992426020ab782ec8fa4dea183ff34`

All match the dispatch/KIT values at both checks.

## Mechanical gates (self-run)

- occlusion_audit.py svg: selftest OK (6 planted classes fired),
  **0 flags**.
- boxtitle_check.py: 81 titles, 849 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. The three shortened Italian box titles fit on the
  rendered cards: `О ЧЁМ ПИШУТ　NOTIZIE`, `В ЭТОМ НОМЕРЕ　SOMMARIO`
  (P1), `ОШИБКИ　GLI ERRORI` (P7) — no overflow, viewed.
- spill_sweep.py: 37 boxes, 190 candidates, **0 SPILL** (190 OBSERVE,
  adjacent-column/head texts as core).
- p8.py compare vs core: **CLEAN, missing=[] extra_count=0
  uncertain=[] keydiff=[]**; noted set 150/150 both — P8 note-set
  equality holds.
- freeze.py diff core-vs-edition: added CJK = 47 chars, all U+3000
  separators; added Latin 454 strings = Italian explanation layer;
  removed = Russian explanation layer + re-wrapped core lines. No
  article, headline, stem, key, match left/right or TO-FILL change.
- style_check.py: rc=0, 8 pages, paper #fbfaf6, CJK visible 0,
  badges 135 mismatch 0.
- pdf_edge_scan.py: 8 pages, 0 TOUCH, 0 NEAR.
- check_core.py: golden 8, each ×2 verbatim (8th twice on P7, as
  core), golden BAD 0, gloss fails 0 (every glossed word occurs in
  the body), orphan line-starts []; one same-baseline measurement
  collision p1 y=1712 'полночь' vs '»' (as core; P1 card viewed
  clean, word-of-week quote renders correctly).
- pdftotext print vs web: byte-identical, 64,849 B each (cmp clean);
  both PDFs 8 pages, 1462.5×2025 pt.
- pdffonts: print 53 subsets, web 58 subsets, every font
  embedded/subset/unicode (emb/sub/uni = yes/yes/yes on all rows).

## Content (full round)

- text.md read line by line; Italian explanation layer complete:
  glosses (`Nota — `), bridges/instructions, bylines, captions,
  furniture (`TESTI IN RUSSO　SPIEGAZIONI IN ITALIANO` masthead strip,
  footer `SETTIMANALE RUSSO VOL.10` ×8, `Pagina N di 8` ×8,
  `— PAGINA N —` P8 separators), P2 word-list definitions, P4 sports
  words, P5 хочу/мечтаю/обещаю box, P6 calendar/chart legends, P7
  error-clinic Italian lines, golden-sentence glosses, P8 writing
  bridge. No Russian explanation residue (`Пояснение` count 0 in
  text.md and print text); Russian retained only as frozen core
  layer (articles, heads, side-box bodies, stems, match sets, model,
  labelled editorial example letters with Italian disclosure).
- 150 exercises checked one by one against stems/text/chart;
  numbering 1–150 continuous; by page 10/18/18/18/18/18/12/38;
  A2 41 / B1 84 / B2 25; types Completa la frase 54, Scelta multipla
  55, Abbinamento 20, Formare frasi 12, Trasformare frasi 4,
  Parafrasi 4, scrittura 1. Registry keys vs core identical except
  #150 writing label `(compito aperto; modello qui sotto)` (Italian,
  as dispatched). Note #3 reads `per ultimo: Kaliningrad` in text.md
  and print.
- Arithmetic: 28,935 − 27,093 = 1,842 (+6.8%); 11 time zones / 10-hour
  midnight wave; holidays 31 Dec–10 Jan = 11 days; week 28 Dec–3 Jan
  = 3 working + 4 holiday days; model text 89 words (recounted).
- Weekdays verified `date -d` Europe/Moscow: 28 Mon, 29 Tue, 30 Wed,
  31 Thu Dec 2026; 1 Fri, 2 Sat, 3 Sun, 4 Mon, 7 Thu, 9 Sat, 10 Sun,
  11 Mon, 14 Thu Jan 2027 — all in-paper weekday/date pairings agree
  (incl. P4 table Пн 28.12 / Ср 30.12 / Вс 03.01, P6 calendar strip).
- TO-FILL: 10 markers, byte-identical to core and in the same order
  (diff clean), none pre-filled; 10 in text.md and 10 in print text.
- Golden phrases 8/8 verbatim, each ×2 (check_core on SVG).
- ABSTRACT.txt: Italian, single line, no ASCII double quote, names
  the real topics (undici mezzanotti Kamchatka→Kaliningrad, giovedì
  31 dicembre, quattro film / Cheburashka 3, Pesnya goda, corsa delle
  promesse 2027 metri, lettere a Ded Moroz, treno, nuove cifre),
  A2–B2, 150 esercizi.
- No internal semantics on the reader surface (SOP/proofread/
  occlusion/cover/excerpt/lint absent from text.md and ABSTRACT;
  TO-FILL by design).
- 8 cards viewed page by page: no overflow, overlap, footer
  intrusion or clipped box title; badges and cross-references
  (страница 2/6/7/8, VOL.11 promises) correct. Images match
  captions and credits: P1 St Basil's in snow (Retired electrician,
  CC0, Wikimedia Commons), P2 Bolotnaya rink pavilion (same credit),
  P7/P8 Bilibin Morozko 1932 (public domain, Wikimedia Commons).

## Findings

None. Whole round zero issues.

FINAL
