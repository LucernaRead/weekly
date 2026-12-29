FINAL
# Proofread round 2 (independent) — 2027-w01-it-fr (VOL.11)

Zero findings. TO-FILL 8 markers present by design (P1 Lotteria, P3 cinema,
P4 Serie A x2 + sci + programme line, P6 manovra x2), same places as core;
per dispatch adjudication they do not block FINAL.

## Scope checked in full
- All visible text read page by page (text.md 1,858 lines): Italian core
  spelling/agreement/conjugation, French explanation layer (glosses,
  captions, instructions, furniture, answer notes) — accents, guillemets,
  spacing before ?/:/!, no leftover Italian explanation beyond core
  furniture kept by precedent (contents, band-subtitle Italian half,
  headings, calendar/fact boxes, four Italian-only box titles).
  Glossed words all occur in the body text.
- All 150 answers re-checked against stems/text/chart: numbering
  continuous 1-150, levels/pages consistent, contents cross-refs correct.
  Arithmetic re-done: IRPEF saving 0/250/500 at 50.000/52.500/55.000
  (10% of excess over 50.000), bonus mamme 100x12=1.200, 500+1.200=1.700,
  Serie A 10+8=18 matches, discounts 100-30%=70 / -50%=50.
  Model text counted: 89 words, as printed.
- Dates/weekdays re-verified TZ=Europe/Rome date -d: 2027-01-04 Mon,
  01-05 Tue, 01-06 Wed, 01-07 Thu, 01-08 Fri, 01-09 Sat, 01-10 Sun;
  Sanremo 2027-02-16 Tue to 02-20 Sat. Facts spot-checked against
  trend-it.md and a fresh web search (Sanremo 2027: De Martino host/
  artistic director, 25 Campioni incl. Primogenito & Santamarea ex aequo,
  named artists and the two Giovani song titles all match).
- All 8 cards viewed: no overflow, overlap, footer intrusion; images
  match captions/credits (CC0/PD per assets/CREDITS.md, 7 assets).
- ABSTRACT.txt: single line, French, no ASCII double quote, topics,
  A2-B2 and 150 exercises stated.

## Mechanical gates re-run by proofreader
- occlusion_audit.py svg: selftest OK, 0 flags.
- boxtitle_check.py: 24 titles, 210 body lines, 0 DEFECT, 0 OBSERVE.
- p8.py compare vs core: CLEAN, 150 noted = 150 noted, missing=[],
  extra_count=0, uncertain=[], keydiff=[] (keys unchanged).
- freeze.py diff vs core: added CJK 32, all U+3000 separators; added
  Latin 490 strings = French explanation layer. Matches KIT.
- pdftotext -layout print vs web: byte-identical (114,020 B each).
  Both PDFs 8 pages, 1462.5x2025 pt.

## SHA256 re-computed (all match dispatch/KIT)
    1c0bd394226bc1297409444944544191faef051f1f701149a66ecb54543554b6  2027-w01-it-fr.text.md
    aaa981f51318d19e7c847b13590c8015f76edba97305171f30a8903ad6cf6ceb  La-Lucerna-VOL11-it-fr.pdf
    15ff1074ea3570e8407a67776291ff1dfad47e7fe7bcc00102e40605ff028413  La-Lucerna-VOL11-it-fr-web.pdf
    4dc9595b8b896aa3de71b271e7b45c73108422362bf28221f98ae04fbba3757b  ABSTRACT.txt
    575fa8f75f267a6ce8988241d8f33d84426c72351a03288a77dac60560ce266b  core-it text (matches dispatch)
