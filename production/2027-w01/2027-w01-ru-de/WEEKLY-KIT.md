# WEEKLY-KIT — 2027-w01-ru-de (VOL.11)

Status: builder self-check only. NOT FINAL — independent proofread still required.
Not published: no insert, commit, push, or index.json change by this builder.
Resume build 2026-12-28: German layer was already in place (text/ABSTRACT/SVG);
this pass verified it, ran the render chain and all gates, wrote this KIT and
the self-check. No source text was changed in the resume pass.

## Spec

- Target Russian (ru) × reader German (de). Week 2027-01-04–01-10, 8 pages,
  150 exercises.
- Lead: «Рождество в четверг: тихая неделя каникул».
- Excerpt (verbatim from core P1 lead): 7 января — Рождество. В четверг страна
  встречает тихий праздник: без курантов в полночь, но с ёлкой, гостями и
  горячим чаем.
- Exercises = 150. By page 10/18/18/18/18/18/12/38; A2 41 / B1 84 / B2 25.
- By type: Ausfüllen 54, Ankreuzen 55, Zuordnen 20, Sätze bilden 12,
  Umschreiben 4, Umformulieren 4, Aufsatz 1.
- Russian core layer frozen verbatim; explanation layer in German throughout
  (glosses, word boxes, instructions, answer notes, captions, furniture).
  Matching/cloze stems stay Russian, dates in stems not translated.

## Core (read-only)

Core `../core-ru/`; contents, sources, images and TO-FILL list: see core KIT.
Trend file `hidden_files/w01/trend-ru.md` (from core build, reused).
Images reused from core only (redsquare_snow.jpg, rink_bolotnaya.jpg CC0;
morozko.jpg Ivan Bilibin 1932 public domain; moth SVG); edition assets
verified identical to core assets (`diff -rq` clean).
Weekdays verified with `date -d` Europe/Moscow: 2027-01-04 Mon, 01-06 Wed,
01-07 Thu, 01-08 Fri, 01-09 Sat, 01-10 Sun, 01-11 Mon, 01-14 Thu.

Core four SHA (from core KIT):
- `2027-w01-ru-core.text.md` 71,519 B `4fc7d22514922f479907944b9b1c555e7cc1664b372f553e2cd55f0c134ccb4e`
- print `Lucerna-VOL11.pdf` 523,744 B `f26197bddd3365b2829a295c77687dfc12c3ab772828a210b8bc378029b6f0bf`
- web `Lucerna-VOL11-web.pdf` 564,865 B `33f85d54e39dcc9b4401203f67a16060cdf5b7eedbf62e5acdc3c34af43c6fc6`
- `ABSTRACT.txt` 591 B `0eae913327cd05e858044970aabf76bc4ca10c25483d3c6ce28479def400377b`

Note: the edition dir still carries byte copies of the core PDFs
(`Lucerna-VOL11.pdf`, `Lucerna-VOL11-web.pdf`) and core text files from the
fan-out copy step; the ru-de deliverables are the `-ru-de` files below.

## German conventions

- Footer: `Lucerna　RUSSISCHE WOCHENZEITUNG VOL.11　TEXT AUF RUSSISCH　ERKLÄRUNGEN AUF DEUTSCH`;
  page line `Seite {n} von 8`. Masthead badge `TEXT AUF RUSSISCH　ERKLÄRUNGEN AUF DEUTSCH`
  (visible on all 8 pages).
- Band titles bilingual: ЖИЗНЬ LEBEN, КУЛЬТУРА KULTUR, СПОРТ SPORT,
  МОЛОДЁЖЬ JUGEND, БОЛЬШОЙ РАЗБОР VERTIEFUNG, ЯЗЫК SPRACHE,
  ТЕСТ И ОТВЕТЫ TEST UND ANTWORTEN.
- Print output `Lucerna-VOL11-ru-de.pdf`, web `Lucerna-VOL11-ru-de.web.pdf`.
- ABSTRACT.txt: single German line, 443 B, no ASCII double quotes.

## Build / reproduce

Translation by scratch map (gen_map.py -> map.json -> apply_map.py, two-phase:
verify every entry on in-memory copies, abort writing nothing on mismatch),
in `hidden_files/w01/scratch-fanout-ru-de/`.

    # SVG rebuild + TOTAL check, never in the edition dir:
    tools/venv/bin/python tools/run_build.py --build production/2027-w01/2027-w01-ru-de \
        --out <scratch>/resume-build --steps run
    tools/venv/bin/python ru_textmd.py . 2027-w01-ru-de.text.md "VOL.11 · Russian text · German explanations"
    # render only under atomic lock tools/render.lock.d (owner.txt self-verified,
    # MemAvailable >= 500 MB foreground 5 s poll, release own lock only):
    # run_build.py --steps render (cards + raw print, jpeg_passthrough +
    # font_dedup inside) -> tools/webpdf.py svg -> tools/flate_to_jpeg.py -q 80

Resume render 2026-12-28T23:06:20Z: lock claimed MemAvailable=5,087,356 kB,
chain rc 0, own lock released 23:07:15Z. Cards 8 × 1950×2700 PNG.

## Gates (final SVG / final PDFs, resume pass)

- run_build scratch rebuild rc 0, TOTAL 150, ALL DONE, no FLOW OVERFLOW /
  HEAD TOO WIDE; rebuilt 8 SVG byte-identical to shipped edition SVG.
- check_core.py: GOLDEN 8, golden BAD 0, gloss fails 0, orphan line-starts [],
  same-baseline collisions 0, P8 svg text chars 8903.
- occlusion_audit.py svg: selftest OK, 0 flags.
- boxtitle_check.py: 75 titles, 800 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep.py: 34 boxes, 171 candidates, 0 SPILL, 171 OBSERVE.
- p8.py compare: core 150 noted, edition 150 noted, CLEAN missing=[]
  extra_count=0 uncertain=[] keydiff=[] (150/150). P8 answer 150 origin
  y=1651.93 pt on 2025 pt page; P8 minimum font 9.75 pt.
- freeze.py baseline (core): 8/8 SVG byte-identical, shipped core SVGs unchanged.
- freeze.py diff: added CJK only U+3000 ×63; added Latin strings 445 (German layer).
- .text.md: 150 exercises, TO-FILL 6 (verbatim vs core, diff clean).
- PDFs: print and web both 8 pages, 1462.5×2025 pts. pdftotext print vs web
  byte-identical, 62,093 B each (cmp clean). Footer `Seite N von 8` ×8,
  TO-FILL ×6, no «Пояснение» residue.
- Fonts: print 53 subsets, web 58 subsets (pdffonts).
- Web compression flate q80: render diff at 72 dpi mean-abs max 0.000481
  (<= 0.0005), text layer byte-identical.
- Cards: 8 PNGs viewed (contact sheet), badge visible, no overflow/overlap/
  footer intrusion seen.

## Final files (four SHA)

- `2027-w01-ru-de.text.md` 67,204 B `2dba9a3be9b0ba79b0ff65e078c233af2c1d9b6c22d90f1651cda8c135866067`
- `Lucerna-VOL11-ru-de.pdf` 571,462 B `a0e02a030cf0a70014fd13ad657e135546863aee54547a2d81f35fa98e2192d8`
- `Lucerna-VOL11-ru-de.web.pdf` 597,143 B `e7493747df5b5a8c328d0e0685cff2d9f7cc2b1cbb6ea38534e7079d0d12f7bf`
- `ABSTRACT.txt` 443 B `ef055bd9bd3ae63ec00347948b3899c2db079d1315fe72d93e8515262ee80e1a`

## TO-FILL: 6, carried verbatim from core

1. P2 official Moscow transport schedule night 6–7 Jan — check before print.
2. P3 four films' box office 1–10 Jan — fill after 10 Jan.
3. P4 scores of matches 4–10 Jan (article) — fill after matches.
4. P4 table: weather/ice 9–10 Jan.
5. P4 table: scores of matches 4–10 Jan.
6. P4 note: scores of matches 4–10 Jan — fill after matches.

No answer depends on a TO-FILL item (checked: Q36/Q94 test verb form / the
word результат only; no key uses scores, box office, weather or transport).

## Proofread record

Builder self-check only (proofread-round1.md): full German explanation layer
read against Russian core, 150 notes/keys checked, weekdays verified, all 8
final cards viewed. Zero findings left. NOT FINAL; independent proofread
required before publish.
