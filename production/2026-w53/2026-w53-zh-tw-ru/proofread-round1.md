# Proofread round 1 (builder self-proofread) — W53 zh-tw-ru VOL.10

Not FINAL. Independent proofreading required (SOP §8).

## What was checked

- Core FINAL round 4; four core SHA recomputed, match core KIT.
- AST string-multiset diff vs core per file: removed = English
  explanation only; added = Russian only (plus 俄語 furniture,
  `ru` reader routing, export headings). Remaining Latin literals
  are core text, code, or proper names (Taipei 101, GSAT, Mayday,
  WinterFest, Ultimate Song Chart, pinyin).
- Russian layer read in full on the 8 rendered cards; вы-address
  consistent; dates Russian form (31 декабря), times 24-hour
  colon (20:27, 6:28, 19:00), inclusive deadline
  по 5 января включительно (P3, P5). No «единственно верного
  ответа нет» case arises in this issue (no open-opinion item).
- All 150 answer keys compared with core registry: identical
  except Q150 key translated (открытое задание, образец ниже);
  levels/pages/types/MCQ balance identical (A2 44 / B1 74 /
  B2 32; pages 10/18/18/18/18/18/12/38; MCQ A27/B29/C23).
  Arithmetic re-derived: 999−360=639; 13分14秒=794秒；
  30,900−29,500=1,400; 30,900−20,008=10,892; 106分=1小時46分；
  360秒=6分鐘； 10−3=7; Dec 28→Jan 22=25 days; Dec 30→Jan 3=4;
  Dec 31→Jan 3=3. Model 136 chars (120–180).
- Dates/weekdays `date -d` Asia/Taipei: Dec 25 Fri, 28 Mon,
  30 Wed, 31 Thu, Jan 1 Fri, 2 Sat, 3 Sun, 4 Mon, 5 Tue,
  21 Thu, 22 Fri, 24 Sun, Feb 4 Thu, 10 Wed, 25 Thu,
  Mar 27 Sat — all as printed / as glossed.
- Glossed terms occur in body (倒數/連假/曙光/散場/分流/學測/
  試場/公眾假期/躉船/即場投票/收官 etc., counted in SVG text).
- TO-FILL 24, per page 2/2/1/13/6/0/0/0, same dates/order as
  core; nothing result-type pre-written. Gloss TO-FILL markers
  print intact; rail markers split only by font run, as core.
- Outward text: no internal semantics (no SOP/proofread/geometry/
  week-code/cover wording; TO-FILL is the by-design marker).
- 8 cards viewed full-size; seam crops (P1 badge, P6 gloss,
  P7 quotes, P8 keys all 150 notes) enlarged: Cyrillic↔CJK/
  Latin/digit/NT$/guillemet/em-dash junctions clean, no glue,
  no double spaces (character scan: 1 hit = intentional
  ellipsis spacing in P7 frame line, as core).
- ABSTRACT Russian, single line, no ASCII double quotes,
  practice frame (150 упражнений … материалом служат темы
  этой недели), facts from this issue only.

## Findings fixed during build

1. P7 B1 head HEAD TOO WIDE → Толпа и тест.
2. P3 秒數小檔 / P4 賽果與補報 box titles over width
   (boxtitle DEFECT, occlusion EDGE) → Досье секунд / Результаты.
3. Q71 note given Russian frame (Премия Ultimate Song Chart).

## Retained / adjudicated

- freeze diff --strict-cjk: added CJK = 俄語 furniture only
  (18 chars), per-page CJK totals identical to core (W52
  zh-tw-ru precedent). Added Latin strings are fragments inside
  Russian notes (Taipei, NT$, GSAT, pinyin, TO-FILL, VOL.11).
- Render diff raw vs final (72 dpi full-page mean abs):
  print mean 0.002768 / max 0.004526, web mean 0.002822 /
  max 0.004631, concentrated on photo pages (prescribed
  flate_to_jpeg q80 recompression, core chain); text pages
  P7/P8 print 0.000216 / 0.000082. Text layers byte-identical.
  Flagged for independent proofreader adjudication.
