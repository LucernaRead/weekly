# Proofread round 1 (builder self-check) — 2026-w52-fr-ja VOL.9

Not a FINAL certification. Independent proofread still required.

## Scope
- SOP + fanout brief read in full; core KIT + W51 fr-ja KIT as structure reference.
- Explanation layer verified key-by-key: all 309 core French strings against the
  Japanese (pairs.txt in scratch), including defect classes: example mistranslation,
  deadline semantics (dernier jour annoncé / fermeture 24 déc. 18 h kept exact),
  first-vs-order (premier tour / première dauphine), same-string mapping (identical
  core strings map to identical Japanese; no divergence found), modality weakening
  (susceptible de changer / peut bouger / doit être le plus bas kept at full strength),
  CJK↔Latin junction (-kern measurement, min advance 1.000 em), dates/weekdays
  (date -d Europe/Paris, all match).
- All 150 registry keys vs core: identical except #150 writing label; notes 145 changed,
  printed noted set 121/150 = core (p8.py CLEAN).
- 8 cards viewed full-page: no overflow, overlap, footer intrusion, tofu, or wrong
  glyph forms; badge + footer pairing visible; TO-FILL 10 verbatim in print.

## Found and fixed
1. n_photo3: « 31 candidates au départ » was 出発時は31人の候補者 (departure time);
   fixed to 最初は31人の候補者, rebuilt and re-gated.

## Observations (not changed)
- Six box headings have no Japanese gloss (width; glossed forms failed HEAD TOO WIDE /
  boxtitle in predecessor builds) — W51 precedent.
- P4 gloss line starts with colon (un essai : ラグビーで5点 wrap); core French has
  the same colon-wrap class (core kinsoku scan 6 hits vs edition 5).
- Print PDF 1,030,879 B, slightly over 1 MB after q80 + font_dedup; web 862,062 B.
- Web compression q85 instead of q80 (q80 render diff 0.000524 > 0.0005 gate).

## Gates
run TOTAL 150 zero warnings; freeze baseline 8/8; freeze diff adjudicated (KIT);
p8 CLEAN 121/150; occlusion 0; boxtitle 0 DEFECT; spill 0 SPILL/122 OBSERVE;
pdftotext print=web byte-identical 51,015 B; TO-FILL 10 everywhere.
