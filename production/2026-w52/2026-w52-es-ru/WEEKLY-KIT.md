# WEEKLY KIT — La Lucerna Spanish Weekly, VOL.9 (2026-W52, 21–27 Dec 2026)

Fan-out edition (target=es, reader=ru). 8 pages, 150 exercises, A2–B2.
Built 2026-12-14/15 by the W52 fanout-es-ru builder and takeover builder
(previous builder killed by a restart drain after the final source fixes;
takeover re-rendered cards/print/web from the fixed SVG and re-ran all
gates). No insert, no commit, no push. Spanish core frozen from core-es
(FINAL); only the explanation layer is Russian (glosses, notes,
furniture, answer notes, instructions, caption glosses), written
natively. TO-FILL slots and the 29-N proclamation wording are verbatim;
no party seats are printed as official.

## Spec

- Masthead VOL.9, week of 21–27 December 2026. Pairing badge on the
  masthead: «ТЕКСТ НА ИСПАНСКОМ　ПОЯСНЕНИЯ НА РУССКОМ — ВЫПУСК ДЛЯ
  РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ»; footer «ТЕКСТЫ НА ИСПАНСКОМ　ОБЪЯСНЕНИЯ НА
  РУССКОМ», «Страница N из 8» on all 8 pages.
- Exercises 150; by page 10/18/18/18/18/18/12/38; by level A2 48 /
  B1 74 / B2 28; by type Дополните 47, Выбор ответа 52, Сопоставление
  16, Составление 7, Преобразование 6, Верно или неверно 4, Пропуски:
  выбор 13, Перевод 4, Письменное задание 1.
- P8 model text 89 words. P8 answers minimum font 10.12pt.
- Contents identical to the core: P1 El Gordo Tue 22 9:00 Teatro Real;
  P2 Christmas at home (Nochebuena, OCU table +8.6%, Reyes letter);
  P3 «Corazonada» advert, markets, cinema; P4 La Liga matchday 17 and
  Christmas break, San Silvestre; P5 second-hand presents, surveys,
  Stranger Things vol. 2 Fri 25; P6 new Cortes Wed 23 10:00, 29-N
  proclamation status (not complete at 14 Dec close; no party seats
  printed as official), lottery odds and tax; P7 future simple /
  compartir + me gustaría / cuando + subjunctive, word of the week
  compartir, editor example letter + disclosure, 8 sentences quoted
  from this issue, VOL.10 preview; P8 assessment + all answers.
- Russian layer: shortenings keep qualifiers, modality and figures
  (décimo = «1/10 билета» everywhere; 8,6 % / 56 % / −27 % kept;
  «абсолютного большинства» kept); Russian thousands use NBSP, decimals
  keep the Russian comma; Spanish core figures keep Spanish
  punctuation. Serif Cyrillic (number/note boxes, P8 answers) is set
  in Noto Serif (Cyrillic) with core-ru metrics (Medium/Bold/
  MediumItalic measurement faces) plus core-ru unkerned run placement
  (_run_w); minimum Cyrillic-Cyrillic word gap in the print PDF is
  2.38pt on P8 (10.12pt type), no merged words on any page.

## TO-FILL (10 spots, verbatim from the core)

1. P1 El Gordo winning number and place of sale (SELAE, after Tue 22).
2. P2 king's message theme (Thu 24 21:00, Casa Real text only).
3. P2 OCU third price check before Nochebuena (with its date).
4. P3 Jumanji opening-weekend box office (distributor figures).
5. P4 matchday 17 results incl. Athletic–Betis (3 spots: article,
   results box, table note; LaLiga official).
6. P4 San Silvestre Salmantina results (Sun 27).
7. P6 29-N proclamation date and official publication (specialist
   fill task; this edition only mirrors the status).
8. P6 Congreso and Senado presidents (after Wed 23 sitting).

## Target identity (fan-out proof)

- Core four SHA-256 re-verified, all matched the dispatch (see
  SYNC-LOG.md): text 57d9c792…ede5f 53,052 B; print b0b9ba23…a9c57
  2,429,198 B; web be76b5d6…27e86 711,879 B; ABSTRACT 4d55d5eb…ae988
  244 B.
- freeze.py diff core vs edition: added CJK characters 9, all U+3000
  (furniture separator); added Latin strings 203, all re-wrapped
  Spanish core fragments plus the Spanish masthead tagline
  «CADA SEMANA EN ESPAÑOL» (same construction as the other es-*
  editions). No CJK ideographs in visible text (checks.py, style_check:
  0).
- p8.py compare vs core CLEAN, noted set 150 = core 150, missing=[],
  extra_count=0, keydiff=[137, 138] only — the two
  translate-into-Russian items whose keys are Russian by design. All
  other keys identical to core.
- Spanish core unchanged except documented furniture: masthead line
  spacing 11.5 → 3.2 (Russian masthead line ink margins), P8 swan-pen
  credit shortened to `Dominio público (Wikimedia Commons)`, and
  `svglib.py` `_D5_READER = "ru"` (Latin+Cyrillic explanation layer in
  Noto Sans; Spanish serif in Newsreader; serif Cyrillic in Noto Serif
  with core-ru metrics and unkerned run placement, R3 fix).

## Build / repro commands

```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-es-ru
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py <scratch>/registry.tsv
/home/hatch/workspace/weekly-git/tools/venv/bin/python checks.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text.py
# render: memory gate (available >= 500 MB) + atomic mkdir
# tools/render.lock.d with owner.txt; release only own lock.
# render.py does cards PNG, print PDF, webpdf.py web PDF, then
# flate_to_jpeg on both PDFs in place (this build: q85, see below).
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/render_driver4.py
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w52/core-es/svg --edition-svg production/2026-w52/2026-w52-es-ru/svg --json <scratch>/freeze-diff3.json
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w52/core-es/svg/p8-ejercicios.svg --edition-p8 production/2026-w52/2026-w52-es-ru/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w52/2026-w52-es-ru/svg --core production/2026-w52/core-es/svg --json <scratch>/occlusion4.json
tools/venv/bin/python tools/boxtitle_check.py production/2026-w52/2026-w52-es-ru --json-dir <scratch>
tools/venv/bin/python tools/spill_sweep.py production/2026-w52/2026-w52-es-ru --json-dir <scratch>
tools/venv/bin/python tools/style_check.py production/2026-w52/2026-w52-es-ru/La-Lucerna-VOL9-es-ru.pdf production/2026-w52/2026-w52-es-ru/svg
tools/venv/bin/python tools/pdf_edge_scan.py production/2026-w52/2026-w52-es-ru
pdftotext La-Lucerna-VOL9-es-ru.pdf print.txt
pdftotext La-Lucerna-VOL9-es-ru-web.pdf web.txt   # byte-identical
```
Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-es-ru/
(map.json 286 entries, apply_map.py, pairs.py, logs, gate JSON,
print-raw2.pdf / web-raw2.pdf pre-compression copies).

## Measurements

- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150; MODELO 89.
  Flow ends P1-headline 1743/1828, P1-citas 2296/2300, P1-quiz
  2491/2560, P2-feature 1520/1540, P2-ex 2407/2580, P3-main
  1524/1560, P3-ex col2 2465/2580, P4-main 1068/1080, P4-ex
  1954/2580, P5-main 1421/1560, P5-ex col2 2406/2580, P6-main
  1535/1540, P6-ex 2434/2580, P7 a2/b1/b2 1414/1477/1605 (bottom
  1850), P8-ex 1054/1252, P8-keys 2547/2560.
- P8 keys flow ends y=2547/2560 (SVG), above the footer rule
  (y=2596). Answers minimum font 10.12pt.
- occlusion_audit: selftest OK (6 planted classes), 0 flags, NEW vs
  core 0. boxtitle_check: 47 titles, 501 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal. spill_sweep: 38 boxes, 177 candidates,
  0 SPILL.
- style_check rc=0: 8 pages, paper #fbfaf6, badges 138 mismatch 0,
  CJK visible 0; font minima p1/p3/p5/p7 11.62pt, p2/p4/p6 12.75pt,
  p8 10.12pt. pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical, 63,155 bytes (plain). Fonts: Newsreader + UnifrakturMaguntia +
  Noto Sans (Latin+Cyrillic explanation layer) + Noto Serif (serif
  Cyrillic, Medium/Bold) + Noto Sans/Serif CJK SC subsets
  (U+3000/full-width parens only); web Lucerna* subsets.
- Compression: flate_to_jpeg q80 on both PDFs. Render diff raw→q80
  at 100 dpi: print mean 0.000015, max page 0.000098; web mean
  0.000037, max page 0.000150 — both ≤ 0.0005. Text layer
  byte-identical print vs web (pdftotext above).
- Print PDF La-Lucerna-VOL9-es-ru.pdf: 752,301 B (raw 1,329,190 →
  flate_to_jpeg q80), sha256
  a82d993af7e8fa037722560bb0691a81abdd0249af05c3dd7c00b15aefc3551f
- Web PDF La-Lucerna-VOL9-es-ru-web.pdf: 565,995 B (raw 703,266 →
  flate_to_jpeg q80), sha256
  dfd403720b978cf20a6b106e00373de5f0cb974029c31e5c412fdc285daff0d7
- text 2026-w52-es-ru.text.md: 62,264 B, sha256
  d1702d4aecc7ce68b5f872e5f13e228545d2a1d232f1272fe1b55617c1fd4e29
- ABSTRACT.txt: 600 B Russian single line, no ASCII double quotes,
  sha256 53256e8f4776e0d1e0169c057c47eff31bd6bac0f1202c3a0500272caca11cc6
- Edition SVG sha256: p1 4ddcdce7c381ef7a7fb4e7333aa08e181207310def70fdbb4cef140234817153;
  p2 4b8e18fc573c7803eb4f3b09076b872c826a228189c604dbfa8b94c47ab97f56;
  p3 034e40bc6fac26950eb0a14392c5898ef225508c00b277df23a750ee4abe4bce;
  p4 449d73cdc3360e960326539c2c795bb5bcb9cf3a130e6e76a7eaa9405b1be336;
  p5 08361f2dd6d7ec64041f178a4d461ba1ba28802dbad01f87a6987fd349b4ebe5;
  p6 9c1adfb5fc2d6a532c958184c0b339170ee7358839d57ead213361e1a62b6f2e;
  p7 818d3007e9e8170ff5f27898754b50e66ddff586cafe19f30b602188f9684418;
  p8 32c5feb37bfa5710d1308a0603100e0923bca948fae261c924df9c6c2167b389.
- Render lock (R3 fix): claimed 2026-12-15 (avail 872 MB) after a
  long queue; render rc=0, own lock released. 8 cards viewed after
  the final render: no overflow, overlap, footer intrusion or
  missing image; serif Cyrillic word spacing normal on P5/P6/P8.

## Proofread record

Builder self-pass round 1: proofread-round1.md. Independent R2
(PROOFREAD-R2.md, NOT FINAL, 5 items: P7 golden-sentence qualifiers,
B2 bridge spelling/subjunctive scope, P8 answer-note qualifiers
79/118/128/67/21, readers'-letters disclosure, P5 PARA SEGUIR) fixed
in the Russian layer only, plus a same-class sweep (And-you/PARA
SEGUIR/box/answer-note qualifiers, slogan in all 4 places, golden
sentence 8 after-tax qualifier); one predecessor sweep error
reverted (132 title). Clean re-render (print+web+8 cards, q80) and
all gates re-run: 150 exercises, p8 CLEAN keydiff=[137,138],
occlusion 0, boxtitle 0 DEFECT, spill 0, style rc=0, edge 0 TOUCH/
0 NEAR, pdftotext print=web. Not self-certified FINAL; fresh full
independent proofread still required.

Independent round3 (PROOFREAD-ROUND3.md, NOT FINAL, 1 class: serif
Cyrillic fell through to Noto Serif CJK SC metrics, inter-word spaces
collapsed on P5/P6/P8) fixed in svglib.py only, zero content-text
change (text.md and ABSTRACT.txt sha256 unchanged): serif Cyrillic
now routes to Noto Serif (Cyrillic) with core-ru measurement faces
(Medium/Bold/MediumItalic/BoldItalic), and core-ru unkerned run
placement (_run_w) was ported after the first re-render still merged
Latin-to-Cyrillic boundaries (P8 answers 40/129). Clean re-render
(print+web+8 cards, q80; render diff print mean 0.000015 / web mean
0.000037, max 0.000150) and all gates re-run: run.py TOTAL 150 zero
warnings (P6-main flow 1535/1540, P8-keys 2547/2560), checks PASS,
freeze added CJK 9 (all U+3000) / added Latin 203, p8 CLEAN
keydiff=[137,138], occlusion 0, boxtitle 0 DEFECT, spill 0, style
rc=0 (badges 138 mismatch 0, P8 min 10.12pt), edge 0 TOUCH/0 NEAR,
pdftotext print=web 63,155 B, merged-word probe 0 hits on all 8
pages, TO-FILL 10 verbatim, 29-N proclamation incomplete and no
seats printed as official. Not self-certified FINAL; fresh full
independent proofread still required.
