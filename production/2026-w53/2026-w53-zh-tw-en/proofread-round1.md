# Proofread round 1 (builder self-proofread) — W53 zh-tw-en VOL.10

Builder self-check on the rebuilt edition (8 cards viewed page by page
+ SVG/text layer + both PDFs). Not self-certified FINAL; independent
round still required (SOP §8), after the TO-FILL fill.

## Scope checked

- All visible text, 8 pages: Traditional Chinese core frozen verbatim
  (8/8 SVGs byte-identical to FINAL core; freeze diff --strict-cjk
  +0/−0, added CJK 0); English explanation layer native throughout
  (glosses, furniture, captions, P8 notes); no simplified-only
  characters (checks.py SIMP_ONLY_HITS []); TC faces only in pdffonts,
  no SC/JP; CJK↔Latin junctions show no eaten spaces on cards.
- Matching/cloze stems Traditional Chinese frozen; source-qualifier
  half-sentences retained （資料來源 lines P1/P4/P6, 資料照片非實景
  captions P2/P3/P5/P7/P8).
- All 150 answers re-derived against stems/articles/chart via registry
  + p8 compare CLEAN (150/150 noted, keydiff=[]); numbering 1–150
  continuous, keys in page order, levels as badged. Arithmetic:
  999−360=639; 13分14秒=794秒； 30,900−29,500=1,400 (4.745%);
  30,900−20,008=10,892; 106分=1小時46分； 360秒=6分鐘； 10−3=7;
  Dec 28→Jan 22=25 days; Dec 30→Jan 3=4; Dec 31→Jan 3=3.
  Writing model 136 chars (120–180).
- Dates/weekdays with `date -d` Asia/Taipei: Dec 25 Fri, Dec 28 Mon,
  Dec 30 Wed, Dec 31 Thu, Jan 1 Fri, Jan 2 Sat, Jan 3 Sun, Jan 4 Mon,
  Jan 5 Tue, Jan 22 Fri, Jan 24 Sun, Feb 25 Thu — all as printed.
- Mechanical gates: run.py TOTAL 150 zero warnings; checks.py PASS;
  freeze baseline 8/8; occlusion 0 flags (positive control fired);
  boxtitle 46 titles 0 DEFECT/OBSERVE/marginal; spill 0 SPILL
  (140 OBSERVE); style_check rc=0 badges 138 no mismatch;
  pdf_edge_scan 0 TOUCH/0 NEAR; pdftotext -layout print = web = raw
  stages byte-identical 104,576 B; render diff vs raw ≤0.000145.
- text.md: internal-semantics grep 0 (standalone serif/sans, hex
  colours, font names, saved,/exercises so far/TOTAL exercises/
  MODEL words); stems, golden-quote source refs (p. 1–6), page
  footers complete; byte-identical to core text.md.
- ABSTRACT.txt: English single line, no ASCII double quote, framework
  wording "150 exercises built from this week's topics".
- TO-FILL: 24 markers (P1×2 P2×2 P3×1 P4×13 P5×6), exactly as core,
  none pre-filled; not counted as findings.
- Images (8 pages viewed): no overflow/overlap/footer intrusion;
  captions match pictures and credit lines as core KIT.

## Findings

0 findings in this rebuild. No source edits after render; four SHA in
WEEKLY-KIT.md / SYNC-LOG.md are the final measured values.
