# WEEKLY-KIT — La Lucerna · Italian Weekly VOL.11 · Russian (ru) explanations

- Target it, reader native ru, slug it-ru, week 2027-01-04–2027-01-10, VOL.11, 8 pages, A2–B2.
- Fan-out of core-it. Core four SHA recomputed and verified against dispatch:
  text 575fa8f75f267a6ce8988241d8f33d84426c72351a03288a77dac60560ce266b (49,869 B);
  print c5901722efd92e69d566779d5cf0ceeb2af6675762c435895c5bea0bb3c1c6d9 (454,004 B);
  web ba5d545a18028941c9ac2281ab36ded46e343dfe1dd10cf80e669022e0ff47ab (351,490 B);
  ABSTRACT 9c540c9c53fd41f6c2a8d0e5f1e30d720ba9ff8e03da6766eb8538111d5571ce (331 B).
  Italian core layer unchanged; explanation layer Russian throughout; masthead/footer
  badge «ИТАЛЬЯНСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.11 ТЕКСТЫ НА ИТАЛЬЯНСКОМ ОБЪЯСНЕНИЯ НА РУССКОМ».
- Trend: core trend file hidden_files/w01/trend-it.md (Epifania/Befana Wed 6 Jan,
  saldi from Tue 5 Jan, Lotteria Italia, Serie A 18ª/19ª, Val di Fassa skiing,
  January exams, Sanremo 2027, manovra 2027); no new trend research for the
  fan-out, explanation layer only. Weekdays re-verified with date -d Europe/Rome:
  4 Mon – 10 Sun Jan 2027.
- Translation via count-verified map (scratch-fanout-it-ru/map.json, 272 entries /
  519 replacements, two-phase apply_map.py) plus layout fixes: shortened bylines/
  glosses/notes, two box titles reverted to Italian-only (IN QUESTO NUMERO,
  I GIOVANI IN NUMERI), P8-keys line-height cap 1.08 (W53 it-ru precedent),
  svglib.py ported from W53 it-ru (serif Cyrillic -> Noto Serif, Cyrillic-seam
  space widening, _D5_READER="ru"). Build run in scratch copy (OUT repointed),
  artifacts copied to the edition dir; run.py not run in the edition dir.
  All 150 answer notes in Russian (grammar examples keep the Italian example
  with Russian framing).
- Exercises 150 (P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38;
  A2 46, B1 71, B2 33; Заполните пропуск 62, Выберите ответ 61, Соедините пары 12,
  Порядок слов 7, Верно или неверно 3, Найдите ошибку 4, Письмо 1, model 89 words).
- Images as core, licences as core KIT/assets/CREDITS.md (Duomo CC0, Trieste shop
  PD, Pinelli Befana CC0, Sailer 1956 PD, Mina 1960 PD, Manzoni/Hayez PD,
  Vermeer PD); captions and credits in Russian.
- TO-FILL: 8 literal markers preserved verbatim in 6 groups (core KIT §7 list):
  Lotteria Italia winning tickets (P1, due 6 Jan night); cinema box-office ranking
  (P3, after 10 Jan); Serie A 18ª/19ª results + standings (P4, after 7/10 Jan);
  sci Val di Fassa/Adelboden results (P4, after 9–10 Jan); SuperLega 14ª results
  (P4 programme, after 10 Jan); manovra Senate final vote + Gazzetta Ufficiale
  date (P6, by 31 Dec 2026). Grep: text.md 8, pdftotext print 8, web 8. None filled.

## Build reproduction
```
# sources in /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-it-ru
# build in a scratch copy (OUT is __file__-relative):
cp -r <edition>/*.py <edition>/assets <scratch>/build/
cd <scratch>/build
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL11-it-ru.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print> <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web> <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py  # registry + text.md export
```
ABSTRACT.txt single line, no ASCII double quotes.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE. P8-keys ends
  y=2455/2552; P6-ex 2515/2580; P1-quiz 2491/2540.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hash clean.
  freeze.py diff core→edition: added CJK = 34 chars, all U+3000 fullwidth
  furniture separators, no CJK glyphs; removed strings are the Italian
  explanation layer only.
- p8.py compare: CLEAN, noted 150/150 both, missing=[] extra=0 keydiff=[].
  P8 answer min font 9.75 pt; last answer baseline 1900.4 pt, footer 1968.0 pt
  (PyMuPDF, print PDF).
- occlusion_audit: 0 flags (selftest 6 classes fired). boxtitle_check: 26 titles,
  297 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep: 29 boxes,
  0 SPILL / 100 OBSERVE.
- pdftotext -layout print vs web byte-identical (120,753 B each), unchanged by
  flate_to_jpeg q80. Print PDF 749,344 B (<1 MB), web 640,908 B, both 8 pages
  1462.5×2025 pt.
- pdffonts web: Newsreader + UnifrakturMaguntia + Noto Sans + Noto Serif subsets
  embedded (Cyrillic explanation layer), CJK subsets for fullwidth separators
  only; no tofu on cards. Latin/Cyrillic seam spaces visually checked on P8
  (seam widening active; five answer notes rephrased Russian-first to avoid
  long Latin runs before Cyrillic).
- 8 cards viewed: no overflow/overlap/footer intrusion; badge pairing and
  ОБЪЯСНЕНИЯ НА РУССКОМ footer on every page; images credited, PD/CC0 retained.
- Render lock claimed by this builder (atomic mkdir, owner.txt, own lock
  released each time; memory gate ≥500 MB held): first render claimed
  2026-12-28T18:30:42Z avail=4505MB, released 18:31:21Z; final render+webpdf
  claimed 18:54:57Z avail=3404MB, released 18:55:51Z; round2-fix render
  claimed 19:04:22Z avail=3684MB, released 19:06:03Z.

## Files & SHA256
- 2027-w01-it-ru.text.md — 57,314 B — 0b3dd3ec1b0669eb1231b4bc0b4077647d8943954580191b3b9903edb3db0f84
- La-Lucerna-VOL11-it-ru.pdf — 749,344 B — 200e1b3a114b2f30ec092230b6a5c4630559948192cf2f5d2405edac7c57d1e5
- La-Lucerna-VOL11-it-ru.web.pdf — 640,908 B — f3fc7b0b82952ddbde81a6e38e09fc372ce97abdfb18c42ba5754e16a6e3ba06
- ABSTRACT.txt — 600 B — e78819fd76c16a8af14b9287f385650ef190168682ef617724f4b066745e8193

## Proofread
proofread-round1.md: builder self-check. proofread-round2.md: independent, 1 issue
(P3 gloss box had Italian terms with no Russian glosses) — fixed 2026-12-28:
Russian glosses added in the other boxes' format (la custode (смотрительница) ·
il cimitero (кладбище) · la trincea (траншея) · l'anteprima (предпоказ) ·
smontare l'albero (разбирать ёлку)); gloss box moved to after P3 para 4 (where
all five terms have appeared) so the longer box stays in-column (P3-main ends
y=1485/1560; in place it jumped a column and crossed the exercises rule).
Same-class sweep: all other gloss/bridge boxes carry Russian; exercise word
lists are prompts with Russian instructions. Core Italian unchanged. Full gates
re-run green (see FIX-LOG.md). Awaiting independent re-proofread (not FINAL).
No git/publish/insert actions taken; index.json untouched.
