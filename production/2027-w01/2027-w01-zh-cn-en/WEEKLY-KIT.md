# WEEKLY-KIT — 2027-w01-zh-cn-en (fan-out from core-zh-cn), VOL.11 (2027-01-04–01-10)

Status: built, all gates green, builder self-proofread round 1 complete
(proofread-round1.md); not self-certified FINAL — independent proofread
pending. No insert/commit/push/index.json change.

Fan-out note: core-zh-cn round-3 independent FINAL was already produced
with an English explanation layer, so this edition is the core
byte-for-byte: Simplified Chinese core layer untouched, explanations
all English, no Traditional conversion, zh-tw not consulted. Identity
map: scratch-fanout-zh-cn-en/map.json (0 content entries; only build
path repoints in content*.py/dump_reg.py/render.py, applied by
apply_map.py with exact count checks). Trend research:
hidden_files/w01/trend-zh-cn.md (2026-12-28, sources below). Core
KIT/FIX-LOG/proofreads copied to scratch core-copies/.

## Spec

- Target: Simplified Chinese (mainland ecosystem), native production,
  never converted from Traditional; zh-tw not consulted.
- Explanation layer: English (glosses, answer notes, ABSTRACT).
- 8 pages: P1 front, P2 life, P3 culture, P4 sport, P5 youth,
  P6 deep read + chart, P7 language focus, P8 test & keys.
- 150 exercises, continuous 1–150. By page 10/18/18/18/18/18/12/38;
  by level A2 59 / B1 65 / B2 26; by type 完成句子 69 / 单选 49 /
  词汇配对 20 / 完形单选 11 / 写作 1 (model 133 chars, 120–180).
- P1 headline 「小寒遇上冰雪节，哈尔滨开门迎客」(15 chars ≤30);
  excerpt candidate first three lead sentences, 71 chars (≤100).
  Word of the week 「年货」niánhuò (P1).
- CJK fonts layered: Simplified core Noto Serif/Sans CJK SC face
  (TTC index 2; JP=0/KR=1/SC=2/TC=3), English explanations
  Newsreader; svglib.py carries D1/D2 run-advance fixes from core.

## Contents

- P1 头版 A2 (Q1–10): Minor Cold meets Harbin Ice and Snow Festival
  lead, week calendar, contents, word 年货， back-to-work brief,
  briefs, quick quiz.
- P2 生活 A2→B1 (Q11–28): back to work, Minor Cold warmth, New Year
  goods list, Spring Festival train-ticket calendar, word cards.
- P3 文化 A2→B1 (Q29–46): Jan 8 new films, New Year gala / year-end
  season wrap-up TO-FILL, Spring Festival season preview.
- P4 体育 B1 (Q47–64): CBA week fixtures (five games Jan 4), ice
  festival opening, New Year climb result TO-FILL.
- P5 青年 B1 (Q65–82): Genshin wish banner ends Jan 5, listening
  report, year word/term review, TO-FILL-6.
- P6 深读 B2 (Q83–100): New Year goods spend-and-save arithmetic
  (JD rebate-tier bar chart, source and basis labelled; rebate is
  not money off at the till).
- P7 词语 A2/B1/B2 (Q101–112): measure words, 先…再…, spend-and-save
  and basis; error clinic, sentence frame, readers' corner (editor
  example + disclosure), phrases of the week, VOL.12 preview.
- P8 测验 (Q113–150): true/false 8, big quiz 10, complete 10,
  read & answer 6, in conversation 3, writing 1; all keys with
  English notes.

## Trend & fact sources

Full research: hidden_files/w01/trend-zh-cn.md (2026-12-28); only its
verified entries are used. Key points: New Year holiday Jan 1–3, back
to work Jan 4; Minor Cold Jan 5 (National Astronomical Observatory of
Japan almanac, 22:10 Beijing time; date only in print); 12th lunar
month starts Jan 8, Laba Jan 15, Major Cold Jan 20; Spring Festival
holiday Feb 5–13 (9 days), make-up workdays Jan 31 and Feb 14.
43rd Harbin International Ice and Snow Festival opens Jan 5 (fixed
date, two sources; closing dates differ, not printed); 28th Ice and
Snow World opened Dec 16, 1.25M m², ~400k m³, adult ticket 328 yuan.
Tmall New Year refresh Jan 3 20:00–Jan 6, goods festival Jan 7–31;
JD New Year shopping season Dec 26–Jan 13, goods festival Jan 14
20:00–Feb 13, cross-store every-200-minus-30 cap 40,000, rebate tiers
500/5, 2000/30, 5000/100, 10000/300, 30000/1200 (Ebrun 2026-12-23/26);
P6 percentages calculated by Lucerna from the published tiers
(1%/1.5%/2%/3%/4%, spend-and-save 15%), chart labelled with source
and basis. 12306 presale 15 days incl. travel day; Spring Festival
travel start not officially announced, Jan 22 first day is a 40-day
convention estimate, labelled as estimate in print. Films Jan 8
《明天，会更好》(Peter Chan; Zhou Xun et al.), 《天使的守望》,
《匿名玩家》; Jan 9 《绿茵追梦者》 (mainland release list, subject
to cinema schedules); year-end season Nov 27–Dec 31 (35 days), over
1B yuan and 70+ films by Dec 17, year over 33.2B yuan (CCTV basis);
《流浪地球3（上）》 Feb 6. CBA regular season stage 2 to Feb 1;
Jan 4 19:35 five games, Jan 5 Beijing–Guangzhou / Xinjiang–Shanxi,
Jan 8 Liaoning–Zhejiang Guangsha (fixtures subject to official
schedule, scores TO-FILL-4). Genshin 7.3 Dec 16, first-half wish to
Jan 5 17:59, event Dec 31–Jan 18 04:59, Archon quest reward to
Jan 26; Honor of Kings warm-winter pack to Jan 7; NetEase Cloud
annual listening report Dec 26 08:00, tenth year; year character
「智」 / term 「词元」 revealed Dec 21. Weekdays verified with
date -d Asia/Shanghai. No international politics; no Chinese
domestic politics.

## Image licences (CC0, verified in core; assets at embedded size)

Reused from W53 core-zh-cn verified CC0 set (Wikimedia Commons),
captions rewritten for this issue, all labelled 资料图 (file photo):
fireworks.jpg 900×330 45,181 B Warren Tobias CC0 (P1);
shanghai.jpg 600×326 39,813 B Larry Qian CC0 (P2);
popcorn.jpg 600×262 32,202 B ViajeroExtraviado CC0 (P3);
mountain.jpg 360×480 43,338 B Galen Crout CC0 (P4);
phone.jpg 600×312 17,845 B NeONBRAND CC0 (P5);
brush.jpg 700×209 28,565 B Mx. Granger CC0 (P7);
writing.jpg 700×347 28,807 B Tookapic CC0 (P8);
lucerna-moth.svg house moth mark.

## TO-FILL inventory (8 markers in print, preserved verbatim)

- TO-FILL-1 ×2 (P1 lead / P6, due 2027-01-04): New Year holiday
  actual travel total, official release only.
- TO-FILL-2 (P3, due 2027-01-04): final New Year gala programmes and
  officially announced guests (rumoured lists banned).
- TO-FILL-3 (P3, due 2027-01-04): year-end season final box office,
  《活久久》/《沙丘3》 opening-day figures, and whether both still
  screening this week (cinema schedules; platform basis noted).
- TO-FILL-4 (P4, due 2027-01-10): CBA New Year and this-week official
  fixtures check and post-game scores.
- TO-FILL-5 (P4, due 2027-01-04): national New Year climb actual
  participants and main-venue report.
- TO-FILL-6 (P5, due 2027-01-04): annual listening-report sharing
  heat and official top-song chart.
- TO-FILL-7 (P7, due 2027-01-11): real reader letters and best P8
  writing — P7 discloses deferral to VOL.12; only letters the user
  sends directly may be printed.

## Promise fulfilment (W53)

1. Readers' corner deferral disclosed — fulfilled: P7 prints a new
   editor-example letter （小林） + disclosure (no real letters by
   Dec 28, deferred to VOL.12, deferral is not cancellation,
   TO-FILL-7); best P8 writing likewise deferred.
2. W53 P7 preview (back to work Jan 4; Minor Cold and Harbin festival
   opening Jan 5) — fulfilled: P1 lead, P2 back-to-work week.
3. W53 TO-FILL due items — results not out at press time; carried
   item by item as TO-FILL-1 to TO-FILL-6 with due dates, no
   invented numbers.

## Build reproduction

From this directory, Python =
/home/hatch/workspace/weekly-git/tools/venv/bin/python

1. `run.py` → 8 SVG in svg/; TOTAL 150, zero FLOW OVERFLOW /
   HEAD TOO WIDE / BOX TITLE TOO WIDE.
2. `dump_reg.py --textmd` → 2027-w01-zh-cn-en.text.md.
3. Render under render lock + memory gate (available ≥500 MB):
   `render.py` → cards/*.png + raw print PDF;
   `tools/webpdf.py svg <web-raw.pdf>`.
4. `tools/flate_to_jpeg.py --quality 80` then `tools/font_dedup.py`
   on both PDFs → Lucerna-VOL11.pdf, Lucerna-VOL11-web.pdf.
   (This fan-out copied the core FINAL PDFs byte-for-byte instead of
   re-rendering; rebuilt SVG are byte-identical to core, see gates.)

## Measurements

- Print PDF: 879,701 B (<1 MB), 8 pages, 1462.5×2025 pts.
  Web PDF: 717,357 B. pdftotext print vs web byte-identical,
  48,854 B each (>0, text layer合格）.
- Fonts: print NotoSerif/NotoSansCJKsc + Newsreader +
  UnifrakturMaguntia; web LucernaNotoSerif/SansCJKSC +
  LucernaNewsreader + LucernaUnifrakturMaguntia. No TC/JP/KR face.
- P8 answer minimum font 9.975 pt (≥9.75 floor, PyMuPDF measured);
  last answer baseline 1892.8 pt, footer line 1947.0 pt, no footer
  intrusion.
- Render difference web vs print (core measurement, same bytes):
  8-page mean 0.000435 (≤0.0005).
- SHA-256 / bytes (identical to core FINAL):
  - 2027-w01-zh-cn-en.text.md 49,534 B
    9a90fed8c0285543a4fbc6f9de5bda3ba1739bad9e2662af1bb752fffd509fcc
  - Lucerna-VOL11.pdf 879,701 B
    27bd7c64f335e0428b7993334fc172e9983c3a7c24e977986a38cc1c4494e0ac
  - Lucerna-VOL11-web.pdf 717,357 B
    0f2c9aa2ceca5ed842ea67205b433157f726ee2dade90b233ea05bc9b2e15e34
  - ABSTRACT.txt 398 B
    56b3993bdf2f0e4bf66d66c553d0a0589ef2e5c16bec9337b49ae629e2e02779

## Proofread record

Core history: builder round 1, independent round 2 NOT FINAL (2 items),
fixed (FIX-LOG.md in scratch core-copies/), independent round 3 FINAL
zero findings 2026-12-28, TO-FILL by design not blocking.
Fan-out builder self-proofread round 1 (proofread-round1.md): all 8
cards viewed, text/answers/dates rechecked, zero findings.
Not self-certified FINAL; independent proofread pending.

## Fan-out gate results (2026-12-28, scratch-fanout-zh-cn-en/)

- Core four SHA recomputed = dispatch/FINAL exactly; edition four SHA
  identical to core (see Measurements).
- run.py in edition dir: TOTAL 150 (A2 59/B1 65/B2 26; pages
  10/18/18/18/18/18/12/38), zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE; rebuilt 8 SVG byte-identical to core;
  dump_reg.py --textmd reproduces text SHA 9a90fed8… (49,534 B).
- freeze.py baseline 8/8 byte-identical, core unchanged; diff
  --strict-cjk: +0/-0 strings every page, added CJK 0, added Latin 0.
- p8.py extract 150/150; compare CLEAN missing=[] extra=0 keydiff=[].
- occlusion_audit 0 flags (selftest fired), NEW vs core 0.
- boxtitle_check 62 titles, 644 body lines, 0 DEFECT/0 OBSERVE/
  0 marginal.
- spill_sweep 39 boxes, 0 SPILL (137 OBSERVE, same class as core).
- pdftotext print vs web byte-identical, 48,854 B; 8 pages,
  1462.5×2025 pts. pdffonts SC face only (see Measurements).
- P8 answer min font 9.975 pt, last baseline 1892.8 pt.
- TO-FILL 8 markers preserved verbatim (TO-FILL-1 ×2, 2–7 ×1).
