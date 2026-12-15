# Proofread round 1 (builder self-proofread) — W52 ja-ru (VOL.9)

Resumed builder, 2026-12-14. Scope: full Russian explanation layer
(all Cyrillic strings in content12/34/56/7/8.py + bslib4.py furniture,
469 strings extracted and read), all 150 exercise keys/notes against
the frozen Japanese core, dates/weekdays, TO-FILL, ABSTRACT, and the
8 rendered cards. Not self-certified FINAL — a fresh full independent
round is required before FINAL (SOP §8).

## Findings (2, both fixed and re-rendered)

1. P1 trend box source line was truncated Russian:
   «Источники и даты — в статьях; неточно» ("...; inaccurately").
   Fixed to «Источники и даты — в статьях.» (same short form as the
   ja-de/ja-fr siblings; the full "figures not exact" clause does not
   fit the 378.5 px inner width at 19 px).
2. P7/Q-note supermoon wording «Суперлуние в ночь на 24-е» means the
   night leading into Dec 24; core says 24日の夜 (night of Dec 24).
   Fixed to «Суперлуние ночью 24 декабря».

After the fixes: run.py re-run TOTAL 150, zero FLOW OVERFLOW /
HEAD TOO WIDE / BOX TITLE TOO WIDE / OPTION TOO WIDE / MATCH RIGHT
WRAPS; text.md re-exported; all gates re-run (see WEEKLY-KIT.md).

## Checked clean

- Core frozen: core-ja FINAL round 4; core four SHA re-computed and
  matching KIT (text 2350bdcd…aa81c, print 26867896…8bf2,
  web 74f12d2b…736d, ABSTRACT 6552c768…3b87). Edition SVG rebuild
  before the two fixes reproduced the previous builder's 8 SVGs
  byte-identical.
- 150 exercises continuous (P1 10 / P2–P6 18 each / P7 12 / P8 38;
  A2 48 / B1 75 / B2 27). Q31 key A = 42組 (21+21, 2 special projects
  separate) verified in source and P8 note set.
- TO-FILL = 5, byte-identical Japanese bridges to core (M-1 champion,
  紅白 song list, figure champions, 高校駅伝 champions, 天皇杯 QF).
- Dates/weekdays verified `date -d` Asia/Tokyo: Dec 20 Sun, 22 Tue
  （冬至）, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 31 Thu （紅白）.
- Russian layer native throughout: furniture （ЯПОНСКИЙ ЕЖЕНЕДЕЛЬНИК,
  Страница n из 8, Пояснение —), gloss pairs （優勝 победа, чемпионский
  титул / 風物詩 сезонная традиция / 冬至 зимнее солнцестояние /
  男女・品目・までに notes), Cyrillic word spacing intact in SVG
  text runs (Noto Serif Medium measurement for serif Russian).
- No Simplified-Chinese explanation residue; band titles
  スポーツ　体育 / 若者・エンタメ　青年 retained as in core and the
  ja-de sibling (Japanese section names).
- ABSTRACT.txt: Russian, single line, 610 B, no ASCII double quotes;
  topics match this issue only.
- freeze.py diff --strict-cjk: added CJK = 15, all adjudicated as
  Japanese headwords quoted inside Russian notes where the core's
  Chinese notes used simplified forms or no quote （敗者復活 ×2 pages,
  値上げ, ゆず湯, 満月, 言語化, 家計) plus 3× U+3000 furniture
  separators. Zero added Chinese explanation text; Japanese core
  strings unchanged.
- p8.py compare CLEAN 150/150, keydiff [137,138,139,140] = P8
  translation keys (expected, Russian). occlusion_audit 0 flags,
  NEW vs core 0. boxtitle_check 0 DEFECT. spill_sweep 0 SPILL.
  ja-core-checks: kinsoku 0, golden PHRASE=1 each (8), TO-FILL=5,
  VOL.9=10, VOL.8=0.

## Cards

All 8 cards visually inspected after rendering (see KIT
Measurements): no overflow, overlap, footer intrusion or glued
Cyrillic; Russian layer clean on every page.
