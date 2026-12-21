# Proofread round 3 (fixer self-check) — W53 zh-tw-de VOL.10

NOT FINAL — fixer self-check only; a fresh full independent round is
required before delivery.

Scope: the 7 coordinator-adjudicated fixes from independent round 2
(4 findings + 3 ambiguities), whole issue re-rendered, all mechanical
gates re-run. Detail in FIX-LOG-round3.md.

- Finding 1 (P5 „vor zwei Jahren Pause"): now „vor einer
  zweijährigen Pause" — matches 接下來休團兩年 / 休團前最後一個跨年.
- Finding 2 (P4 „Xinzhuang Gymnasium"): now „Sporthalle Xinzhuang"
  （新莊體育館）; no false-friend school reading.
- Finding 3 (P3 gloss + P8 note 30): both now „ein Leben lang
  zusammen" for 一生一世.
- Finding 4 (P5 comma): deleted.
- Ambiguity 1 (text.md English headings): now German headings after
  the zh-cn-de precedent （頭版　Titelseite … 測驗與答案　Test und
  Lösungen); no English residue in text.md headings.
- Ambiguity 2 (P6 „Grundlohn" ×2 terms): 本薪 = „Grundgehalt"
  (payslip gloss + side box), 基本工資 = „gesetzlicher Mindestlohn"
  vs 最低工資 = „Mindestlohn"; the distinction the article teaches is
  now visible in German. „Grundlohn" occurs nowhere.
- Ambiguity 3 (P2 „1. Jan. Mitternacht"): now „24 Uhr am 1. Jan.",
  consistent with the stated 42 hours and 1月1日晚上12點.

Gates: run.py TOTAL 150 zero warnings; checks.py PASS; freeze diff
added CJK = 18 德/語 furniture only (adjudicated exception); p8
compare CLEAN keydiff=[]; occlusion 0 flags; boxtitle 0/0/0; spill
0 SPILL; style_check P8 min 9.75 pt, badges 138 no mismatch;
pdftotext print = web = raw stages byte-identical (104,212 B);
pdffonts TC faces only, no SC/JP; TO-FILL 24 unchanged; ABSTRACT
unchanged. Cards P2–P6 + P8 viewed, fixes print cleanly.

New four SHA: text 49,685 B
a8a6fe30f426926dd768c3ea93a22e1405a2e86262b406add852a25101dc82b6;
print 1,201,327 B
aca39767d9b1e9e6d87c85195db930fda19e304904ce5f3392b2294ac19f467f;
web 965,531 B
c315d3de61ed5bd0098857be135e7b1351900e23c8bb6add15e24d78d9849ebf;
ABSTRACT 563 B
65e73efc10b40cc5bc89a5445651a4fda2c8851a2912bff1bc11f085162f9a11
(unchanged).
