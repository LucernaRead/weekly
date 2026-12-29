NOT FINAL

# Independent proofread round 2 — 2027-w01-zh-tw-de, VOL.11

## Finding (1)

1. P3 sidebar box title: 年味小檔 glossed "Festakte". Festakte means
   ceremonial acts; the box is a festival fact file (core gloss
   "Festival file": WinterFest/Weiya/market/Send-off dates), and the
   sibling boxes use Kartei (Terminkartei, GSAT-Kartei,
   Wochenend-Kartei). Should be e.g. "Festkartei". Evidence: card
   p3-culture, text.md line 2153-2155; core text.md "Festival file".

## Verified clean

- Four SHA recomputed, all match dispatch/KIT: text 5bd0a842…,
  print 294a08da…, web 77e3a391…, ABSTRACT 5306483c…; core text
  233cceba… matches.
- freeze diff --strict-cjk: added CJK 0 (removed CJK only the
  英文講解 furniture); core layer untouched.
- p8 compare: CLEAN, 150/150 noted, missing=[] extra=0 keydiff=[].
- occlusion_audit: 0 flags, NEW vs core 0 (positive control fired).
- boxtitle_check: 46 titles, 587 body lines, 0 DEFECT/0 OBSERVE.
- checks.py PASS (quotes 2x, SIMP_ONLY_HITS [], chart geometry).
- pdftotext -layout print vs web byte-identical (105,036 B);
  both PDFs 8 pages, 1462.5x2025 pts.
- pdffonts: TC faces only (Noto Serif/Sans CJK TC + Newsreader;
  web Lucerna*TC subsets), no SC/JP/KR face.
- All 8 cards viewed: no overflow/overlap/footer intrusion;
  images captioned 資料照片 with German Foto credits.
- German explanation layer read against core English throughout
  (freeze added/removed strings); answers/arithmetic/dates
  rechecked (date -d Asia/Taipei: Jan 4 Mon, Jan 5 Tue, Jan 10
  Sun, Jan 22 Fri, Jan 23 Sat, Jan 31 Sun, Feb 4 Thu).
- TO-FILL 31 preserved (2026-12-27x4, 2027-01-01x6, 2027-01-03x9,
  2027-01-05x2, 2027-01-10x10), per adjudication not blocking.
- Print PDF 1,104,239 B >1 MB, CJK subsets, KIT-recorded, accepted.
- Promises (tickets Jan 4-5, GSAT Jan 5, WinterFest end, reader
  letters) all present; ABSTRACT German, facts match issue.
