# WEEKLY-KIT — Die Lucerna · 德语周报 VOL.9 · 简体中文讲解 (de-zh-cn)

- Target de, reader native zh-cn, slug 2026-w52-de-zh-cn, week 2026-12-21–2026-12-27,
  VOL.9, 8 pages, A2–B2, 150 exercises.
- Fan-out of core-de. Core four SHA recomputed at takeover and match core KIT §7:
  text e27a13ed94e0345bae5d9cda3cc24cf24700fd57c593828e15cc60acea6688b3 (44,627 B);
  print bd8ed9bc25dba0986ffa5af7bb1018a936f36d15c6c0adde4d206ef83833011a (602,160 B);
  web bdc708144bc23037cc1ee97a1b94b7b764a1b00280e4288c34c5f30a78527974 (312,986 B);
  ABSTRACT 4ba68580fa49c55ec44aacae436c970ce7bb1a26896cddce09bf80562f92cb71 (295 B).
  Core not modified. Core KIT status at takeover: fix round 3 done, awaiting
  independent re-proofread (not self-certified FINAL there either).
  TO-FILL 10 literal markers preserved verbatim (core KIT §5:
  1 Bundesrat 18 Dec P6; 2 Handball-EM 20 Dec P4; 3 Bundesliga MD14 20 Dec P4;
  4 Darts 19./23. Dec P4; 5 Sportler des Jahres 20 Dec P4; 6 Deutschland singt
  attendance 23 Dec P1; 7 Heiligabend weather 24 Dec P2; 8 Jumanji box office
  28 Dec P3; 9 Christmas chart #1 28 Dec P5; 10 reader letters before VOL.10 P7).
  Grep: text.md 10, pdftotext print 10, web 10.
- Takeover note: predecessor builder was killed by drain after translating the
  explanation layer (map.json literal rules, two-phase apply_map.py count-verified),
  gating (freeze baseline/diff, p8, occlusion, boxtitle, spill all green) and
  writing ABSTRACT, but before rendering (no cards/PDFs). This takeover re-read
  the full text export (2,206 lines), fixed four Simplified Chinese glosses
  (see proofread-round1.md), rebuilt, re-gated, rendered and compressed.
- German core frozen: registry vs core n/page/level/key identical 150/150;
  types translated only （完形填空 55 / 选择题 52 / 造句 13 / 改写 4 / 判断对错 8 /
  词语配对 12 / 对话 5 / 写作 1), 84 answer notes translated to Simplified Chinese.
  P8 compare CLEAN, keydiff [].
- Explanation layer all Simplified Chinese native-written (never converted from
  Traditional): bridges, glosses （译注｜), vocab boxes, UND SIE, instr/type labels,
  captions, P7 quote glosses + Fehlerklinik notes, furniture
  （德语周报 VOL.9 德国一起唱 / 正文德语 讲解简体中文 / 为中文读者编写的版本）,
  footer 正文德语　讲解简体中文 + 第N版／共8版. Section bands (LEBEN/KULTUR/SPORT/
  JUGEND/VERTIEFUNG/SPRACHE + subtitles) byte-identical to core; P8 band adds
  练习与答案 / 期末测验 / 全部答案见本页下方.
  Defect classes checked: shorten qualifiers kept （热红酒平均约4,60欧元 with 2026;
  Pflege 最高3.539欧元/12月31日前； Q41 约1.000); Euro clinic (no -s after numerals,
  ein Euro/fünf Euro, die Euros colloquial) and Pfand gloss （杯子押金，退杯时退还，
  不是酒价的一部分）; Sternsinger chalk 20/27 = new year 2027, stars = Star of
  Bethlehem (core fix-round-3 wording); Adventskranz caption 三支紫色蜡烛和一支
  粉色蜡烛——四支都已点燃 matches printed crop (four flames viewed on P1 card);
  Grundform bridges 括号中是原形 (P4 comparative, P6 verb forms).
- Fonts: svglib _D5_READER=cjk, Noto Serif/Sans CJK SC faces only for the reader
  layer (SC index, never TC/JP/KR), Latin in Newsreader. pdffonts print/web:
  Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC embedded subsets.
  CJK↔Latin junctions viewed on all 8 cards: no overlap/tofu (fullwidth
  punctuation sits tight by design; rawdict bbox gaps are a measurement artefact
  of the fullwidth cell, cards show clean ink separation).
- Images: core PD/CC0 set only, credits as core (assets/CREDITS.md).

## Build reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-de-zh-cn
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # reg.json + 2026-w52-de-zh-cn.text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print PDF, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw> <print-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> Die-Lucerna-VOL9-de-zh-cn.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> Die-Lucerna-VOL9-de-zh-cn.web.pdf
```

Web q85 was pre-authorized for this edition if q80 render diff exceeded 0.0005;
q80 measured worst page 0.000331, so q80 kept and q85 not used.

## Measurements / gates (final build, 2026-12-14)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  Flow ends: P1-headline 1841 (rule 1844, same as core, visually clear),
  P1-quiz 2486, P2-ex 2275, P3-ex 2141, P4-ex 2347, P5-ex 2132, P6-ex 2171,
  P7 col3 1454.5, P8-battery 1227, P8-keys 2280 (bottom 2560).
- verify.py rc=0: TOTAL 150, by page {1:10, 2:18, 3:18, 4:18, 5:18, 6:18,
  7:12, 8:38}, by level A2 69 / B1 68 / B2 13, numbering continuous,
  SVGs byte-identical on re-run, SOP 1.1 style audit True, P7 verbatim ≥2 each
  (phrase 1 = 3 incl. MUSTER), forbidden terms none (incl. HINWEIS /
  ERKLÄRUNGEN AUF DEUTSCH), CJK on all 8 pages, Traditional-only probe {},
  headline 25/56, Chinese footer + 第N版／共8版 8/8, top band no overlap,
  MUSTER 范文（100词） = 100 words, P8 min font 13.0 units = 9.75 pt.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hash
  unchanged. freeze.py diff core→edition rc=0: added CJK 2,026 chars =
  Simplified Chinese explanation layer; added Latin strings 206, adjudicated
  run fragments split at CJK boundaries (German headwords in glosses, numbers,
  furniture) — no new German core text; removed strings are the German
  explanation layer only.
- p8.py compare --total 150: CLEAN, noted 150/150 both, missing=[]
  extra_count=0 uncertain=[] keydiff=[]. P8 last content bbox bottom
  1971.7 pt / 2025 pt, min font 9.75 pt (PyMuPDF, web PDF).
- occlusion_audit.py: selftest OK (6 planted classes fired), 0 flags.
  boxtitle_check.py: 30 titles, 296 body lines, 0 DEFECT / 0 OBSERVE.
  spill_sweep.py: 32 boxes, 97 candidates, 0 SPILL / 97 OBSERVE.
- Dates/weekdays verified `TZ='Europe/Berlin' date -d`: 21 Dec Mon, 23 Dec Wed,
  24 Dec Thu, 25 Dec Fri, 27 Dec Sun, 29 Dec Tue, 1 Jan 2027 Fri,
  8 Jan 2027 Fri — all match print + ABSTRACT.
- pdftotext print vs web byte-identical 45,066 B (cmp clean), 10 TO-FILL each.
  Both PDFs 8 pages, 1462.5×2025 pt.
- Print PDF 779,774 B (<1 MB): raw 4,522,002 → flate q80 1,799,091 →
  font_dedup (4 CJK SC families merged) 779,774; render mean-abs-diff
  fat vs q80 worst page 0.000091, mean 0.000033 (≤0.0005).
- Web PDF 657,789 B: webpdf raw 1,267,767 → flate q80 657,789; render diff
  worst page 0.000331, mean 0.000131 (≤0.0005; q85 pre-authorization unused).
- 8 cards viewed: no overflow/overlap/footer intrusion; SC glyph forms correct;
  P1 Advent wreath three violet + one pink candle, four flames, matching
  caption; badge/footer pairing visible every page; images credited as core.
- Render lock: claimed atomically (mkdir + owner.txt
  `w52-fanout-de-zh-cn-takeover`) at tight poll after 462,952 tries,
  MemAvailable 1,361 MB at claim (≥500 MB gate), released own lock only after
  verifying marker; foreign locks never touched. (An earlier claim attempt
  was killed by tool timeout while still polling; no lock was held then.)
- ABSTRACT.txt: Simplified Chinese single line, no ASCII double quotes, 379 B.

## Files & SHA256

- 2026-w52-de-zh-cn.text.md — 44,421 B — c4f739e643894b2b84c9bcd44ccc24597409231a44c67ae3bc8407dbb9fae58d
- Die-Lucerna-VOL9-de-zh-cn.pdf — 779,774 B — 37190c533caaaf5632f89dc4a212a572b1a928087ca6061902abc31cf2606370
- Die-Lucerna-VOL9-de-zh-cn.web.pdf — 657,789 B — fcdab7635601e7a3b03279fff7a6151773c745b1d48127ab0eb8e25d1f7fe5d9
- ABSTRACT.txt — 379 B — 46c26948f828cb8faf03cc75f2db129618dad09a21b8b313464a63b1d11c3a85

## Proofread

proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
Not inserted/committed/pushed.
