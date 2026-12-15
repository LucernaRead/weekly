NOT FINAL — 3 findings (all in the Russian explanation layer; Japanese core frozen and clean)

# Independent proofread round 1 — W52 ja-ru (VOL.9, 2026-12-21–27)

Fresh independent round, 2026-12-14. Scope: all 8 rendered cards read
page by page, full Russian layer sentence-by-sentence against the
frozen Japanese core (core-ja FINAL round 4), all 150 keys/notes,
limiters, person consistency, TO-FILL, ABSTRACT, text.md, both PDFs,
and every mechanical gate re-run independently. Edition not modified;
this report is the only file written.

## Findings (3)

1. **P7, reader's corner note — incomplete vs the Japanese note.**
   Printed: «Пример редакции, не настоящее письмо. Лучшая работа
   прошлого номера не поступила: VOL.10. Тема: „Мой иероглиф года".»
   Japanese (same box): the letter is an editorial example; **both**
   a real reader's letter **and** last issue's best writing did not
   arrive; **they will appear in VOL.10**; new theme follows.
   The Russian drops the reader's letter entirely and has no
   "will appear" verb — «не поступила: VOL.10» does not say the
   items are deferred to VOL.10. Should be, e.g.: «Пример редакции,
   не письмо читателя: оно и лучшая работа не поступили, выйдут в
   VOL.10. Тема: „Мой иероглиф года".» (Box bottom is tight —
   last baseline y=1806.6, box ends 1815.76 — so the fix needs a
   fit check / slight box growth and re-render.)
2. **P8, Q96 note — announced scope shifted, stray "+".**
   Printed: «96. 4,144 — К апр. 2027 известно: +4 144 позиции».
   Core (P6): 「2027年も、4月までに4,144品目の値上げが分かっています」
   — rises **through April 2027 are already known** (announced
   scope, inclusive endpoint). «К апр. … известно» reads as
   "will be known by April", and the "+" (in no other sibling
   edition) suggests 4,144 *additional* positions. Should be, e.g.:
   «К апр. 2027 уже известно о 4 144 позициях».
3. **P7, golden phrases — numeral government.**
   Printed: «„嵐" выбран с результатом 45 473 голоса. (с. 3)»
   «с результатом 45 473 голоса» is ungrammatical; Russian needs
   «с результатом в 45 473 голоса» or, shorter: «„嵐" выбран,
   набрав 45 473 голоса.» Core: 「「嵐」は、45,473票で選ばれました。」

## Checked clean (everything else)

- Four SHA re-computed, match dispatch and KIT exactly: text
  `2bcb01f0…3cac9` 39,841 B; print `052444fd…0cec1` 878,187 B;
  web `2018fd61…25de` 1,519,585 B; ABSTRACT `fdda6d9e…fc23` 610 B.
  Both PDFs 8 pages, 1462.5×2025 pt; pdftotext print = web
  byte-identical (111,952 B with -layout, >0).
- Russian semantics vs Japanese, all pages: 優勝 = «победа,
  чемпионский титул» (not the event); 風物詩 = «сезонная
  традиция»; 冬至 = «зимнее солнцестояние / самый короткий день
  года»; 男女 scope kept («по 58 школ у мужчин и женщин», Q50/Q53);
  品目 = «позиции, виды товаров» throughout; までに inclusive
  («открытки отправить до 27 декабря» Q19, clinic «для крайнего
  срока используйте „までに"», model «сделайте … к …»); Q31 key
  A = 42 группы (21 красная + 21 белая; 2 спецпроекта отдельно);
  supermoon «ночью 24 декабря» (Q103, night of Dec 24, not eve).
- Limiters all present: 約→«около» (570 тыс. огней, 200 деревьев,
  560 млн открыток), までに→«к 9 декабря» (Q67/Q71/Q72),
  超えた/報道→«по сообщениям, продано более 30 млн» (Q66/Q79/Q125),
  など→«и др.» (Q86), golden phrases (8, limiters intact apart
  from finding 3), And-you boxes (P2/P3/P5, вы-form, scope matches
  Japanese), next-issue preview title «Следующий номер (VOL.10)»
  over the frozen Japanese preview.
- Person consistency: вы-imperatives throughout (читайте, напишите,
  пришлите, заполните, сопоставьте, используйте, соединяйте,
  выражайте, переведите); no ты-forms.
- TO-FILL = 5, byte-identical to core (diff empty): P1 M-1 champion,
  P3 紅白 song list, P4 figure champions / 高校駅伝 champions /
  天皇杯 QF.
- 150 exercises continuous (cards: P1 1–10, P2 11–28, P3 29–46,
  P4 47–64, P5 65–82, P6 83–100, P7 101–112, P8 113–150);
  KIT counts measured from source and exact: A2 48 / B1 75 / B2 27;
  types дополнение 50, выбор ответа 51, соответствие 12,
  составление предложения 8, верно/неверно 11, выбор в тексте 13,
  перевод 4, письменная работа 1. Badges match levels on all cards.
- P8 note-set: p8.py compare CLEAN, 150/150 noted both sides,
  keydiff [137, 138, 139, 140] = the four Russian translation keys
  (137 «Иероглиф года — „嵐".», 138, 139, 140), each correct.
- occlusion_audit re-run: selftest OK, 0 flags, NEW vs core 0.
  boxtitle_check: 35 titles, 453 body lines, 0 DEFECT, 0 marginal.
  spill_sweep: 0 SPILL (113 OBSERVE). ja-core-checks: kinsoku 0,
  golden PHRASE=1 ×8, TO-FILL=5, VOL.9=10, VOL.8=0.
- freeze diff --strict-cjk: added CJK = 15, adjudication verified
  character by character — P1 敗・復 （敗者復活 quoted in Russian
  note), P8 値・げ （値上げ）, ゆ・ず・湯 （ゆず湯）, 敗・復， 語
  （言語化）, 満 （満月）, 計 （家計）, plus U+3000 ×3 (P2/P5/P7
  furniture). All Japanese headwords quoted inside Russian notes;
  zero added Chinese explanation text; core strings unchanged.
- Fonts: pdffonts print+web — CJK faces JP only
  (NotoSerif/SansCJKjp / Lucerna…CJKJP), no SC face; Russian serif
  Noto Serif (Medium print / Regular web), Russian sans Noto Sans.
  Cyrillic word spacing intact on all 8 cards (incl. P8 answer
  columns); CJK↔Latin/Cyrillic junctions show clean ink gaps
  (gloss lines, «冬至 = …» notes); box right edges clear of text
  (boxtitle 0 marginal, visually confirmed P1–P8).
- Box/band titles: Japanese parts align 45/45 with core columns;
  スポーツ　体育 / 若者・エンタメ　青年 retained as in core.
- text.md first line complete: «# Lucerna Японский еженедельник
  VOL.9 — M-1 · 嵐 · フィギュア». ABSTRACT Russian single line,
  no ASCII double quotes, topics match this issue only.
- Dates/weekdays verified `date -d` Asia/Tokyo: Dec 14 Mon,
  20 Sun, 21 Mon, 22 Tue （冬至）, 23 Wed, 24 Thu, 25 Fri, 26 Sat,
  27 Sun, 28 Mon, 29 Tue, 31 Thu （紅白）; Jan 2 Sat, 3 Sun, 4 Mon,
  10 Sun — all as printed.
- 8 cards visually inspected: no overflow, overlap, footer
  intrusion, glued Cyrillic, or image/caption mismatch
  (microphone P1, osechi P2, Kiyomizu P3, Tokyo Tower P8; CC0
  credits printed).

Verdict: NOT FINAL — fix the 3 Russian-layer items above,
re-render, and re-proofread the full round.
