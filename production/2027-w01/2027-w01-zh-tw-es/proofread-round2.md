FINAL — 0 问题

# Independent proofread round 2 — 2027-w01-zh-tw-es (VOL.11, 2027-01-04–01-10)

Scope: SOP + brief-proofreader read in full; edition KIT, builder
round 1, core-zh-tw KIT, trend-zh-tw.md, W53 promise entry read.
All visible text read page by page (text.md + 8 cards viewed);
all 150 answers rechecked against stems/articles/charts; dates/
weekdays verified `date -d` Asia/Taipei (Jan 4 Mon–Jan 10 Sun;
Jan 3 Sun, 17 Sun, 20 Wed, 21 Thu, 22 Fri, 23 Sat, 24 Sun,
31 Sun; Feb 4 Thu, 5 Fri, 6 Sat, 10 Wed, 11 Thu, 25 Thu — all
as printed). Arithmetic rechecked: break 7 / transport 10 /
east booking 11 / school 21; Jan 23–Feb 4 = 13 d; lights
18–23 = 5 h; GSAT countdown Jan 4→22 = 18 d; Jan 5→20 = 15 d;
Jan 4→10 = 6 d; model 126 chars. Numbering 1–150 continuous
(answers extracted 150, in order); cross-refs P2/P3–P5/P6 and
P7 golden quotes verbatim from article titles (checks.py: 8
phrases ×2, SIMP_ONLY_HITS [], chart geometry exact, PASS).
Spanish layer native throughout, no residual English explanation
(only proper nouns/pinyin/TO-FILL); glosses match core facts,
no new facts introduced. Promises: tickets Jan 4–5, GSAT Jan 5
lookup (viewing Jan 21 correction stated), WinterFest ending —
fulfilled; reader letters/best writing disclosed as editor
example rolling to VOL.12.

## Gates (re-run independently)
- freeze.py diff --strict-cjk vs core-zh-tw: added CJK 0 on all
  8 pages (core CJK minus furniture label only); core text SHA
  recomputed 233cceba56ff2805a7a392db3280131826e235ab9359cf6a8be0bf6f03ef5e34, matches dispatch.
- p8.py compare: CLEAN, 150/150 noted, missing=[] extra=0 keydiff=[].
- occlusion_audit (selftest fired): 0 flags, NEW vs core 0.
- boxtitle_check: 46 titles, 577 body lines, 0 DEFECT/0 OBSERVE/0 marginal.
- pdftotext -layout print vs web byte-identical, 106,395 B each;
  both PDFs 8 pages, 1462.5×2025 pts.
- pdffonts: print Noto Serif/Sans CJK tc + Newsreader; web
  LucernaNoto*TC subsets + Newsreader — TC face only, no SC/JP/KR.
  8 cards viewed: no overflow/overlap/footer intrusion; captions
  state file photos and match images; TC glyphs correct.
- TO-FILL 31 in source/text/PDF, inventory matches KIT/core
  (2026-12-27 ×4, 2027-01-01 ×6, 2027-01-03 ×9, 2027-01-05 ×2,
  2027-01-10 ×10) — by design per adjudication, not a defect.
- Print PDF 1,099,946 B recorded in KIT (CJK subsets, core
  precedent) — not a defect per adjudication.

## Four SHA (recomputed, match KIT/dispatch)
- 2027-w01-zh-tw-es.text.md 49,984 B
  9da4a1aead8530f23cf79a4ab2b98fa1f8d69e430941941580212a50ddc04093
- Lucerna-VOL11.pdf 1,099,946 B
  92180ad733f7b610ad10bd79ddea7a1bf996def018685cab4d01269e78532f3e
- Lucerna-VOL11-web.pdf 902,581 B
  a01e2e398219d41fd38d3da9cf614f7ebb65563f4a94ee1ef89ca677a3451729
- ABSTRACT.txt 534 B (Spanish single line, no ASCII double quote)
  a07e5aae54ea0eb05ac9847ff28188fc2e893b0f653c6f78bc9acaddffb15075

Verdict: FINAL, zero findings in this full independent round.
No files modified except this report; no insert/commit/push.
