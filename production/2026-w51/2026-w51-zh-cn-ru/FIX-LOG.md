# FIX-LOG — W51 zh-cn-ru (VOL.8), fan-out build fixes, 2026-12-08

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-cn-ru/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-zh-cn-ru-dec08/`
Basis: gate runs during the fan-out build (run.py warnings, freeze, occlusion, boxtitle, spill).
No commit, no push (build only). Every fix below was also patched into `build_map.py`,
so the map stays the source of truth; after each fix round the patched map was
re-applied to a pristine core copy and diffed against the edition (identical).

## 1. Map-build corrections (found by the count simulation, before apply)

- **Byline order**: `Lucerna editors　Reading level A2 → B1` must be replaced before the
  plain `A2` byline (the latter is a prefix of the former). Swapped in the map.
- **手搓 typo**: four P7 entries had `手搀` (U+6400) instead of `手搓` (U+6413)
  (`Words for this week…`, `One more to practise…`, `The ten buzzwords…`,
  `Try it yourself…`). Fixed in the map.
- **jiāodiǎnzhàn**: source has no space (`jiāodiǎnzhàn — …`); map had `jiāodiǎn zhàn`. Fixed.
- **Harbin. count**: 2 remaining after the Disney container (Q76 + Q84 in content8), not 1. Fixed.
- **Leftover "and"**: the P7 paragraph `Two more words: … (bù shāoxīn) and 大结果 …`
  was translated with the English `and` kept; fixed to `и` in the new string.

## 2. Section heads too wide (run.py: 9× HEAD TOO WIDE)

Russian glosses too long for the column; replaced with the W50 zh-cn-ru precedents:

- `A　读一读选一选　Прочитай и выбери` (×5) → `Читай, выбери`
- `C　读赛程　Работа с расписанием` → `Читай расписание`
- `C　图表读数　Прочитай диаграмму` → `Читать диаграмму`
- `C　完成句子　Дополни предложение` (P8) → `Дополнить`
- `D　读一读，答一答　Прочитай и ответь` (P8) → `Читай, ответь`

## 3. P8 keys overflow (run.py: FLOW OVERFLOW [P8-keys], +29 px)

Russian notes wrapped to 2 lines where the English took 1 (18 extra key lines).
Shortened 15 notes (12 distinct strings; 3 shared by 2 questions each) so each key
fits on one line; total key lines 153 = core 153, keys flow ends 2506.4 as in the core:

- `«Мстители 5» выходят в материковом Китае 16 декабря.` → `«Мстители 5» выходят 16 декабря.` (Q1, Q7)
- `Предпродажа перевалила за 100 млн юаней к 5 декабря, 21:06.` → `Предпродажа перевалила за 100 млн юаней.` (Q3, Q9)
- `«Мстители 4» собрали в материковом Китае 4,406 млрд юаней.` → `«Мстители 4» собрали 4,406 млрд юаней.` (Q4)
- `Вступительный экзамен в магистратуру — 19–20 декабря.` → `Экзамен в магистратуру — 19–20 декабря.` (Q6, Q10)
- `Новая ледяная горка длиной 400 метров в западной зоне.` → `Новая ледяная горка 400 метров в западной зоне.` (Q21)
- `Звёздная неделя охватывает Ханчжоу, Пекин и Хайкоу.` → `Звёздная неделя: Ханчжоу, Пекин, Хайкоу.` (Q38)
- `申遗 = подавать заявку на включение в список наследия, b` → `申遗 = заявка на включение в список наследия, b` (Q43)
- `Пекин играет четыре матча на этой неделе (14, 16, 18, 20 декабря).` → `У Пекина 4 матча на неделе (14, 16, 18, 20 декабря).` (Q59)
- `20 декабря женская команда «Бэйцзин Шоуган» принимает Чжэцзян.` → `20 декабря: «Бэйцзин Шоуган» — Чжэцзян (жен.).` (Q60)
- `Допуск, удостоверение личности, письменные принадлежности.` → `Допуск, удостоверение личности, канцелярия.` (Q78)
- `报录比 = соотношение подавших заявки и поступивших, d` → `报录比 = соотношение заявок и поступивших, d` (Q98)
- `Зарубежные авторы делятся видео о покупках в Китае.` → `Зарубежные авторы снимают покупки в Китае.` (Q107)
- `Компания из одного человека, работает с ИИ-агентами.` → `Компания из одного человека с ИИ-агентами.` (Q108)
- `Его отсутствие вызвало споры; списки не единогласны.` → `Его отсутствие вызвало споры.` (Q111)
- `5 января — церемония фестиваля, а не открытие парка.` → `5 января — церемония, а не открытие парка.` (Q115)

## 4. Pairing badge (freeze --strict-cjk FAIL: added CJK 1, `俄`)

First draft kept the Chinese part: `简体中文正文　俄语讲解 — …`. The `俄` is a CJK
character the core does not have, so strict-CJK failed. Fixed to the W50 zh-cn-ru
form (Chinese part dropped): `КИТАЙСКИЙ　ТЕКСТ　ПОЯСНЕНИЯ НА РУССКОМ`.
Freeze diff after the fix: added CJK 0.

## 5. P1 word-of-week vs the row-B rule (occlusion LINEX ×1)

The P1 word-of-week gloss `「预售」 yùshòu — билеты в предпродаже. …` wrapped to
3 lines; the 3rd line (`预售。`, baseline 1846.2) crossed the row-B rule at y=1844.
Shortened to `「预售」 yùshòu — предпродажа. 电影还没上映，先买票，叫预售。`
(2 lines, last baseline 1837.6). Occlusion after the fix: 0 flags.

## 6. P7 frame box title too wide (boxtitle DEFECT +43.0 px)

`本周句式　Конструкция предложения` overflowed its box by 43 px (core −22.0).
Shortened to `本周句式　Конструкция`. Boxtitle after the fix: 0 DEFECT (87 titles).

## 7. P1 calendar box spill (spill_sweep 1 SPILL, +6.30 px)

The calendar note `На момент сдачи номера: 7 дек. Финалы киберспорта завершаются
13 дек.; дата открытия «Мира льда и снега» уточняется — результаты добавить до
сдачи номера. Всё время — пекинское.` wrapped to 5 lines and spilled 6.3 px below
the fixed-height box (bottom 1358). Shortened to 4 lines (dropped the producer
instruction `— результаты добавить до сдачи номера`, which is tracked as TO-FILL
in the KIT, not reader text): `На момент сдачи номера: 7 дек. Финалы киберспорта
завершаются 13 дек.; дата открытия «Мира льда и снега» уточняется. Всё время —
пекинское.` Spill sweep after the fix: 0 SPILL (175 OBSERVE).

## 8. D2 fix (mandatory port, not a defect fix)

Ported core-ko's trailing-space block into this edition's `svglib.py` `text()`
(after the D1 leading-space block). Verified by crop-checks on CJK↔Latin junctions
(P1 band, P2/P6 gloss boxes, P7 A2 paragraph): spaces intact, no gluing.
