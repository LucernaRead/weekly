FINAL — zero findings in a fresh full independent round

# Independent proofread round 2 — W52 ja-ru (VOL.9, 2026-12-21–27)

Fresh independent round, 2026-12-15, skeptical re-proof of the whole
edition (not only the three round-1 fixes). Scope: SOP + repo AGENTS +
proofreader brief read in full; all 8 rendered cards inspected page by
page; full Russian explanation layer sentence-by-sentence against the
frozen Japanese core (core-ja); all 150 keys/notes; limiters, tense,
deadline semantics, person consistency; TO-FILL; ABSTRACT; text.md;
both PDFs; every mechanical gate re-run independently. Edition not
modified; this report is the only file written.

## Round-1 fixes verified in place

1. P7 reader's corner: «Пример редакции, не письмо читателя: оно и
   лучшая работа не поступили, выйдут в VOL.10. Тема: «Мой иероглиф
   года».» — real reader letter + best writing both disclosed as not
   arrived, deferred to VOL.10, theme present; fits the box on the card.
2. P8 Q96: «96. 4,144 — К апр. 2027 уже известно о 4 144 позициях» —
   announced-through-April-2027 scope, no stray "+".
3. P7 golden phrase: ««嵐» выбран, набрав 45 473 голоса. (с. 3)» —
   numeral government correct.

## Four SHA (recomputed, match dispatch and KIT exactly)

- text `9cf3448deee4e220172f7c88fa19dca2f5bf98cf16f8418bfde591ab5c3fc65f` 39,823 B
- print `14d0079286ea296fe55cb014e875631b24115f9c5fe593079f9cfac609ca86b0` 878,120 B
- web `d007de109caa8ad404a5db1bdc1b3728a06b53f78eead2a2bf2b76af2f829a6e` 1,519,537 B
- ABSTRACT `fdda6d9ec86a9b4a56521ba81387f369c0fb72a9bea70d35bf6c048c10c0fc23` 610 B

Both PDFs 8 pages, 1462.5×2025 pt; pdftotext print = web
byte-identical, 60,203 B each (>0). pdffonts: CJK faces JP only
(NotoSerif/SansCJKjp print, Lucerna…CJKJP web), no SC face; Russian
serif Noto Serif, Russian sans Noto Sans.

## Gates re-run independently

- occlusion_audit (vs core): selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 35 titles, 453 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal (box right edges clear).
- spill_sweep: 0 SPILL (113 OBSERVE, all neighbouring furniture).
- p8.py compare: CLEAN, 150/150 noted both sides,
  keydiff [137, 138, 139, 140] = the four Russian translation keys,
  each correct against its Japanese stem.
- freeze diff --strict-cjk: added CJK = 15, adjudicated character by
  character as before — Japanese headwords quoted inside Russian notes
  (敗者復活， 値上げ, ゆず湯, 満月, 言語化, 家計) plus 3× U+3000
  furniture separators; zero added Chinese explanation text, zero new
  Japanese content, core Japanese strings unchanged (added
  Japanese-bearing SVG strings are only re-segmentation of gloss
  headwords / TO-FILL line wraps / clinic quotations).
- ja-core-checks: kinsoku 0, golden PHRASE=1 ×8, TO-FILL=5,
  VOL.9=10, VOL.8=0.
- Assets byte-identical to core-ja (all 6 files, sha256 equal).
- text.md: 9 headings (same as core), first line «# Lucerna Японский
  еженедельник VOL.9 — M-1 · 嵐 · フィギュア» (masthead name, VOL.9,
  themes present); TO-FILL 5 lines byte-identical to core.
- ABSTRACT: Russian, single line, no ASCII double quotes, topics from
  this issue only, A2–B2 and 150 exercises stated.

## Content checked clean

- Russian semantics vs Japanese, all pages: glosses exact （決勝 финал,
  敗者復活 раунд возвращения проигравших, 優勝 победа/чемпионский
  титул, 風物詩 сезонная традиция, 冬至 зимнее солнцестояние / самый
  короткий день года, 品目 позиции/виды товаров throughout, 家計
  семейный бюджет, 推し любимый человек или вещь, 司会 ведущие);
  every glossed headword occurs in the article text.
- Limiters preserved: 約→«около» (570 тыс. огней, 200 деревьев,
  560 млн открыток), までに inclusive («открытки отправить до
  27 декабря» Q19, clinic «для крайнего срока используйте „までに"»,
  model «пожалуйста, сделайте … к …», «к 9 декабря» Q67/Q71/Q72),
  超えた/報道→«по сообщениям, продано более 30 млн» (Q66/Q79/Q125),
  など→«и др.» (Q86), 男女 scope («по 58 школ у мужчин и женщин»
  Q50/Q53), announced scope Q96 (above), golden phrases ×8 with
  limiters intact, And-you boxes P2/P3/P5 (conditional and scope kept),
  next-issue preview «Следующий номер (VOL.10)» over the frozen
  Japanese preview. No added facts, no dropped qualifiers in short
  strings (teasers/titles/golden phrases).
- Person consistency: вы-imperatives throughout (читайте, напишите,
  пришлите, заполните, сопоставьте, используйте, соединяйте,
  выражайте, переведите, ищите); zero ты-forms in the whole SVG text.
- 150 exercises continuous (P1 1–10, P2 11–28, P3 29–46, P4 47–64,
  P5 65–82, P6 83–100, P7 101–112, P8 113–150); KIT counts measured
  from source AST and exact: levels A2 48 / B1 75 / B2 27; types
  дополнение 50, выбор ответа 51, соответствие 12, составление
  предложения 8, верно/неверно 11, выбор в тексте 13, перевод 4,
  письменная работа 1. All 150 keys re-verified against stems,
  articles and chart (Q31 A = 42 группы, 21+21, 2 спецпроекта
  отдельно; 45,473/218,570 = 20.8%; 45,473/17,076 ≈ 2.7;
  5.6/7.5 ≈ −25%; model writing 152 знаков as printed).
- Dates/weekdays verified `date -d` Asia/Tokyo: Dec 14 Mon, 20 Sun,
  21 Mon, 22 Tue （冬至）, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun,
  28 Mon, 29 Tue, 31 Thu （紅白）; Jan 2 Sat, 3 Sun, 4 Mon, 10 Sun —
  all as printed.
- 8 cards visually inspected: no badge/footer overlap with images,
  no box right-edge spill, Cyrillic word spacing intact on every page
  including P8 serif answer columns (Noto Serif measurement, core-ru
  parity), no overflow/footer intrusion, image/caption match
  (microphone P1, osechi P2, Kiyomizu P3, Tokyo Tower P8; CC0 credits
  printed). Band titles スポーツ　体育 / 若者・エンタメ　青年 retained
  as in core.

Verdict: FINAL — a full independent round with zero findings.
