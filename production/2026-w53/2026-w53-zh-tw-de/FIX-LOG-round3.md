# FIX LOG round 3 — W53 zh-tw-de (VOL.10)

Fixer pass after independent proofread round 2 (NOT FINAL, 4 findings +
3 ambiguities), coordinator adjudication applied item by item. All
changes in the German explanation layer; Traditional Chinese core
frozen, no core string touched. Pre-fix four SHA verified against the
dispatch before any edit (text 49,652 B / print 1,201,241 B / web
965,462 B / ABSTRACT 563 B, all exact).

## Changes (count-checked literal replacements in build source)

1. P5 Mayday gloss (content56.py): „162 Shows in 106 Minuten, vor
   zwei Jahren Pause." → „… vor einer zweijährigen Pause."
2. P4 gloss (content34.py): „in Kaohsiung Arena und Xinzhuang
   Gymnasium" → „in Kaohsiung Arena und Sporthalle Xinzhuang".
3. P3 gloss (content34.py): „1314 klingt wie ein Leben zusammen" →
   „1314 klingt wie ein Leben lang zusammen"; Q30 answer note (printed
   on P8): „1314 klingt wie ein Leben." → „1314 klingt wie ein Leben
   lang zusammen."
4. P5 gloss (content56.py): „zuerst den schließenden Ort, und früh
   gehen." → comma deleted.
5. text.md page headings (export_zhtw_textmd.py): English
   `## Page N — …` → German headings after this week's zh-cn-de
   precedent, section names in Traditional: 頭版　Titelseite /
   生活　Leben / 文化　Kultur / 體育　Sport / 青年　Jugend /
   深讀　Tiefenlektüre / 詞語　Sprachfokus /
   測驗與答案　Test und Lösungen.
6. P6 „Grundlohn" split by body context (content56.py, all three
   occurrences): 本薪 → „Grundgehalt" (payslip gloss „Grundgehalt plus
   feste Zulagen"; side box „Grundgehalt? Versicherte Stufe? Ihr
   Anteil?"); 基本工資 → „gesetzlicher Mindestlohn" (name-change gloss
   „Aus dem gesetzlichen Mindestlohn wurde Mindestlohn (Gesetz,
   1. Jan. 2025).", distinguishing it from 最低工資 = „Mindestlohn").
   A first longer wording overflowed flow P6-main; shortened to the
   printed form, re-run clean.
7. P2 metro gloss (content12.py): „31. Dez. 6 Uhr bis 1. Jan.
   Mitternacht." → „31. Dez. 6 Uhr bis 24 Uhr am 1. Jan." (42 hours /
   1月1日晚上12點 fix the end of Jan 1).

Residue scan after edits: Grundlohn / Gymnasium / „vor zwei Jahren" /
„ein Leben zusammen" / „1. Jan. Mitternacht" / stray comma — 0 hits in
source, text.md and PDF text.

## Rebuild + gates (whole issue re-rendered)

- run.py: TOTAL 150, zero warnings (after the item-6 shortening).
- checks.py: PASS (quotes 2×, SIMP_ONLY_HITS [], chart geometry exact).
- freeze.py diff --strict-cjk: added CJK = 18, exactly 德/語 ×9
  furniture (adjudicated exception, as round 2); no core CJK change.
- p8.py compare: CLEAN, 150/150, missing=[] extra_count=0 keydiff=[].
- occlusion_audit.py svg: selftest OK, 0 flags.
- boxtitle_check.py: 46 titles, 0/0/0. spill_sweep.py: 0 SPILL
  (147 OBSERVE).
- style_check.py: 8 pages, P8 min font 9.75 pt, badges 138, no
  mismatch; palette extras = core chart/moth set.
- Render under render lock (own lock claimed 2026-12-21T14:58:35Z,
  avail 1,932 MB; released 15:01:48Z) + webpdf; JPEG q80 passthrough +
  font dedup on print and web.
- pdftotext -layout: print = web = both raw stages byte-identical,
  104,212 B each. PDFs 8 pages, 1462.5×2025 pts.
- pdffonts: print NotoSerifCJKtc / NotoSansCJKtc only (+ Newsreader,
  DejaVu, masthead); web LucernaNoto*TC subsets only. No SC/JP face.
- TO-FILL: 24 markers, unchanged. ABSTRACT.txt unchanged.
- Cards P2–P6 + P8 viewed: all seven fixes print correctly, no
  overflow/overlap/footer intrusion.

## New four SHA

- `2026-w53-zh-tw-de.text.md` a8a6fe30f426926dd768c3ea93a22e1405a2e86262b406add852a25101dc82b6, 49,685 B
- `Lucerna-VOL10-zh-tw-de.pdf` aca39767d9b1e9e6d87c85195db930fda19e304904ce5f3392b2294ac19f467f, 1,201,327 B
- `Lucerna-VOL10-zh-tw-de-web.pdf` c315d3de61ed5bd0098857be135e7b1351900e23c8bb6add15e24d78d9849ebf, 965,531 B
- `ABSTRACT.txt` 65e73efc10b40cc5bc89a5445651a4fda2c8851a2912bff1bc11f085162f9a11, 563 B (unchanged)

Not self-certified FINAL; fresh independent proofread round required.
No git, no publish.
