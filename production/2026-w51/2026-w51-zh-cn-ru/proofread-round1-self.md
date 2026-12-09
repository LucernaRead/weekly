# Proofread — round 1 (self-check), 2026-W51 zh-cn-ru — NOT FINAL

Edition: `2026-w51-zh-cn-ru` (target zh-cn, native ru), VOL.8, Dec 14–20, 2026.
Core: `production/2026-w51/core-zh-cn/` (round-3 FINAL, 0 issues).
Date: 2026-12-08. Author: fan-out builder (self-check).

**This is a self-check by the builder, NOT an independent proofreading round.
It does NOT certify FINAL. An independent proofreading round must be dispatched
separately by the coordinator before the edition can be called FINAL.**

## Scope of the read-through

- **All 150 Russian answer notes** (registry `note` fields, Q1–Q150) read one by one
  (`scratch-fanout-zh-cn-ru-dec08/ru-notes.txt`).
- **All 286 distinct Russian strings** of the explanation layer — heads, glosslines,
  glosses, box titles, furniture, "And you?" paragraphs, P7 paragraphs, error-clinic
  notes, golden-quote glosses, foot, P8 heads/notes — read from the extracted string
  dump (`scratch-fanout-zh-cn-ru-dec08/ru-strings.txt`).
- **All 8 cards** of the final render reviewed visually; the 3 regions changed after
  the first render (P1 word-of-week paragraph, P1 calendar note, P7 frame title)
  re-checked by crop on the final cards; D2 junction crops checked (P1 band `VOL.8`,
  P2/P6 gloss boxes, P7 A2 paragraph).

## Findings

**No Russian spelling, grammar, agreement, or case errors found.**
**No leftover English in the explanation layer** except deliberately kept
proper nouns / acronyms / brand names / producer labels, all verified against the
core: `CBA`, `PMGC`, `PGC`, `Token`, `China Haul`, `Star Awards`, `Disney`,
`Maimang 50`, `Mate X8`, `TO-FILL`, `VOL.9`, `Level A2→B1` (kept core label),
`Photo: … — CC BY…` (core credit line).

Spot-checks on tricky translations (all read, all kept):

- Glosslines: `yùshòu 预售 — предпродажа` (shortened from `билеты в предпродаже`,
  see FIX-LOG §5); `kāiyuán 开园 — (о парке) открыться`; `kāibǎn 开板 — (о горнолыжном
  курорте) открыться к сезону`; `shēnyí 申遗 — подавать заявку на включение в список
  наследия ЮНЕСКО`; `zǒngjuésài 总决赛 — гранд-финал`; `jiāodiǎnzhàn — главный матч,
  центральная игра тура` (from the unspaced pinyin `jiāodiǎnzhàn`).
- P7 A2: `Десять модных слов вышли 1 декабря, и 词元登顶了 — Token на первом месте.`
  `Модное слово берёт 句, а не 股 или 座.` `手搓 (shǒucuō, делать руками, а не
  с помощью ИИ)`.
- P7 B1: `××友好型 (подходит для ××) и 新大众×× (новые массовые ××). ×× — это слот:
  туда можно подставить много слов.` `Так что 「中国购物开箱」 (China Haul) — тоже
  конструкция: зарубежные авторы делятся видео о покупках в Китае.`
- P7 B2: `Пять из десяти — про ИИ.` `Десятое модное слово: пробуждение китайской
  ДНК.` `Попробуй сам: в этом номере какие слова будут живы и в следующем году?
  词元，还是手搓？`
- Error clinic (P7): `Открытие парка — не церемония.` `Предпродажа — не кассовые
  сборы.` `Подавшие заявки — не поступившие.` `Поворот — не бум.` `Конструкция:
  不是 … 而是 … — не X, а Y.`
- Golden quotes (P7): `Прежде чем ехать, проверь объявление.` `Смотри на старт,
  потом на повороты.` `Кривая впервые повернула.` `Сначала — письменный тур.`
  `Сначала проверь числа, потом утверждения.`
- Letter disclosure (P7): `Примечание редакции: настоящих писем к 7 декабря не
  поступило. Перенесено в VOL.9, не отменено.`
- Calendar note (P1, after shortening): `На момент сдачи номера: 7 дек. Финалы
  киберспорта завершаются 13 дек.; дата открытия «Мира льда и снега» уточняется.
  Всё время — пекинское.`
- P8 heads: `A　判断对错　Верно или неверно`, `B　本周大测验　Большой тест`,
  `C　完成句子　Дополнить`, `D　读一读，答一答　Читай, ответь`, `E　情景说话　В разговоре`,
  `F　写一写　Письмо`; `Ответы — по страницам, с пояснением к каждому ответу`;
  `Все пояснения на русском`.
- Foot: `LUCERNA — ЕЖЕНЕДЕЛЬНИК НА УПРОЩЁННОМ КИТАЙСКОМ`.

Notes with mixed Chinese kept from the core (verified against the core registry):
Q92 `474 − 347 = 127.` (numbers only, identical to the core); Q119 `347万 — на 40 000
больше, чем в 2026 году.` (the `347万` is the core's, the rest translated);
Q103 `Модное слово берёт 句, а не 股 или 座。` (measure words stay Chinese).

## Non-defects noted (for the independent proofreader)

1. **Q112 three-way check (c): 149/150.** The key `中式DNA觉醒` does not occur in the
   article text. Verified identical in the core (0 occurrences in the core `.text.md`
   too) — a pre-existing core property, not a fan-out defect. The independent
   proofreader may want to note it for the core team, but it is out of this
   edition's scope to change.
2. **P4 luge image right edge** shows partial `var` banner lettering. The source
   image itself carries it; not a layout defect.
3. **TO-FILL ×3 + Harbin date TBC** are unchanged from the core (see WEEKLY-KIT §3);
   they are not proofreading defects — they are the fill round's job.

## Gate status at the time of this self-check (final render, driver 4)

- `run.py`: TOTAL 150, 0 warnings.
- Freeze baseline 8/8 byte-identical; freeze diff `--strict-cjk`: added CJK 0.
- P8 extract 150/150; p8 compare CLEAN.
- Occlusion 0 flags; boxtitle 0 DEFECT; spill sweep 0 SPILL.
- Print vs web PDF text layer byte-identical (102,045 B).
- Three-way keys: registry vs core 150/150; registry vs printed 150/150;
  key-in-article 149/150 (see non-defect 1 above).
- P8 min font 13.3 px = 9.98 pt; P8 true last baseline 2537.12 (inside the 2560 guide).

## Conclusion

Self-check complete: the Russian explanation layer reads cleanly, matches the core
layer, and the edition passes every automated gate. **FINAL status is NOT claimed
— the independent proofreading round is still required.**
