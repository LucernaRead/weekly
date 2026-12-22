# WEEKLY-KIT — W53 zh-tw-ru VOL.10

Traditional Chinese target × Russian reader, 2026-12-28–2027-01-03,
8 pages, 150 exercises. Explanation layer Russian (native rewrite);
Traditional Chinese text frozen verbatim from `core-zh-tw` (FINAL,
independent round 4). Simplified and Traditional are independent;
this edition was never converted or consulted against zh-cn.

## Four SHA (builder round, not FINAL)

- text `2026-w53-zh-tw-ru.text.md` 58,345 B
  `20bef069b556b9d035d49e7bcba59f65082a9831d96e461cb765ab4874012fb3`
- print `Lucerna-VOL10.pdf` 1,369,901 B
  `4c162e612e2e41f0a8d708809c4730399702f36c22028642af4d16fd7d0aea94`
- web `Lucerna-VOL10-web.pdf` 1,131,467 B
  `655225946146160b0af2d58040fc326c63f88c56afba950bee5b70072b8efe22`
- ABSTRACT `ABSTRACT.txt` 1,068 B
  `4d55efb03e481d6ccde50dfe869126069dad036a429e2231ba956f0282c4015d`

Core four (re-verified): text 48,810 B c9fc505a…fea8; print
1,193,368 B ff50ce79…680a; web 957,561 B 77853000…fcb43;
ABSTRACT 494 B c087605b…691b.

## Insert frontmatter (verbatim, do not paraphrase)

- title: 一個午夜，兩座城市，三天連假
- excerpt: 「12月31日星期四午夜，台北101放360秒煙火，香港維港放15分鐘。一個午夜，兩座城市用兩種煙火迎接2027年；倒數結束，台灣和香港一起放三天連假。」
- exercises: 150

## Furniture source

Russian furniture verbatim from W52 zh-tw-ru (VOL.9→VOL.10):
badge 繁體中文正文　俄語講解　Текст на традиционном китайском,
пояснения на русском; footer 繁體中文正文　俄語講解; gloss
prefix Прим.｜; band subtitles Жизнь/Культура/Спорт/Молодёжь/
Глубокое чтение/Фокус на языке/Тест и ключи; instructions
Заполните/Сопоставьте/Письмо; P8 Ключи по порядку страниц,
с краткой заметкой к каждому заданию; Заметки на русском
✓ = образец письма; — Страница {pg} —; export headings
Обложка/Жизнь/Культура/Спорт/Молодёжь/Глубокое чтение/
Фокус на языке/Тест и ключи; H1 Lucerna — еженедельник на
традиционном китайском, VOL.10. New rail heads follow the same
Досье pattern. `tools/tables.py` has no `ru` column (known).

## Fonts

Core TC serif/sans for Han; `_D5_READER="ru"` routes sans
Latin+Cyrillic to Noto Sans Medium/Bold. pdffonts print+web:
Noto Serif/Sans CJK TC only (no SC/JP), Noto Sans, Newsreader,
DejaVu, masthead. P8 answer minimum 13.0 px (9.75 pt); last
answer baseline y=2542.16, footer band y=2580, margin 37.84 px
(true SVG values, same as core).

## TO-FILL (24; same values/order as core, never pre-written)

1. Fireworks actuals/crowds, Taipei 101 + Victoria Harbour —
   [TO-FILL 2027-01-01] (P1 lead/gloss, P3 seconds rail).
2. New Year weather/sunrise visibility, Alishan attendance —
   [TO-FILL 2027-01-01] (P2 weather box/gloss).
3. TPBL Jan 2–3 scores/best players — [TO-FILL 2027-01-03]
   (P4 article/gloss/results rail).
4. W52 follow-ups: Taipei Marathon champions/finishers, HBL
   boys last eight/girls progress, Christmasland final
   attendance, twin-dome first-night setlists —
   [TO-FILL 2026-12-27] (P4 follow-up article/gloss/rail).
5. Ultimate Song Chart major winners/My Favourite Song —
   [TO-FILL 2027-01-01] (P5 article/gloss/rail).
6. Mayday film opening figures, only if published —
   [TO-FILL 2027-01-03] (P5 article/gloss/rail).
Per page 2/2/1/13/6/0/0/0.

## Reproduce

```bash
ED=/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-tw-ru
SCR=/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-zh-tw-ru
PY=/home/hatch/workspace/weekly-git/tools/venv/bin/python
cd $ED && $PY run.py            # TOTAL 150, zero warnings
$PY checks.py
$PY /home/hatch/workspace/weekly-git/tools/occlusion_audit.py svg
$PY /home/hatch/workspace/weekly-git/tools/boxtitle_check.py .
$PY /home/hatch/workspace/weekly-git/tools/spill_sweep.py .
$PY /home/hatch/workspace/weekly-git/tools/freeze.py baseline \
  --build /home/hatch/workspace/weekly-git/production/2026-w53/core-zh-tw \
  --core-svg /home/hatch/workspace/weekly-git/production/2026-w53/core-zh-tw/svg \
  --out $SCR/freeze-baseline
$PY /home/hatch/workspace/weekly-git/tools/freeze.py diff \
  --core-svg /home/hatch/workspace/weekly-git/production/2026-w53/core-zh-tw/svg \
  --edition-svg svg --strict-cjk
$PY /home/hatch/workspace/weekly-git/tools/p8.py compare \
  --core-p8 /home/hatch/workspace/weekly-git/production/2026-w53/core-zh-tw/svg/p8-test.svg \
  --edition-p8 svg/p8-test.svg --total 150
# render under atomic lock + memory gate (scratch render_driver.sh):
sh $SCR/render_driver.sh
$PY export_zhtw_textmd.py svg 2026-w53-zh-tw-ru.text.md \
  "Lucerna — еженедельник на традиционном китайском, VOL.10"
```

Slimming chain (core zh-tw chain): render.py → print-raw;
webpdf.py → web-raw; flate_to_jpeg --quality 80 + font_dedup
for both PDFs (print raw 7,231,513 → 1,369,901; web raw
2,335,806 → 1,131,467).

## Gates (builder round)

run TOTAL 150 zero OVERFLOW/HEAD TOO WIDE; checks PASS
(SIMP_ONLY_HITS []); occlusion 0 flags (positive control
fired); boxtitle 0 DEFECT (46 titles); spill 0 SPILL;
freeze baseline 8/8 byte-identical; freeze diff added CJK
= 俄語 furniture only (18 chars), per-page CJK totals
identical; p8 compare CLEAN 150/150 keydiff=[]; registry
identical to core (Q150 key translated); PDFs 8 pages
1462.5×2025 pt; pdftotext print vs web byte-identical
108,543 B; render diff raw vs final 72 dpi full-page mean
print 0.002768 / web 0.002822 (photo pages, q80; text pages
≤0.00022) — see proofread-round1.md. 8 cards + seam crops
viewed. Independent proofreading still required; not FINAL.
