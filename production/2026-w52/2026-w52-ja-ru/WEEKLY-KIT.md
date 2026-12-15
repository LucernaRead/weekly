# WEEKLY-KIT — W52 ja-ru (VOL.9)

## Spec

- Target: Japanese (`ja`); reader native: Russian (`ru`). Issue week
  2026-12-21–2026-12-27, VOL.9. 8 pages, A2–B2, 150 exercises
  (A2 48 / B1 75 / B2 27; pages 10/18/18/18/18/18/12/38; types
  дополнение 50, выбор ответа 51, соответствие 12,
  составление предложения 8, верно/неверно 11, выбор в тексте 13,
  перевод 4, письменная работа 1). Q31 key A = 42組 (21+21,
  2 special projects separate).
- Source core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-ja/`
  FINAL round 4 (zero issues). Core four SHA re-verified 2026-12-14
  before resuming: text `2350bdcd…aa81c` 38,325 B; print
  `26867896…8bf2` 916,947 B; web `74f12d2b…736d` 1,732,763 B;
  ABSTRACT `6552c768…3b87` 357 B.
- Japanese core text frozen byte-identical; explanation layer
  (Simplified Chinese in core) rewritten natively in Russian.
  Masthead pairing badge 日本語版 VOL.9 retained; footer
  `Lucerna　ЯПОНСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.9　Текст на японском　Пояснения на русском`;
  page line `Страница {n} из 8`; gloss prefix `Пояснение — `.
- Fonts: Japanese core → Noto Serif/Sans CJK JP face only (no SC
  face); Russian sans → Noto Sans, Russian serif (P8 notes and
  Q137–140 translation keys) → Noto Serif measured with the Medium
  face (core-ru parity, Cyrillic word spacing intact); Latin labels
  Newsreader; masthead UnifrakturMaguntia. pdffonts print+web
  verified: CJK JP faces only, no SC.
- Band titles スポーツ　体育 / 若者・エンタメ　青年 retained as in
  core and W51/ja-de precedent (Japanese section names).

## Resume note (2026-12-14)

First builder was interrupted by a restart drain after translation,
SVG build, gates, text.md and ABSTRACT, before rendering (cards were
still core copies, no PDFs/KIT). Resumed builder verified the
existing state instead of rebuilding: core four SHA re-computed and
matching; edition sources re-run (`run.py` TOTAL 150, zero warnings)
reproduced all 8 SVGs byte-identical; full Russian-layer
self-proofread found and fixed 2 defects (P1 truncated source line,
P7 supermoon night wording — see proofread-round1.md); sources
rebuilt, text.md re-exported, all gates re-run fresh; rendering and
PDF chain completed under the render lock.

## TO-FILL (printed bridges, 5, byte-identical to core)

1. P1 M-1 champion name/result — after Dec 20 final.
2. P3 紅白 song list — when NHK announces.
3. P4 figure-skating champions — after Dec 26/27.
4. P4 高校駅伝 champion schools — after Dec 20.
5. P4 天皇杯 quarter-final results — after Dec 23.

## Build reproduction

Explicit absolute paths; python
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Edition dir `/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ja-ru`.
Scratch `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-ja-ru`.

1. `run.py` → 8 SVG, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
   BOX TITLE TOO WIDE / OPTION TOO WIDE / MATCH RIGHT WRAPS.
2. Render under atomic lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d`
   (mkdir claim, owner.txt, 5 ms tight poll, MemAvailable 967 MB
   ≥ 500 at claim, waits 735,779; only own lock released):
   `render.py` → `cards/*.png` 1950×2700 (4× supersample, D2 fix) +
   raw print PDF; `tools/webpdf.py svg <scratch>/web-raw.pdf`.
3. Print: `tools/jpeg_passthrough.py <raw> <edition> <scratch>/print-jpeg.pdf`
   then `tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL9-ja-ru.pdf`.
4. Web: `tools/flate_to_jpeg.py <scratch>/web-raw.pdf
   Lucerna-VOL9-ja-ru.web.pdf --quality 80` (q80 diff within gate,
   q85 not needed).
5. Text: `textmd.py <edition> 2026-w52-ja-ru 2026-w52-ja-ru.text.md
   'Lucerna Японский еженедельник VOL.9 — M-1 · 嵐 · フィギュア'`
   exported from source literals.

## Measurements / gates (re-run 2026-12-14 on resume)

- Print PDF 878,120 B (<1 MB); web PDF 1,519,537 B; text.md
  39,823 B; ABSTRACT.txt 610 B (Russian single line, no ASCII
  double quotes).
- pdftotext print vs web byte-identical, 60,203 B each (>0);
  compression chains text-identical to raw PDFs (all four 60,203 B).
  Both PDFs 8 pages, 1462.5×2025 pt.
- Web flate q80 render diff (72 dpi mean abs): mean 0.000076,
  max page 0.000213 (≤0.0005, no q85 needed). Print
  passthrough+font-dedup diff mean 0.000162, max page 0.000522
  (font-dedup hinting class; text identical, cards visually clean).
- freeze.py baseline 8/8 (first builder); freeze diff --strict-cjk:
  added CJK = 15, all adjudicated Japanese headwords quoted inside
  Russian notes （敗者復活， 値上げ, ゆず湯, 満月, 言語化, 家計)
  plus 3× U+3000 furniture separators; zero added Chinese
  explanation text, Japanese core strings unchanged.
- p8.py compare: CLEAN, 150/150 noted both sides, keydiff
  [137, 138, 139, 140] (P8 translation keys, expected).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 35 titles, 453 body lines, 0 DEFECT.
- spill_sweep: 0 SPILL (113 OBSERVE).
- ja-core-checks: kinsoku 0, golden PHRASE=1 each (8), TO-FILL=5,
  VOL.9=10, VOL.8=0.
- P8 answer max baseline y=2516.68 (SVG, footer excluded), answer
  min font 13.3 px.
- All 8 cards visually inspected: no overflow/overlap/footer
  intrusion; Russian layer and Cyrillic spacing clean on every page.

## SHA-256

- `2026-w52-ja-ru.text.md` 39,823 B
  `9cf3448deee4e220172f7c88fa19dca2f5bf98cf16f8418bfde591ab5c3fc65f`
- `Lucerna-VOL9-ja-ru.pdf` 878,120 B
  `14d0079286ea296fe55cb014e875631b24115f9c5fe593079f9cfac609ca86b0`
- `Lucerna-VOL9-ja-ru.web.pdf` 1,519,537 B
  `d007de109caa8ad404a5db1bdc1b3728a06b53f78eead2a2bf2b76af2f829a6e`
- `ABSTRACT.txt` 610 B
  `fdda6d9ec86a9b4a56521ba81387f369c0fb72a9bea70d35bf6c048c10c0fc23`

## Proofread record

Builder self-proofread round 1 complete (resumed builder, full
Russian layer + all 150 keys + dates + 8 cards), 2 defects found,
fixed and re-rendered, zero remaining issues; see
proofread-round1.md. Not self-certified FINAL — a fresh full
independent round is required before FINAL (SOP §8).

## Fix round (2026-12-15, independent round 1 NOT FINAL, 3 findings)

Russian layer only; Japanese core frozen. (1) P7 reader's-corner note
completed: «Пример редакции, не письмо читателя: оно и лучшая работа
не поступили, выйдут в VOL.10. Тема: «Мой иероглиф года».» (real
reader letter + best writing both missing, deferred to VOL.10).
(2) P8 Q96 note: «К апр. 2027 уже известно о 4 144 позициях»
(announced-through-April scope, stray + removed). (3) P7 golden
phrase: ««嵐» выбран, набрав 45 473 голоса.» Same-class sweep
(disclosure completeness / announced scope / Russian numeral
government over all numeral-bearing Russian strings): no further
findings. Rebuilt (run.py TOTAL 150, zero warnings), text.md
re-exported, all gates re-run fresh (occlusion 0/NEW 0, p8 CLEAN
150/150 keydiff 137-140, boxtitle 0 DEFECT, spill 0, ja-checks
kinsoku 0 / TO-FILL 5 / VOL.9 10, freeze added CJK 15 adjudicated
as before), clean re-render under atomic render lock (claimed
avail 1,235 MB ≥ 500; only own lock touched), print
jpeg-passthrough + font-dedup, web flate q80 (render diff mean
0.000076, max page 0.000213 ≤ 0.0005; print diff mean 0.000162,
max 0.000522 font-dedup class), pdftotext print = web = raw
60,203 B byte-identical, pdffonts JP faces only (no SC), P7/P8
cards visually inspected clean. A fresh full independent
proofread round is still required before FINAL.
