# WEEKLY-KIT — La Lucerna · Italian Weekly VOL.11 · Japanese (ja) explanations

- Target it, reader native ja, slug it-ja, week 2027-01-04–2027-01-10, VOL.11, 8 pages, A2–B2.
- Fan-out of core-it (FINAL, proofread-round3-independent zero findings).
  Core four SHA recomputed and unchanged: text
  575fa8f75f267a6ce8988241d8f33d84426c72351a03288a77dac60560ce266b (49,869 B);
  print c5901722efd92e69d566779d5cf0ceeb2af6675762c435895c5bea0bb3c1c6d9 (454,004 B);
  web ba5d545a18028941c9ac2281ab36ded46e343dfe1dd10cf80e669022e0ff47ab (351,490 B);
  ABSTRACT 9c540c9c53fd41f6c2a8d0e5f1e30d720ba9ff8e03da6766eb8538111d5571ce (331 B).
  Italian core layer unchanged; explanation layer native Japanese throughout.
  Masthead pairing visible: イタリア語週刊 VOL.11; footer 本文はイタリア語 解説は日本語.
- Trend/facts: core KIT + hidden_files/w01/trend-it.md; no new facts in fan-out.
  Weekdays re-verified date -d Europe/Rome: 4 Mon – 10 Sun Jan 2027.
- Translation via count-verified map (scratch-fanout-it-ja/map.json, 270 entries /
  517 replacements, two-phase apply_map.py) + layout fixes (P1/P5 box titles
  shortened, P3 exercises rule moved ey 1620→1730, P6 side box 640→680 and
  second box 866→906, P4 match definition shortened). svglib.py = W53 it-ja
  verbatim (JP TTC face 0, kern-off measure, kinsoku, D2 trailing-space
  advance, Latin→CJK junction pad). Builds run in scratch copy with OUT
  repointed; outputs copied to edition dir.
- Exercises 150 (P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38;
  A2 46, B1 71, B2 33; 文を完成させなさい 62, 選択問題 61, 語彙の組み合わせ 12,
  並べ替えなさい 7, 正誤問題 3, 誤りを見つけなさい 4, 作文 1, model 89 words).
  Answer notes all Japanese; writing key （自由なテーマ、モデル文は下）.
- Images as core, licences as core KIT/assets/CREDITS.md; captions/credits Japanese.
- TO-FILL: 8 literal markers / 6 groups preserved verbatim (core KIT §7):
  Lotteria Italia winning tickets (P1, due 6 Jan night); cinema box-office
  ranking (P3, after 10 Jan); Serie A 18ª/19ª results + standings (P4,
  after 7/10 Jan); sci Val di Fassa/Adelboden results (P4, after 9–10 Jan);
  SuperLega 14ª results (P4 programme, after 10 Jan); manovra Senate final
  vote + Gazzetta Ufficiale date (P6, by 31 Dec 2026). Grep text/print/web = 8/8/8.

## Build reproduction
```
# build in scratch copy (OUT repointed), render under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <scratch>/web-raw.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw> <print-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> La-Lucerna-VOL11-it-ja.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> La-Lucerna-VOL11-it-ja.web.pdf
```
ABSTRACT.txt single line, no ASCII double quotes.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE. P8-keys ends y=2484/2552.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity unchanged.
  freeze.py diff core→edition: added CJK 3,945 chars = Japanese explanation
  layer (ja reader; strict-cjk is for zh/ja target editions); added Latin
  412 strings are rewrap fragments at CJK boundaries.
- p8.py compare --target it --total 150: CLEAN, noted 150/150 both,
  missing=[] extra=0 uncertain=[] keydiff=[]. P8 min answer font 9.75 pt;
  last answer baseline 1902.3 pt, footer 1968.0 pt.
- occlusion_audit: 0 flags (selftest 6 classes fired). boxtitle_check:
  28 titles, 328 body lines, 0 DEFECT / 0 OBSERVE. spill_sweep: 29 boxes,
  0 SPILL / 123 OBSERVE.
- pdftotext -layout print vs web byte-identical (112,135 B each).
  Render mean-abs-diff vs raw worst page: print 0.000024, web 0.000207 (≤0.0005).
  Print 714,997 B (<1 MB), web 834,864 B, both 8 pages 1462.5×2025 pt.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif
  CJK JP only, no SC/TC/KR, emb=yes.
- 8 cards viewed in full: no overflow/overlap/footer intrusion, no tofu;
  badge pairing P1, footer pairing every page.
- Render lock (atomic mkdir + owner.txt, own lock released each time):
  claimed try=12 avail=1386MB 2026-12-28T18:07:30Z; try=5 avail=1218MB
  18:11:34Z; final try=31 avail=3813MB 18:20:56Z, released 18:22:05Z.

## Files & SHA256
- 2027-w01-it-ja.text.md — 52,762 B — b0503df72361f9fdbe8f294c034fbb0190c38b3c5d4d1706c03a4bde481d2331
- La-Lucerna-VOL11-it-ja.pdf — 714,997 B — 76c43db4aa0eb2f02961ba555c8c0ce16845d572be3f6348ea6a81240abb8831
- La-Lucerna-VOL11-it-ja.web.pdf — 834,864 B — fbcdf005bdd9d68dd06beae2a661406a6d99e94432fdf1469dcea672485e1236
- ABSTRACT.txt — 455 B — 555df673af2b7b9fa855b537247f8d34152d6d81093207babc691ad6b74eba2a

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
Not inserted/published; no git; index.json untouched.
