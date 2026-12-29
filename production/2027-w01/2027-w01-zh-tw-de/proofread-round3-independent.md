NOT FINAL

# Independent proofread round 3 — 2027-w01-zh-tw-de, VOL.11

## Finding (1)

1. P2 sidebar 上期補報， German note: "Feuerwerksmengen und
   Sonnenaufgang: [TO-FILL 2027-01-01]." The Chinese box reports
   台北101與維港煙火人潮、元旦日出看不看得到、阿里山音樂會人數
   (fireworks *crowds*, sunrise visibility, concert attendance);
   core gloss: "Fireworks crowds and sunrise". "Feuerwerksmengen"
   means quantities of fireworks, not the crowds — a German reader
   expects fireworks counts. Should be e.g. "Menschenmengen beim
   Feuerwerk und Sonnenaufgang:" or "Feuerwerkspublikum und
   Sonnenaufgang:". Evidence: card p2-life, text.md lines
   1439–1446, core text.md "Fireworks crowds and sunrise".

## Verified clean

- Round-2 fix confirmed: P3 年味小檔 gloss now "Festkartei"
  (text.md line 2155, card p3-culture fits box); no "Festakte".
- Four SHA recomputed, all match dispatch/KIT: text 49,987 B
  f43b9260…, print 1,104,237 B b740e12e…, web 906,872 B
  d502295d…, ABSTRACT 603 B 5306483c…; core text 233cceba…
  re-verified on core-zh-tw text.md.
- freeze diff --strict-cjk: added CJK 0 on all 8 pages (removed
  CJK only 英文講解 furniture); core layer untouched. All added
  German strings read against removed core English page by page.
- p8 compare: CLEAN, 150/150 noted, missing=[] extra=0 keydiff=[];
  answers/arithmetic rechecked (7/10/11/21 days, 10−7=3, 21−11=10,
  Jan 5→20 = 15, Jan 23–Feb 4 = 13, lights 18–23 = 5 h,
  doors→show = 3 h, Jan 4→22 = 18, Jan 4→10 = 6).
- occlusion_audit: 0 flags, NEW vs core 0 (positive control fired).
- boxtitle_check: 46 titles, 587 body lines, 0 DEFECT/0 OBSERVE/
  0 marginal. checks.py PASS (quotes 2× each, SIMP_ONLY_HITS [],
  chart dots/bars exact).
- pdftotext -layout print vs web byte-identical, 105,038 B each;
  both PDFs 8 pages, 1462.5×2025 pts.
- pdffonts: TC faces only (print Noto Serif/Sans CJK tc +
  Newsreader/DejaVu/CairoFont; web Lucerna*TC subsets), no
  SC/JP/KR face. D2: zero CJK↔Latin adjacency pairs in text.md.
  Kinsoku: no line-initial closing punctuation on the 8 cards
  (SVG node-initial punctuation is digit-node segmentation).
- All 8 cards viewed: no overflow/overlap/footer intrusion;
  images captioned 資料照片 with German Foto credits; no English
  explanation residue (only proper names/GSAT/YOASOBI/ibon).
- Dates/weekdays rechecked with date -d Asia/Taipei: Jan 4 Mon,
  Jan 5 Tue, Jan 9 Sat, Jan 10 Sun, Jan 17 Sun, Jan 20 Wed,
  Jan 21 Thu, Jan 22 Fri, Jan 23 Sat, Jan 24 Sun, Jan 31 Sun,
  Feb 4 Thu, Feb 5 Fri, Feb 6 Sat, Feb 10 Wed, Feb 25 Thu —
  all as printed. Facts match trend-zh-tw.md anchors.
- TO-FILL 31 preserved (2026-12-27×4, 2027-01-01×6,
  2027-01-03×9, 2027-01-05×2, 2027-01-10×10 by occurrence count),
  per adjudication not blocking FINAL.
- Print PDF 1,104,237 B >1 MB, CJK subsets, KIT-recorded, accepted.
- Promises (tickets Jan 4–5, GSAT Jan 5, WinterFest end, reader
  letters with VOL.12 rollover) all present; ABSTRACT German,
  single line, facts match issue.
