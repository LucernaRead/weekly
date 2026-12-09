# Self proofread — round 1 — 2026-w51-nl-fr

Builder's own read-through (NOT independent proofreading, NOT a FINAL
certification). The independent proofreader is dispatched separately by
the coordinator. Read 2026-12-08/09 by the fan-out builder
(`fanout-nl-fr-dec08`).

## What was checked

- All 8 cards (PNG, 1950×2700) viewed in full, twice: render 2
  (pre-F8/F9) and render 3 (post-F8/F9, P2–P6 re-viewed; P1/P7/P8
  sources untouched by F8/F9, render-3 cards identical in content).
- Registry vs core (`compare_reg.py`): 150 entries, page/level/type
  diffs empty (types via French mapping), keydiff [137, 138, 150] —
  expected, see KIT Translation scope.
- Content checks (`check_nl.py`, AST-based, source-only): PASS —
  gloss 35/35, P7 quotes 8/8, P6 chart bars [164, 116, 72, 48],
  key-in-article 137 strict PASS / 0 MISS / 2 COMPUTED / 10
  ADJUDICATED (evidence mechanically verified) / 1 EXEMPT (Q150) /
  0 UNCERTAIN.
- All gates on the final build (see KIT Gates): freeze diff added CJK
  0; p8 CLEAN keydiff [137, 138]; occlusion 0 flags; boxtitle 0
  DEFECT; spill 1 inherited; pdftotext byte-identical; eaten-space 0;
  P8 baseline measured from real PDF span origins.
- `.text.md` inspected: 990 lines, 43,164 B, 476 items + Answers
  appendix (150 entries, validated); model essay present (line 959);
  P7 quotes present with "Pagina N" labels; no code/path junk (the
  single grep hit is the exporter's own slug header naming
  `content*.py`).
- ABSTRACT.txt: one French line, no ASCII double quotes, facts only
  from this issue (masthead + target-language name + A2–B2 + 150
  exercises + lead items).

## Findings and fixes (all fixed and re-verified; see FIX-LOG.md)

- F0: Q150 type comparison "写作" → "Écriture" (would have printed
  the key instead of ✓ note).
- F1–F5: layout overflows from the French layer (P1 headline, P6
  gloss, 19 P8 key notes, P8 photo, P7 col3) — all measured, fixed,
  re-run green.
- F6: P6 chart title ran off the page (occlusion EDGE) — shortened.
- F7: three French box titles overflowed (boxtitle regressions) —
  shortened to fit.
- F8: two word-list orphans found on the cards (P3 "stembus", P6
  "helmplicht · leverancier") — A/B instructions shortened to the P1
  short form on P2–P6. P3 fixed; P6 needed F9.
- F9: P6 orphan persisted (whole-item column breaks) — C head gap
  13 → 7. Both list lines now in col 2. Re-viewed on the render-3
  cards: fixed.

## Per-page visual notes (render 3)

- P1: masthead/footer render correctly (no literal `\u3000`); bridge,
  "DE WEEK IN CIJFERS　CHIFFRES" box, agenda, "IN DEZE EDITIE
  SOMMAIRE", "HET WOORD VAN DE WEEK" + French gloss, Binnenhof photo
  + caption/credit, "BLIKSEMQUIZ　QUIZ ÉCLAIR" Q7–10 — all clean.
  "NU JIJ　À TOI DE JOUER" head sits directly above the photo (core
  layout, no overlap).
- P2: article, "ZO ONTHOUD JE HET　RETENIR" box, gloss, "WIST JE
  DAT?" facts box, "EN JIJ?　ET TOI?" box, four word cards, exercises
  A–D — clean. The facts-box last line ("lijnnummers IC, ICD en S.")
  sits at the box bottom edge — inherited from core (see below).
- P3: article, photo, "TOP 2000 IN CIJFERS" box, gloss, exercises
  A–D — clean. B word list now whole in col 1 ("… afscheid · /
  stembus"). A instruction 1 line.
- P4: article, 1912 team photo, "SPEELRONDE 16: NOG ONBEKEND" box,
  gloss, exercises A–D — clean. The box title extends ~40 px past the
  box edge — inherited from core (see below). B list whole in col 1.
- P5: article, "ZO DOE JE MEE" box, gloss, "JONGEREN IN CIJFERS"
  box, "EN JIJ?　ET TOI?" box, island photo, exercises A–D — clean.
  B list whole in col 1 ("… doneren · / overleven").
- P6: article, "DE GRAFIEK　Le graphique" chart (bars + values +
  disclosure), cyclists photo, "DE FATBIKE IN DRIE KENMERKEN" box,
  gloss (4 lines), exercises A–D — clean. C word list now whole in
  col 2 ("… identificatieplicht · / helmplicht · leverancier").
- P7: three grammar columns + exercises, "PAS OP!　ATTENTION!"
  clinic, "HET WOORD　LE MOT" box, "BRIEVEN VAN LEZERS" (Joris
  example letter + disclosures), books photo, 8 golden sentences
  (Dutch + French + "Pagina N", in-column, tight to quotes),
  "VOLGENDE WEEK　La semaine prochaine (VOL.9)" band — all clean.
- P8: test sections A–H (E translation items as reworked: Q137/Q138
  French keys, Q139/Q140 French bodies), model essay, pen photo +
  caption clear of the ANTWOORDEN rule (10 px gap), all 150 keys
  printed in 4 columns (last baseline Q114 at y_svg 2537.30, within
  the 2560 bottom) — clean.

## Inherited observations (core-identical, NOT defects)

- P4 box title "SPEELRONDE 16: NOG ONBEKEND" overflows its box by
  +40.5 px — identical in core-nl (boxtitle on core: same title, same
  +40.5 px). Frozen Dutch text + frozen box geometry; nothing to fix
  in the fan-out.
- P2 facts-box last line ("lijnnummers IC, ICD en S.") sits 7.77 px
  below the "WIST JE DAT?" box bottom — identical at identical
  coordinates in core-nl (spill_sweep on core: same 1 SPILL). Frozen
  Dutch facts + core box-height formula.

## Conclusion

CLEAN (self round only). All issues found in this round were fixed
(F0–F9) and re-verified on the final build: gates green, both
word-list orphans fixed on the cards, no overflow / overlap /
truncation / orphan remains. The two inherited core items above are
recorded as observations for the coordinator, not defects. This
round does NOT certify FINAL — that is the independent proofreader's
verdict, dispatched separately by the coordinator.
