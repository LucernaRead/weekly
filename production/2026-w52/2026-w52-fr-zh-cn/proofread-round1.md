# Proofread round 1 (builder self-check) — 2026-w52-fr-zh-cn VOL.9
Not a FINAL certification. Independent proofread still required.

## Scope
SOP + fan-out brief + core KIT read at takeover. Core four SHA recomputed, match dispatch.
All 309 expl.py keys read paired against core French. Registry compared to core
programmatically. Dates checked with TZ='Europe/Paris' date -d (21 Mon, 25 Fri, 27 Sun,
6 Jan Wed, 18 Apr 2027 Sun — all match printed Chinese layer). 8 cards viewed full size.

## Checks
- Explanation layer fully Simplified Chinese native-written: furniture, gloss boxes g1–g6,
  bridges, word lists, grammar points, readers' corner comment/disclosure, P8 labels/notes,
  footer/badge. Remaining French is core layer (articles, stems, captions, match options,
  section names in bilingual headings) — byte-identical to core by construction
  (content*.py unchanged; freeze diff removed strings = French explanation only).
- Identical expl values vs core are only frozen items: stem_e1–e5, note_wrap,
  n_futur2–4, n_neg1–2 (French forms being taught).
- Modality kept: prévu = 已排定，尚未实现 / 预定日程，可能变动 (not stated as fact);
  décidé = 已决定，结果已知. il est prévu que + indicative rendered correctly (gp7/n_d5).
  Deadline/inclusive-boundary wording checked (dernier jour, jusqu'au, avant le 24):
  no boundary shifted. Tense labels checked (présent/passif/conditionnel/futur proche).
  Same-string items consistent (une dauphine 亚军, une séance 一场电影 throughout;
  première dauphine 第一亚军 in answer note).
- All 150 answer keys identical to core (registry diff: notes + #150 label only);
  p8 compare CLEAN 121/150, keydiff=[150].
- TO-FILL 10 markers verbatim in text.md/SVG/pdftotext; none filled, none dropped.
- Cards p1–p8: no overflow, overlap, footer intrusion, tofu; CJK↔Latin junctions clean
  (-kern measurement); badge pairing visible P1, footer pairing every page;
  captions/credits as core. P8 answers legible, min font 11.25 pt.
- Gates: run TOTAL 150 zero warnings; freeze baseline 8/8; occlusion 0; boxtitle 0 DEFECT;
  spill 0 SPILL; print/web pdftotext byte-identical 47,231 B.

## Issues found and fixed during build
1. Web q80 render diff 0.000524 > 0.0005 → web recompressed q85 (0.000141); see KIT.
2. Print q80 2,283,908 B (per-page CJK subsets) → font_dedup merged SC subsets →
   997,991 B (<1 MB), text layer byte-identical, worst-page diff 0.000137.

## Open items for independent proofreader / coordinator
- Web q85 deviation from brief q80 (gate-driven, documented in KIT).
- P8 band sub-line prints Chinese before French (综合评估 ÉVALUATION), unlike other
  bands; cosmetic, predecessor's string, left as built.
- Match-exercise options and captions remain French (core layer, same as core design).
