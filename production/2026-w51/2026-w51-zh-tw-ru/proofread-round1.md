# Proofread round 1 — W51 zh-tw-ru (VOL.8)

Self-proofread on the rendered product (build 4: print PDF
`Lucerna-VOL8-zh-tw-ru.pdf`, web PDF, all 8 cards). 2026-12-07, fan-out
builder `fanout-zh-tw-ru-dec07`.

## 1. Method

- **Keys vs stems (all 150):** the edition's exercise registry was
  compared tuple-by-tuple against the FINAL core's registry
  (n, page, level, type, key) — **identical for all 150** (keys identical:
  True). Stems and options were compared literal-by-literal from the
  build sources — **0 mismatches** (no KEY, STEM, or OPTS difference).
  MCQ keys are A/B/C only; fill-in keys fit their stems; match-set keys
  are a/b/c/d per set. The core is FINAL (proofread-until-zero, fix
  build 5: ex. 114 B→A, ex. 134 一→20 fixed and verified in both PDFs),
  and this edition inherits its keys byte-identically.
- **Notes vs keys (all 150 Russian notes):** every number/date in each
  Russian note was checked against the core's Chinese note for the same
  exercise, with format normalisation (24-hour clock, 萬 → thousands,
  month names vs numbers, thousands separators). 15 apparent mismatches
  after normalisation — **all benign format artifacts, 0 factual
  discrepancies**: "22:00" for 晚上10點 (×7), "06:30" for 早上六點半
  (×2), "02:00" for 凌晨2時, 2.8萬人 → 28 000 (×2), 6萬人 → 60 000,
  10萬袋 → 100 000, "февраля" for 2月, "ноября" for 11月. No number,
  date, or fact differs.
- **Target-content byte identity:** all 685 pure-CJK string literals in
  this edition's sources occur in the core's sources (edition-only set
  EMPTY); freeze diff --strict-cjk vs core: 0 added CJK characters on
  all 8 pages. Captions verified identical to the core in all 5 content
  files.
- **Facts spot-checked on the cards:** Geminids Dec 14 22:00 / 150 per
  hour / moon sets 21:33; Dune Dec 15 / Avengers Dec 16 / US Dec 18;
  Monet Dec 12–2027-04-13 / 57 works / 53 artists / 400 / 500; Andy Lau
  20 shows from Dec 18; MIRROR 14 shows Dec 11–26; Taichung carnival
  Dec 14–Jan 3 / 17 m tree; marathon Dec 20 06:30 / 9,000 + 19,000 ≈
  28,000; Braves 4–0; lucky bag 249 / 100,000 / draw Feb 19 2027;
  cold-front definition Taipei ≤14°C / 30-yr average Dec 8; LINE
  deadline Dec 31 23:59; 健康幣 1,000 coins. All match the core.
- **Gates run on the final build:** run.py TOTAL 150 zero warnings;
  checks.py PASS; freeze baseline 8/8; freeze diff added CJK 0;
  p8 extract 150/150, compare CLEAN; occlusion 0 flags; boxtitle
  0 DEFECT / 0 OBSERVE; spill 0 SPILL; font minima [12.0, 11.62, 11.62,
  11.62, 11.62, 12.75, 11.62, 9.75] pt (exactly the core's); print/web
  text byte-identical (116,897 bytes each).
- **Visual check:** all 8 cards opened and looked at (see §3).

## 2. Defects found and fixed

All defects were layout defects found by the gates / spill sweep on
builds 1–3, fixed in rounds 2–4, re-verified on build 4. No content
defect (wrong key, wrong fact, wrong translation) was found at any
stage.

1. **P3-main FLOW OVERFLOW (build 1, ended 2946 vs bottom 2560).**
   Russian glosses wrapped to more lines than the core's Chinese
   (g1 6, g2 9, g3 6, g4 7 lines vs core 5/5/4/4). Round 2 shortened
   them toward core counts — but the overflow persisted identically:
   the savings only moved the column breaks (the match_set still
   started at y=2219). Round 3 shortened the glosses further to
   4/4/5/4 lines, counting the 12-char 「Примечания｜」 prefix that the
   round-2 measurement had omitted. P3-main now ends 2357 — exactly
   the core's end; the match_set lands as in the core. Verified on
   the card: match_set 43–46 fits at the bottom of column 2.
2. **P4-main FLOW OVERFLOW (build 1, ended 1280 vs bottom 1020).**
   Same cause (glosses + byline). Round 2 shortened the 3 P4 glosses
   to core counts and the byline to 1 line
   ("Редакция　Источник: анонс марафона, 2026."). P4-main now ends
   889. Verified on the card: chart caption line does not overlap
   the 「本週賽程」 box title; 「馬拉松詞卡」 in place.
3. **P8-keys FLOW OVERFLOW (build 1, ended 2589 vs bottom 2560).**
   38 of the 150 key lines wrapped to 2 lines in Russian. Round 2
   shortened 29 key notes to 1 line each. P8-keys now ends 2372.
   Verified on the card: all 150 keys printed, last key (150) well
   above the footer.
4. **4 HEAD TOO WIDE (build 1).** P6-ex 「看圖答題　Читаем шкалу
   времени」 / 「深讀測驗　Тест на глубокое чтение」, P7-a2
   「A2　流星雨的話　Слова о метеорах」, P7-b1 「B1　漲價與福袋的話　Слова
   о ценах」 — all 438–442px at 25 pt vs 422.5px limit. Round 2 replaced
   them with measured-fitting Russian (По шкале времени / Тест по
   чтению / Метеоры / Цены). Zero HEAD TOO WIDE since build 2.
5. **P7-b1 column overflow (build 1, ended 1644 vs bottom 1560).**
   B1 intro (5 lines) + definition para (9 lines) too long. Round 2
   shortened both (intro 5→4, definition 9→7 lines). B1 now ends 1543.
6. **3 SPILL (build 3 spill sweep).** P2 「你呢？」 grey para, 3 lines,
   last line 14.8px below its 250px box; P5 福袋小檔 grey para, 4 lines,
   last line 11.5px below its 470px box (flagged twice: BELOW one box,
   ABOVE the next). Round 4 shortened both to 2 lines. Spill now
   0 SPILL, 168 OBSERVE (same non-spill classes as the core's 152).

## 3. Visual check (all 8 cards)

- **P1:** masthead + badge (繁體中文正文　Объяснения на русском);
  lead story + 2 gloss boxes; rail (流星雨小表 Метеоры, 本週大事 На
  этой неделе, 本週一詞 Слово недели); quiz (快速測驗 Быстрый тест,
  標題填空 Слова заголовков); footer "Страница 1 из 8". Clean.
- **P2:** band 生活 Жизнь; weather box 本週天氣 Погода（待補） with
  the core's English TO-FILL text, no invented temperatures; 你呢？
  grey para 2 lines inside its box; 事實框 Факты недели; exercises
  with Заполнить / Соотнести / Посчитай. Clean.
- **P3:** match_set 43–46 fits; 4 glosses in-box; Monet image +
  caption; rail (雙片小檔 Фильмы, 你呢？ А ты?, 莫內展小檔 Моне,
  演唱會小檔 Концерты). Clean.
- **P4:** chart title in Russian; chart caption lines (Chinese +
  Russian) clear of the 本週賽程 box; 詞卡 in place; byline 1 line;
  rail (馬拉松小檔 Марафон, 本週賽程 Игры, 你呢？ А ты?). Clean.
- **P5:** 福袋小檔 grey para 2 lines inside its box; ex. 71 present
  (stem + key 周杰倫 in registry); match 79–82; harbour photo. Clean.
- **P6:** timeline chart title + caption in Russian, no overlap with
  數字一覽 box; heads По шкале времени / Тест по чтению fit. Clean.
- **P7:** three columns (Метеоры / Цены / Слова о забеге), all heads
  fit; B1 column ends 1543; A2 image clear of the quotes hline; error
  clinic (3 items, Russian notes); sentence frame; readers' corner =
  editor's example letter (labelled 編輯範例) + disclosure in Russian;
  8 quotes with Russian glosses + page refs (с. N); VOL.9 preview.
  Clean.
- **P8:** sections A–F with Russian heads; writing strip + 140-char
  model answer; keys header (Ответы — по страницам, с примечанием к
  каждому пункту; Все объяснения на русском; ✓ = образец письменного
  задания); all 150 keys with Russian notes, page separators
  — Страница N —; notes photo + caption. Clean.

## 4. TO-FILL and F-MAIL carried over

- P2 weather box: carried over exactly as in the core (title
  「本週天氣　Погода（待補）」 + English paragraph with TO-FILL). No
  temperatures invented.
- Readers' corner: editor's example letter + deferral disclosure carried
  over exactly; the Russian grey note states it is the editor's example,
  not a real letter, and the promise rolls to VOL.9. No reader letter
  invented.

## 5. Observations (not defects)

- P7-b2 ends 1553/1560 (7px spare) and P7-b1 1543/1560 — tight but
  passing, as in the core (whose B2 column is similarly full).
- P2/P5/P6 glosses run longer than the core's (5→10 and 5→10 lines in
  two cases) but their flows end with margin (P2-main 1763, P5-main
  2259, P6-main 431) — left unshortened deliberately.
- P3 gloss g1 drops the "two days earlier than the US" clause (the P1
  article and P1 gloss carry it); g2 drops the Water-Lilies mention
  (the P3 article carries it); g3 drops AsiaWorld-Expo; g4 drops the
  carnival theme name. All facts remain in the issue's articles and
  exercises; the shortenings were required for the fit (see §2.1).
- P1 Dune gloss keeps the full text (wider box, 3 lines, fits).

## 6. Verdict

**0 defects remaining.** TOTAL 150, all gates green, all 8 cards
visually clean, target content byte-identical to the FINAL core,
TO-FILL and F-MAIL carried over exactly. Ready for the coordinator's
insert/publish step. No commit/push done by this build.
