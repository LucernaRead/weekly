# Proofread round 1 — builder self-check (NOT FINAL) — 2026-w53-fr-it

Builder self-check only; does not certify FINAL. Awaiting independent proofread.

## Scope checked
- Full visible text read page by page (text.md + 8 cards): French core layer frozen
  (content*.py byte-identical to core-fr, diff -rq; freeze baseline 8/8, freeze diff
  added CJK 29 all U+3000 separators, removed strings = French explanation layer).
- Italian explanation layer: furniture/badge/footer vs W52 fr-it and tables.py
  (badge TESTI IN FRANCESE　SPIEGAZIONI IN ITALIANO — L'EDIZIONE PER I LETTORI
  ITALIANI visible P1; footer pairing + Pagina n di 8 on all 8 pages; gloss prefix
  Nota — ). Glosses g1–g6, bridges, heads, P7 grammar points, courrier
  comment/disclosure, writing instruction and all P8 notes read in Italian; French
  remains only as target text, quoted terms, frozen stems e1–e5 and core exercise
  labels (e.g. Vrai ou faux ? ×5, same as fr-en/core content layer).
- 150 exercises: registry TOTAL 150 (10/15/18/18/17/18/12/42; A2 51 B1 76 B2 23);
  p8 compare CLEAN, noted 121/150 both, keydiff=[150] translated writing label only.
  Answer notes spot-checked against stems on P8 card (dates, 46 %, 174, comparatives,
  si + conditionnel, il est prévu que + indicatif).
- Dates/weekdays TZ='Europe/Paris' date -d: 28 Dec Mon … 3 Jan Sun, 4/6 Jan,
  15/28 Jan, 1 Feb Mon, 18 Apr 2027 Sun — all match print.
- TO-FILL: 14 markers in text.md and pdftotext print, same 11 items as core KIT;
  none filled, no result pre-written. Reader-letters example disclosure in Italian,
  promise rolled to VOL.11 as core.
- 8 cards viewed: no overflow, overlap, footer intrusion or tofu; images and credits
  as core (Arc CC0, galette CC0, Lens–PSG archive Sept 2020 CC0, Serre Chevalier PD).

## Findings fixed during build
1. head_outils HEAD TOO WIDE → shortened to STRUMENTI (W52 fr-it precedent), re-ran.
2. mots_photo monde-ouvert line boxtitle DEFECT +13.5px → shortened, boxtitle 0.

## Gates (post-fix)
run.py TOTAL 150 zero warnings; occlusion 0 flags; boxtitle 0 DEFECT/0 OBSERVE;
spill 0 SPILL/104 OBSERVE; pdftotext print=web 48,704 B byte-identical, unchanged by
q80 JPEG passthrough; render diff ≤0.0005 both; P8 min font 11.25 pt, last content
bbox bottom 1914.4 pt, footer baseline 1968 pt; pdffonts subsets embedded.

## Conclusion
Self-check clean after the two fixes above. Not FINAL — independent proofread required.
