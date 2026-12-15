# FINAL — independent proofread, 2026-w52-ru-es (VOL.9)

Verdict: **FINAL**. One complete independent round, zero findings.
Read-only: no source changed, no insert/commit/push, weekly-direct
untouched. Only this report was written.

## Scope

- Read SOP (`/home/hatch/workspace/weekly-direct/SOP.md`), repo
  AGENTS.md, W52 proofreader brief, edition WEEKLY-KIT.md and builder
  self-check `proofread-round1.md` in full.
- Read edition `2026-w52-ru-es.text.md` in full (889 lines, P1–P8,
  all 150 exercises, answer key, model essay) line-by-line against
  core-ru text.md (889 lines; 495 byte-identical, 394 differing lines
  all explanation layer: types/instructions/glosses/bridges/answer
  notes/furniture/Spanish box-title suffixes). Russian core layer
  (articles, headlines, stems, options, keys) frozen; team/proper
  names keep Russian form in the core («Локомотив», «Спартак»,
  «Динамо», ЦСКА, «Авангард», «Трактор», «Нефтехимик», СКА), Spanish
  transliteration only inside Spanish notes («Lokomotiv» contra el
  CSKA Q50, Cheliábinsk, Bolshói, Vólogda, Masha, Grigoróvich, Klin).
- Spanish layer checked item by item against the Russian core:
  same-string mistranslation (none), deadline/modality/tense
  (hasta el 10 de enero Q146; desde las 9:00 Q55; trasladaron el
  día libre Q111; estará lista el 22 de diciembre for core
  «Украшение закончат 22 декабря», related-fact golden-phrase note
  by core design), weakening/scope (none; más de 400 actividades,
  unas 1.300, no más-type bounds preserved), Spanish number format
  in notes (1.200 / 1.250 / unas 1.300; Russian keys keep 1 200 /
  1 250 / 1 300), box titles consistent with core box contents
  (96 headings = core 96; abbreviated Spanish suffixes LA SEMANA /
  TARDE / JUEGOS / 1 ENERO / KHL: 22–27 DICIEMBRE match their boxes),
  glossed words present in the text.
- Key facts re-verified: main tree decoration finished 22 Dec,
  Kremlin children's tree opens 25 Dec, 28–30 Dec still working
  days, holidays 31 Dec–10 Jan (11 days), back 11 Jan. Weekdays
  checked with `date -d` (Europe/Moscow): 21 Dec 2026 Mon,
  22 Tue, 25 Fri, 28 Mon, 30 Wed, 31 Thu, 10 Jan 2027 Sun,
  11 Jan Mon — all as printed; Q113 note "lunes, 21 de diciembre"
  correct. Chart 357/458/610/811, 610−357=253 re-derived.
- All 150 answers re-derived from stems/text; answer keys 1–149
  byte-identical to core, Q150 open task with 84-word model.
  Numbering continuous 1–150, levels/badges as KIT (A2 41 / B1 84 /
  B2 25).
- TO-FILL: 19 markers, verbatim identical strings in identical
  positions vs core (text.md and extracted PDF text both 19).
- ABSTRACT.txt: Spanish, single line (619 B, one trailing newline),
  zero ASCII double quotes; topics mirror core abstract (ten days
  to the Kremlin chimes, main tree, Kremlin children's party
  25 Dec, eleven days from 31 Dec, «El cascanueces» at the Bolshói,
  Russian figure-skating championship, Abuelo del Frío train,
  Vólogda New Year capital, olivier two methods, word of the year
  «нишевый»), levels A2/B1/B2 and 150 ejercicios present.
- Viewed all 8 cards full-page: no overflow, overlap, footer
  invasion, or stale content; badge/footer Spanish on all 8 pages
  ("TEXTO EN RUSO / EXPLICACIONES EN ESPAÑOL", "SEMANARIO RUSO
  VOL.9", "Página N de 8"); images and captions match (Red Square
  CC0, Bolotnaya rink CC0, Bilibin Morozko 1932 PD). Cards/PDFs
  newer than SVGs/text (no stale render).

## Gates re-run independently

- check_core.py: golden 8×2, BAD 0, gloss fails 0, orphan [], collisions 0.
- occlusion_audit.py svg: selftest OK, **0 flags**.
- boxtitle_check.py: 92 titles, 854 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep.py: 39 boxes, 198 candidates, **0 SPILL** (198 OBSERVE = adjacent-column candidates, visually clean on cards).
- p8.py compare: core 150 noted, edition 150 noted, CLEAN, missing=[], extra_count=0, **keydiff=[]** (note-set equal).
- freeze.py diff: added CJK only U+3000 ×62 (furniture separator); added Latin = Spanish explanation layer; removed = core Russian explanation fragments only.
- Print PDF 8 pages, web PDF 8 pages (1462.5×2025 pt); pdftotext print = web byte-identical, 65,070 B each; TO-FILL in extracted text 19.

## Four SHA re-verified (match dispatch and KIT exactly)

Core (frozen, read-only):
- text f8295e3261b1a7f9b5f3df1f1a9f317e4e00e6bd14e494b7bdcfdde1cc9e09f5 74,591 B
- print 4c965ecf258129daf4c1e80f4e26e9a53850d41f7a68c14021f1739b4a187ae2 596,250 B
- web 15ea7954970013a9504dcbd29ef151a4161aaeee9d3731d6084c3e4f2c666fba 569,015 B
- ABSTRACT 72a2bceb9ea8fed7e6fcf9909c3b4181a0bed7a4486941742bee148903c000dc 700 B

Edition (this proofread):
- text 2ac14c5ac427f24d3bb5db46019bf5a83ff12a75a8b5dfa91b1cdbabdaaf3661 70,389 B
- print 4a718fcc064f1342a39f965d2fa87a8c244e12bb90bdb6b076dbc7a410885890 601,333 B
- web 7d6e75de638df35cecd9a2b243f6463d546ecdda5b9281922918b325300c36c6 599,612 B (q85, pre-authorized)
- ABSTRACT b2951abcbfb8a6777be1027b6aeb6f32e23785ae95a4f9ca52ef84b6228684cb 619 B

KIT is this edition's own (ru-es, VOL.9, fan-out conventions and
gates recorded). Zero findings; FINAL.
