# PROOFREAD R2 (independent) — W52 nl-ja, De Lucerna VOL.9

Verdict: NOT FINAL — 1 finding (KIT count only; edition content clean).

## Finding
1. WEEKLY-KIT.md, Measurements: "freeze diff: added CJK 3,077 chars".
   Re-ran tools/freeze.py diff (core-nl/svg vs edition svg):
   TOTAL added CJK characters: 3,076; added Latin strings 69 (matches KIT).
   Fix: KIT 3,077 -> 3,076. No rebuild needed; four SHA unaffected.

## Verified clean (full round)
- Four SHA/size exact: text 55,945 B ed1ec8b7…f9e8a0; print 1,058,375 B
  6bc1d16c…d6bc; web q85 999,849 B a3f74c76…8639; ABSTRACT 528 B
  158ff7f6…7cca (Japanese, single line, no ASCII double quotes, VOL.9,
  150 exercises, A2–B2).
- Dutch frozen vs core-nl: freeze diff added Latin = 69 explanation/
  furniture fragments only (headwords, numbers, split runs), no new Dutch
  core text; removed = Chinese explanation layer + replaced slogan.
  Serious Request Glazen Huis closes Thu 24 Dec 20:00, Openingsshow
  23:00, Top 2000 from Fri 25 Dec 00:00 — verbatim.
- Japanese layer read in full (text.md + 8 cards): no mistranslation or
  contradiction found. Qualifiers kept: F1だけ/最も軽い, 12歳から,
  16:00から入園, 例文で実際の手紙ではありません + VOL.10 carry-over
  (P7 letter complete incl. disclosure), 唯一の答えはありません.
  tot en met inclusive: 1月3日まで（3日を含む） x3 (holidays, darts).
  Golden sentences verbatim Dutch, Japanese keeps だけ/最も軽い;
  EN JIJ and preview short lines drop no qualifier that changes meaning.
  冬至, 決勝 (finale, not 優勝), instruction person consistent
  (ください), Japanese number/date formats, tense checked.
  No 優勝/風物詩/男女各/品目/までに-date usage in this edition.
- 150 exercises: numbers 1–150 continuous in text.md; registry measured
  TOTAL 150, levels A2 47/B1 71/B2 32, pages 10/18/18/18/18/18/12/38,
  types 64/45/8/7/8/13/4/1 — all match KIT. Model essay 92 words.
  Answers rechecked against stems/articles/chart (88+2=90, 2000-19=1981,
  98-10=88, PSV 38, 7h41, solstice 21:50). p8.py compare CLEAN,
  150/150 noted both, missing=[], extra=0, keydiff=[137,138] sanctioned;
  stems 139/140 Japanese with Dutch keys frozen.
- TO-FILL 9 verbatim (T1, T2x2, T3x2, T4–T7) in text.md, print, web.
- Gates re-run: occlusion_audit selftest OK, 0 flags, NEW vs core 0;
  boxtitle_check 25 titles/349 body lines, 0 DEFECT/0 OBSERVE;
  spill_sweep 26 boxes, 0 SPILL, 89 OBSERVE (all adjudicated non-spill
  neighbours on cards). Box titles/column heads/instruction right edges
  inspected on all 8 cards: no overflow, overlap, footer intrusion;
  CJK-Latin junctions clean (Top 2000は, PSVが, 20:00に etc.).
  Column heads match core content (no zh-tw B1 ticket/exam head applied).
- Fonts: pdffonts print+web = Noto Sans/Serif CJK JP only, no SC/TC/KR;
  JP glyph forms on cards. Both PDFs 8 pages, 1462.5x2025 pt.
  pdftotext print == web byte-identical, 54,054 B each, text layer present.
- Dates/weekdays TZ=Europe/Amsterdam date -d: 21 Mon, 24 Thu, 25 Fri,
  26 Sat, 27 Sun, 28 Mon, 31 Thu, 15 Tue, 14/7 Mon, 3 Jan Sun,
  4 Jan Mon, 28 Feb Sun — all match print.
- KIT other own counts measured: flows, P8 last baseline y=2535.64,
  answers min font 13.5 SVG units, spill/boxtitle/p8 numbers — match.
- text.md box titles complete (all 25 boxtitle titles present).

Note: registry count check via dump_reg.py re-saved edition (and core
p1–p7) SVGs deterministically (flows identical to KIT); four SHA
re-verified unchanged afterwards. No insert/commit/push; weekly-direct
untouched.
