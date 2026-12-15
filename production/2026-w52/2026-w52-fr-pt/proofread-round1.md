# Proofread round 1 (builder self-check) — W52 fr-pt VOL.9

Not a FINAL certification. Independent proofread still required.

## Scope checked
- All 8 cards viewed at full size (p1–p8): no overflow, overlap, footer intrusion,
  clipped headings or tofu. Badge/footer/page line Portuguese on every page
  (`Página {n} de 8`); gloss prefix `Nota — `.
- Explanation layer read in full (expl.py 309 keys, European Portuguese):
  encomendas/saldos/ceia/tronco de Natal/râguebi/desporto/equipa forms used;
  no Brazilian forms spotted; dates/weekdays agree with core
  (21 seg, 24 qui, 25 sex, 26 sáb, 27 dom — `date -d` Europe/Paris verified).
- French core untouched: content*.py cmp-identical to core; stem_e1–e5 byte-identical;
  registry vs core differs only in 145 note fields + #150 writing key.
- 150 keys: registry-generated; p8 compare CLEAN, noted 121/150 = core, keydiff=[150].
- TO-FILL: 10 markers verbatim in text.md, SVG and pdftotext print (8 items, core KIT).
- Mechanical gates: run TOTAL 150 zero warnings; freeze baseline 8/8, diff added
  CJK 17×U+3000 only; occlusion 0 flags; boxtitle 0 DEFECT (after 1 fix:
  mots_photo `um programa de televisão` → `um programa de TV`, +11.5 px over);
  spill 0 SPILL/105 OBSERVE; pdftotext print=web 48,901 B byte-identical,
  unchanged by flate_to_jpeg (print q80 worst diff 0.000137; web q80 0.000524
  over gate → q85 worst 0.000141, recorded in KIT).
- P8 min font 11.25 pt; last content bbox bottom 1914.4 pt (footer 1971.4 pt).
- ABSTRACT.txt: single line Portuguese, no ASCII double quotes, 318 B.

## Findings
- 1 build-time defect found and fixed (boxtitle overflow above), rebuilt and
  re-gated to 0 DEFECT before render. No other issues found in this self-check.

## Verdict
Builder self-check complete, ready for independent proofread. NOT FINAL.
