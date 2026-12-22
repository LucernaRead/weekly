# Proofread round 2 (independent) — W53 ja-ru, VOL.10

Verdict: FINAL

Independent full round on the rendered edition (8 cards viewed
full-size, P8 answer area and P3/P4 gloss boxes re-viewed enlarged;
Russian layer read in full page by page from the SVG text nodes,
including all 150 P8 notes reconstructed by coordinates). Zero
problems found. The 6 TO-FILL bridges remain by design (see below);
they must be filled after their events with a full re-proofread
before publication, as the KIT states.

## Four SHA recomputed (all match builder/KIT)

- `2026-w53-ja-ru.text.md` 38,634 B
  `a5987fbbf8e83ef0743dbe5383bb76d44fd15fc683ce8526dcb40f6367c68487`
- `Lucerna-VOL10-ja-ru.pdf` 894,984 B
  `2d3545737529e49cc9ba35342a71cf7b383a9146e15618c5bd63891a3b7c293e`
- `Lucerna-VOL10-ja-ru.web.pdf` 1,552,745 B
  `0d98ac4297edf6fbb7d577d4057660cdbb2dce215b194c77c7914fc178a73a05`
- `ABSTRACT.txt` 676 B
  `fd35d22b651d5ae541458b599991aa3350ba51d2333e9f9342e728077f5a7646`

## Russian layer (read in full, P1–P8)

- Grammar/cases/aspect/prepositions clean throughout: gloss boxes
  (P1 путь туда/обратно, этап, отборочный забег, канун Нового года;
  P2 поездка домой, место по брони, посетитель храма, первая продажа
  года, «счастливый мешок», новогоднее приветствие в императорском
  дворце; P3 список песен, ведущий, первое выступление, мирские
  желания, монах, кандидат; P4 запасной, корпоративная команда,
  открытие, четвертьфинал, полуфинал; P5 обычная сумма, ориентир,
  несчастливое число, сбережения, на что потратить, любимый человек
  или вещь; P6 прогноз, фактический результат, пожертвование,
  оплата, доля), P2 word cards, P7 three-level glosses, error clinic
  (Для срока используйте までに / Не используйте だ и です вместе /
  Соединяйте и-прилагательные формой на て / Причину выражайте через
  ので), model line, reader corner, 8 golden-phrase translations,
  «А теперь вы» prompts, chart title (Доля тех, кто соблюдал обычай),
  and all 150 P8 notes.
- No Chinese explanation residue: freeze added CJK = 0 (below);
  text.md contains no 说明/讲解/答案/练习/中文/读音/拼音/汉字;
  kanji/reading explanations re-aimed at Russian readers verified
  place by place (transliterations хацумодэ, кисэй, отосидама,
  поти-букуро, имикадзу, оси, кукан, экидэн; 4=«死»/9=«苦» sound
  explanation stays in the Japanese core text, gloss gives
  несчастливое число / число, которого избегают).
- Russian date/time/number forms: 31 декабря, 2 и 3 января, в
  понедельник 28 декабря … в воскресенье 3 января, 6:50, 9:15,
  19:20, decimal commas (38,89 млн, 49,5 %), space thousands
  (45 000, 24 039, 2 001–3 000), по 31 декабря включительно (×3:
  Q96, Q112, ABSTRACT), по 5 января включительно (Q23).
- «единственно верного ответа нет» present verbatim on P8
  (Письменное задание (единственно верного ответа нет); образец
  (150 знаков) ниже).
- Furniture verbatim vs W52 ja-ru (VOL.9→VOL.10): Главная тема, В
  этом номере, Слово недели, Короткие новости, Молниеносная
  викторина, А теперь вы, Упражнения со страницы N, Ответы на
  странице 8. Уровни перемешаны; ищите по номеру, Клиника ошибок,
  Модель недели, Уголок читателей, Фразы недели (дословно из статей
  номера), Следующий номер (VOL.11), Тест и ответы, Ответы — по
  страницам; найдите свой номер, Заполните пропуск / Сопоставьте
  пары / Составьте предложение / Верно или неверно? / Переведите /
  выбор ответа; footer Lucerna　ЯПОНСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.10　Текст
  на японском — Пояснения на русском; Страница N из 8; Пояснение —.
  VOL.10 ×10, VOL.9 ×0.
- Every gloss headword occurs in the body text (checked
  programmatically against text.md, all 33 headwords present ≥2×).
- No internal semantics on the reader surface (no week/language
  codes, SOP/proofread/geometry wording; TO-FILL bridges are the
  designed core bridges, see below).

## Cyrillic seams (full coverage, both directions)

- Measured every adjacent text-node pair on all 8 pages (PIL true
  advances with the edition's own faces: Noto Sans/Serif Medium,
  Newsreader, Noto CJK JP): pairs involving Cyrillic with gap
  < −1.0 px (collapse/overlap) or same-size gap > 1.8 px (extra
  space) — zero hits. The only large gaps are the designed
  exercise-number → Russian label gaps (22–50 px).
- P8 all 150 notes: word spacing intact everywhere (enlarged crops
  checked; no it-ru-style collapse), incl. Cyrillic↔Japanese,
  Cyrillic↔digit, «…» quotes, parentheses (прогноз), em dashes,
  % (49,5 %), decimal commas.
- Textual scan: no double spaces, no space before . , ; : ! ? % ) »,
  no space after (, in SVG text, text.md or ABSTRACT.
- Retained observation (not a defect): P3 gloss last line
  「　僧侶 монах.」 and P4 gloss last line 「　準決勝 полуфинал.」
  begin with the U+3000 gloss separator carried over by wrapping,
  rendering as a one-character hanging indent inside the cream box.
  Same class shipped in W51 ja-ru (P2 「　申請する」, P4 「　延期分」);
  no text is clipped, overlapped or misread.

## CJK layering / freeze / answers

- pdffonts print + web: CJK faces are Noto Serif/Sans CJK JP only;
  zero SC faces in either PDF. Japanese glyph forms spot-checked on
  cards (直, 骨-class shapes JP). Russian sans = Noto Sans, P8 notes
  Noto Serif, Latin labels Newsreader, masthead UnifrakturMaguntia.
- freeze.py diff --strict-cjk: added CJK characters = 0 on every
  page (Japanese core frozen, no new CJK); added Latin strings 29
  (Latin/digit fragments inside Russian notes/furniture, adjudicated,
  same count as builder).
- p8.py compare: CLEAN, 150/150 noted both sides, keydiff
  [137, 138, 139, 140] exactly. Translation keys verified against
  the Japanese stems: 137 Путь туда в эстафете Хаконэ — 2 января;
  138 Первый рассвет в Токио — около 6:50 утра 1 января; 139 2027
  год — год Овцы; 140 JTB опубликовала прогноз новогодних поездок
  3 декабря — all correct, each with см. страницу N.
- All 150 answer keys identical to core except 137–140 (p8 compare);
  numbering continuous 1–150; notes re-checked against stems/body
  (dates, counts, percentages, chart values 69,9/64,7/61,7/49,5/
  39,9 %, sums) — no mismatch. Frozen digit keys keep core
  thousands commas (24,039 / 3,000 / 10,000 / 3,808) while Russian
  notes use space thousands — core-frozen, retained.

## TO-FILL, ABSTRACT, excerpt, dates

- TO-FILL ×6, byte-identical to core-ja and in the same order
  (diff of extracted bridge strings: identical); nothing
  pre-written; no exercise answer depends on a bridge (answers all
  resolve from printed body text).
- ABSTRACT.txt: Russian, single line, no ASCII double quotes,
  practice frame «150 упражнений по темам этой недели», masthead /
  target language / A2–B2 / exercise count present, facts match the
  issue (Хаконэ 2–3 января,
  «Кохаку», колокол 108 ударов, отосидама, JTB, по 31 декабря
  включительно).
- Excerpt seed verbatim in text.md: 「箱根駅伝の往路は、1月2日に
  行われます。朝8時に東京の大手町を出て、箱根の芦ノ湖まで走り
  ます。」exercises = 150.
- Dates/weekdays re-verified with date -d (Asia/Tokyo): 2026-12-28
  Mon, 29 Tue, 30 Wed, 31 Thu, 2027-01-01 Fri, 02 Sat, 03 Sun,
  04 Mon, 05 Tue, 07 Thu, 10 Sun — all match Japanese core and
  Russian notes (incl. P8 Q113–120 weekday keys).

## Mechanical gates (self-run)

- occlusion_audit (with --core): selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 35 titles, 490 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep: 35 boxes, 0 SPILL (112 OBSERVE).
- style_check: 8 pages; min font P1–P3 11.62 pt, P4–P7 12.75 pt,
  P8 9.98 pt; paper #fbfaf6 present; badges 141 (A2 45/B1 72/B2 24),
  no badge mismatches, badge text Latin-only. (Fills outside palette
  are the chart/photo-adjacent core colours, same as core.)
- pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- p8.py compare: CLEAN 150/150, keydiff [137, 138, 139, 140].
- freeze.py diff --strict-cjk: added CJK 0, added Latin 29.
- pdftotext print vs web: byte-identical, 59,447 B each (>0);
  both PDFs 8 pages, 1462.5×2025 pt.
- ja-core-checks: kinsoku [], golden PHRASE=1 ×8, TO-FILL=6,
  VOL.10=10, VOL.9=0.
- 8 cards viewed: no overflow, overlap, footer intrusion, or image/
  caption mismatch (P1 microphone/Kelly Sikkema CC0, P2 osechi/Ocdp
  CC0, P3 Kiyomizu/HAGAT hOMSZE CC0, P8 Tokyo Tower/Syced CC0;
  P1 word-of-week gloss one line clear of the rule, P2 lucky-bag
  gloss inside its box, P8 answers end clear of the footer).

Conclusion: FINAL — one full independent round, zero problems.
TO-FILL bridges (6) still require filling after their events plus
a full re-proofread before publication.
