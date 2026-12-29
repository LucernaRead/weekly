# WEEKLY-KIT — 2027-w01 ru-en (VOL.11)

Status: builder self-check only. NOT FINAL — independent proofread still required.
Not published: no insert, commit, push, or index.json change by this builder.

## Spec

- Target Russian (ru) × reader English (en). Week 2027-01-04–01-10, 8 pages, 150 exercises.
- Lead: «Рождество в четверг: тихая неделя каникул».
- Excerpt (verbatim from core P1 lead): 7 января — Рождество. В четверг страна встречает тихий праздник: без курантов в полночь, но с ёлкой, гостями и горячим чаем.
- exercises = 150. By page 10/18/18/18/18/18/12/38; A2 41 / B1 84 / B2 25.
- By type: Sentence completion 54, Multiple choice 55, Matching 20, Sentence building 12, Rewrite 4, Paraphrase 4, writing 1.
- Russian core layer frozen verbatim; explanation layer in English throughout
  (glosses, word boxes, instructions, answer notes, captions, furniture).
  Matching/cloze stems stay Russian, dates in stems not translated.

## Core (read-only, FINAL)

Core `../core-ru/`, proofread-round2-independent.md begins FINAL, zero findings.
Core four SHA recomputed and matched dispatch/core KIT exactly, core unmodified:

- `2027-w01-ru-core.text.md` 71,519 B `4fc7d22514922f479907944b9b1c555e7cc1664b372f553e2cd55f0c134ccb4e`
- print `Lucerna-VOL11.pdf` 523,744 B `f26197bddd3365b2829a295c77687dfc12c3ab772828a210b8bc378029b6f0bf`
- web `Lucerna-VOL11-web.pdf` 564,865 B `33f85d54e39dcc9b4401203f67a16060cdf5b7eedbf62e5acdc3c34af43c6fc6`
- `ABSTRACT.txt` 591 B `0eae913327cd05e858044970aabf76bc4ca10c25483d3c6ce28479def400377b`

Contents, sources and images: see core KIT; trend file
`hidden_files/w01/trend-ru.md` (already present from core build, reused, not rewritten).
Images reused from core only (redsquare_snow.jpg, rink_bolotnaya.jpg CC0;
morozko.jpg Ivan Bilibin 1932 public domain; moth SVG); edition assets verified
identical to core assets (`diff -rq` clean).
Weekdays verified with `date -d`: 2027-01-04 Mon, 01-07 Thu, 01-10 Sun.

## English conventions

- Footer: `Lucerna　RUSSIAN WEEKLY VOL.11　Russian text　English explanations`;
  page line `Page {n} of 8`. Masthead badge `TEXT IN RUSSIAN　ENGLISH EXPLANATIONS`.
- Gloss prefix `Note — `. Bylines e.g. `From the Lucerna editors　Reading level: A2`,
  P4 `Lucerna sports desk　Level: B1`.
- Band titles bilingual: ЖИЗНЬ LIFE, КУЛЬТУРА CULTURE, СПОРТ SPORT,
  МОЛОДЁЖЬ YOUNG PEOPLE, БОЛЬШОЙ РАЗБОР IN DEPTH, ЯЗЫК LANGUAGE,
  ТЕСТ И ОТВЕТЫ TEST AND ANSWERS.
- `_D5_READER = "latin"` in svglib.py; `NOTE_RIGHT = RIGHT - 10` ported in bslib4.py;
  print output `Lucerna-VOL11-ru-en.pdf`, web `Lucerna-VOL11-ru-en.web.pdf`.
- ABSTRACT.txt: single English line, no ASCII double quotes.

## Build / reproduce

Translation by scratch map (gen_map.py -> map.json -> apply_map.py, two-phase:
verify every entry on in-memory copies, abort writing nothing on mismatch).
Final map: 274 entries, 459 replacements.

    /home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
    /home/hatch/workspace/weekly-git/tools/venv/bin/python ru_textmd.py . 2027-w01-ru-en.text.md "VOL.11 · Russian text · English explanations"
    # render only under atomic lock /home/hatch/workspace/weekly-git/tools/render.lock.d
    # (owner.txt self-verified, memory >= 500 MB, release own lock only):
    # render.py -> cards + raw print; tools/jpeg_passthrough.py; tools/font_dedup.py
    # tools/webpdf.py svg; tools/flate_to_jpeg.py (see quality note below)

Resume note (2026-12-28): a previous builder had finished translation, build,
gates and text.md but timed out on the render lock three times. This resume
re-ran run.py/text export and all SVG gates on the final sources, then rendered:
lock claimed 2026-12-28T15:29:39Z avail=1474MB, chain rc 0, own lock released.
Cards 8 × 1950×2700 PNG.
Web compression: flate q80 gave render diff max 0.000533 (> 0.0005 gate), so the
web PDF was re-flated from the same web-raw at q88 under the lock
(avail=2350MB); final diff max 0.000274, text layer byte-identical.

## Gates (final SVG / final PDFs)

- run.py rc 0, TOTAL 150, ALL DONE, no FLOW OVERFLOW / HEAD TOO WIDE. Model text 81 words.
- check_core.py: golden 8, all ×2, BAD 0, gloss fails 0, orphan line-starts [],
  same-baseline collisions 0, P8 svg text chars 8866.
- occlusion_audit.py svg: selftest OK, 0 flags (first-run P1 LINEX «Christmas.»
  fixed by shortening the word-box line to «Not to confuse: Святки come after
  Christmas.»; re-run clean).
- boxtitle_check.py: 76 titles, 791 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep.py: 34 boxes, 169 candidates, 0 SPILL, 169 OBSERVE.
- p8.py compare: core 150 noted, edition 150 noted, CLEAN missing=[] extra_count=0
  uncertain=[] keydiff=[] (150/150). P8 answer 150 origin y=1651.93 pt on 2025 pt page.
- freeze.py baseline: 8/8 SVG byte-identical, shipped core SVGs unchanged.
- freeze.py diff: added CJK only U+3000 ×47; added Latin strings 450 (English layer).
- Registry keys/pages/levels vs core (dump_reg both): 150/150 identical
  (essay key label translated only).
- .text.md: 150 exercises, 310 blocks, TO-FILL 6.
- PDFs: print and web both 8 pages, 1462.5×2025 pts. pdftotext print vs web
  byte-identical, 61,281 B each. Footer `Page N of 8` ×8, TO-FILL ×6,
  no «Пояснение» residue.
- Fonts: print 53 subsets, web 58 subsets; Cyrillic Noto Serif/Sans,
  Latin Newsreader/Noto Sans, CJK only for U+3000 separators.
- P8 minimum font 9.75 pt.
- Render diff at 72 dpi mean-abs: web raw -> flate q88 max 0.000274 (<=0.0005).

## Final files

- `2027-w01-ru-en.text.md` 67,354 B `10b473cb38149cb31ecc40feccee2df8e8ed70da6589a4b681355ce5fdceaacb`
- `Lucerna-VOL11-ru-en.pdf` 568,034 B `b1e3dd3f5eb1ae94c52d8e6111a5d419d82761e55e8a2b2ba3ea4cc99cbfce45`
- `Lucerna-VOL11-ru-en.web.pdf` 616,421 B `9862de4a0e5b6e8b4106281eb6a92d5bfd516b7a0a0a3f94d519e24d026e75ec`
- `ABSTRACT.txt` 561 B `18f882008b2cd73eb4c1175b2321c1a095722318000c555b475b697191faac90`

## TO-FILL: 6, carried verbatim from core

1. P2 official Moscow transport schedule night 6–7 Jan — check before print.
2. P3 four films' box office 1–10 Jan — fill after 10 Jan.
3. P4 scores of matches 4–10 Jan (article) — fill after matches.
4. P4 table: weather/ice 9–10 Jan.
5. P4 table: scores of matches 4–10 Jan.
6. P4 note: scores of matches 4–10 Jan — fill after matches.

## Proofread record

Builder self-check only (proofread-round1.md): full English explanation layer read
against Russian core, 150 notes/keys checked, weekdays verified, all 8 final cards
viewed full-page. NOT FINAL; independent proofread required before publish.
