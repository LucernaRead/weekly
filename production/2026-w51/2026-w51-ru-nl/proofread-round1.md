# Proofread round 1 — 2026-w51-ru-nl (self, 2026-12-07)

Scope: full read of `2026-w51-ru-nl.text.md` (878 lines, 150 exercises)
+ visual check of all 8 rendered cards (`cards/*.png`, 1950×2700).

## Verdict: FINAL — 0 issues.

## §1. Text read (all 8 pages, ex. 1–150 + answers)

- All 150 exercises present (A2 41 / B1 84 / B2 25; by page
  10/18/18/18/18/18/12/38), keys and notes match the translation map;
  ex. 71 key `трилогия` unchanged (`71. трилогия — трилогия = drie
  films`).
- No untranslated Russian explanation string remains: no `Пояснение`,
  no Russian `Вставьте`/`Выберите`/`Сопоставьте`/`Составьте`/
  `Перепишите`/`Перефразируйте`/`Сочинение` type or instr strings; the
  only `Страница` hits are the intended `(Страница N)` page tags in
  the 8 P7 quotes.
- No Spanish remnants: no `palabras`/`explicaciones`/`español`/
  `página`/`ejercicio`/`completar`/`opción` anywhere in the text
  export.
- Dutch notes consistent with the W50 pair precedent: verb-pair notes
  use `→` (`идти → идёт`), word-gloss notes use `=` (`каток =
  ijsbaan`), grammar notes translated (`Onderwerp + werkwoord +
  plaats`), dates in Dutch (`17 december`), proper names
  kept Russian (`Челябинск`, `Григоровича`, `Мацуев`, `Вильнёва`,
  `«Мельница»`); match-set labels translated with the dash dropped.
- P7 language-column paras kept Russian; only bridges, ex notes,
  clinic 3rd strings, word etymology, disclosure and quote notes
  translated. Clinic: wrong sentence + correction kept Russian, note
  translated (`Data staan in de genitief: «17 декабря».`).
- F-MAIL: two editor's examples + Dutch disclosure carried over
  (`Er zijn geen echte brieven binnengekomen: hier zijn voorbeelden
  van de redactie. De belofte geldt voor VOL.9.`); no reader letter
  invented.
- TO-FILL: 10 occurrences (9 lines in the text export, 10 in the
  SVGs — one table-cell TO-FILL shares a line; same counts as core
  and ru-es) carried over verbatim, boxed, unfilled — Grand Prix
  Final results; First Channel Cup results/scores; KHL derby result;
  «Ёлки 13» box office; Moscow weather 14–20 Dec; «Щелкунчик» Navka
  show reviews/box office. Nothing invented. P2 weather TO-FILL
  verbatim: `[TO-FILL: прогноз погоды в Москве на 14–20 декабря —
  проверить перед печатью.]`.
- Model essay (H, ex. 150) byte-identical to core (H section of the
  text export compares identical; 86 words).
- Weekday re-check (`date -d`, Europe/Amsterdam): 14 Dec 2026 Monday,
  15 Dec Tuesday, 17 Dec Thursday, 20 Dec Sunday, 30 Dec Wednesday,
  11 Jan 2027 Monday, 18 Dec Friday, 19 Dec Saturday — all match the
  paper (ПОНЕДЕЛЬНИК 14th, ЧЕТВЕРГ 17th, ВОСКРЕСЕНЬЕ 20th, среда 30th,
  понедельник 11 Jan, calendar strip пн–вс 14–20 with 19–20 weekend).
- Answer-key spot checks against the text: 1. 18 women ✓; 3. 17–20
  Dec ✓; 5. from 5 000 roubles ✓; 15. 11 days (31 Dec–10 Jan) ✓;
  83. 2 weekend days ✓; 84. 5 working days ✓; 85. ijsbaan en ski's
  (34%) ✓; 86. 27% ✓; 122. 34 locaties ✓; 126. 44,66 s ✓;
  127. Washington–Calgary 10:3 ✓. p8.py compare vs core: CLEAN.

## §2. Visual check (all 8 cards)

- P1: masthead + top strip + kicker line clean; headline 42 chars;
  `ГЛАВНАЯ ТЕМА HOOFDTHEMA` + Dutch edition line; `СЕЙЧАС ВЫ NU JIJ`
  exercises 1–6; `НЕДЕЛЯ В ЦИФРАХ IN CIJFERS` box fits;
  `О ЧЁМ ПИШУТ IN DE MEDIA` sidebar; `В ЭТОМ НОМЕРЕ INHOUD`
  contents; `СЛОВО НЕДЕЛИ HET WOORD` with Dutch gloss; weather
  TO-FILL boxed; Red Square photo + caption + credit clean;
  `БЛИЦ-ВИКТОРИНА SNELQUIZ` with Dutch note; footer
  `Pagina 1 van 8`.
- P2: band `ЖИЗНЬ HET LEVEN`; feature article; gloss boxes with
  `Uitleg —` prefix clean; `РОЖДЕСТВО: ДАТЫ` sidebar; `А ВЫ? EN JIJ?`
  box; rink photo + credit clean; words list with Dutch examples all
  on one line (`gratis ansichtkaart op het Manegeplein` fits);
  exercises 11–28, sections A–D, Dutch instructions.
- P3: band `КУЛЬТУРА CULTUUR`; Nutcracker article with Navka-show
  TO-FILL inline; gloss boxes clean; `ГЛАВНОЕ — КОРОТКО` /
  `КАК ПРОВЕСТИ ВЕЧЕР` boxes clean; exercises 29–46 (`Koppel de
  paren`, `Maak de zin`, `Maak goede zinnen van de woorden`).
- P4: band `СПОРТ SPORT`; Kornev/Ovechkin articles; First Channel
  Cup table with `[TO-FILL: счёт]` ×3 + `Итоги турнира [TO-FILL]`;
  KHL table clean; closing para carries 2 TO-FILLs; sidebars
  `КОРНЕВ: ТРИ ЗОЛОТА` / `ОВЕЧКИН: ЦИФРЫ`; exercises 47–64.
- P5: band `МОЛОДЁЖЬ JONGEREN`; cinema article with «Ёлки 13»
  TO-FILL inline; gloss boxes clean; `«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО`
  box (see §4 obs. 1); `КИНО 17 ДЕКАБРЯ` / `ИГРЫ И «АЛИСА»` boxes;
  exercises 65–82 all present; ex. 82 body last ink baseline
  y=2557.22, lowest dark ink row 2561 in the ex column area, footer
  hline 2596 — ~33px clear (the flow cursor 2594 is para-gap
  bookkeeping, not ink).
- P6: band `БОЛЬШОЙ РАЗБОР UITGEBREID`; palladium article with the
  CORRECTED date sentence (see §6); genomes article; gloss box Dutch;
  `НЕДЕЛЯ 14.12–20.12` sidebar; `ЗА И ПРОТИВ VOOR/TEGEN` box fits;
  calendar strip 14–20 (пн–вс, 19–20 weekend yellow); chart
  34/27/21/18% with bilingual practice-data disclaimer; exercises
  83–100 (`Kijk naar de kalender en het diagram en antwoord.`,
  `Voeg de twee zinnen samen tot één zin.`, `Herschrijf`).
- P7: band `ЯЗЫК TAAL`; A2/B1/B2 columns + Dutch bridges clean;
  clinic box `ОШИБКИ FOUTEN` with Dutch notes clean; `СЛОВО HET
  WOORD` box; Pushkin portrait + caption + credit clean (see §4
  obs. 3); letters box `ПИСЬМА ЧИТАТЕЛЕЙ` + Dutch disclosure clean;
  8 quotes `ФРАЗЫ НЕДЕЛИ (letterlijk uit de artikelen van dit
  nummer)` with Dutch translations + `(Страница N)` tags, clear of
  the preview box (max baseline 2372.67); next-week band
  `СЛЕДУЮЩАЯ НЕДЕЛЯ (VOL.9) VOLGENDE WEEK (VOL.9)` clean.
- P8: test sections A–H (113–150) + model essay (86 words) clean;
  ANSWERS title `ОТВЕТЫ — ANTWOORDEN — PER PAGINA; ZOEK HET
  OPGAVENUMMER` does not overlap the right note (`Bij elk antwoord
  een korte toelichting　✓ = opstel`); all 150 keys present in the
  answers section (p8 extract 150/150, compare CLEAN); LAST KEY
  BASELINE y=2546.33 (`tijd`, col 3), footer hline 2596 — 49.67px
  clear, inside the 2560 guide; Morozko skipped by design (no room,
  same as core).

## §3. Gates (all green, 2026-12-07)

- run.py TOTAL 150 (A2 41 / B1 84 / B2 25), 0 FLOW OVERFLOW.
- freeze baseline 8/8 byte-identical; freeze diff adjudicated PASS
  (bad_removed=0, bad_added=0, a4_only=0); added CJK only U+3000 (51).
- p8 extract 150/150; compare CLEAN (with `--total 150`).
- occlusion audit 0 flags; check_core rc=0 (GOLDEN 8/8, gloss fails
  0, orphan line-starts [], same-baseline collisions 0).
- gates.py 17/17 PASS (footer VOL.8, TO-FILL == 10, top-strip gap
  74.0px, chart labels, gloss 21, P7 quotes 8, images+credits 3/3,
  headline 42 chars).
- pdftotext print vs web byte-identical (111,494 B each).
- dump_cjk.py: only U+3000 separators. spill_sweep: 0 SPILL.
- P8 min font 9.75pt (both PDFs; matches core).

## §4. Observations (inherited core geometry — NOT defects, NOT fixed)

1. P5 box title `«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО` ink ends x=1902.3,
   +40.3px past its cream box edge (1862) and +17px past the right
   text margin (1885). Byte-identical in the FINAL core (same x/y/
   size); `boxtitle_check.py` flags it identically on core and
   edition. W50 precedent: inherited boxtitle overflow = observe, do
   not fix in the fan-out (fixing would change frozen Russian target
   geometry). Occlusion audit: 0 flags.
2. P1 `[BODY]` `2026 ` +16.7px (top-strip date line vs the tool's
   1862 frame) — identical in the core; same handling as (1).
3. P7 Pushkin portrait band-crop cuts the top of the head — identical
   in the core (image + caption copied byte-identical).
4. P8-keys flow cursor (2346) is NOT the last baseline: the real last
   key baseline is 2546.33 (core: 2546.33, same pattern). Measured
   from the rendered card, per the task rule. P5-ex cursor 2594
   likewise is para-gap bookkeeping, not ink (§2 P5).
5. Gloss headword `масс-спектрометрия` wraps as `масс /
   спектрометрия` — identical in the core (hyphen-split word);
   `gates.py` compares hyphen-insensitively.

## §5. Junction spacing (Cyrillic↔Latin, measured on the rendered cards)

- 124 adjacent cross-script run pairs checked (complete adjacent-pair
  set under the SVG enumeration; the ru-es 460 count used a different
  enumeration). 0 real defects.
- SVG ink-box probe: 2 tight hits, both inherited core geometry with
  clear visible gaps on the card — P3 `XVIII века` (−0.4px, PIL
  integer-bbox rounding artifact; crop viewed, gap visible) and P3
  `— XXVI зимний` (0.0px, same artifact; crop viewed, gap visible).
  Both junctions byte-identical in the core.
- PNG pixel-gap probe (corrected split at the next run's element x):
  13 zero-gap hits, all explained artifacts, all viewed — 12 are band
  titles/subtitles on dark green (`ЖИЗНЬ　HET LEVEN`, `КУЛЬТУРА　CULTUUR`,
  `СПОРТ　SPORT`, `МОЛОДЁЖЬ　JONGEREN`, `БОЛЬШОЙ РАЗБОР　UITGEBREID`,
  `ЯЗЫК　TAAL`, `ТЕСТ И ОТВЕТЫ　TOETS EN ANTWOORDEN`, `УРОВЕНЬ　A2/B1/B2`):
  the probe's light-background threshold sees the dark band as ink;
  crops viewed, clear visible gaps. 1 is the dark B2 badge after
  `ОТВЕЧАЙТЕ` on P8: same artifact, crop viewed, clear gap.
- No glyph-touching junction found.

## §6. Known core error — ALREADY FIXED in the source core before copying

- The task brief said the ru core's P6 palladium paragraph
  (content56.py:130) wrongly said the paper came out on 2 December
  2026 in Nature Communications, with a core fix "in flight", and
  instructed building on the core as it stands.
- Observation: the fix had ALREADY landed in the working-tree core
  before the copy. The current core line 130 reads:
  "О работе сообщили 2 декабря: она вышла в журнале Nature
  Communications 11 сентября." — announced 2 Dec (Skoltech press
  announcement), published 11 Sept 2026 (DOI
  10.1038/s41467-026-77431-1). Correct.
- The edition line 130 is byte-identical to the current core; the
  rendered P6 card shows the corrected sentence. This edition does
  NOT contain the known error; no cascade patch is needed for it.
  (The ru-es sibling still carries the old wrong text. The core's own
  `proofread-round3.md:113` still cites the old wrong date in its
  notes, but the source itself is fixed.)
- Verdict below is therefore FINAL on everything, with no known-error
  item remaining.

**Verdict: FINAL — 0 issues.**
