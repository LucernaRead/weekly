FINAL

# Independent proofread round 2 — W52 zh-tw-en (VOL.9, 2026-12-21–2026-12-27)

Verdict: **FINAL** — one complete independent round, zero findings.
Edition: `/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-tw-en/`
(traditional Chinese target × English reader). Core:
`/home/hatch/workspace/weekly-git/production/2026-w52/core-zh-tw/`
(FINAL round 4). This round verifies the zero-text-change rebuild and
the pairing labels; core facts were not reopened, and nothing in this
edition diverges from the core.

## Scope completed

- Read SOP.md and the W52 proofreader brief in full; read the edition
  WEEKLY-KIT.md, builder self-proofread round 1 and SYNC-LOG.md.
- Read `2026-w52-zh-tw-en.text.md` in full (6,697 lines), all 8 pages,
  including every article, English note, exercise stem and option.
- Viewed all 8 rendered cards page by page (p1-front … p8-test):
  no overflow, overlap, footer intrusion, caption/image mismatch or
  truncated line on any page; charts on P4 (timeline 12/20–12/27) and
  P6 (bars 82/111/74/139) match their labels and the text.
- Re-verified all 150 answer keys item by item against stems, articles
  and charts (see below); key numbering in the P8 key block is exactly
  1–150, continuous, no gaps or duplicates.
- Re-ran the mechanical gates myself (below); did not run run.py in the
  edition directory; changed no file except this report.

## Rebuild equivalence (core → edition)

- 8/8 SVGs byte-identical to core (`cmp` per file, SHA-256 equal):
  p1 b4675e4a…, p2 b40e2f81…, p3 94955b40…, p4 5ff44007…,
  p5 4a8fe42b…, p6 acf5c958…, p7 fb827b90…, p8 995f059f….
- 8/8 cards byte-identical to core cards.
- Sources and assets byte-identical to core (content12/34/56/7/8.py,
  bslib4.py, svglib.py, run.py, render.py, checks.py, dump_reg.py,
  export_zhtw_textmd.py; assets/ tree `diff -rq` clean).
- `freeze.py diff --strict-cjk`: every page +0 strings / −0 strings,
  added CJK 0, added Latin 0 (CJK counts 968/1318/1373/953/1266/995/
  1050/980 identical both sides). RC 0.
- `p8.py compare --total 150`: CLEAN, core 150 noted, edition 150
  noted, missing=[] extra_count=0 uncertain=[] keydiff=[]. RC 0.
- `occlusion_audit.py svg`: 0 flags; positive control fired all six
  classes (BOXTITLE/COVER/EDGE/FOOTER/LINEX/TEXTX). RC 0.
- `boxtitle_check.py`: 46 titles, 597 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal. RC 0.

## Four SHA re-computed (match dispatch and KIT exactly)

Edition:
- text `be28c8dc4596a3412e03df35425f41dc463ae6da2ed066b642bb7ad84aa04bfd`, 49,446 B (= core)
- print `be33d28e12d47b6ecefbe72cc997b0cfe8cccf9fce1fbb2d2ba7599d65230c47`, 1,137,577 B
- web `03badc526574955792428558045c1f80a71956f6676beb33c9445f88a0b1a243`, 905,685 B
- ABSTRACT `b866c129fa7e759ab4df7d6e1f92310315d0a19b48df18d5ce6d3960632f9c04`, 465 B (= core)

Core re-verified: text be28c8dc… 49,446 B; print 392ed9bb… 1,137,577 B;
web cbd34458… 905,689 B; ABSTRACT b866c129… 465 B. Print/web byte
differences vs core are rebuild metadata only (same page count, same
extracted text, identical SVGs/cards).

## Pairing labels, fonts, PDFs

- P1 badge visible: 「繁體中文正文　英文講解　Traditional Chinese text,
  English notes」; footer on all 8 pages visible: 「Lucerna　繁體中文
  週報 VOL.9　繁體中文正文　英文講解」 + 「第N版／共8版」 (N = page).
  Masthead Lucerna with no article; edition line and top strip as KIT.
- pdffonts print: CJK only NotoSerifCJKtc / NotoSansCJKtc (Regular+
  Bold); web: LucernaNotoSerifCJKTC / LucernaNotoSansCJKTC; Latin
  Newsreader (+ DejaVuSans-Bold, CairoFont/UnifrakturMaguntia masthead).
  No SC or JP face in either PDF; glyphs on cards are TC forms
  (e.g. 臺/灣/週/報/講/解 rendered in TC shapes throughout).
- Both PDFs 8 pages, 1462.5 × 2025 pt. `pdftotext -layout` print vs
  web byte-identical: 107,335 B each, SHA-256
  092f6de6c96af0e13a5dbb07387da9ca7de18a87e54e5d0c4748b85be6cf7836.
- ABSTRACT.txt: English, single line (one trailing newline), no ASCII
  double quote, names VOL.9, Dec 21-27 2026, solstice tangyuan,
  Dec 25-27 break (Taiwan Constitution Day; Hong Kong Christmas and
  Boxing Day), Christmasland closing Dec 27, Christmas Eve full moon,
  Taipei Marathon, HBL, WTT Hong Kong finals, final-exam week,
  twin-dome concerts, holiday train bookings, English notes, A2-B2,
  150 exercises — all present in the issue, no invented fact.
- No internal labels in text.md (no zh-tw / W52 / SOP / proofread /
  待補), no printed 「·」.

## TO-FILL (19, verbatim, same positions as core)

Counted in text.md and per SVG: total 19 — P2 ×2 `[TO-FILL 2026-12-21]`,
P3 ×1 `[TO-FILL 2026-12-27]`, P4 ×13 (8× `[TO-FILL 2026-12-20]`,
5× `[TO-FILL 2026-12-27]`), P5 ×3 `[TO-FILL 2026-12-26]`; by date
2026-12-20 ×8, 2026-12-21 ×2, 2026-12-26 ×3, 2026-12-27 ×6. Identical
to core and to the KIT list; no value invented.

## Dates / weekdays (date -d, Asia/Taipei)

2026-12-20 Sun, 12-21 Mon, 12-22 Tue, 12-23 Wed, 12-24 Thu, 12-25 Fri,
12-26 Sat, 12-27 Sun, 12-28 Mon, 12-31 Thu, 2027-01-01 Fri,
2027-01-03 Sun, 2026-11-13 Fri, 2026-11-26 Thu, 2026-12-09 Wed,
2026-12-13 Sun — every printed weekday (冬至週二、連假週五至週日、
馬拉松週日、WTT決賽週日、雙蛋週六/週日、跨年週四、元旦週五)
matches. Inclusive counts check: Nov 13–Dec 27 = 45 days; Dec 25–Jan 3
with Dec 28–31 leave = 10 days; Dec 20→27 difference 7 days;
Dec 22→25 difference 3 days; Dec 21–24 = 4 days.

## English explanation layer

Read against the Chinese body page by page: no mistranslation found.
Deadline semantics are exact: T-Cat by 5 p.m. Dec 23, 7-ELEVEN by
5 p.m. Dec 22, to arrive by Dec 24; HSR Christmas booking opened
Nov 26 at midnight; Christmasland closes Dec 27 (not open New Year's
Eve); Nutcracker final show Dec 27 14:30; Santa meet-and-greets
Dec 23–27, open to 1:30 a.m. Christmas Eve; full moon Dec 24 9:28 a.m.,
largest since 2018, about 356,738 km; Taiwan Dec 25 = Constitution
Day vs Hong Kong Christmas (error clinic and Q115 consistent);
unreserved seat 自由座 glossed correctly. Answer-key English notes
match their keys (e.g. Q41 45 days, Q60 7 days, Q84 111−82=29,
Q85 82+74=156, Q86 111+139=250, Q42 1,280−180=1,100).

## 150 answers re-verified item by item

P1: 1B 2C 3A 4B 5湯圓 6團年飯 7=25 8=45 9=480萬 10連假.
P2: 11A 12B 13C 14A 15B 16C 17抽籤 18=23 19十 20滿月 21=14
22麻油雞 23B 24A 25a 26b 27c 28d.
P3: 29A 30B 31C 32A 33B 34C 35冬節圓 36做冬 37=27 38冬日小鎮
39=22 40=1,280 41B 42A 43a 44b 45c 46d.
P4: 47C 48A 49B 50C 51B 52A 53=20 54=9,000 55新竹 56=69 57七
58亞軍 59C 60B 61a 62b 63c 64d.
P5: 65A 66B 67C 68B 69A 70C 71期末考 72大巨蛋 73小巨蛋 74實名制
75=25 76寒假 77B 78C 79a 80b 81c 82d.
P6: 83A 84B 85C 86A 87B 88C 89A 90C 91C 92A 93=82 94=111 95=74
96=139 97疏運 98聖嬰 99=28 100訂票.
P7: 101連假 102A 103做冬 104C 105疏運 106B 107期末考 108A 109C
110收官 111B 112團年飯.
P8: 113A（錯）114B（對）115B（錯）116A（對）117A（錯）118B（對）
119B 120C 121A 122C 123B 124A 125C 126B 127A 128C 129湯圓
130=25 131=27 132四 133=20 134期末考 135疏運 136滿月 137=82
138=139 139C 140B 141A 142A 143C 144B 145A 146B 147B 148A 149B
150 writing model (recounted 132 characters, within 120–180).
Every key agrees with its stem/options and the source article/chart;
level badges present on every item; cross-references (P1→P2/P6, P1→P3/P5,
P2→P6/P7, golden quotes with page numbers) all point to the right pages.

## Findings

None. Zero issues in this complete round.

Not inserted, not committed, not pushed; no file changed except this
report.
