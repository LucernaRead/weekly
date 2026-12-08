# WEEKLY-KIT — 2026-w51-es-ru (Spanish target, Russian explanations)

VOL.8 · week 14–20 December 2026 · 150 exercises · built 2026-12-08 (build 7).
Fan-out of the W51 Spanish core (`production/2026-w51/core-es`, FINAL).
Russian explanation layer only; Spanish target content byte-identical
to the core except the layout fixes in §5.

## §1 Source
- Core: `production/2026-w51/core-es` (VOL.8, 150 exercises; core gates
  2026-12-07: run.py 0 warnings TOTAL 150, freeze 8/8, p8 extract
  150/150 compare CLEAN, occlusion 0, keycheck 150/150, golden 8/8).
- Style precedent: W50 es-ru (`production/2026-w50/2026-w50-es-ru`) for
  Russian explanation style; W51 es-it scratch
  (`hidden_files/w51/scratch-fanout-es-it-dec08`) for the apply-script /
  export / three-way-check approach.
- Build scratch (translation table, logs, gate JSONs):
  `hidden_files/w51/scratch-fanout-es-ru-dec08/`
  (`translations.py`, `build_map.py`, `map.json`, `apply_map.py`,
  `fix2.py`, `fix3.py`, `fix4.py`, `update_records.py`,
  `export_text_fanout.py`, `three_way_check.py`, `render_driver.sh`,
  `build1–4.log`, `render.log`, `freeze1/`, `freeze-diff.json`,
  `occlusion4.json`, `spill4.log`, `boxtitle4.log`, `registry.json`,
  `edition-svg-build3/4/final.sha256`, `update_records.py`).
- Build-5 fix scratch (F4/F5 notes, F2 checker, F3 record):
  `hidden_files/w51/scratch-fix-es-ru-r2-dec08/`
  (`fix5.py`, `update_records5.py`, `three_way_check-fixed.py`,
  `measure_notes*.log`, `render_driver5.sh`, `build5.log`,
  `dump_reg5.log`, `export5.log`, `render5.log`, `gates5.log`,
  `freeze-diff5.json`, `three_way5.log`, `p8-compare5.log`,
  `measure_p8b5.log`, `slim-print5.log`, `font-dedup5.log`,
  `slim-web5.log`, `edition-svg-build5.sha256`, `build5-sha.txt`).
- Build-6 fix scratch (note 14 square correction, F6):
  `hidden_files/w51/scratch-fix-es-ru-note14-dec08/`
  (`fix6.py`, `measure_note14.py`, `update_records6.py`,
  `dump_reg6.py`, `three_way_check6.py`, `measure_p8b6.py`,
  `render_driver6.sh`, `gates6.sh`, `build6.log`, `dump_reg6.log`,
  `export6.log`, `render6.log`, `gates6.log`, `freeze-diff6.json`,
  `three_way6.log`, `p8-compare6.log`, `p8-compare6.json`,
  `measure_p8b6.log`, `slim-print6.log`, `font-dedup6.log`,
  `slim-web6.log`, `edition-svg-build6.sha256`, `build6-sha.txt`,
  `build6-fat-sha.txt`, `registry.json`, `p8-note14.png`).
- Build-7 fix scratch (Stranger Things anniversary reframe, §5 item 10):
  `hidden_files/w51/scratch-fix-es-ru-stranger-dec08/`
  (`fix7.py`, `measure_fix7.py`, `update_records7.py`,
  `render_driver7.sh`, `gates7.sh`, `dump_reg7.py`,
  `three_way_check7.py`, `measure_p8b7.py`, `build7.log`,
  `dump_reg7.log`, `export7.log`, `render7.log`,
  `render7-driver.log`, `gates7.log`, `freeze-diff7.json`,
  `three_way7.log`, `p8-compare7.log`, `p8-compare7.json`,
  `measure_p8b7.log`, `slim-print7.log`, `font-dedup7.log`,
  `slim-web7.log`, `edition-svg-build7.sha256`, `build7-sha.txt`,
  `build7-fat-sha.txt`, `registry.json`, `p5-build7.png`,
  `p8-build7.png`, `p8-q68q69.png`).
- Tools: `tools/venv/bin/python` only. No git operations in this build;
  no commits/pushes; no Discord.

## §2 Build
1. Copied core-es build sources (content12/34/56/7/8.py, bslib4.py,
   svglib.py, render.py, run.py) + `assets/` into the edition dir.
2. CJK inventory of the unmodified core copy: 255 distinct literals,
   468 occurrences (identical to es-it). Translation table keyed by the
   es-it table's Italian values (`T = {zh: RU[it]}`); map built (259
   entries, 472 replacements) and applied cleanly, with a self-check
   asserting every Italian value is covered exactly once. Result: 259
   applied, 0 remaining CJK in code lines (only svglib.py comments +
   line-341 docstring "for 重阳" remain, not rendered).
3. Fix pass 2 (P7 col3 + P8 notes, see §5), fix pass 3 (P8-keys overflow,
   §5), fix pass 4 (occlusion/boxtitle/spill, §5), fix pass 5 (P8 notes
   45/135 grammar corrections, §5). Final build = build 5.
4. `run.py` build 5: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE.
   By page P1 10 / P2 18 / P3 18 / P4 18 / P5 18 / P6 18 / P7 12 / P8 38;
   by level A2 48 / B1 74 / B2 28; by type Дополнить предложения 47,
   Выбрать ответ 52, Подобрать пары 16, Составить предложения 7,
   Преобразовать предложения 6, Верно или неверно 4, Заполнить пропуски
   13, Перевести 4, Сочинение 1. MODELO words: 99.
   Flow ends (build 5, identical to build 4): P1-quiz 2491/2560, P2-ex 2492/2580,
   P3-ex 2495/2580, P4-ex 2219/2580, P5-ex 2406/2580, P6-ex 2458/2580,
   P7 col3 1963.89 (= core), P8-ex 1054/1252, P8-keys cursor 2550/2560.
5. Render (lock `render.lock.d`; build-5 driver waited 31 attempts / ~2.5 min
   behind two holders — es-it-correction-dec08, then fanout-es-zh-cn-dec08 —
   claimed 10:41:58Z, memory 1595 MB available, released 10:45:16Z):
   `render.py` → print PDF + web PDF (render.py runs `webpdf.py` itself).
   Fat build 5: print 1,779,974 B
   (`b48d37aced6bf2892cfee4760fc9d2cd661e73e327567e00843b796ab75f192b`),
   web 566,201 B
   (`37f27049059fc083a80029ca8a01b5d8c31090e7979f97dbff025010e4d33243`).
6. Slimming: print PDF via `tools/jpeg_passthrough.py` (JPEG
   passthrough + A4×150 q80; 3 images swapped, 1,779,974 → 521,147 B)
   then `tools/font_dedup.py` (merged the 12 per-page Noto CJK SC
   subsets — 4 families — into 4 fonts, 521,147 → 390,048 B);
   web PDF via `tools/flate_to_jpeg.py` (q80 re-encode, 3 images,
   566,201 → 429,527 B). Text layer byte-identical fat vs slim for
   both PDFs, and print vs web byte-identical (57,576 bytes plain,
   120,570 bytes with `-layout`). CORRECTION to the build-4 KIT claim:
   the print PDF does contain CJK subsets after all (the 13 U+3000
   full-width spaces plus the P7 full-width parens
   "（ejemplo, escrito por la redacción）" — 57 glyphs in
   NotoSerifCJKsc-Regular); build 4 simply never ran font_dedup, so its
   521,142 B still carried the 12 subsets. The merged fonts render the
   same glyphs (P7 parens visually verified on the build-5 card).
7. Text export `export_text_fanout.py` (stub-bslib4 recording run, same
   approach as es-it; es content needs `text_w`/`GUT`/`Flow.y` in the
   stub — added) → `2026-w51-es-ru.text.md`, 62,002 bytes (build 4:
   61,981; +21 bytes = the two corrected notes only).
8. Build 6 (fix6, note 14 square correction, §5 item 9): `run.py`
   identical counts to build 5 (TOTAL 150; by page P1 10 / P2 18 /
   P3 18 / P4 18 / P5 18 / P6 18 / P7 12 / P8 38; by level A2 48 /
   B1 74 / B2 28; MODELO words 99; P8-keys ends 2550/2560).
   Render (lock `render.lock.d`; claimed immediately 11:10:47Z,
   memory 1543 MB available, released 11:12:26Z): fat print
   1,780,145 B, fat web 566,359 B. Slimmed as build 5 (JPEG
   passthrough + A4×150 q80, then font_dedup; web flate_to_jpeg
   q80): print 390,184 B, web 429,685 B. Text export 62,011 bytes
   (build 5: 62,002; +9 bytes = the corrected note only).
9. Build 7 (fix7, Stranger Things anniversary reframe, §5 item 10):
   `run.py` identical counts to build 6 (TOTAL 150; by page P1 10 /
   P2 18 / P3 18 / P4 18 / P5 18 / P6 18 / P7 12 / P8 38; by level
   A2 48 / B1 74 / B2 28; MODELO words 99; P8-keys ends 2550/2560;
   0 FLOW OVERFLOW / HEAD TOO WIDE). Flow ends moved only on P5:
   P5-main 1266 → 1302 / 1560 (fact-box row now 2 lines), P5 col3
   1460.75 → 1520.28 (shb +1 line, etvous gloss +1 line; exercises
   hline at 1620, ~100 px clear); P5-ex unchanged 2406/2580;
   P8-keys unchanged 2550/2560. Render (lock `render.lock.d`;
   waited behind cascade-zh-tw-nl-dec08, claimed 11:34:10Z, memory
   ≥500 MB, released 11:35:08Z): fat print 1,780,353 B, fat web
   566,564 B. Slimmed as build 6 (JPEG passthrough + A4×150 q80,
   then font_dedup; web flate_to_jpeg q80): print 390,245 B, web
   429,890 B. Text export 62,118 bytes (build 6: 62,011; +107 bytes
   = the reframed strings only). Registry re-dumped to the build-7
   scratch (dump_reg.py hardcodes its output into the old fan-out
   scratch — the build-7 copy writes to its own scratch dir instead;
   the build-6 registry is untouched).

## §3 Gates (all pass, on the shipped build-7 artifacts)
- run.py: TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE.
- freeze baseline (core): 8/8 byte-identical; core integrity confirmed
  (shipped core SVGs unchanged by the run).
- freeze diff core vs edition: added CJK chars 13, all U+3000
  (UNCHANGED from build 6); added Latin strings 155 — build 6: 137,
  the +18 is ALL on p5 (11 → 29; p1 10, p2 10, p3 5, p4 7, p6 1,
  p7 25, p8 68 all unchanged); p8 strings +1005, unchanged.
  Adjudication (freeze-diff7.json vs freeze-diff6.json, string by
  string): pages 1–4, 6, 7 have zero added/removed-string changes;
  p8 changes by exactly two words (+ADD "среду", −ADD "выходит" —
  the Q69/Q68 note words); p5's new added strings are reflow
  fragments of the 7 reframed strings only (article para, fact-box
  row, shb, etvous + gloss, Q68 stem, Q78 stem) and its new
  removed strings are the old reframe fragments ("llega",
  "pasará", "jueves 31", "Ves", "están", "viernes 25 llega").
  No Spanish target word lost outside the reframe. Registry diff
  build 6 → build 7: exactly two entries differ, both notes only
  (Q68, Q69); no key differs.
- p8 extract: 150/150 noted. p8 compare: CLEAN, missing=[], extra=0,
  keydiff=[137, 138] (the two A2 Перевести items; informational per
  tools/p8.py — translation-item keys are legitimately Russian).
  gates7.sh passes `--total 150` (the gates6.sh omission is fixed;
  no re-run needed this time).
- occlusion_audit.py: 0 flags (selftest OK).
- boxtitle_check.py: 0 DEFECT, 2 OBSERVE (both inherited in class from
  the core, which overflows the same boxes: P2 "Рождественские"
  +175.0 px vs core +112.0; P5 "Цифры" +58.7 px vs core +17.7; both
  overhang into empty column space, no overlap, no clip).
- spill_sweep.py: 0 SPILL (141 OBSERVE; build 6: 136 — the +5 are
  re-split runs of the 2-line fact-box gloss row plus y-shifts of
  the same P5 items, verified by diffing the OBSERVE lists;
  no new box, no real spill).
- style_check.py: rc=0; badges 138, no mismatches; CJK chars in visible
  text: 0; P8 min font 10.12pt.
- pdftotext print vs web: byte-identical (57,690 bytes plain, 120,856
  bytes with `-layout`); fat vs slim also byte-identical for both PDFs.
  (Build 6: 57,585 / 120,574; the +105/+282 is the reframed text.)
- three_way_check.py (CORRECTED checker — see §5 item 6): (a) registry vs core
  147/150 — diffs only 137, 138 (Russian Перевести keys) + 150 (Сочинение
  registry key is an explanation-layer label, translated per W50
  precedent); (b) printed keys from P8 SVG 150/150, registry vs printed
  150/150; Q150 prints as "✓ См. образец в разделе H на этой странице
  (99 слов)"; (c) key-in-article now genuinely checks the Russian type:
  Дополнить предложения 47 items, 32 with alpha first word, 0 missing;
  all types 133 alpha first words, 0 missing.
  Note: the checker's note-strip used `rsplit(" — ", 1)`, which
  mis-parsed the 35 Russian notes that themselves contain " — "
  (es-it notes contain none, so it passed there); fixed to strip the
  known registry note from the end of each entry (exact for both the
  notes with " — " and Q137, whose key itself contains " — ").
- P8 last baseline MEASURED (not flow cursor): PDF span origin
  1904.8 pt = SVG y 2539.7 (SVG-side last baseline also 2539.7);
  footer hline at 2596 → 56.3 px clear gap. (Flow cursor 2550 is past
  the last baseline by design; the last printed baseline is 2539.7,
  inside.) UNCHANGED from builds 5–6 — both corrected notes stay
  1 line (measured with the build's own `wrap()` at 13.5 serif in
  422.5 px: Q68 "выходит" → "вышел", Q69 "четверг" → "среду"),
  and the corrected entries were verified on the rendered P8 card
  (p8-q68q69.png in the build-7 scratch).
- pdf_edge_scan.py (D2 junction scan, delivered print PDF at 200 dpi):
  8 pages, 0 TOUCH, 0 NEAR; min ink distance to edge: top ~54 pt,
  bottom 53.6 pt, left ~66 pt, right ~64–66 pt.
- SVG hashes: edition-svg-build7 == edition-svg-final (build 7); p1–p4,
  p6, p7 identical build 6→7, only p5 + p8 changed (p5: the 7
  reframed strings; p8: exactly two note words, Q68 "выходит"→"вышел"
  and Q69 "четверг"→"среду", verified by diffing the SVG text runs
  against the round-4 rerun of build 6).
- Print/web PDFs contain the same 3 images as the core at the same
  source resolutions (pdfimages -list identical before slimming).
  Print PDF is smaller than the core's fat build (390 KB slimmed vs
  1.78 MB fat) because jpeg_passthrough downscaled the images to
  A4×150 and font_dedup merged the 12 per-page CJK subsets into 4
  fonts; the Latin subsets are left untouched by design.

## §4 Translation decisions (Russian explanation layer)
Precedent: W50 es-ru. Type names: 完成句子→Дополнить предложения;
单选→Выбрать ответ; 完形单选→Заполнить пропуски; 词汇配对→Подобрать
пары; 造句→Составить предложения; 句型转换→Преобразовать предложения;
判断对错→Верно или неверно; 翻译→Перевести; 写作→Сочинение.
instr: 填空→Заполни; 造句→Составить предложения; 改写→Перепиши;
判断→Реши; 把词和释义配对→Подбери пары; 翻译→Перевести;
写作→Сочинение.
- Gloss/bridge: "term, russian · term, russian."; 讲解｜ prefix →
  "Пояснение — ".
- Box/band titles keep Spanish head + Russian subtitle: "LOS PREMIOS
  Призы", "VIDA　Жизнь", "DEPORTE　Спорт", "A FONDO　Глубже",
  "LENGUA　Язык", "EJERCICIOS　УПРАЖНЕНИЯ　СТРАНИЦА N",
  "EJERCICIOS Y RESPUESTAS　Упражнения и ответы", "Страница 8".
- Footer: "La Lucerna　ИСПАНСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.8　ТЕКСТЫ НА
  ИСПАНСКОМ　ОБЪЯСНЕНИЯ НА РУССКОМ"; right footer `Страница {n} из
  {total}`; gloss prefix "Пояснение — ".
- Kicker: "ИСПАНСКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.8　EL GORDO　LA INVESTIDURA
  EL CINE", 36 serif bold, spacing 1.8 (measured text_w 1560.7,
  total 1666.9 vs core 1665.5).
- EN ESTA EDICIÓN size 24→20.5 and ERRORES TÍPICOS 23→18.5 via EXTRA
  whole-line entries (W50 precedent; measured 380.5 / 382.4 px vs
  ~378.5 box width).
- Top strip: "Каждую неделю　Что читают испанцы — по-испански".
- P1 band right: "ДО РОЗЫГРЫША 8 ДНЕЙ　КУПИ БИЛЕТ" + "Результат — в
  VOL.9".
- P8 header: "ОТВЕТЫ　Все ответы с пояснениями — по страницам, ищите
  номер" + right "Одно пояснение к каждому вопросу　✓ — сочинение";
  P8 separator kept "— PÁGINA {pg} —" (both W51 es-it and es-de kept
  it); content8.py line 135 type-check changed `== "写作"` →
  `== "Сочинение"` automatically via the T map.
- Translation exercises: A2 items' keys become Russian ("Вторник —
  день розыгрыша El Gordo.", "В четверг прозвучат песни."), note
  "Сверься с оригиналом."; B1/B2 items' keys stay Spanish, stems
  become Russian ("Рождественская корзина дорожает в среднем на 8,6%.
  → ___", "Без абсолютного большинства нужно договариваться. → ___").
- Render filenames: `La-Lucerna-VOL8-es-ru.pdf` /
  `La-Lucerna-VOL8-es-ru-web.pdf` (render.py runs webpdf.py itself;
  do NOT call webpdf.py separately).

## §5 Layout fixes made in this edition (not in the core)
1. P7 col3 geometry (fix2.py): the two Russian clinic notes wrapped to
   2 lines each (2 × 19.5×1.36 = 53.04 px), pushing P7 col3 to 2016.93
   (core 1963.89). Shortened to 1 line each: "После «he» ставится
   причастие прошедшего времени." → "После «he» ставится причастие."
   (533.1 → 310.4 px); "«cuando» + будущее время: сослагательное
   наклонение." → "«cuando» + будущее: сослагательное."
   (548.3 → 359.3 px). P7 col3 ends 1963.89 = core exactly.
   Rejected as levers: the Corazonada note (2 lines, 741 px total,
   cannot reach 1 line) and the ldcn note (all candidates stayed
   3 lines).
2. P8-keys overflow (fix2.py + fix3.py): build 1 had 6 overflow warnings
   (flow ended 2590, bottom 2560). Four notes shortened in fix2 (Q15,
   Q29, Q32, Q69) did not move the flow end — the end y is pinned by
   the clamp (last entry renders at 2560 + its own height), so it only
   moves once the overflow is fully cleared; the simulator confirmed
   warnings 6 → 5 and the four entries did drop from 2 lines to 1.
   Thirteen more notes shortened in fix3 (Q56, Q57, Q81, Q82, Q85,
   Q89, Q92, Q95, Q96, Q91+Q127 shared note, Q132, Q133, Q139), all
   verified 1 line with `wrap()` at 13.5 serif in 422.5 px before
   applying. Build 3: 0 overflow; P8-keys ends 2550.
3. Occlusion / boxtitle / spill (fix4.py): build 3 had 5 occlusion
   flags, 1 boxtitle DEFECT, 1 spill.
   - P7 quotes sit in fixed 108 px slots; three Russian glosses wrapped
     to 2 lines and overlapped the next quote / the footer band.
     Shortened to 1 line each (measured at 19.5 sans in 917 px):
     quote 1 "Дети из Сан-Ильдефонсо поют номера и призы, один за
     другим, в прямом эфире по ТВ и радио." → "Дети Сан-Ильдефонсо
     поют номера и призы в прямом эфире."; quote 4 "Церемония «Гойи»
     состоится в субботу, 6 февраля 2027 года, в «Наварра Арене» в
     Памплоне." → "Церемония «Гойи» состоится в субботу, 6 февраля
     2027 года, в Памплоне." (not flagged — 9 px clear — but also
     2 lines in a 108 px slot); quote 7 "В первом голосовании
     кандидату нужно абсолютное большинство: 176 мест из 350." →
     "В первом голосовании нужно абсолютное большинство: 176 мест
     из 350." (The dropped details stay in the Spanish line above
     each gloss.)
   - P4: the ¿Y TÚ? Russian prompt wrapped to 5 lines; its last word
     "пришли" landed on the fixture-band top edge (baseline y=1156.72
     vs band 1156.0, 35% of ink covered). Shortened to 4 lines:
     "…или дома по телевизору? …Напиши два предложения по-испански
     и пришли." → "…или по телевизору? …Напиши два предложения и
     пришли." ("дома" and "по-испански" are redundant with the Spanish
     prompt above it). P4 col3 now ends 1134.0, 22 px clear of the band.
   - P1 title "EL SORTEO EN CIFRAS　В цифрах" over +11.9 px (DEFECT,
     regression vs core −18.0). W50 es-ru precedent: bare noun. →
     "EL SORTEO EN CIFRAS　Цифры" (measured width 487.4 → 456.5 px;
     now over −15.9 px). The P5 "BENIDORM FEST, EN CIFRAS　В цифрах"
     title gets the same term for consistency (over +86.5 → +58.7 px,
     still an inherited-class OBSERVE).
   - P1 BREVES box: "bajo la lluvia." sat 10.40 px below the drawn box
     (bottom 2290). Verified the SAME spill exists in the core (core
     spill sweep also 1 SPILL, identical box/line) — inherited, not a
     fan-out regression. Fixed in this edition only (core untouched),
     same as es-it fix4: content12.py:144 box height 416 → 432
     (bottom 2306; next text at y=2348, 42 px clear). Spill re-run:
     0 SPILL.
   Build 4: occlusion 0, boxtitle 0 DEFECT / 2 OBSERVE, spill 0 SPILL.
4. Record update (update_records.py, no content change): applied the
   fix2/fix3/fix4 Russian string changes to `translations.py` +
   `map.json` (25 pairs; no old string remains), so a future
   re-application of the map reproduces the shipped edition.
5. Grammar-note corrections (fix5.py, build 4 → build 5; independent
   proofread round 2, F4/F5): both sentences use copular "ser", so
   neither has a direct object — the inherited "дополнение" analysis
   was wrong in both notes (core-inherited from the Chinese
   "主语 + 动词 + 宾语").
   - Q45 (content34.py:106): `Подлежащее + глагол + дополнение + время`
     → `Подлежащее + глагол-связка + именная часть + время` ("será" is
     the copula; "Capital Europea de la Cultura" is the predicative).
   - Q135 (content8.py:65): `Подлежащее + глагол + дополнение` →
     `Время + глагол-связка + подлежащее` ("El sábado" is a time
     adverbial; "la gala" is the subject).
   Line shape measured first with the build's own `wrap()` at 13.5
   serif in 422.5 px: both build-4 entries already wrapped to 2 lines
   in the P8-keys block, and both replacements stay at 2 lines (note
   45: 301.8 → 369.2 px alone; note 135: 245.9 → 252.3 px alone), so the
   P8-keys flow end stays 2550/2560 and the P8 last baseline stays
   1904.8 pt = SVG 2539.7. The notes are longer than the originals (45:
   40 → 50 chars; 135: 32 → 34 chars) because a correct analysis must
   name the copula and the predicative; no shorter correct Russian
   phrasing fits the sibling notes' pattern. Both corrections verified
   on the rendered P8 card. After the fix, no note in the registry
   contains "дополнение" (verified: 0 hits in registry + text.md).
   Keys (Spanish target) untouched.
   Record update (update_records5.py): the same 2 pairs applied to
   `translations.py` + `map.json` (2 entries); no old string remains.
6. Checker fix (F2, `three_way_check.py` in the build scratch): check
   (c) tested `e["type"] == "Completare frasi"`, but the registry
   types are Russian, so it matched 0 items while printing "150
   checked, missing=[]" — vacuous. Fixed to test "Дополнить
   предложения" and to print the actual counts (47 items, 32 alpha
   first word, 0 missing; all types 133 alpha, 0 missing). The
   note-strip fix itself (35 notes contain " — ") was verified correct
   and untouched.
7. Record correction (F3): KIT §3 "added Latin strings 136" was stale
   (a build-3 number); the build-4 re-run measured 137 and the build-5
   re-run confirms 137. Corrected here.
8. NOT fixed — F1 (coordinator adjudication, recorded): the
   proofreader's F1 is the `.text.md` export header (production-process
   sentences + "## Page PN" headings from the shared
   `export_text_fanout.py` template, byte-identical in every es/it
   sibling and already in all 53 published W51 editions; the it-zh-tw
   round-2 proofreader flagged the identical header and the coordinator
   adjudicated it a systemic template observation, not an edition
   defect). This edition's header was NOT rewritten — that would
   diverge it from the shared template. F1 is recorded as a systemic
   template observation for a separate template-level decision, NOT a
   defect for this edition; it does not block the build.
9. Note-14 square correction (fix6.py, build 5 → build 6; coordinator
   re-check F6, AFTER round 3 returned FINAL): note 14 said La Navideña
   is at Plaza Mayor until Jan 7 — wrong square. La Navideña is at
   Plaza de España (Nov 21–Jan 7, with the ice rink); the Plaza Mayor
   market ends Dec 31 (edition lines 215/937 state that market fact
   correctly — NOT touched, nor the Q on 104 casetas, content12.py:282).
   `content12.py:264`: `«Навиденья» на Пласа-Майор — до 7 января` →
   `«Навиденья» на Пласа-де-Эспанья — до 7 января`. Core-inherited
   (core-es text.md:1775 "14. 7 — 马约尔广场 Navideña 开到 1 月 7 日")
   — fixed in THIS EDITION ONLY, core untouched. Transliteration:
   the edition has no Cyrillic transliteration of "Plaza de España"
   elsewhere — the article (line 211) and the exercise stem
   (content12.py:265) use the Latin "La Navideña de la Plaza de
   España"; the only Russian rendering is the translated "Каток — на
   площади Испании" (ice-rink question, content12.py:289). The note
   follows the edition's transliterated square-name convention
   ("Plaza Mayor" → "Пласа-Майор"), so "Plaza de España" →
   "Пласа-де-Эспанья" by the same rule. Line shape measured first
   with the build's own `wrap()` at 13.5 serif in 422.5 px: the full
   P8-keys entry stays 1 line (48 → 53 chars), so the P8-keys flow
   end stays 2550/2560 and the P8 last baseline stays 1904.8 pt =
   SVG 2539.7 (56.3 px clear). Keys (Spanish target) untouched.
   Record update (update_records6.py): the same pair applied to
   `translations.py` + `map.json` (1 entry); no old string remains.
   Why two proofread rounds + the coordinator's family sweep all
   missed it: they grepped the Latin script "Plaza Mayor" while this
   edition names the square in Cyrillic ("Пласа-Майор") in the note.
10. Stranger Things anniversary reframe (fix7.py, build 6 → build 7;
    independent proofread round 4, F1; coordinator-set pattern,
    identical to es-pt build 10 / es-ja build 7 / es-zh-tw build 6).
    The P5 item presented the season-5 release as arriving in
    December 2026; it aired in 2025 (Vol. 1 Wed 26 Nov 2025, Vol. 2
    Thu 25 Dec 2025, finale Wed 31 Dec 2025 — `date -d` verified).
    Core-inherited (core-es content56.py) — fixed in THIS EDITION
    ONLY, core untouched. Spanish strings verbatim from the
    coordinator brief; Russian glosses mine, in this edition's style.
    - Article para: "el viernes 25 de diciembre llega" → "hace un
      año, el jueves 25 de diciembre de 2025, llegó"; "se estrenó"
      → "se había estrenado"; "el jueves 31 de diciembre" → "el
      miércoles 31 de diciembre"; "¿qué pasará" → "¿qué pasó".
    - Fact box: "25 — de diciembre, viernes: ..." → "25 — de
      diciembre, jueves: «Stranger Things», volumen 2, hace un año";
      gloss "(пятница, 25 декабря: ..., 2-й том)" → "(четверг,
      25 декабря: ..., 2-й том, год назад)" — keeps the edition's
      "(weekday, date: show, volume)" shape, "год назад" trailing
      like es-pt's trailing "há um ano". The row now wraps to 2
      lines (measured first with the build's own `wrap()` at 21
      serif: "год назад)" alone on line 2); the box auto-sizes, and
      es-pt's shipped fact-box row also wraps to 2 lines — accepted
      pattern outcome. P5-main flow end 1266 → 1302 / 1560, clean.
    - shb: "el viernes 25 llega «Stranger Things»." → "el viernes 25
      vuelve «Stranger Things», un año después." ("viernes 25"
      stays — Dec 25, 2026 IS a Friday; present-day rewatch.)
    - etvous: "¿Ves «Stranger Things» el 25 ...?" → "¿Vuelves a ver
      «Stranger Things» el 25 ...?"; gloss "ты смотришь 25-го" →
      "ты пересматриваешь 25-го" (both occurrences: the eh height
      computation and the render line).
    - Q68 stem "llega el..." → "se estrenó el..."; key stays B;
      note "выходит 25 декабря" → "вышел 25 декабря" (past tense,
      matching "se estrenó"; cf. Q81 note "1-й том вышел 26 ноября").
    - Q69 note "Финал — в четверг, 31 декабря, и в кино США" →
      "Финал — в среду, 31 декабря, и в кино США".
    - Q78 stem (coordinator scope addition, found by the es-pt
      round-5 proofreader): "Todos están ___ el capítulo final.
      (esperar)" → "Todos estaban ___ el capítulo final. (esperar)";
      key "esperando" unchanged; note "esperar → esperando" states
      no upcoming-finale claim and needs no change. Section C still
      teaches estar + gerund, now in the imperfect.
    - Weekday sweep: all Russian weekday words in the sources
      checked. Only the Stranger Things dates changed. Dec 17, 2026
      IS a Thursday — the Benidorm Fest lines (Q117 note, Q130 note,
      Q138 key, Q32 note, P7 quote gloss) are CORRECT and untouched.
    - NOT changed, all verified: Q69 options/key C; Q76 gerund key
      "viendo"; D V/F "El volumen 1 se estrenó el 26 de noviembre."
      Verdadero; P8 Q120 key B + note "возвращаются 25 декабря"
      (anniversary rewatch); "El ___ final es el 31 de diciembre."
      key "capítulo"; note 14 "«Навиденья» на Пласа-де-Эспанья";
      title/byline; shb line 2 ("una serie para Navidad").
      All keys preserved by design — registry diff build 6→7 shows
      exactly two entries differing, both notes only.
    - Record update (update_records7.py): the 4 Russian pairs
      applied to `translations.py` + `map.json` (4 entries); no old
      string remains. Spanish target changes are edition-only
      divergences from the core and do not belong in the CJK→Russian
      map.

## §6 TO-FILL (19 places, verbatim, unfilled — never invent fill data)
P1 BREVES RAE director result (vote Thu 10 Dec); P3 Goya nominations
(Tue 15 Dec 11:00) + Forqué winners (Sat 19 Dec); P4 J16 results
(11–14 Dec) + Champions J6 results (8–9 Dec) + Copa-table footer;
P6 result box (10 places: official 29-N result, turnout, PP/PSOE/Vox
votes+seats, absolute majority?) + pensions definitive figure
(Tue 15 Dec). Winner consistency: PP/Feijóo (per core KIT §6).

## §7 Standing rules
- Spanish target content stays byte-identical to the core; only the
  explanation layer is translated (plus the §5 layout fixes).
- TO-FILL spots stay verbatim/boxed/unfilled.
- `index.json` only via `node lint.mjs --write` (insertion is the
  coordinator's job, not this build). Print PDF does NOT go into
  `issues/`.
- P7 letter's full-width parens "（ejemplo, escrito por la redacción）"
  are core Spanish target content, kept verbatim.

## §8 Proofread record
- Self-proofread round 1: `proofread-round1.md` (2026-12-08). Full-text
  read of the .text.md (all 8 pages, 150 exercises + answers); dates,
  numbers and names cross-checked article/box/exercise/note; TO-FILL 19
  verbatim; model text 99 words. Verdict: zero findings. Observations
  accepted without change: O1 Q133/Q134 phrase the same "time first"
  rule differently ("Время — в начале" vs "Сначала время") — mirrors
  the core's own distinct phrasings; O2 Q82's note is a single
  "Пока неизвестно", complete in context; O3 fix-pass shortenings drop
  details that stay visible in the adjacent Spanish stem/article;
  O4 transliteration choices consistent (белен / Навиденья /
  Фейхоо-Абаскаль).
- Independent proofread round 2: `proofread-round2-independent.md`
  (2026-12-08, independent subagent; all build-4 claims re-measured,
  all gates re-run, all 8 cards viewed, full end-to-end read of the
  .text.md, facts fresh-checked against 2026-12-08 sources). Verdict:
  NOT FINAL — 5 issues (F1 export-header template observation, F2
  vacuous three-way check (c), F3 stale KIT freeze total 136, F4 note
  135 wrong grammar analysis, F5 note 45 same defect class). F2–F5
  fixed in build 5 (see §5 items 5–7); F1 adjudicated systemic, not an
  edition defect (see §5 item 8), not fixed here.
- Self-proofread of build 5: `proofread-round2-fix5-self.md`
  (2026-12-08). All gates re-run on the shipped build-5 artifacts;
  P8 card viewed (notes 45/135 corrected, answers end above the
  footer); P7 full-width parens verified rendering after font_dedup.
  Verdict: FINAL — zero findings.
- CORRECTION: the build-5 round-3 FINAL verdict does NOT stand.
  The coordinator's re-check after round 3 found note 14 names the
  wrong square (La Navideña at Plaza Mayor — it is at Plaza de
  España; see §5 item 9). Two proofread rounds and the coordinator's
  family sweep all missed it because they grepped the Latin script
  "Plaza Mayor" while the note names the square in Cyrillic. Fixed
  in build 6 (§5 item 9): the one corrected note re-measured
  (1 line, flow end and last baseline unchanged) and verified on the
  rendered P8 card; all gates re-run green on the shipped build-6
  artifacts (see §3).
- Independent proofread round 4: `proofread-round4-independent.md`
  (2026-12-08, independent subagent; all build-6 claims re-measured,
  all gates re-run, all 8 cards viewed, full end-to-end read of the
  .text.md, facts fresh-checked against 2026-12-08 sources).
  Verdict: NOT FINAL — 1 issue (F1 Stranger Things presented as
  arriving in December 2026; it aired in 2025 — Vol. 1 Wed 26 Nov
  2025, Vol. 2 Thu 25 Dec 2025, finale Wed 31 Dec 2025, fresh-checked
  against Wikipedia + trade coverage, weekdays confirmed with
  `date -d`). Note 14 verified correct; notes 45/135 still correct;
  all other facts verified. Fixed in build 7 (§5 item 10): the
  anniversary reframe, all gates re-run green on the shipped
  build-7 artifacts (see §3). The round-4 §6 systemic observation
  (the `.text.md` export header) is the same template observation as
  round-2 F1 — NOT a defect, not rewritten.

## §9 Artifacts (SHA-256, sizes) — build 7
- Print PDF `La-Lucerna-VOL8-es-ru.pdf` (slimmed: JPEG passthrough +
  A4×150 q80, then font_dedup):
  `32431621ad6b6b553cd16d7e54a56018ea1965ab1fba8767c3a639065538d2a1`,
  390,245 bytes. (Fat build before slimming: 1,780,353 bytes,
  `adcb639f268ab9bf24c969fa9f097acd2384992ddb87c2a25248c9594b792522`;
  after jpeg_passthrough only: 521,526 bytes.)
- Web PDF `La-Lucerna-VOL8-es-ru-web.pdf` (slimmed: flate_to_jpeg q80):
  `2458196e8c6c92cc8b8ec4e28bb302c12f2a246aaeafa9f5e6f05a4ec90d4df7`,
  429,890 bytes. (Fat build before slimming: 566,564 bytes,
  `4e9950f270dc4633362e658a1002b40c5e7f9e30d44fdbf6a7430ada0fc53b35`.)
- Text `2026-w51-es-ru.text.md`:
  `e02fb1bd320da3c34278913629f0edac23c6f10e5bb3931e0f4dba8c7902dc67`,
  62,118 bytes.
- ABSTRACT.txt:
  `5d1eac786ab5df900e93875c4ef6cc19f662159cfc352a08984e19b8399c93d5`,
  445 bytes, single line, no ASCII double quotes. (Unchanged build 4→7.)
- Edition SVGs (build 7 = final):
  p1 `4bd19dc37a061acc9bb98ab8696f9d0cc83f24bfc2636262d3498a6404624778`,
  p2 `c762b1da6578d4adae4c29a2e7a490a3972e59994a68f3614a09f69bea87824e`,
  p3 `69ade7ef233943206e84f899637ec024ccdf6653384fbdc39638a5afabdc49c2`,
  p4 `31f78e16416a70db9446870639716da67e7736fffeafdb5a8fc43d709167fb65`,
  p5 `ec9f11de9a375c2f5166b382c7ed3b4076f4400a7177f24e673ef6d3245ecf2a`,
  p6 `cdeafc0b61931af75ca370461a03c494a89ba98f10b810d7ffa37d99a3ba9599`,
  p7 `3e57fe2e25aa443d3928900a4ff427920a90a9713b1d280b5bb10a6a13c5bec0`,
  p8 `dd1fb86758ddfe7e1384249d2b16c361ddc55f9698011d706a089370646a3767`.
  (p1–p4, p6, p7 identical to build 6; only p5 + p8 changed.)
- Build-6 artifacts (superseded): print
  `6a6f0695f69c3dda16617fd3e50a048c63202373b35907662c8b28a2cfbee2ff`,
  390,184 bytes; web
  `bcc925e8750482924e2ebbde08057932f703e793702cfa41d721bde2d59a528b`,
  429,685 bytes; text
  `279d90fdce1627ef0b60ebc9fc5e024fa96110e6aed1dd3843558577873b71ed`,
  62,011 bytes; p5 SVG
  `fc70e40397b9e7c75763f0681ec8d5067fdabc733525473247291dc1dcf3ef04`;
  p8 SVG
  `c71520fdfa7863d8751c518b14a2ac4af3e5cbb2e564f93076ccd6d6b2b3bb76`.
- Build-5 artifacts (superseded): print
  `a515b2e157fe038369af001cdbf4ef9c43c256bda52fe6c4ef47079b35e286f6`,
  390,048 bytes; web
  `a68b3d0c4ffd67b120b12b73e35b336ea78fe3b81b6b684f84617a9002c586b5`,
  429,527 bytes; text
  `05097040308da4197d4b639f605f9de10957ad0a128722ad65f02bb9debeefa9`,
  62,002 bytes; p8 SVG
  `c55108e2e0a3ddd640a08cf79b09ea71042a7b30e047f7cab5470a6ddd8145db`.
- P8 last baseline MEASURED: PDF span origin 1904.8 pt = SVG y 2539.7
  ("73. favorito — favorito = фаворит", col 2); footer hline at 2596
  → 56.3 px clear. Flow cursor 2550.

## §10 ABSTRACT.txt (Russian, single line)
La Lucerna — новости с 14 по 20 декабря 2026 года: розыгрыш El Gordo 22 декабря, Рождество на улицах, премии «Гойя» и «Форке», 16-й тур Ла Лиги и Кубок Короля, «Бенидорм Фест» и инвеститура — 150 упражнений по темам этой недели от A2 до B2 с объяснениями на русском.
