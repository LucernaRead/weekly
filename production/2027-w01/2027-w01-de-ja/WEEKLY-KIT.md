# WEEKLY-KIT — 2027-w01-de-ja (VOL.11)

German target × Japanese reader edition, issue dates 2027-01-04–01-10.
Fan-out of core-de; core German layer untouched, explanation layer fully
Japanese (native-written, 敬体 as W53 de-ja). Trend/facts: core KIT +
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/trend-de.md`.
Contents, exercise stats, image licences, TO-FILL list (12 items /
18 markers) and W53 promise fulfilment: identical to core-de KIT
§2/§4/§5/§6; TO-FILL markers retained verbatim (18 in text/print/web).
Weekdays re-verified `TZ=Europe/Berlin date -d`: 2027-01-04 Mon …
2027-01-10 Sun.

Core four SHA-256: text
1da8cb8ec410f05b2cb570114b047eb148cfd18da2f470ed91324ae9fb4e0b90
(44,951 B), print f4eb55d859211334d94acd662ed7ba4c1d2ea422296da7b0930b61beb44e42a8
(638,947 B), web 6a8c17f5b3b367e3b67c6457ef79594c3e0e71b2e02cce97a5ae8c1ca7458ad9
(352,228 B), ABSTRACT 71c1aab40b8de41a877f3b1d557e3ca8460a0dad325c37d6757380332c9306e4
(374 B). All four re-hashed at start, match.

Japanese furniture from W53 de-ja (VOL.10→11): ドイツ語週刊 VOL.11
3つの州は祝日 / ドイツ語テキスト・日本語解説 — 日本語話者向けエディション /
footer ドイツ語テキスト　日本語解説 + N / 8 ページ / 答えは8ページ /
Nページ参照 / 選択: / MUSTER　模範文 (100語) / すべての答えと短い解説
(1–8ページ) / gloss prefix 注 — . Types: 穴埋め 55 / 選択問題 52 /
文の組み立て 13 / 書き換え 4 / 正誤問題 8 / 組み合わせ 12 / 対話 5 /
作文 1. Registry vs core: n/page/level identical 150/150, key diff
only [150] (自由課題, reader-language writing key), note diffs 98
(Japanese answer notes). No translation exercises in this core.
Gloss headwords 30/30 present in core German text.

Fonts: svglib.py ported verbatim from W53 de-ja (JP face TTC index 0,
_D5_READER="cjk", kern-off CJK measurement, kinsoku small-kana NO_START,
D2 trailing-space advance). pdffonts print/web: Noto Serif/Sans CJK
**JP only**, no SC/TC/KR, all embedded/subset/ToUnicode.

## Build reproduction

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`;
tools in `/home/hatch/workspace/weekly-git/tools/`. Translation via
scratch `hidden_files/w01/scratch-fanout-de-ja/map.json` (168 literal
rules, 399 replacements, two-phase count-verified apply_map.py) +
fix1.py (12 note shortenings) + fix2.py (P6 chart labels restored to
core German 8/5 Länder after note-rule overreach, caught on card).
Build ran in scratch copy (`scratch-fanout-de-ja/build/`), outputs
copied back. In this directory:

```
<venv> run.py            # 8 SVGs, TOTAL 150, no overflow warnings
<venv> dump_reg.py       # reg.json + 2027-w01-de-ja.text.md
<venv> verify.py         # style/verbatim/headline/MUSTER/TO-FILL audit
<venv> <tools>/freeze.py baseline --build ../core-de --core-svg ../core-de/svg --out <scratch>/freeze-baseline
<venv> <tools>/freeze.py diff --core-svg ../core-de/svg --edition-svg svg
<venv> <tools>/occlusion_audit.py svg/ --json gates/occlusion.json
<venv> <tools>/boxtitle_check.py .
<venv> <tools>/spill_sweep.py .
<venv> <tools>/p8.py compare --core-dir ../core-de --edition-dir . --target de --total 150
# render under the shared render lock (tools/render.lock.d), memory gate
# available >= 500 MB:
<venv> render.py         # cards/*.png + print PDF (raw, Flate images)
<venv> <tools>/webpdf.py svg/ <scratch>/raw-web.pdf
<venv> <tools>/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-q80.pdf
<venv> <tools>/font_dedup.py <scratch>/print-q80.pdf Die-Lucerna-VOL11-de-ja.pdf
<venv> <tools>/flate_to_jpeg.py --quality 80 <scratch>/raw-web.pdf Die-Lucerna-VOL11-de-ja-web.pdf
```

## Measurements (2026-12-28)

- run.py: TOTAL 150; zero FLOW OVERFLOW / HEAD TOO WIDE warnings.
- verify.py rc=0; by page {1:10, 2:18, 3:18, 4:18, 5:18, 6:18,
  7:12, 8:38}; levels A2 69 / B1 68 / B2 13; numbering continuous;
  SVGs byte-identical on rerun; SOP §1.1 style audit pass; P7 verbatim
  8/8 at 2×; forbidden strings none (incl. HINWEIS / ERKLÄRUNGEN AUF
  DEUTSCH / Antworten auf Seite 8 / CJK SC); real CJK on all 8 pages;
  headline 36/56; Japanese footer + N/8ページ 8/8; MUSTER 模範文
  (100語) = 100 words; min fonts P8 13.0 SVG = 9.75 pt floor, others
  11.625–12.75 pt; TO-FILL markers 18.
- freeze baseline: 8/8 core SVGs byte-identical, core integrity OK.
  freeze diff vs core: added CJK 2,403 chars = Japanese explanation
  layer (reader ja; --strict-cjk is for zh/ja target editions);
  added Latin 214 strings adjudicated run fragments at CJK
  boundaries; source-level changed lines vs core are exactly the
  de-en explanation set (fix2 restored the only two exceptions).
- occlusion_audit rc=0: selftest OK (6 planted classes fired),
  `svg/: 0 flags`.
- boxtitle_check rc=0: 31 titles, 305 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal.
- spill_sweep rc=0: 32 boxes, 87 candidates, 0 SPILL, 87 OBSERVE.
- p8 compare CLEAN: core 150 = edition 150 noted, missing=[],
  extra=0, uncertain=[], keydiff=[150] (writing key in Japanese).
- Print PDF 783,074 B (<1 MB); web PDF 709,679 B; both 8 pages
  1462.5×2025 pt; pdftotext print = web byte-identical (46,765 B),
  TO-FILL 18 each. Render mean-abs-diff raw vs final worst page:
  print 0.000120, web 0.000359 (both ≤0.0005).
- P8 last answer baseline y=2554.18 (footer line 2596, footer 2624);
  answer min font 9.75 pt.
- Render lock claimed atomically (mkdir + owner.txt) three times
  (avail 4574/2804/3424 MB, ≥500 MB gate), own lock released each
  time after marker check; foreign locks never touched. One render
  attempt died on disk quota (EDQUOT) mid-pipeline; own scratch raws
  freed, pipeline re-run clean under lock.
- 8 cards viewed in full (P6 re-viewed after fix2): no
  overflow/overlap/footer intrusion; JP glyph forms correct;
  badge/footer pairing visible every page; CJK↔Latin seams clean.
- ABSTRACT.txt: Japanese single line, no ASCII double quotes, 574 B;
  frame 今週の話題を素材にした150問の練習.
- SHA-256 / bytes:
  - 2027-w01-de-ja.text.md — bd2631e0bba280005a4e6807e0c19040dc80fd4329d4d9060d49df70365b3d87 — 46,050 B
  - Die-Lucerna-VOL11-de-ja.pdf — 5c01a5e39fc41b098dc19fde7365d728465683ff922537736f6b959580c199d2 — 783,074 B
  - Die-Lucerna-VOL11-de-ja-web.pdf — d44df01ba2bbee54ccb95446faaf926710a673068ebd1bdea22f22af52df146f — 709,679 B
  - ABSTRACT.txt — bb01e8f9cd9db58c36ecb021ff8b4ca11cdd1727d2386d217ec7919776b691af — 574 B

## Proofread record

Builder self-proofread round 1: `proofread-round1.md` (1 defect found
and fixed: P6 chart labels; rebuilt, gates re-run, re-rendered under
lock, P6 card re-viewed). **Not FINAL** — independent proofreading
round required before insert. TO-FILL fills (12 items / 18 markers,
29 Dec–10 Jan) each need re-proof of touched pages.
Not published: no insert/commit/push, index.json untouched.
