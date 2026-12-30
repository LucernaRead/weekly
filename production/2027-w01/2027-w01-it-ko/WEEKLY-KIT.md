# WEEKLY-KIT — La Lucerna · Italian Weekly VOL.11 · Korean (ko) explanations

- Target it, reader native ko, slug it-ko, week 2027-01-04–2027-01-10, VOL.11, 8 pages, A2–B2.
- Fan-out of core-it (FINAL). Core text SHA recomputed and unchanged:
  575fa8f75f267a6ce8988241d8f33d84426c72351a03288a77dac60560ce266b (49,869 B);
  print c5901722efd92e69d566779d5cf0ceeb2af6675762c435895c5bea0bb3c1c6d9 (454,004 B);
  web ba5d545a18028941c9ac2281ab36ded46e343dfe1dd10cf80e669022e0ff47ab (351,490 B);
  ABSTRACT 9c540c9c53fd41f6c2a8d0e5f1e30d720ba9ff8e03da6766eb8538111d5571ce (331 B).
  Italian core layer unchanged; explanation layer native Korean throughout,
  every glossed term carries a Korean gloss (no bare word lists).
  Masthead pairing visible: 이탈리아어 주간지 VOL.11; footer 텍스트는 이탈리아어 해설은 한국어.
- Trend/facts: core KIT + hidden_files/w01/trend-it.md; no new facts in fan-out.
  Weekdays re-verified date -d Europe/Rome: 4 Mon – 10 Sun Jan 2027.
- Translation via count-verified map (scratch-fanout-it-ko/map.json, 274 entries /
  521 replacements, two-phase apply_map.py) + title shortenings (P1 목차,
  P5 GIOVANI 청년, I GIOVANI IN NUMERI 숫자) after boxtitle/occlusion flags.
  svglib.py = it-ja layer with KR TTC face (index by name), Noto Serif/Sans CJK KR
  families, kern-off wrap measure, drawn advance = max(kern-off, per-glyph
  rounded sum) (round2 D2c, de-ko parity), D2d Hangul junction ink-gap guard
  (replaces proportional junction pad), D2 trailing-space advance, Hangul
  eojeol wrap. Builds run in scratch copy; outputs copied to edition dir.
- Exercises 150 (P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38;
  A2 46, B1 71, B2 33; 문장을 완성하세요 62, 객관식 61, 단어 짝짓기 12,
  문장 만들기 7, 참 거짓 판단 3, 오류 찾기 4, 쓰기 1, model 89 words).
  Answer notes all Korean; writing key (자유 주제, 모범 글은 아래에).
- Images as core, licences as core KIT/assets/CREDITS.md; captions/credits Korean.
- TO-FILL: 8 literal markers / 6 groups preserved verbatim (core KIT §7):
  Lotteria Italia winning tickets (P1, due 6 Jan night); cinema box-office
  ranking (P3, after 10 Jan); Serie A 18ª/19ª results + standings (P4,
  after 7/10 Jan); sci Val di Fassa/Adelboden results (P4, after 9–10 Jan);
  SuperLega 14ª results (P4 programme, after 10 Jan); manovra Senate final
  vote + Gazzetta Ufficiale date (P6, by 31 Dec 2026). Grep text/print/web = 8/8/8.

## Build reproduction
```
# build in scratch copy, render under render.lock.d + memory gate >=500MB
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <scratch>/web-raw.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw> <print-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> La-Lucerna-VOL11-it-ko.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> La-Lucerna-VOL11-it-ko.web.pdf
```
ABSTRACT.txt single line, no ASCII double quotes.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE. P8-keys ends y=2484/2552.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity unchanged.
  freeze.py diff core→edition: added CJK 3,623 chars = Korean explanation layer
  (ko reader, adjudicated per string class); added Latin 397 strings are
  rewrap fragments at CJK boundaries.
- p8.py compare --target it --total 150: CLEAN, noted 150/150 both,
  missing=[] extra=0 uncertain=[] keydiff=[]. P8 min answer font 9.75 pt;
  last answer baseline 1902.3 pt, footer 1968.0 pt.
- occlusion_audit: 0 flags (selftest 6 classes fired). boxtitle_check:
  36 titles, 437 body lines, 0 DEFECT / 0 OBSERVE. spill_sweep: 29 boxes,
  0 SPILL / 152 OBSERVE.
- pdftotext -layout print vs web byte-identical (111,108 B each).
  Render mean-abs-diff vs raw worst page: print 0.000033, web 0.000231 (≤0.0005).
  Print 517,296 B (<1 MB), web 758,173 B, both 8 pages 1462.5×2025 pt.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif
  CJK KR only, no SC/TC/JP, emb=yes.
- 8 cards viewed in full: no overflow/overlap/footer intrusion, no tofu;
  badge pairing P1, footer pairing every page.
- Render lock (atomic mkdir + owner.txt, own lock released): claimed try=14
  avail=1053MB 2026-12-28T20:39:35Z, released 20:41:01Z (round2 fix rebuild).
  Memory gate held (>=500MB).

## Files & SHA256
- 2027-w01-it-ko.text.md — 52,896 B — 86ccf0b3fbc1b44b4e84c4ea3a2763bea6b9834ac664ee09731baeab95bc4244
- La-Lucerna-VOL11-it-ko.pdf — 517,296 B — 594b9e9f409fffaf7b57e8cd024f183cd5db33b45b817cdb6e0b876c2caec913
- La-Lucerna-VOL11-it-ko.web.pdf — 758,173 B — 354208450e6015b77f1eff54e3076fe96c3c268abe2098b389a184c7c289f2ed
- ABSTRACT.txt — 401 B — 893d5648057cee9957d1b999ea3d522629900d3463848486a6dc65f6370c916f

## Proofread
proofread-round1.md: builder self-check (not FINAL).
proofread-round2.md: independent NOT FINAL, 4 classes (footer/P8 eojeol spaces
eaten, junction spaces/particle detachment, ABSTRACT phrasing) — fixed, see
FIX-LOG.md; full gates re-run. Awaiting independent re-proofread (not FINAL).
Not inserted/published; no git; index.json untouched.
