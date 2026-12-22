# WEEKLY-KIT — Die Lucerna · 德语周报 VOL.10 · 简体中文讲解 (de-zh-cn)

- Target de, reader native zh-cn, slug 2026-w53-de-zh-cn, week 2026-12-28–2027-01-03,
  VOL.10, 8 pages, A2–B2, 150 exercises. Fan-out of FINAL core `core-de`
  (independent proofread round 4, FINAL). Build only; not published.
- Core four SHA recomputed at start, all match core KIT §8:
  text 4a2d001aa25a089023b79f84dbe7ff300118ce18c1c34dcfe34705ca25e76cea (45,249 B);
  print 1fd0321b740509c5484196a0be937334e4f797861cdfb6c418ea6128c1834fcb (642,022 B);
  web bcec307289b085da0109e4fe798c421e0589bd4ccfac2b99dddf592f6e744c44 (328,233 B);
  ABSTRACT f70b5c26f4d0eae1411c6328e20c1c2c03839838436d8902195c03f2586457e2 (314 B).
  Core not modified (freeze baseline re-hash unchanged).
- Reference editions: W52 `2026-w52-de-zh-cn` (furniture/ABSTRACT frame, VOL.9→10,
  gloss prefix 译注｜, footer 正文德语　讲解简体中文 + 第N版／共8版, type/instr labels,
  answer notes + captions translated to Simplified Chinese) and W53 `2026-w53-de-en`
  (explanation-layer inventory of this core). Excerpt for insert (donor de-en/de-es
  frontmatter, verbatim): "Am Montag springen die Frauen in Oberstdorf. Am 28. Dezember
  um 15.15 Uhr beginnt dort die Vierschanzentournee der Frauen — zum ersten Mal springen
  sie an allen vier Orten mit: Oberstdorf, Garmisch-Partenkirchen, Innsbruck und
  Bischofshofen." exercises=150.
- German core frozen: registry vs core n/page/level/key identical 150/150;
  types translated only （完形填空 55 / 选择题 52 / 造句 13 / 改写 4 / 判断对错 8 /
  词语配对 12 / 对话 5 / 写作 1), 91 answer notes carry Simplified Chinese.
  P8 compare CLEAN, keydiff [].
- Explanation layer all Simplified Chinese native-written (never converted from
  Traditional): bridges, glosses （译注｜), vocab boxes, UND SIE prompts, instr/type
  labels, captions + photo credits （照片：… — CC0/公共领域）, P7 toolbox/phrase
  glosses + Fehlerklinik notes, furniture （德语周报 VOL.10 女子跳四山 /
  德语正文　简体中文讲解 / 为中文读者编写的版本）, footer 正文德语　讲解简体中文
  + 第N版／共8版. Section bands and box titles byte-identical to core; P8 band adds
  练习与答案 / 期末测验 / 全部答案见本页下方. Qualifiers kept (e.g. caption
  摄于2021年新年，如每年午夜一样； gloss der Glücksbringer 据说能带来好运；
  gesetzt 种子名单中有固定编号； 556 Milliarden，即5560亿； note 每季393欧元）.
  Traditional-only probe {} in SVG and .text.md; no German explanation residue
  (HINWEIS / ERKLÄRUNGEN AUF DEUTSCH / Antworten auf Seite 8 absent).
- Fonts: svglib _D5_READER=cjk, Noto Serif/Sans CJK SC faces only for the reader
  layer (SC index auto-detected, never TC/JP/KR), Latin in Newsreader.
  pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC
  embedded subsets only. CJK↔Latin junctions viewed on all 8 cards: no
  overlap/tofu.
- Images: core PD/CC0 set only, credits as core (assets/CREDITS.md); captions
  checked against crops (P1 Berlin fireworks/Brandenburg Gate, P3 crowned
  Sternsinger, P4 1907 ski jump, P7 reading room, P8 darts in board).
- Applied via scratch `map.json` (211 literal rules, 384 replacements) +
  `apply_map.py` (two-phase count-verified, abort-writes-nothing; clean after
  two count fixes in the map itself). Later fix rounds (P8 keys shortening,
  P2 etvous lengthening) via exec Python replace scripts with count asserts.
  Build sources never edited with muse.write/edit. Scratch:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-de-zh-cn/`
  (stale core PDFs/text/KIT/proofreads moved there, not deleted).

## Build reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-de-zh-cn
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # reg.json + 2026-w53-de-zh-cn.text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print PDF, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-fat> <print-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> Die-Lucerna-VOL10-de-zh-cn.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> Die-Lucerna-VOL10-de-zh-cn.web.pdf
```

## Measurements / gates (final build, 2026-12-22)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  Flow ends: P1-headline 1713, P1-quiz 2486, P2-ex 2247 (col 3/3), P3-ex 2141,
  P4-ex 2347, P5-ex 2132 (col 2/3), P6-ex 2220, P7 col3 1484, P8-battery 1260,
  P8-keys 2548 (bottom 2560; first build 2579 — answer notes shortened,
  re-measured 2548).
- verify.py rc=0: TOTAL 150, by page {1:10, 2:18, 3:18, 4:18, 5:18, 6:18,
  7:12, 8:38}, by level A2 69 / B1 68 / B2 13, numbering continuous,
  SVGs byte-identical on re-run, SOP 1.1 style audit True, P7 verbatim ≥2 each
  (phrase 1 = 3 incl. MUSTER), forbidden terms none (incl. HINWEIS /
  ERKLÄRUNGEN AUF DEUTSCH), CJK on all 8 pages, Traditional-only probe {},
  headline 30/56, Chinese footer + 第N版／共8版 8/8, top band no overlap,
  MUSTER 范文（100词） = 100 words, P8 min font 13.0 units = 9.75 pt.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged. freeze.py diff core→edition rc=0: added CJK 1,979 chars =
  Simplified Chinese explanation layer; added Latin strings 215, adjudicated
  run fragments split at CJK boundaries (German headwords in glosses, numbers,
  furniture, P8 key rewrap) — no new German core text; removed strings are the
  German explanation layer/furniture + P8 key rewrap fragments only.
- p8.py compare --total 150: CLEAN, noted 150/150 both, missing=[],
  extra_count=0 uncertain=[] keydiff=[] (note-set equal to core).
  P8 last answer bbox bottom 1897.2 pt / 2025 pt (web PDF, PyMuPDF),
  min font 9.75 pt; keys flow end y=2548 SVG units (footer line 2596).
- occlusion_audit.py: selftest OK (6 planted classes fired), 0 flags
  (first run 1 LINEX on P2 — RECHNEN rule crossed feature text after the
  shorter Chinese etvous pulled the section up; etvous lengthened by one
  line, re-audit 0). boxtitle_check.py: 30 titles, 304 body lines,
  0 DEFECT / 0 OBSERVE. spill_sweep.py: 32 boxes, 96 candidates,
  0 SPILL / 96 OBSERVE.
- .text.md internal-semantics grep: serif/sans standalone lines 0, hex
  colours 0, font names 0, saved,/exercises so far/TOTAL exercises/MODEL
  words 0, flow[ 0, SOP/proofread/lint/scratch 0 (2 hits are "Sophie");
  duplicated long line is the legitimately repeated exercise stem (P2/P8).
- Dates/weekdays verified `TZ='Europe/Berlin' date -d`: 28 Dec Mon,
  29 Dec Tue, 31 Dec Thu, 1 Jan Fri, 2 Jan Sat, 3 Jan Sun, 5 Jan Tue,
  6 Jan Wed, 8 Jan Fri — all match print + ABSTRACT.
- pdftotext print vs web byte-identical 45,179 B (cmp clean), 10 TO-FILL each.
  Both PDFs 8 pages, 1462.5×2025 pt.
- Print PDF 808,985 B (<1 MB): raw 4,707,062 → flate q80 1,831,870 →
  font_dedup (4 CJK SC families merged) 808,985; render mean-abs-diff
  fat vs final worst page 0.000083, mean 0.000034 (≤0.0005).
- Web PDF 654,597 B: webpdf raw 1,264,326 → flate q80 654,597; render diff
  worst page 0.000370, mean 0.000112 (≤0.0005).
- 8 cards viewed in full: no overflow/overlap/footer intrusion; SC glyph
  forms correct; badge/footer pairing visible every page; images credited
  as core, captions match crops.
- Render lock: claimed atomically (mkdir + owner.txt
  `w53-de-zh-cn-builder`) first try, MemAvailable 686,800 kB at claim
  (≥500 MB gate), released own lock only after verifying marker.
- ABSTRACT.txt: Simplified Chinese single line, no ASCII double quotes, 375 B.

## Files & SHA256

- 2026-w53-de-zh-cn.text.md — 44,470 B — 3bfd26b35e12f15b684c8eb56a564892d56ecdec1c701d4e83b4ed46f890fb88
- Die-Lucerna-VOL10-de-zh-cn.pdf — 808,985 B — 7820cd4992d3a68ccfca648f495f94e036baf37682d7fa677cafe06e7153252b
- Die-Lucerna-VOL10-de-zh-cn.web.pdf — 654,597 B — bd2a76f6e6fc80d6f2dcf9467d42f44dd7d60925bd4bff89accd96e77e72d446
- ABSTRACT.txt — 375 B — 92f921311bbfcfb6b2c5de14675f950d872eb6c09f2ab199300171694e3c8059

## TO-FILL (10 literal markers, carried verbatim from the core, 1:1 with core KIT §5)

1. [TO-FILL 1 · fällig 28. Dezember bis 3. Januar] P4 Vierschanzentournee results.
2. [TO-FILL 2 · fällig 29. Dezember] P3 Sternsinger actual participation.
3. [TO-FILL 3 · fällig 31. Dezember] P1 Berlin "Yeah 27!" attendance.
4. [TO-FILL 4 · fällig 27. Dezember] P4 darts German round-3 results;
   [TO-FILL 4 · fällig 3. Januar] P4 darts final result (two markers).
5. [TO-FILL 5 · fällig 3. Januar] P3 NEINhorn opening audience.
6. [TO-FILL 6 · fällig 31. Dezember] P4 Silvesterlauf results.
7. [TO-FILL 7 · fällig 31. Dezember] P3 Dinner for One ratings.
8. [TO-FILL 8 · fällig vor VOL.11] P7 real reader letters (marker inside the
   Chinese defer line, verbatim).
9. [TO-FILL 9 · fällig 1. Januar] P6 fireworks sales/PM values.

Grep-verified: text.md 10, pdftotext print 10, web 10. Nothing invented.

## Proofread

proofread-round1.md: builder self-check (not FINAL). Awaiting independent
proofread. Not inserted/committed/pushed; index.json untouched.
