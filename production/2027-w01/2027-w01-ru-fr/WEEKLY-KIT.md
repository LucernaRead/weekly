# WEEKLY-KIT — 2027-w01 ru-fr (VOL.11)

Status: builder self-check only. NOT FINAL — independent proofread still required.
Not published: no insert, commit, push, or index.json change by this builder.

## Spec

- Target Russian (ru) × reader French (fr). Week 2027-01-04–01-10, 8 pages, 150 exercises.
- Lead: «Рождество в четверг: тихая неделя каникул».
- Excerpt (verbatim from core P1 lead): 7 января — Рождество. В четверг страна встречает тихий праздник: без курантов в полночь, но с ёлкой, гостями и горячим чаем.
- exercises = 150. By page 10/18/18/18/18/18/12/38; A2 41 / B1 84 / B2 25.
- By type: Compléter 54, Choix 55, Appariement 20, Phrases 12, Transformer 4, Reformuler 4, Rédaction 1.
- Russian core layer frozen verbatim; explanation layer written natively in French
  (not translated through English). Matching/cloze stems stay Russian, dates in stems
  not translated; answer notes in French per W53 ru-fr precedent.
- Source-qualifier half-sentences retained (e.g. P1 print source line
  «По российским СМИ, январь 2027 г.», P6 «Chiffres fédéraux fixés par la loi ; les
  retraites ne changent pas en janvier.», note 146 «jusqu'au 10 janvier inclus»).

## Core (read-only, FINAL)

Core `../core-ru/`, proofread-round2-independent.md begins FINAL, zero findings.
Core four SHA recomputed at start and at end, matched core KIT / dispatch exactly,
core unmodified:

- `2027-w01-ru-core.text.md` 71,519 B `4fc7d22514922f479907944b9b1c555e7cc1664b372f553e2cd55f0c134ccb4e`
- print `Lucerna-VOL11.pdf` 523,744 B `f26197bddd3365b2829a295c77687dfc12c3ab772828a210b8bc378029b6f0bf`
- web `Lucerna-VOL11-web.pdf` 564,865 B `33f85d54e39dcc9b4401203f67a16060cdf5b7eedbf62e5acdc3c34af43c6fc6`
- `ABSTRACT.txt` 591 B `0eae913327cd05e858044970aabf76bc4ca10c25483d3c6ce28479def400377b`

Contents, sources and images: see core KIT; trend file
`hidden_files/w01/trend-ru.md` (already present from core build, reused, not rewritten).
Images reused from core only (redsquare_snow.jpg, rink_bolotnaya.jpg CC0;
morozko.jpg Ivan Bilibine 1932 public domain; moth SVG); edition assets verified
identical to core assets (`diff -rq` clean).
Weekdays verified with `date -d` (Europe/Moscow): 2026-12-31 Thu, 2027-01-04 Mon,
01-05 Tue, 01-06 Wed, 01-07 Thu, 01-08 Fri, 01-09 Sat, 01-10 Sun, 01-11 Mon,
01-14 Thu.

## French conventions

- Footer: `Lucerna　HEBDOMADAIRE RUSSE VOL.11　TEXTE EN RUSSE　EXPLICATIONS EN FRANÇAIS`;
  page line `Page {n} sur {total}`. Masthead badge `TEXTES EN RUSSE　EXPLICATIONS EN FRANÇAIS`.
- Gloss prefix `Note — `. Bylines e.g. `Rédaction de Lucerna　Niveau : A2`,
  P4 `Rédaction sportive de Lucerna　Niveau : B1`.
- Instructions: Complétez / Associez les dates/paires / Associez dates et faits /
  Formez la phrase / Transformez / Reformulez / Rédigez.
- Band titles bilingual per W53: ЖИЗНЬ VIE, КУЛЬТУРА CULTURE, СПОРТ SPORT,
  МОЛОДЁЖЬ JEUNESSE, БОЛЬШОЙ РАЗБОР EN PROFONDEUR, ЯЗЫК LANGUE,
  ТЕСТ И ОТВЕТЫ TEST ET CORRIGÉ.
- `_D5_READER = "latin"` in svglib.py; `NOTE_RIGHT = RIGHT - 10` ported in bslib4.py;
  print output `Lucerna-VOL11-ru-fr.pdf`, web `Lucerna-VOL11-ru-fr.web.pdf`.
- French transliteration only inside French notes/captions (Vologda, Vassilievski,
  Bolotnaïa, Tchebourachka, Koliadki, Sotchivo, Macha, Bilibine, Sotchelnik, Sviatki).
- ru_textmd.py exporter headings localized in the edition copy
  («Diagramme (roubles par mois)», «Corrigé»); text.md re-exported from it.
- ABSTRACT.txt: single French line, framed «150 exercices à partir des thèmes de cette semaine».

## Build / reproduce

Translation by scratch map (gen_map.py -> map.json -> apply_map.py, two-phase:
verify every entry on in-memory copies, abort writing nothing on mismatch).
Final map: 270 entries, 342 replacements.

    /home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
    /home/hatch/workspace/weekly-git/tools/venv/bin/python ru_textmd.py . 2027-w01-ru-fr.text.md "VOL.11 · Russian text · French explanations"
    # render only under atomic lock /home/hatch/workspace/weekly-git/tools/render.lock.d
    # (owner.txt self-verified, memory >= 500 MB, release own lock only):
    # render.py -> cards + raw print; tools/jpeg_passthrough.py; tools/font_dedup.py
    # tools/webpdf.py svg; tools/flate_to_jpeg.py --quality 80

Final render: lock claimed 2026-12-28T13:31:59Z avail=541MB after a dead-owner
lock (fr-de, pid dead, owner file 13:01:23Z) reached the 30-minute stale rule and
was cleared by the waiting pool; during rendering the lock owner file was changed
by another waiter, so this builder's trap correctly did not release a lock it no
longer owned. Cards 8 × 1950×2700 PNG.

## Gates (final SVG / final PDFs)

- run.py rc 0, TOTAL 150, ALL DONE, no FLOW OVERFLOW / HEAD TOO WIDE. Model text 81 words.
- check_core.py: golden 8, all ×2, BAD 0, gloss fails 0, orphan line-starts [],
  same-baseline collisions 0, P8 svg text chars 8948.
- occlusion_audit.py svg: selftest OK, 0 flags (one first-run LINEX on P1
  «après Noël.» fixed by shortening the word-box line; re-run clean).
- boxtitle_check.py: 76 titles, 820 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep.py: 34 boxes, 169 candidates, 0 SPILL, 169 OBSERVE.
- p8.py compare: core 150 noted, edition 150 noted, CLEAN missing=[] extra_count=0
  uncertain=[] keydiff=[] (150/150). P8 last line baseline: answer 150 origin
  y=1630.79 pt on 2025 pt page.
- freeze.py baseline: 8/8 SVG byte-identical, shipped core SVGs unchanged.
- freeze.py diff: added CJK only U+3000 ×47; added Latin strings 431 (French layer);
  removed strings adjudicated as Russian explanation layer + rewrapped core lines.
- Registry keys/pages/levels vs core (dump_reg both): 150/150 identical
  (essay key label translated only).
- Seam scan (bidirectional Cyrillic<->Latin character geometry over SVG text runs):
  119 boundaries, minimum true ink gap 3.15 px (P8 «а» -> «marque»); one
  0.01 px advance-gap is a trailing-space run («et » -> «обещаю», ink gap
  4.98 px), adjudicated clean; enlarged rendered crops viewed (scratch qc/).
- .text.md: 150 exercises, 310 blocks, 96 headings (same as core), TOC Стр. 2–8
  complete, 8 golden phrases with (Page 1)–(Page 7) sources, 150 numbered
  answers, TO-FILL 6. Internal-semantics grep (standalone serif/sans, hex
  colours, font names, FLOW/OVERFLOW): 0.
- PDFs: print and web both 8 pages, 1462.5×2025 pts. pdftotext print vs web
  byte-identical, 61,777 B each; raw print and raw web text also byte-identical
  to final. Footer `Page N sur 8` ×8, `HEBDOMADAIRE RUSSE VOL.11` ×8,
  TO-FILL ×6, no «Пояснение» residue.
- Fonts: print 53 subsets, web 58 subsets; Cyrillic Noto Serif/Sans,
  Latin Newsreader/Noto Sans, CJK only for U+3000 separators. No subset explosion.
- P8 minimum font 9.75 pt.
- Render diffs at 72 dpi mean-abs: web raw -> flate q80 max 0.000357 (<=0.0005);
  print raw -> jpeg_passthrough A4 + font_dedup max 0.003294 (A4 downscale route,
  text layer byte-identical).

## Final files

- `2027-w01-ru-fr.text.md` 66,620 B `5cb57d77629826dc9ee2c53ec225d3894f0ffd9040ec552339061346e716e5dd`
- `Lucerna-VOL11-ru-fr.pdf` 571,123 B `4b374eb7b8414cf5403d9e13d63d6d43aeda5b77d44cacdbb72979da3025979d`
- `Lucerna-VOL11-ru-fr.web.pdf` 596,763 B `68b3da9e9dccef6b87da1dfd3b47e75bf5d7e4e02c085192acbbb626e24879bb`
- `ABSTRACT.txt` 581 B `5081e394d14ad29472bcdd8cd0d805b368c9f4c75c254b0b357087afc8c8a986`

## TO-FILL: 6, carried verbatim from core

1. P2 official Moscow transport schedule night 6–7 Jan — check before print.
2. P3 four films' box office 1–10 Jan — fill after 10 Jan.
3. P4 scores of matches 4–10 Jan (article) — fill after matches.
4. P4 table: weather/ice 9–10 Jan.
5. P4 table: scores of matches 4–10 Jan.
6. P4 note: scores of matches 4–10 Jan — fill after matches.

## Proofread record

Builder self-check only (proofread-round1.md): full French explanation layer read
against Russian core, 150 notes/keys checked, weekdays verified, all 8 final cards
viewed full-page, enlarged seam/clinic crops viewed. Defect found and fixed during
build: P1 word-box French line wrapped across the rule (occlusion LINEX), shortened
to «Ne confondez pas — Святки : après Noël.», sources restored from core, map
reapplied, rebuilt, all gates re-run on final SVG. NOT FINAL; independent
proofread required before publish.
