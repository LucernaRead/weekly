# Proofread round 1 — builder self-check (NOT FINAL)

Edition 2026-w53-fr-ru, VOL.10. Builder self-check only; independent
proofreading is assigned separately by the coordinator. This is not a FINAL
certification.

## Scope checked
- Full visible text read page by page (text.md export + 8 cards viewed; P3
  re-viewed after the pâte feuilletée gloss fix).
- Russian explanation layer read in full: furniture, badge, glosses, bridges,
  exercise instructions/type names, answer notes, courrier comment/disclosure,
  writing instruction. Dates/times in Russian form (31 декабря, 20:45).
- All 150 answer keys verified identical to core registry (only 142 note
  fields and #150 writing key differ); notes spot-checked against articles
  on the P8 card (dates, times, 46 %, prices, fixtures).
- Gloss terms (62) checked present in body text.
- TO-FILL: 14 markers, same items/order as core, none filled.
- Mechanical gates: run.py TOTAL 150 zero warnings; freeze baseline 8/8 +
  diff adjudicated (added CJK all U+3000); p8 compare CLEAN 121/150,
  keydiff=[150]; occlusion 0 flags; boxtitle 0/0/0; spill 0 SPILL;
  pdftotext print==web byte-identical; q80 render diff ≤0.0005 both.

## Issues found and fixed during build
1. P5 mots_photo line ran off page (occlusion EDGE) — shortened.
2. P5 jeu vidéo gloss overran cream box (boxtitle DEFECT +84.6px) — shortened.
3. P3 pâte feuilletée gloss ink touched box edge (boxtitle marginal, seen on
   card) — shortened to «слоёное тесто»; rebuilt, re-rendered, all gates re-run.

## Retained as-is
- Captions in French (core layer, W52 fr-ru precedent).
- P8 section heads A/B/E French-only (frozen core content, same in siblings).
- Serif Cyrillic in Noto Serif CJK SC (W52 fr-ru mechanism, _D5_READER=ru).

Zero issues remain in this self-check round.
