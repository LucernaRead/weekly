# WEEKLY-KIT — 2027-w01 ru-nl (VOL.11)

Status: builder self-check only. NOT FINAL — independent proofread still required.
Not published: no insert, commit, push, or index.json change by this builder.

## Spec
- Target Russian (ru) × reader Dutch (nl). Week 2027-01-04–01-10, 8 pages, 150 exercises.
- Lead: «Рождество в четверг: тихая неделя каникул». Excerpt verbatim from core P1 lead (see core KIT).
- Exercises by page 10/18/18/18/18/18/12/38; A2 41 / B1 84 / B2 25.
- By type: Zinnen aanvullen 54, Meerkeuze 55, Koppelen 20, Zinnen bouwen 12, Herschrijven 4, Parafraseren 4, Schrijven 1.
- Russian core layer frozen verbatim; explanation layer in Dutch throughout
  (glosses, word boxes, instructions, answer notes, captions, furniture).

## Core (read-only, FINAL)
Core `../core-ru/`, proofread-round2-independent.md begins FINAL, zero findings.
Core four SHA recomputed and matched dispatch/core KIT exactly, core unmodified:
- `2027-w01-ru-core.text.md` 71,519 B `4fc7d22514922f479907944b9b1c555e7cc1664b372f553e2cd55f0c134ccb4e`
- print `Lucerna-VOL11.pdf` 523,744 B `f26197bddd3365b2829a295c77687dfc12c3ab772828a210b8bc378029b6f0bf`
- web `Lucerna-VOL11-web.pdf` 564,865 B `33f85d54e39dcc9b4401203f67a16060cdf5b7eedbf62e5acdc3c34af43c6fc6`
- `ABSTRACT.txt` 591 B `0eae913327cd05e858044970aabf76bc4ca10c25483d3c6ce28479def400377b`
Contents, sources, images: core KIT; trend file `hidden_files/w01/trend-ru.md`
(already present from core build, reused, not rewritten). Assets verified
identical to core (`diff -rq` clean). Weekdays verified with `date -d`:
2027-01-04 Mon, 01-07 Thu, 01-10 Sun.

## Dutch conventions
- Footer: `Lucerna　RUSSISCH WEEKBLAD VOL.11　Russische tekst　Nederlandse uitleg`;
  page line `Pagina {n} van 8`. Masthead badge `TEKST IN HET RUSSISCH　UITLEG IN HET NEDERLANDS`.
- Gloss prefix `Uitleg — `. Bylines e.g. `Van de Lucerna-redactie　Leesniveau: A2`,
  P4 `Lucerna-sportredactie　Niveau: B1`.
- Band titles bilingual: ЖИЗНЬ LEVEN, КУЛЬТУРА CULTUUR, СПОРТ SPORT,
  МОЛОДЁЖЬ JONGEREN, БОЛЬШОЙ РАЗБОР VERDIEPING, ЯЗЫК TAAL, ТЕСТ И ОТВЕТЫ TEST EN ANTWOORDEN.
- `_D5_READER = "latin"` in svglib.py; `NOTE_RIGHT = RIGHT - 10` ported in bslib4.py;
  print `Lucerna-VOL11-ru-nl.pdf`, web `Lucerna-VOL11-ru-nl.web.pdf`.
- ABSTRACT.txt: single Dutch line, no ASCII double quotes.

## Build / reproduce
Translation by scratch map (make_map.py -> map.json -> apply_map.py, two-phase:
verify every entry on in-memory copies, abort writing nothing on mismatch).
Map: 274 entries, 459 replacements (old strings/counts from the verified
core->ru-en map, Dutch new strings written natively for this edition).
    /home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
    /home/hatch/workspace/weekly-git/tools/venv/bin/python ru_textmd.py . 2027-w01-ru-nl.text.md "VOL.11 · Russische tekst · Nederlandse uitleg"
    # render only under atomic lock /home/hatch/workspace/weekly-git/tools/render.lock.d
    # (owner.txt self-verified, memory >= 500 MB, release own lock only):
    # render.py -> cards + raw print; tools/jpeg_passthrough.py; tools/font_dedup.py
    # tools/webpdf.py svg; tools/flate_to_jpeg.py (see quality note below)
Render claimed 2026-12-28T15:54:58Z avail=1490MB, chain rc 0, own lock released.
Cards 8 × 1950×2700 PNG. Web flate q80 gave render diff max 0.000533
(> 0.0005 gate), so web PDF re-flated from same web-raw at q88 under lock
(avail=2985MB); final diff max 0.000274, text layer byte-identical.

## Gates (final SVG / final PDFs)
- run.py rc 0, TOTAL 150, ALL DONE, no FLOW OVERFLOW / HEAD TOO WIDE. Model text 81 words.
- check_core.py: golden 8 all ×2, BAD 0, gloss fails 0, orphan line-starts [],
  same-baseline collisions 0, P8 svg text chars 8871.
- occlusion_audit.py svg: selftest OK, 0 flags (first-run P1 LINEX «Kerstmis.»
  fixed by shortening word-box line to «Let op: Святки komen na Kerstmis.»; re-run clean).
- boxtitle_check.py: 76 titles, 797 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal
  (P1 titles shortened to NIEUWS / INHOUD after first-run overflow).
- spill_sweep.py: 34 boxes, 172 candidates, 0 SPILL, 172 OBSERVE.
- p8.py compare: core 150 noted, edition 150 noted, CLEAN missing=[] extra_count=0
  uncertain=[] keydiff=[] (150/150).
- freeze.py baseline: 8/8 SVG byte-identical, shipped core SVGs unchanged.
- freeze.py diff: added CJK only U+3000 ×47; added Latin strings 461 (Dutch layer).
- .text.md: 150 exercises, 310 blocks, TO-FILL 6, no «Пояснение» residue.
- PDFs: print and web both 8 pages, 1462.5×2025 pts. pdftotext print vs web
  byte-identical, 61,311 B each. TO-FILL ×6.
- Fonts: print 53 subsets, web 58 subsets; Cyrillic Noto Serif/Sans,
  Latin Newsreader/Noto Sans, CJK only for U+3000 separators.
- P8 minimum font 9.75 pt.
- Render diff at 72 dpi mean-abs: web raw -> flate q88 max 0.000274 (<=0.0005).

## Final files
- `2027-w01-ru-nl.text.md` 67,129 B `1d847f59069f73edc4193e7715088f303f065271198b8c19e19719e84dfb179c`
- `Lucerna-VOL11-ru-nl.pdf` 541,496 B `80a950f0e04254cd2e2dbb7830611768dd0ae09ef103edb6a8897ffc73097d04`
- `Lucerna-VOL11-ru-nl.web.pdf` 595,225 B `6ed6084a8377e0141ef5c5626bc177cd46f6468ce406ce9a659f14110545d304`
- `ABSTRACT.txt` 587 B `622b1bef403b91ab2bee854e47a43752b339bdc98e09e5137f22bf07130aa01d`

## TO-FILL: 6, carried verbatim from core (by design, not blocking)
1. P2 official Moscow transport schedule night 6–7 Jan — check before print.
2. P3 four films' box office 1–10 Jan — fill after 10 Jan.
3. P4 scores of matches 4–10 Jan (article) — fill after matches.
4. P4 table: weather/ice 9–10 Jan.
5. P4 table: scores of matches 4–10 Jan.
6. P4 note: scores of matches 4–10 Jan — fill after matches.

## Proofread record
Builder self-check only (proofread-round1.md): full Dutch explanation layer read
against Russian core, 150 notes/keys checked, weekdays verified, all 8 final cards
viewed full-page. NOT FINAL; independent proofread required before publish.
