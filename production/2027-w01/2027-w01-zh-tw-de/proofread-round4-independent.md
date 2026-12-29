NOT FINAL

# Independent proofread round 4 — 2027-w01-zh-tw-de, VOL.11

## Finding (1)

1. P3 gloss under 送神、清屯，年味一步步來： "Nach Weiya kommen der
   Verabschiedungstag am 31. Jan. und das Großreinemachen. Jeder
   Januarschritt geht auf den Silvesterabend zu." The Chinese steps
   （搶票、尾牙、年貨、大掃除） walk toward 除夕， which this issue
   itself dates to 5 Feb. (P1: 除夕2月5日； P6 Zahlen im Überblick:
   除夕2月5日，初一2月6日）. "Silvesterabend" in German is the
   evening of 31 December — already past when these January steps
   happen — so a German reader is pointed at the wrong date. Core
   gloss: "Every January step walks toward New Year's Eve" (the
   Lunar New Year's Eve, 除夕）. Should be e.g. "Jeder Januarschritt
   geht auf den Vorabend des Frühlingsfests zu." Evidence: card
   p3-culture; text.md lines 1753–1757; content34.py line 35;
   core-zh-tw content34.py line 35. Same-class scan: "Silvester"
   occurs nowhere else in this edition; Neujahrseinkauf/
   Neujahrswaren for 年貨 match the established zh-cn-de usage and
   are not flagged.

## Verified clean

- Round-3 fix confirmed: P2 上期補報 note now "Menschenmengen beim
  Feuerwerk und Sonnenaufgang: [TO-FILL 2027-01-01]." (card
  p2-life, fits box); no "Feuerwerksmengen". Round-2 fix "Festkartei"
  still in place (P3), no "Festakte".
- Four SHA recomputed, all match dispatch/KIT: text 50,000 B
  7c5c88aece6ca1cd32cabc78acc5d81172202590f250d9e97c4dff83f6470310;
  print 1,104,243 B
  bb69ef9a21036326655ee5826f0c161ea85d4728a397c995e63448b51057b973;
  web 906,895 B
  92865dd7780d18ac3f8c7819dd4fa11b1837de7e1fa487b54e19acaf628f8fb4;
  ABSTRACT 603 B
  5306483c1c545fd9bfa33a26ddc5d5d7a6d231aacab2d8933fdd4b94c5cfacb3.
  Core zh-tw text SHA 233cceba… re-verified on core-zh-tw text.md.
- Full read, no sampling: all 8 pages of text.md read end to end;
  every added German string read against the removed core English
  page by page (freeze diff). No other mistranslation, no English
  explanation residue (only proper names/GSAT/YOASOBI/ibon/DEA),
  no repeated German words.
- Answers: keys 1–150 continuous (machine-checked) and each checked
  against its question/text/chart; arithmetic rechecked (7/10/11/21
  days, 10−7=3, 21−11=10, Jan 5→20 = 15, Jan 23–Feb 4 = 13,
  lights 18–23 = 5 h, doors→show = 3 h, Jan 4→22 = 18,
  Jan 4→10 = 6). P7 golden sentences verbatim from this issue with
  correct page refs (S. 1–6).
- Dates/weekdays rechecked with date -d Asia/Taipei: Jan 3 Sun,
  Jan 4 Mon, Jan 5 Tue, Jan 9 Sat, Jan 10 Sun, Jan 17 Sun,
  Jan 20 Wed, Jan 21 Thu, Jan 22 Fri, Jan 23 Sat, Jan 24 Sun,
  Jan 31 Sun, Feb 4 Thu, Feb 5 Fri, Feb 6 Sat, Feb 10 Wed,
  Feb 11 Thu, Feb 25 Thu — all as printed. Facts match
  trend-zh-tw.md anchors (tickets Jan 4–5, GSAT lookup Jan 5 09:00 /
  viewing Jan 21, WinterFest end Jan 5, tennis Jan 3–10, YOASOBI
  Jan 9–10, marathon Jan 17 / 78,000).
- Gates re-run by me: freeze diff --strict-cjk added CJK 0 on all
  8 pages (removed CJK only 英文講解 furniture); p8 compare CLEAN,
  150/150 noted, missing=[] extra=0 keydiff=[]; occlusion_audit
  0 flags, NEW vs core 0 (positive control fired); boxtitle_check
  46 titles, 587 body lines, 0 DEFECT/0 OBSERVE/0 marginal;
  checks.py PASS (quotes 2× each, SIMP_ONLY_HITS [], chart
  dots/bars exact).
- pdftotext -layout print vs web byte-identical, 105,051 B each;
  both PDFs 8 pages, 1462.5×2025 pts.
- CJK extra checks (TC face only, per dispatch): pdffonts print
  Noto Serif/Sans CJK tc + Newsreader/DejaVu/CairoFont, web
  Lucerna*TC subsets + LucernaNewsreader — no SC/JP/KR face.
  D2: zero CJK↔Latin adjacency pairs in text.md. Kinsoku: no
  line-initial closing punctuation on the 8 cards.
- All 8 cards viewed: no overflow/overlap/footer intrusion;
  images captioned 資料照片 with German Foto credits matching the
  pictures; chart bars 7/10/11/21 and P4 timeline correct.
- TO-FILL 31 preserved verbatim (2026-12-27×4, 2027-01-01×6,
  2027-01-03×9, 2027-01-05×2, 2027-01-10×10 by occurrence count,
  some line-wrapped in text.md), per adjudication not blocking.
- Print PDF 1,104,243 B > 1 MB, CJK subsets, KIT-recorded, accepted.
- Promises present: tickets Jan 4–5, GSAT Jan 5, WinterFest end,
  reader letters/best essay rolled to VOL.12 with disclosure;
  ABSTRACT German, single line, facts match issue.
