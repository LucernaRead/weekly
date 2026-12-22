# proofread-round1 — W53 fr-nl builder self-check (not FINAL)

Builder self-check only; does not certify FINAL. Awaiting independent proofread.

## Scope read
- Full visible text read page by page (text.md + 8 cards): French core layer
  byte-identical to core-fr (content*.py cmp-identical; freeze diff removed
  strings are the French explanation layer only). Dutch explanation layer read
  for de/het, verb position, prepositions, Dutch times (20.45 uur), 46% /
  1.605 number style, weekday/date pairs (date -d Europe/Paris, all match).
- All 150 keys re-derived against stems via registry diff vs core: only 141
  note fields and #150 writing key (Dutch) differ; every other key identical.
- Gloss terms unchanged from core; core round 4 verified each glossed word
  occurs in the body. TO-FILL 14 markers, same order as core, none filled.
- Furniture verbatim from tables.py furniture nl --target fr (badge, footer,
  Pagina {n} van 8, Uitleg —). ABSTRACT Dutch single line, no ASCII quotes.

## Gates (evidence in WEEKLY-KIT Measurements)
- run.py TOTAL 150 zero warnings; freeze baseline 8/8, diff added CJK 26 all
  U+3000 (visible 0); p8 compare CLEAN keydiff=[150], extract noted 121/150
  (PRINT_NOTES design as core); occlusion 0; boxtitle 0 DEFECT (2 shortenings
  applied during build, then re-verified); spill 0; style rc=0; edge 0 TOUCH.
- pdftotext print/web byte-identical 48,638 B; q80 render diff print 9.22e-05,
  web 2.39e-04 (≤0.0005); P8 min font 11.25 pt, last content bbox 1920.2/2025 pt.
- 8 cards viewed individually: no overflow, overlap, footer intrusion or tofu;
  badge pairing on P1, footer pairing every page, image credits as core.

## Findings during build (fixed, re-rendered/re-verified)
1. boxtitle DEFECT P1 agenda_sub over +5.5px → shortened to «Van 28 december
   tot 3 januari».
2. boxtitle DEFECT P5 mots_photo gloss over +46.5px → shortened to «un monde
   ouvert — immens groot».
No other defects found in this self-check round.
