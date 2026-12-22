# WEEKLY-KIT — 2026-w53 ru-fr (VOL.10)

Status: builder self-check only. NOT FINAL — independent proofread still required.
Not published: no insert, commit, push, or index.json change by this builder.

## Spec

- Target Russian (ru) × reader French (fr). Week 2026-12-28–2027-01-03, 8 pages, 150 exercises.
- Lead: «Одиннадцать раз полночь: от Камчатки до Калининграда».
- Excerpt (copied verbatim from donor ru-en frontmatter): В четверг, 31 декабря, Новый год придёт одиннадцать раз. Сначала полночь наступит на Камчатке. Последним Новый год встретит Калининград.
- exercises = 150. By page 10/18/18/18/18/18/12/38; A2 41 / B1 84 / B2 25.
- By type: Compléter 54, Choix 55, Appariement 20, Phrases 12, Transformer 4, Reformuler 4, Rédaction 1.
- Russian core layer frozen verbatim; explanation layer written natively in French
  (not translated through English). Matching/cloze stems stay Russian, dates in stems
  not translated; answer notes in French per W52 ru-fr precedent.
- Source-qualifier half-sentences retained (e.g. print source line
  «По российским СМИ, декабрь 2026 г.», «environ 5,2 millions»,
  P6 «Chiffres fédéraux fixés par la loi ; les retraites ne changent pas en janvier.»,
  note 146 «jusqu'au 10 janvier inclus»).

## Core (read-only, FINAL)

Core `../core-ru/`, proofread-round4-independent.md begins FINAL, zero findings.
Core four SHA recomputed at start, matched core KIT exactly:

- `2026-w53-ru-core.text.md` 74,218 B `9247978c0c68d25428da34af2b84ae7e1ce24beaa8c0e7c91e1b96da5296eaa8`
- print `Lucerna-VOL10.pdf` 524,991 B `27be76c6e078778c0d7684f8e9e24b8c411d83faaf50d491a6fafb7b05c2b04c`
- web `Lucerna-VOL10-web.pdf` 566,176 B `39fe1c4fb30581a121facf6b2aaf6e40aa38cb520f03ea34c65b5aa78914b79b`
- `ABSTRACT.txt` 658 B `49f7d5dda06a5423124f6a3bdc44353f5ba2094ce68059d7b0417e08759a92a3`

Contents, sources and images: see core KIT. Images reused from core only
(redsquare_snow.jpg, rink_bolotnaya.jpg CC0; morozko.jpg Ivan Bilibine 1932 public
domain; moth SVG); edition assets verified identical to core assets.
Weekdays verified with `date -d` (Europe/Moscow): 2026-12-28 Mon, 12-31 Thu,
2027-01-01 Fri, 01-03 Sun, 01-04 Mon, 01-07 Thu, 01-09 Sat, 01-10 Sun,
01-11 Mon, 01-14 Thu.

## French conventions

- Footer: `Lucerna　HEBDOMADAIRE RUSSE VOL.10　TEXTE EN RUSSE　EXPLICATIONS EN FRANÇAIS`;
  page line `Page {n} sur {total}`. Masthead badge `TEXTES EN RUSSE　EXPLICATIONS EN FRANÇAIS`.
- Gloss prefix `Note — `. Bylines e.g. `Rédaction de Lucerna　Niveau : A2`,
  P4 `Rédaction sportive de Lucerna　Niveau : B1`.
- Instructions: Complétez / Associez les dates/paires / Associez dates et villes /
  Formez la phrase / Transformez / Reformulez / Rédigez.
- Band titles bilingual per W52: ЖИЗНЬ VIE, КУЛЬТУРА CULTURE, СПОРТ SPORT,
  МОЛОДЁЖЬ JEUNESSE, БОЛЬШОЙ РАЗБОР EN PROFONDEUR, ЯЗЫК LANGUE,
  ТЕСТ И ОТВЕТЫ TEST ET CORRIGÉ.
- `_D5_READER = "latin"` in svglib.py; `NOTE_RIGHT = RIGHT - 10` ported in bslib4.py;
  print output `Lucerna-VOL10-ru-fr.pdf`.
- French transliteration only inside French notes/captions (Vologda, Iaroslavl,
  Kamtchatka, Kaliningrad, Novossibirsk, Tchebourachka, Macha, Bilibine).
- ABSTRACT.txt: single French line, framed «150 exercices à partir des thèmes de cette semaine».

## Build / reproduce

Translation by scratch map (gen_map.py -> map.json -> apply_map.py, two-phase:
verify every entry on in-memory copies, abort writing nothing on mismatch).
Final map: 255 entries, 321 replacements.

    /home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
    /home/hatch/workspace/weekly-git/tools/venv/bin/python ru_textmd.py . 2026-w53-ru-fr.text.md "VOL.10 · Russian text · French explanations"
    # render only under atomic lock /home/hatch/workspace/weekly-git/tools/render.lock.d
    # (owner.txt self-verified, memory >= 500 MB, release own lock only):
    # render.py -> cards + raw print; tools/jpeg_passthrough.py; tools/font_dedup.py
    # tools/webpdf.py svg; tools/flate_to_jpeg.py --quality 80

Final render: lock claimed 2026-12-22T15:22:03Z avail=1752MB, released
2026-12-22T15:24:45Z (own lock only). Cards 8 × 1950×2700 PNG.

## Gates (final SVG / final PDFs)

- run.py rc 0, TOTAL 150, ALL DONE, no FLOW OVERFLOW / HEAD TOO WIDE. Model text 89 words.
- check_core.py: golden 8, BAD 0, gloss fails 0, orphan line-starts [];
  one same-baseline collision p1 y=1712 'полночь' vs '»' (same as core/ru-en; card viewed, clean).
- occlusion_audit.py svg: selftest OK, 0 flags.
- boxtitle_check.py: 81 titles, 840 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep.py: 37 boxes, 189 candidates, 0 SPILL, 189 OBSERVE.
- p8.py compare: core 150 noted, edition 150 noted, CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[] (150/150).
- freeze.py baseline: 8/8 SVG byte-identical, shipped core SVGs unchanged.
- freeze.py diff: added CJK only U+3000 ×47; added Latin strings 446 (French layer);
  removed strings adjudicated as Russian explanation layer + rewrapped core lines.
- Seam scan (bidirectional Cyrillic<->Latin character geometry over SVG text runs):
  116 boundaries, 0 flags under 2 px, minimum ink gap 3.15 px
  (P8 y=1878.7 'финиш' -> 'c'); enlarged rendered crops viewed (scratch qc/).
- .text.md: 150 exercises, 310 blocks, 96 headings (same as core), TOC Стр. 2–8 complete,
  8 golden phrases with (Page 1)–(Page 7) sources, 130 single stems + 5 matching blocks
  covering 20 = 150, 150 numbered answers, TO-FILL 10.
  Internal-semantics grep (standalone serif/sans, hex colours, font names,
  FLOW/OVERFLOW, build-log fragments): 0.
- PDFs: print and web both 8 pages, 1462.5×2025 pts. pdftotext print vs web
  byte-identical, 64,873 B each. Footer `Page N sur 8` ×8,
  `HEBDOMADAIRE RUSSE VOL.10` ×8, TO-FILL ×10, no «Пояснение» residue.
- Fonts: print 53 subsets, web 58 subsets; Cyrillic Noto Serif/Sans,
  Latin Newsreader/Noto Sans, CJK only for U+3000 separators. No subset explosion.
- P8 minimum font 9.75 pt; answer 150 origin y=1640.92 pt on 2025 pt page.
- Render diffs at 72 dpi mean-abs: web raw -> flate q80 max 0.000363 (<=0.0005);
  print raw -> jpeg_passthrough A4 + font_dedup max 0.001359 (A4 downscale route,
  text layer byte-identical).

## Final files

- `2026-w53-ru-fr.text.md` 69,797 B `8364437463ec65859bc10cf2803813a041dc42e7a5374f2bb497710dc8fdafa2`
- `Lucerna-VOL10-ru-fr.pdf` 574,203 B `7d1791851bcf41037cc6752871ca36e0765c79607227e1fa653679412e195e9a`
- `Lucerna-VOL10-ru-fr.web.pdf` 599,900 B `aee423805ac30351f8e52fc34538792e84d6f7bd7ae1ad8ce35579a7e4a68ff5`
- `ABSTRACT.txt` 599 B `1199c2b733777e9ffd546817b09ea17043ca9527c2621ebe8d03102a24c93959`

## TO-FILL: 10, carried verbatim from core

1. P2 Vologda 3 Jan festival place/time.
2. P2 official Moscow transport schedule night 31 Dec–1 Jan.
3. P2 «Ледовая Москва» final ticket prices.
4. P3 four films' box office 1–3 Jan.
5. P3 exact TV programme 31 Dec.
6. P4 how many people ran 1 Jan.
7. P4 table: number of participants 1 Jan.
8. P4 table: scores 30 Dec and 3 Jan.
9. P4 scores of matches 30 Dec and 3 Jan.
10. P5 exact Ded Moroz train stop times this week.

## Proofread record

Builder self-check only (proofread-round1.md): full French explanation layer read
against Russian core, 150 notes/keys checked, weekdays verified, all 8 final cards
viewed full-page, enlarged seam crops viewed. Defects found and fixed during build:
P7 occlusion (clinic/disclosure shortened), three boxtitle overflows shortened
(CHIFFRES / LA PRESSE / CLINIQUE), standalone «sans» reworded to «chômé» for the
.text.md internal grep, P1 badge line removed (moth overlap), French colon-before-
Cyrillic seams reworded. NOT FINAL; independent proofread required before publish.
