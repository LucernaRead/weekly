# PROOFREAD R3 (independent) — W52 nl-ja, De Lucerna VOL.9

Verdict: FINAL — complete round, zero findings.

## Verified
- Four SHA/size exact: text 55,945 B ed1ec8b7…f9e8a0; print 1,058,375 B
  6bc1d16c…d6bc; web q85 999,849 B a3f74c76…8639; ABSTRACT 528 B
  158ff7f6…7cca (Japanese, single line, no ASCII double quotes, VOL.9,
  150 exercises, A2–B2). Both PDFs 8 pages, 1462.5x2025 pt.
- Dutch frozen vs core-nl: freeze.py diff added CJK 3,076 (KIT now
  correct), added Latin 69 = explanation/furniture fragments only
  (headwords, numbers, CJK-boundary split runs), no new Dutch core
  text; removed = Chinese explanation layer + replaced slogan.
  Glazen Huis closes Thu 24 Dec 20:00, Openingsshow 23:00, Top 2000
  from Fri 25 Dec 00:00 — verbatim.
- Japanese layer read in full (text.md + 8 cards) against core:
  qualifiers kept (F1だけ/最も軽い, 12歳から, 16:00から入園,
  例文で実際の手紙ではありません + VOL.10 carry-over,
  唯一の答えはありません); tot en met inclusive:
  1月3日まで（3日を含む） x3 (holidays x2, darts); golden sentences
  verbatim Dutch (all 8 present in body), Japanese keeps だけ/最も軽い;
  EN JIJ and VOL.10 preview drop no meaning-changing qualifier;
  冬至, 決勝 (finale, not 優勝), person (ください), numbers/dates,
  tense all correct. No mistranslation or contradiction found.
- 150 exercises: 1–150 continuous; levels A2 47/B1 71/B2 32, pages
  10/18/18/18/18/18/12/38 measured from text.md; model essay 92 words.
  Answers rechecked vs stems/articles/chart (98-10=88, 88+2=90,
  2000-19=1981, PSV 38, 7h41, solstice 21:50, 76-74).
  p8.py compare CLEAN, 150/150 noted both, missing=[], extra=0,
  uncertain=[], keydiff=[137,138] sanctioned; stems 139/140 Japanese
  with Dutch keys frozen.
- TO-FILL 9 verbatim (T1, T2x2, T3x2, T4–T7) in text.md, print, web.
- Gates re-run: occlusion_audit selftest OK, 0 flags, NEW vs core 0;
  boxtitle_check 25 titles/349 body lines, 0 DEFECT/0 OBSERVE;
  spill_sweep 26 boxes, 0 SPILL, 89 OBSERVE (non-spill neighbours,
  adjudicated on cards). All 8 cards viewed: no overflow, overlap,
  footer intrusion, right-edge ink or CJK-Latin junction defect;
  badge/footer pairing visible every page.
- Fonts: pdffonts print+web = Noto Sans/Serif CJK JP only, no
  SC/TC/KR; JP glyph forms on cards. pdftotext print == web
  byte-identical, 54,054 B each, web text layer present.
- Dates/weekdays TZ=Europe/Amsterdam date -d: 7/14 Mon, 15 Tue,
  20 Sun, 21 Mon, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon,
  31 Thu, 3 Jan Sun, 4 Jan Mon, 28 Feb Sun — all match print.
- KIT own counts measured: freeze added CJK 3,076, Latin 69;
  P8 last answer baseline y=2535.64, answers min font 13.5 SVG units;
  boxtitle/spill/p8 numbers match. text.md first-line title correct;
  all core Dutch box/column titles present in edition text.md.

No insert/commit/push; weekly-direct untouched.
