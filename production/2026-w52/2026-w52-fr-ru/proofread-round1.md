# Proofread round 1 (builder self-check) — 2026-w52-fr-ru

Not a FINAL certification. Independent proofread still required.

## Scope checked
- All 309 expl.py keys against the French core values: Russian native-written;
  frozen French stems stem_e1–e5 byte-identical; formula notes unchanged.
- Known defect classes: explanation mistranslating target examples (glosses keep
  the French term, Russian definition matches the article sense — pont, réveillon,
  bûche, essai, dauphine, médiane/moyenne); deadline semantics (no не позднее/до
  deadline phrasing introduced; dates rendered as plain dates); first-vs-order
  (première dauphine = первая вице-мисс; premier/second tour = первое/финальное
  голосование); same-string mapping (conflicting-map check in gen_and_apply.py —
  identical French strings map to one Russian string only; answer keys verified
  unchanged in registry diff, only #150 label differs); Cyrillic↔Latin junctions
  (serif Cyrillic spaces ~5 px at 21.5 px, positive gap, no ink overlap; crops of
  P3 mots / P4 chiffres checked in scratch).
- Dates/weekdays with `TZ='Europe/Paris' date -d`: 21–27 Dec 2026 Mon–Sun,
  12 Dec Sat, 6 Jan 2027 Wed, 18 Apr 2027 Sun — all match print.
- 8 cards viewed full-page; P3/P4 right-column crops enlarged.
- TO-FILL 10 markers present verbatim (text.md / SVG / pdftotext).
- Numbers in Russian notes spot-checked against keys: 581/340/132 €, 62 %,
  18:00 Strasbourg, 21:05/14:00 rugby, 1 884 Ifop, 31 candidates, 19 ans.

## Fixes made during build (all expl.py only)
1. g1 gloss shortened (7→6 lines) — P1 FLOW OVERFLOW cleared, ends y=1825 as core.
2. box_senat shortened — P6-opinion flow 1319→1289 (bottom 1300).
3. Headings head_foot/head_lire/head_opinion/head_comp6/head_outils shortened or
   Russian-only — HEAD TOO WIDE ×5 cleared.
4. Right-column titles head_mots_fetes/head_chiffres/head_sortir/head_3dates
   Russian-only + three mots glosses shortened — occlusion EDGE ×2 and
   boxtitle DEFECT ×8 cleared to 0.
5. Web PDF flate q80→q85 (render diff 0.000524 → 0.000141; gate ≤0.0005).

## Retained observations (not changed)
- Serif Cyrillic inter-word spaces are narrow (~5 px at 21.5 px) in mots lists
  and serif notes; gap is positive, no overlap — same rendering mechanism as the
  shipped W51 fr-ru and W52 it-ru editions.
- Some section headings remain French-only or bilingual (target-language section
  titles, W51 precedent); every explanation sentence is Russian.
- Print PDF 1,121,538 B (>1 MB) after q80 — Cyrillic font subsets; web PDF
  674,171 B. No further compression applied beyond the dispatch gate.

## Gate summary
run.py TOTAL 150 zero warnings; freeze baseline 8/8; freeze diff added CJK 23
(all U+3000); p8 CLEAN 121/150 keydiff=[150]; occlusion 0; boxtitle 0 DEFECT;
spill 0 SPILL; pdftotext print==web 56,213 B byte-identical pre/post compression.
