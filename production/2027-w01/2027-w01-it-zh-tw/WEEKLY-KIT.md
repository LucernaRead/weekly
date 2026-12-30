# WEEKLY-KIT — La Lucerna · 義大利語週報 VOL.11 · 繁體中文講解 (it-zh-tw)

- Target it, reader native zh-tw, slug it-zh-tw, week 2027-01-04–2027-01-10, VOL.11, 8 pages, A2–B2.
- Fan-out of core-it FINAL; core text SHA 575fa8f75f267a6ce8988241d8f33d84426c72351a03288a77dac60560ce266b (49,869 B) verified unchanged; core print c5901722efd92e69d566779d5cf0ceeb2af6675762c435895c5bea0bb3c1c6d9, web ba5d545a18028941c9ac2281ab36ded46e343dfe1dd10cf80e669022e0ff47ab, ABSTRACT 9c540c9c53fd41f6c2a8d0e5f1e30d720ba9ff8e03da6766eb8538111d5571ce (core KIT §8).
- Italian core layer unchanged; explanation layer native Traditional Chinese (Taiwan usage: 義大利語/週報/講解/折扣季/刷卡), written independently, zh-cn edition not consulted; every vocab entry carries a Traditional gloss. Masthead pairing visible: 義大利語週報 VOL.11; footer 正文義大利語 講解繁體中文.
- Trend/facts: core KIT + hidden_files/w01/trend-it.md; no new facts. Weekdays date -d Europe/Rome: 4 Mon – 10 Sun Jan 2027.
- Translation via count-verified map (scratch-fanout-it-zh-tw/map.json, 270 entries / 517 replacements, two-phase apply) + layout fixes (P3 exercises rule ey 1620→1730, P5 box title 數字看青年→青年數字). svglib.py = 2027-w01 fr-zh-tw layer verbatim (TC face index 3, kern-off measure, kinsoku, D2 trailing-space advance, Latin→CJK junction pad). Builds in scratch copy; outputs copied to edition dir.
- Exercises 150 (P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38; A2 46, B1 71, B2 33; 完成句子 62, 單選 61, 配對 12, 重組句子 7, 是非題 3, 找錯誤 4, 寫作 1, model 89 words). Answer notes all Traditional Chinese.
- Images/licences as core KIT/assets/CREDITS.md; captions/credits Traditional Chinese.
- TO-FILL: 8 literal markers / 6 groups preserved verbatim (core KIT §7): Lotteria Italia winning tickets (P1, 6 Jan night); cinema box-office (P3, after 10 Jan); Serie A 18ª/19ª results+standings (P4, after 7/10 Jan); sci Val di Fassa/Adelboden (P4, after 9–10 Jan); SuperLega 14ª (P4, after 10 Jan); manovra Senate vote + Gazzetta Ufficiale (P6, by 31 Dec 2026). Grep text/print/web = 8/8/8; no answer depends on them.

## Build reproduction
```
# scratch copy build, render under render.lock.d + memory gate >=500MB
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <scratch>/web-raw.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw> <print-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> La-Lucerna-VOL11-it-zh-tw.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> La-Lucerna-VOL11-it-zh-tw.web.pdf
```
ABSTRACT.txt single line, no ASCII double quotes.

## Measurements
- run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE. P8-keys ends y=2484/2552.
- freeze baseline 8/8 core SVGs byte-identical, core unchanged. freeze diff: added CJK 3,045 chars = Traditional explanation layer; added Latin 444 strings are rewrap fragments.
- p8 compare --target it --total 150: CLEAN, noted 150/150, missing=[] extra=0 uncertain=[] keydiff=[]. P8 min answer font 9.75pt; last answer baseline 1902.3pt, footer 1968.0pt.
- occlusion 0 flags (selftest 6 classes fired); boxtitle 28 titles/314 body lines 0 DEFECT/0 OBSERVE/1 marginal; spill 29 boxes 0 SPILL/122 OBSERVE.
- pdftotext -layout print vs web byte-identical (107,835 B each). Render mean-abs-diff vs raw worst page: print 0.000033, web 0.000231 (≤0.0005). Print 785,070 B (<1MB), web 895,305 B, 8 pages 1462.5×2025pt.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK TC only, no SC, emb=yes.
- 8 cards viewed in full (twice; final render): no overflow/overlap/footer intrusion/tofu; badge P1, footer pairing every page; Latin↔CJK junction pad visible.
- Render lock atomic mkdir+owner.txt, own lock released: claimed try=282 avail=1133MB 2026-12-28T20:38:44Z (first render, superseded svglib); final try=294 avail=1602MB 20:48:37Z, released 20:49:53Z.

## Files & SHA256
- 2027-w01-it-zh-tw.text.md — 50,007 B — a9e7599b01557541d02c7d329b08109720db124506c4d062089b5429fb07b023
- La-Lucerna-VOL11-it-zh-tw.pdf — 785,070 B — 8b1270abbc3b081624d91e25fee31dbb25db52667f50110969694859f75d6c0c
- La-Lucerna-VOL11-it-zh-tw.web.pdf — 895,305 B — 002aad03b93a68b17ae35c2c7de75ae0b5dd8486041d8182efaaac3e9da8066a
- ABSTRACT.txt — 422 B — aa3f15068791c84a2bb1fbf25779af88c4160eb9ce4c0bee49d22b7badf27bfa

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
Not inserted/published; no git; index.json untouched.
