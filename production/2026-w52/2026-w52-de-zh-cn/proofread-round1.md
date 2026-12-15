# Proofread round 1 (builder self-check) — 2026-w52-de-zh-cn

Not FINAL. Independent proofread still required.

Scope: full text export read page by page (P1–P8, all 150 exercises + answers),
8 cards viewed, registry vs core compared field by field, dates/weekdays
verified with `TZ='Europe/Berlin' date -d`, gates re-run (see WEEKLY-KIT.md).

Findings fixed in this round (Simplified Chinese explanation layer only;
German core untouched, registry key diffs remain []):
1. P7 quote gloss shorten: 热红酒平均4,60欧元。 → 2026年热红酒平均约4,60欧元。
   (core: Eine Tasse kostet 2026 im Durchschnitt etwa 4,60 Euro — year and
   etwa qualifier restored).
2. P7 quote gloss shorten: 不申领，就会失去这笔钱。 →
   须在12月31日前申领最高3.539欧元的年度余额，不申领就会失效。
   (bis zu 3.539 Euro / bis zum 31. Dezember restored).
3. P6 gloss geheim: 秘密的，不得让任何人知道 → 秘密投票，谁投了什么票不得公开
   (secret-ballot scope; Die Wahl war geheim).
4. Q41 answer note: 1.000 → 约1.000 (etwa 1.000 Sternsinger).

Checked and kept:
- Sternsinger chalk: 20/27 = 2027, stars = Star of Bethlehem (core
  fix-round-3 wording, no Chinese gloss contradicts it); 星歌者 gloss.
- Adventskranz caption 三支紫色蜡烛和一支粉色蜡烛——四支都已点燃 vs printed
  crop on P1 card: three violet + one pink candle, four flames visible.
- Euro/Pfand: clinic Euro（欧元）在数字后不加 -s: ein Euro、fünf Euro,
  但口语中说 die Euros; Pfand gloss 杯子押金，退杯时退还，不是酒价的一部分；
  je Meter 每米， Durchschnitt 平均值， Mindestlohn je Stunde / Deutschlandticket
  im Monat bases match core.
- Grundform bridges: P4 用比较级填空（括号中是原形）, P6 用正确形式填空
  （括号中是原形） — 原形 correct for both comparative base and verb infinitive.
- Section bands LEBEN/KULTUR/SPORT/JUGEND/VERTIEFUNG/SPRACHE + subtitles
  byte-identical to core; P8 band adds Chinese 练习与答案/期末测验/
  全部答案见本页下方. Footer/badge pairing visible every page.
- TO-FILL 10 markers verbatim in text.md and both PDFs' text layers.
- SC glyph forms on all 8 cards; pdffonts shows Noto Sans/Serif CJK SC only
  (no TC/JP/KR); Traditional-only probe {} in verify.py; CJK↔Latin junctions
  viewed clean on cards.

Known shortfalls (inherited from core): P8 answers 9.75 pt floor; P1 headline
flow 1841 vs nominal 1828, visually clear of rule at 1844; no drop cap.
Results behind TO-FILL markers pending by press date.
