# Proofread round 1 (builder self-check, not FINAL) — W53 nl-it

Date: 2026-12-21. Builder self-proofread of the fan-out edition
(target nl × reader it). Dutch core layer frozen from FINAL core-nl;
this round checks the Italian explanation layer, furniture, and all
mechanical gates. A fresh independent round is required before FINAL
(SOP §8.4); this report does not self-certify.

## Scope checked
- All 254 Italian explanation strings read in full (map.json values),
  against the Dutch articles/stems and the core Chinese glosses.
- 8 cards viewed in full; P1 word gloss and P7 golden block re-viewed
  as crops (scratch qc/) after fixes.
- Registry vs core: 150/150 page/level, keydiff [137, 138, 150]
  (sanctioned translation/writing keys). Numbering continuous.
- TO-FILL: 8 printed markers T1×2, T2×2, T3, T4, T5, T6, verbatim and
  in core order; no results pre-written.
- Golden sentences 8/8 verbatim in the text export; Italian
  translations checked against the Dutch.
- Glossed Dutch words occur in the articles (core FINAL verification;
  Dutch layer frozen, freeze diff added CJK = 9 U+3000 only).
- Dates/weekdays TZ=Europe/Amsterdam date -d; arithmetic 98−10=88,
  30+15=45, last-hour 9 songs.
- Captions/credits match images as core; no internal-structure
  semantics on reader pages; no Chinese residue (visible CJK 0).

## Findings found and fixed during build
1. P1 bridge gloss overflowed the headline flow — shortened.
2. P1 agenda/contents/week-in-numbers titles overflowed their boxes
   (occlusion EDGE/TEXTX, boxtitle DEFECT ×5, then ×1) — shortened
   to Appuntamenti / Indice / In numeri / Trucco / La parola.
3. P1 word-of-week gloss second line sat on the row rule — shortened
   to one line.
4. P7 last golden translation clipped by the VOLGENDE WEEK band —
   golden translations shortened; re-viewed clean as crop.
5. P8 match instruction overflowed into the next column — Abbina.
6. Italian polish: jaarwisseling gloss (fine dell'anno), IkPas
   student-version note, NOS Jaaroverzicht note, F1 golden
   translation (tutto l'anno retained).

## Gates (final build)
run.py TOTAL 150 zero warnings; freeze baseline 8/8 + diff (added
CJK 9 U+3000, added Latin 446); p8 CLEAN 150/150 keydiff [137, 138];
occlusion 0 flags; boxtitle 0 DEFECT/0 OBSERVE; spill 0 SPILL;
style_check rc=0; pdf_edge_scan 0 TOUCH/0 NEAR; pdftotext print=web
53,821 B byte-identical; P8 last baseline y=2551.3, clearance 44.7 px.

## Remaining
Independent proofread round required. Not published; no git,
no insert, index.json untouched.
