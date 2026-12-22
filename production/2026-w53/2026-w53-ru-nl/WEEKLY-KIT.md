# WEEKLY-KIT — 2026-w53-ru-nl

Edition: Russian target × Dutch reader, VOL.10, week 28 December 2026 –
3 January 2027 (Monday 28 December – Sunday 3 January; weekdays verified
with `date -d`, Europe/Moscow: 28 Mon, 29 Tue, 30 Wed, 31 Thu Dec 2026;
1 Fri, 2 Sat, 3 Sun, 4 Mon, 7 Thu, 9 Sat, 10 Sun, 11 Mon, 14 Thu Jan
2027). Slug `2026-w53-ru-nl`. Built 2026-12-21 by the W53 fanout-ru-nl
builder. No insert, no commit, no push, `index.json` untouched.

Excerpt seed (ru family, fixed, exercises=150): «В четверг, 31 декабря,
Новый год придёт одиннадцать раз. Сначала полночь наступит на Камчатке.
Последним Новый год встретит Калининград.» Verified present verbatim in
the P1 text export.

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w53/core-ru/`
  (FINAL, proofread-round4-independent whole round zero issues).
  Core four SHA re-verified at start and at end, all match core KIT:
  text `9247978c0c68d25428da34af2b84ae7e1ce24beaa8c0e7c91e1b96da5296eaa8`
  (74,218 B); print `27be76c6e078778c0d7684f8e9e24b8c411d83faaf50d491a6fafb7b05c2b04c`
  (524,991 B); web `39fe1c4fb30581a121facf6b2aaf6e40aa38cb520f03ea34c65b5aa78914b79b`
  (566,176 B); ABSTRACT `49f7d5dda06a5423124f6a3bdc44353f5ba2094ce68059d7b0417e08759a92a3`
  (658 B).
- SOP `/home/hatch/workspace/weekly-direct/SOP.md`, fan-out brief and
  core KIT read in full. References: W53 ru-it (same family; explanation
  layer scope, NOTE_RIGHT port, bilingual titles) and W53 it-nl (Dutch
  furniture, gloss prefix `Uitleg — `, type-name conventions).
  Furniture verbatim from `tools/tables.py furniture nl --target ru
  --week 2026-w53`: badge `TEKSTEN IN HET RUSSISCH　UITLEG IN HET
  NEDERLANDS — DE EDITIE VOOR NEDERLANDSTALIGE LEZERS` (masthead uses
  the short form `TEKSTEN IN HET RUSSISCH　UITLEG IN HET NEDERLANDS`,
  measured-width variant as in ru-it, centre shifted x=975→880 so it
  clears the Russian date line), footer `Lucerna　RUSSISCH WEEKBLAD
  VOL.10　TEKSTEN IN HET RUSSISCH　UITLEG IN HET NEDERLANDS`, page line
  `Pagina {n} van 8`, gloss prefix `Uitleg — `, P8 separators
  `— PAGINA {n} —`.
- Scratch: `hidden_files/w53/scratch-fanout-ru-nl/` (map.json,
  apply_map.py, fix_map.json … fix9_map.json, render_chain.sh, gate
  logs, registry dump, freeze logs, raw PDFs, pdftotext outputs, qc/).
- Russian core layer unchanged: source diff vs core only
  explanation-layer lines (content12 70, content34 72, content56 85,
  content7 45, content8 55, bslib4 3, svglib 1 [_D5_READER cjk→latin],
  render 2, ru_textmd 4 [Pagina/Antwoorden/Diagram headings];
  run.py/dump_reg.py/check_core.py identical). Registry keys vs core
  identical except #150 writing label `(открытое задание, образец ниже)`
  → `(open opdracht; modeltekst hieronder)` (ru-it precedent; the only
  translation-task key, in Dutch). TO-FILL markers: 10, preserved
  verbatim in the same order, none filled.

## Build / reproduce

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`

    cd production/2026-w53/2026-w53-ru-nl
    $PY run.py                      # 8 SVGs, TOTAL 150, 0 warnings
    $PY dump_reg.py                 # registry
    $PY check_core.py .
    $PY ../../../tools/occlusion_audit.py svg
    $PY ../../../tools/boxtitle_check.py .
    $PY ../../../tools/spill_sweep.py .
    $PY ../../../tools/p8.py compare --core-p8 ../core-ru/svg/p8-test.svg \
        --edition-p8 svg/p8-test.svg --total 150
    $PY ../../../tools/freeze.py baseline --build . --core-svg svg --out <scratch>/freeze-base
    $PY ../../../tools/freeze.py diff --core-svg ../core-ru/svg --edition-svg svg
    $PY ru_textmd.py . 2026-w53-ru-nl.text.md "VOL.10 · Teksten in het Russisch · Uitleg in het Nederlands"
    $PY ../../../tools/style_check.py Lucerna-VOL10-ru-nl.pdf svg
    $PY ../../../tools/pdf_edge_scan.py .

Translation applied via scratch `map.json` (287 entries, 476
replacements) + `apply_map.py` (two-phase: verify every
[file, old, new, count] sequentially on in-memory copies, abort writing
nothing on any mismatch, then write), then count-asserted fix maps
(fix_map.json … fix9_map.json) from builder self-proofread. Note and
instruction entries are context-anchored (key + note) so match-set
lefts and keys are never touched; instruction entries precede type
entries so `instr=` values are not swallowed by type replacements.

Render under the shared render lock (`tools/render.lock.d` atomic mkdir
+ owner.txt read back before rendering, only own lock released; final
claim 2026-12-21T22:36:41Z, MemAvailable 1,226 MB at claim, 1,116 MB
before webpdf): render.py (8 cards + raw print PDF) →
tools/jpeg_passthrough.py (A4 150 PPI cap) → tools/font_dedup.py
(print final) → tools/webpdf.py (web raw) → tools/flate_to_jpeg.py
--quality 80 (web final). Full chain in scratch `render_chain.sh` /
`render.log`.

## Counts (registry, verified)

- TOTAL exercises: **150**, numbering 1–150 continuous. By page
  10/18/18/18/18/18/12/38. By level A2 41 / B1 84 / B2 25.
- By type: Vul de zin aan 54, Meerkeuze 55, Koppel de woorden 20,
  Maak zinnen 12, Zinnen herschrijven 4, Parafraseren 4, schrijven 1.
- Model text (P8 H): 89 words. Golden phrases: 8, each ×2 (8th on P7
  only, as core), verbatim.
- run.py: rc 0, zero FLOW OVERFLOW / HEAD TOO WIDE. Flow ends:
  P1-headline col 2/2 y=1819/1838; P1-late y=2229/2300; P1-quiz
  y=2521/2560; P2-feature y=1498/1540; P2 col3 ends 1024.5;
  P2-ex y=2341/2580; P3-feature y=1494/1540; P3 col3 ends 1538.5;
  P3-ex y=2044; P4-main y=886/960; P4 tables end 1468.2;
  P4-ex col 2/3 y=2126; P5-feature y=1428/1540; P5 col3 ends 1599.5;
  P5-ex y=1916; P6-main y=1062/1180; P6 chart ends 1794;
  P6-ex y=2378; P7-a2 y=1157, b1 y=1092, b2 y=1312 (bottom 1560);
  P7 Morozko ends 1721.8; P7 col3 ends 1786.4; P8-ex y=824/1252;
  P8-keys col 3/3 y=2160.2/2560; P8 Morozko caption ends 2501.8
  (footer rule 2596).

## Files — sizes and SHA-256

- Text `2026-w53-ru-nl.text.md`: 69,485 B
  `e6146d721f88eaf037b685cc75af47b86f420ddd906c20ca8f4063ff59ad065a`
  (exported from build sources via ru_textmd.py, 150 exercises, 310 blocks)
- Print PDF `Lucerna-VOL10-ru-nl.pdf`: 569,487 B, 8 pages
  `97b2d0fe8672c8690bdc0d71dad84f527e7ab62853308de24c878afa55db6b6e`
- Web PDF `Lucerna-VOL10-ru-nl.web.pdf`: 595,149 B, 8 pages
  `5e58cfb9019a0e5843192bf2821148ebb12433094dd1d8dc6c6b61e09cd02029`
  (raw webpdf → flate q80, 4 images swapped)
- ABSTRACT.txt: 410 B, Dutch, one line, no ASCII double quotes
  `322c8b7497a62150a450442bb3eecd2cb75ec83f68dcda0ecd76fa0640686fee`
- Cards (1950×2700 PNG): p1 1,422,988 B, p2 1,347,643 B,
  p3 1,247,839 B, p4 983,369 B, p5 1,209,160 B, p6 923,060 B,
  p7 1,303,840 B, p8 1,279,968 B. All 8 viewed: no overflow, overlap
  or footer collision; captions match images (St Basil's snow /
  Bolotnaya rink pavilion / Bilibin Morozko), credits retained.

## Gates (2026-12-21, final build)

- run.py: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE.
- check_core.py: golden 8 ×2 each (8th on P7 only, as core), BAD 0,
  gloss fails 0 (every glossed word occurs in the body), orphan
  line-starts [], one same-baseline collision p1 y=1712 'полночь' vs
  '»' (as core; card viewed clean).
- occlusion_audit.py svg: selftest OK (6 planted classes fired),
  **0 flags**.
- boxtitle_check.py: 81 titles, 852 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal (after shortening one Dutch box title, see
  proofread-round1.md).
- spill_sweep.py: 37 boxes, 191 candidates, **0 SPILL**, 191 OBSERVE.
- p8.py compare vs core: **CLEAN, missing=[] extra_count=0
  uncertain=[] keydiff=[]** (noted set 150 of 150 both; printed keys
  identical to core). P8 note-set equality holds.
- freeze.py baseline (edition self-reproduction): **8/8
  byte-identical**, core SVGs unchanged.
- freeze.py diff core-vs-edition: adjudicated PASS — added CJK is only
  U+3000 separators (47 chars total, as ru-it); added Latin 450 strings
  are the Dutch explanation layer; removed strings are the Russian
  explanation layer and re-wrapped core lines (source diff proves no
  article, headline, stem, key, match left/right or TO-FILL line
  changed).
- style_check.py: **rc=0**, 8 pages, paper #fbfaf6, CJK visible 0,
  badges 135 mismatch 0; font minima p1/p2/p7 11.62pt, p3–p6 12.75pt,
  p8 9.75pt.
- pdf_edge_scan.py: 8 pages, **0 TOUCH, 0 NEAR**.
- pdftotext: print = web byte-identical (64,522 B each, cmp clean),
  unchanged by JPEG compression.
- Render diff (72 dpi grey, mean abs): web raw vs flate q80 max page
  p1 0.000363 (≤ 0.0005), mean 0.000124. Print raw vs final
  (jpeg_passthrough A4-150PPI downscale + font_dedup, core route) max
  page p1 0.001359, other image pages 0.000485/0.001126/0.000818,
  text pages 0; text layer byte-identical.
- pdffonts: print 53 subsets, web 58 subsets, all embedded/subset
  (Newsreader / Noto Sans / Noto Serif / UnifrakturMaguntia /
  NotoSansCJKsc / NotoSerifCJKsc; Cyrillic in Noto Serif/Sans, Latin
  in Newsreader/Noto Sans, CJK SC only for U+3000 separators).
- P8 answer minimum font size: 9.75 pt. Last printed answer (150.)
  baseline y=1608.76 pt; footer rule 1947 pt; page height 2025 pt.
- Arithmetic re-checked: 28.935 − 27.093 = 1.842 (+6,8%); 11 time
  zones / 10-hour wave; holidays 31 Dec–10 Jan = 11 days; week
  28 Dec–3 Jan = 3 working + 4 holiday days.
- Footer `Pagina N van 8` ×8, `RUSSISCH WEEKBLAD VOL.10` ×8, TO-FILL
  ×10 in extracted print text; no `Пояснение` in reader text. P1 badge
  `TEKSTEN IN HET RUSSISCH　UITLEG IN HET NEDERLANDS` visible on
  masthead strip. No internal semantics on reader surface
  (SOP/proofread/occlusion/cover/excerpt/lint absent from text.md;
  TO-FILL by design).

## Translation decisions

Translated into Dutch natively (de/het, verb position, Dutch decimal
comma and time notation 14.00 uur; it-nl conventions): gloss prefix
`Пояснение｜` → `Uitleg — `; exercise type names (Дополните→Vul de zin
aan, Выберите→Meerkeuze, Сопоставьте→Koppel de woorden, Составьте→Maak
zinnen, Перепишите→Zinnen herschrijven, Перефразируйте→Parafraseren,
Сочинение→schrijven); `instr` values (Вставьте→Vul in, Составьте→Zet
in de juiste volgorde, Перепишите→Herschrijf, Перефразируйте→Zeg het
anders, Сочинение→Schrijf, Соедините даты→Koppel de datums, Соедините
пары→Koppel de paren, Соедините даты и города→Koppel datums en
steden); registry notes (`X — definition` → `X = Nederlands`; verb
forms `X — Y` → `X → Y`; dates `31 декабря`→`31 december`; names:
Vologda, Jaroslavl, Kamtsjatka, Kaliningrad, Novosibirsk, Moskou,
Tsjeboerasjka; Dutch number format 28.935 roebel / 5,2 miljoen;
sentence-pattern notes `onderwerp–ww–tijd/plaats/voorwerp/ww`);
match-set notes (drop ` — `, Dutch/date headword, keep letter;
«Летучая мышь» → Vleermuis); box/band titles bilingual with U+3000
separator where width allows (one shortened after boxtitle DEFECT:
DE CIJFERS); exercise-header `Antwoorden op pagina 8` notes; bylines;
captions + credits; P2 word-list definitions and examples; P4
sports-word and P5 хочу/мечтаю/обещаю definitions (headwords kept
Russian); P6 calendar/chart explanation lines; P7 error-clinic
explanations, word etymology line, reader-letter disclosure,
golden-sentence glosses (`Pagina N`); P8 writing bridge with
`geen eenduidig antwoord`, model label, answers head + right note,
`— PAGINA N —` separators; footer and page line per tables.py.
NOTE_RIGHT = RIGHT − 10 ported from ru-it. _D5_READER set to "latin".
text.md headings localised (Pagina/Antwoorden/Diagram) in
ru_textmd.py.

Kept Russian (byte-identical to core): masthead and banner, section
heads, band subtitles, article paragraphs, side-box bodies and most
side-box titles, contents list, TO-FILL box bodies, P7 language-column
paragraphs, golden quotes themselves, example letters (labelled
пример от редакции) with Dutch disclosure line, model text, match-set
lefts and rights, exercise stems and keys (except the #150 writing
label, translated). Images as core with credits retained: P1/P2
Retired electrician CC0 (Wikimedia Commons), P7/P8 Ivan Bilibin public
domain (Wikimedia Commons).

## TO-FILL ×10 (carried over verbatim, same order, none filled)

As core KIT list 1–10: P2 Vologda 3 Jan festival place/time; P2
official Moscow transport schedule night 31 Dec–1 Jan; P2 «Ледовая
Москва» final ticket prices; P3 four films' box office 1–3 Jan; P3
exact TV programme 31 Dec; P4 how many people ran 1 Jan; P4 table
number of participants 1 Jan; P4 table scores 30 Dec and 3 Jan; P4
scores of matches 30 Dec and 3 Jan; P5 exact Ded Moroz train stop
times this week.

## Proofread record

- Builder self-check round 1: `proofread-round1.md` in this directory
  (full read of the Dutch layer in text.md, 150 registry notes checked
  against keys, weekdays verified, arithmetic re-checked, 8 cards
  viewed). Defects found and fixed before final render: one bilingual
  box title over width (boxtitle DEFECT), P7 disclosure LINEX/spill,
  P2 word-list spill, P8 answer notes wrapping so the Morozko image
  was skipped (notes shortened), P1 badge touching the date line
  (centre shifted), Latin→Cyrillic spacing eaten in two lines
  (reworded), «Летучая мышь» note Muis→Vleermuis. NOT independent,
  NOT FINAL — ready for independent proofread.
- No insert, commit or push done by the builder; `index.json`
  untouched.
