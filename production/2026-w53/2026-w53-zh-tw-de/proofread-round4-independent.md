FINAL

# Proofread round 4 (independent) — W53 zh-tw-de VOL.10 (2026-12-28–2027-01-03)

Independent proofreader, sceptical full pass after round-3 fixes.
Read in full: SOP (`weekly-direct/SOP.md`), proofreader brief, this
edition's WEEKLY-KIT, core-zh-tw WEEKLY-KIT (frozen baseline),
proofread-round2-independent.md (NOT FINAL 4+3), FIX-LOG-round3.md,
proofread-round3.md, and the complete edition text
(`2026-w53-zh-tw-de.text.md`, all 8 pages). All gates below re-run by
me; `run.py` not run in the edition directory; no source changed,
no git, no publish.

## Four SHA — all match dispatch/KIT exactly

- text `2026-w53-zh-tw-de.text.md` 49,685 B
  `a8a6fe30f426926dd768c3ea93a22e1405a2e86262b406add852a25101dc82b6` ✓
- print `Lucerna-VOL10-zh-tw-de.pdf` 1,201,327 B
  `aca39767d9b1e9e6d87c85195db930fda19e304904ce5f3392b2294ac19f467f` ✓
- web `Lucerna-VOL10-zh-tw-de-web.pdf` 965,531 B
  `c315d3de61ed5bd0098857be135e7b1351900e23c8bb6add15e24d78d9849ebf` ✓
- `ABSTRACT.txt` 563 B
  `65e73efc10b40cc5bc89a5445651a4fda2c8851a2912bff1bc11f085162f9a11` ✓

## Seven round-3 fixes — each verified in print text and on cards

1. P5 Mayday gloss: „162 Shows in 106 Minuten, vor einer
   zweijährigen Pause." — matches 接下來休團兩年 / 休團前最後一個跨年；
   „vor zwei Jahren" residue 0.
2. P4 gloss: „in Kaohsiung Arena und Sporthalle Xinzhuang"
   （新莊體育館）; „Gymnasium" residue 0.
3. P3 gloss and P8 note 30: both „1314 klingt wie ein Leben lang
   zusammen" (2 occurrences, 一生一世）; short form residue 0.
4. P5 gloss comma deleted: „zuerst den schließenden Ort und früh
   gehen."; comma form residue 0.
5. text.md page headings German (8): 頭版　Titelseite / 生活　Leben /
   文化　Kultur / 體育　Sport / 青年　Jugend / 深讀　Tiefenlektüre /
   詞語　Sprachfokus / 測驗與答案　Test und Lösungen; no English
   `## Page …` heading remains.
6. P6 wage terms split: 本薪 = „Grundgehalt" (payslip gloss
   „Grundgehalt plus feste Zulagen" + side box „Grundgehalt?
   Versicherte Stufe? Ihr Anteil?"), 基本工資 = „gesetzlicher
   Mindestlohn" („Aus dem gesetzlichen Mindestlohn wurde
   Mindestlohn (Gesetz, 1. Jan. 2025)."), distinct from 最低工資 =
   „Mindestlohn"; „Grundlohn" residue 0 in source, text.md and PDF.
7. P2 metro gloss: „31. Dez. 6 Uhr bis 24 Uhr am 1. Jan." —
   consistent with 42 hours and 1月1日晚上12點；
   „1. Jan. Mitternacht" residue 0.

## Freeze / fan-out gates (re-run by me)

- `freeze.py diff --strict-cjk`: added CJK = 18, exactly 德×9 + 語×9
  (P1 +4: subline + footer; P2–P8 +2 each: footer), the adjudicated
  德語講解 furniture exception replacing core 英文講解； removed CJK
  only that furniture plus footer 第/版/共 (→ „Seite N von 8"). No
  core article, stem, option or key CJK added, removed or altered.
  The tool's STRICT-CJK FAIL is solely this exception.
- `p8.py compare`: **CLEAN**, core 150 noted / edition 150 noted,
  missing=[] extra_count=0 uncertain=[] **keydiff=[]**.
- `occlusion_audit.py svg`: selftest OK (all planted classes fired),
  **0 flags**.
- `boxtitle_check.py .`: 46 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
- `spill_sweep.py .`: 0 SPILL (147 OBSERVE, furniture neighbours).
- `checks.py`: PASS — 8 golden quotes exactly 2×, **SIMP_ONLY_HITS []**
  (no Simplified-only characters), P4 dots [582.5, 977.0, 1371.5] and
  P6 bars [548.0, 634.6, 935.6, 980.0] exact.
- `style_check.py`: 8 pages, P8 min font 9.75 pt, badges 138, no badge
  mismatch; palette extras are the chart/moth set, same as core.
- PDFs: 8 pages, 1462.5×2025 pts both. `pdftotext -layout` print =
  web byte-identical, 104,212 B each (text layer present).
- `pdffonts`: print NotoSerifCJKtc / NotoSansCJKtc only (+ Newsreader,
  DejaVu, masthead); web LucernaNoto*TC subsets only. **No SC/JP face**
  in either PDF.

## Full-text / answer / fact checks (whole issue, not only the fixes)

- All 8 pages read in full: Traditional Chinese core frozen, German
  explanation layer fully German — glosses, bands, instruction labels
  (Lückentext/Zuordnen/Verstanden?/Rechnen/Grafik lesen), captions and
  credits, footers „Seite N von 8", P8 notes „Notizen auf Deutsch",
  text.md headings German. English residue scan: only proper names
  (Taipei 101, Ultimate Song Chart Awards, AsiaWorld-Expo, GSAT,
  TPBL, P. LEAGUE+, WinterFest, Christmasland). No Chinese explanation
  residue beyond the frozen core and the 德語講解 furniture; glossed
  terms (P7 lists 倒數/跨年/連假/曙光， 散場/分流/學測/試場，
  公眾假期/躉船/即場投票/收官 and note terms) all occur in the body.
- 150 answers re-checked one by one against stems/articles/charts;
  keys identical to core (p8 keydiff=[]), numbering 1–150 continuous,
  page order and badges as KIT. Arithmetic re-derived: 10−3=7;
  360 s=6 min; 999−360=639; 13 min 14 s=794 s; Dec 30→Jan 3=4;
  106 min=1 h 46 min; Dec 28→Jan 22=25; 30,900−29,500=1,400;
  30,900−20,008=10,892; Dec 31→Jan 3=3; +4.745% as printed.
  Writing model 136 chars (120–180) at Q150.
- Weekdays verified with `date -d` Asia/Taipei: 2026-12-25 Fri,
  12-27 Sun, 12-28 Mon, 12-30 Wed, 12-31 Thu, 2027-01-01 Fri,
  01-02 Sat, 01-03 Sun, 01-04 Mon, 01-05 Tue, 01-21 Thu, 01-22 Fri,
  01-24 Sun, 02-04 Thu, 02-10 Wed, 02-25 Thu, 03-27 Sat — all as
  printed in body and German glosses.
- TO-FILL: **24 markers**, exactly as core — per page P1×2, P2×2,
  P3×1, P4×13, P5×6 (PDF page count); dates in text.md 2027-01-01 ×8,
  2027-01-03 ×10, 2026-12-27 ×6; nothing result-type pre-written.
- ABSTRACT.txt: German, single line, no ASCII double quote, real
  topics + A2–B2 + 150 Übungen + VOL.10 + dates.
- Outward content: no internal semantics in text.md (scan: SOP /
  proofread / occlusion / freeze / W53 / zh-tw / scratch / github all
  0; VOL.10 is the printed issue number); TO-FILL is the by-design
  marker only.
- 8 cards viewed page by page: no overflow, overlap, footer intrusion
  or clipped German furniture; all seven fixes print correctly;
  captions match pictures and credit lines (sunrise file photo
  labelled non-Taiwan, c.1920 harbour archive photo, basketball
  archive photo, notes/books stock).

## Verdict

FINAL — one full independent round, zero findings. The seven round-3
fixes are correct and complete; core layer, freeze exception, P8
equality, geometry, fonts, TO-FILL and the four SHA are all clean.
