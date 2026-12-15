# Proofread round 1 (self) — 2026-w52-fr-zh-tw, 2026-12-14

NOT FINAL. Builder self-check only; awaiting independent proofread.

## Scope
- Full visible text read page by page (text.md export, P1–P8).
- Explanation layer (expl.py, 309 keys) checked key-by-key against
  core-fr French values: native Traditional Chinese, no Simplified
  residue in printed text, qualifiers kept when shortened
  (劃線價過去30天最低價; 排定的節目可能變更—不要與比賽結果混淆;
  26日只有阿爾薩斯-摩澤爾放假; 尚未實現 vs 結果已經確定).
- Reader-layer traps checked: no Hong Kong holiday (25 Dec only;
  26 Dec Alsace-Moselle only), 連假 only glossing un pont, amounts in
  euros (no NT$), no 八強/HBL/local substitution.
- 150 keys rechecked: registry vs core identical except Q150 writing
  key (translated) and answer notes; p8 compare CLEAN 121=121,
  keydiff=[150] explained.
- Dates/weekdays verified with date -d (Europe/Paris): 21 Mon–27 Sun
  Dec 2026, 12 Dec Sat, 6 Jan 2027 Wed, 18 Apr/2 May 2027 Sun.
- Band heads checked against core (French head + TC gloss each page);
  footers 第N版／共8版, badges present.
- All 8 cards visually inspected: seams (CJK/Latin junctions),
  right edges, box titles, image captions/credits, no overflow,
  no clipped text; P8 answers legible at 11.25 pt.
- TO-FILL: 10 markers verbatim from core (8 items, see KIT).

## Findings / fixes this round
1. ABSTRACT.txt lacked 學法語 search phrase and VOL.9 — revised
   (single line, TC, no ASCII double quotes). No other text change;
   predecessor translation stood as audited.
2. Web PDF q80 render diff 0.000524 exceeded 0.0005 gate — re-encoded
   q85, diff 0.000141, recorded in KIT.

## Retained as-is
- Q22/Q87/Q140–144 notes repeat the matching letter (pont = 連假 a) —
  core pattern, retained.
- P1 headline flow note y=1825 vs bottom 1812 — core's own, visually
  clear above rule, retained.
- Print PDF 1,108,014 B after q80 + font_dedup (TC subsets) — recorded
  in KIT.

## Gates
run TOTAL 150 zero warnings; head_check PASS; freeze baseline 8/8,
diff added CJK 2,424 / Latin 260 all explanation-layer; p8 CLEAN
121=121 keydiff[150]; occlusion 0 flags; boxtitle 0 DEFECT;
spill 0 SPILL; pdftotext print/web byte-identical (47,180 B);
print diff 0.000137, web q85 diff 0.000141.
