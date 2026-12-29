# Proofread round 1 — builder self-check (2027-w01-fr-ko, VOL.11)

Not FINAL. Independent proofread still required.

## Scope checked
- All 309 expl.py values read against core French: furniture/badge/footer pairing
  (프랑스어 본문 한국어 해설 — 한국어 독자를 위한 판), gloss boxes g1–g6, word lists,
  bridges, grammar points gp1–gp8, courrier comment/disclosure, P8 labels, writing
  instruction, answer notes n_* (142 registry note diffs), dates/weekdays.
- Core layer untouched: content12/34/56/7/8.py, bslib4.py, run.py, dump_reg.py
  cmp-identical to core-fr; stem_e1–e5 frozen French; captions French (core).
- Registry vs core: n/page/level/type/key identical except #150 writing key (Korean);
  notes Korean. Answers not re-derived (core FINAL round 3), spot-checked against
  notes (dates, 5 weeks, 93,40 euros, 11 avril 2027, comparatives, conditionnel).
- Dates verified TZ='Europe/Paris' date -d: 2 Jan Sat, 4 Mon, 5 Tue, 6 Wed, 7 Thu,
  8 Fri, 9 Sat, 10 Sun, 9 Feb Tue, 11 Apr Sun — all match print.
- Gloss headwords 36/36 in core text; Hanja 0; no internal labels in text.md
  (week code/slug/cover/SOP/proofread/occlusion/scratch/lint grep 0 hits).
- TO-FILL 9 verbatim in text.md/print/web; none filled, no answer depends on them.
- 8 cards viewed in full: badge P1, footer pairing + page line every page, no
  overflow/overlap/footer intrusion/tofu; KR glyph forms correct.

## Findings
- One defect found and fixed during build: P3 mots_fetes gloss overflow +6.0px
  (boxtitle DEFECT) — 얇고 노릇한 페이스트리 → 얇은 페이스트리, rebuilt, boxtitle
  0 DEFECT, occlusion 0 flags.
- Retained by design: 9 French box heads (W53 fr-ko precedent), French captions,
  core French writing stem above Korean instruction (core layout), p8 noted 121/150
  (PRINT_NOTES design, adjudicated).

## Gates (final build)
run TOTAL 150 zero warnings; freeze baseline 8/8, diff added CJK 2,820 adjudicated;
p8 CLEAN 121=121 keydiff [150]; occlusion 0; boxtitle 0 DEFECT; spill 0 SPILL;
seam min gap 0.83 pt; pdftotext print=web 49,853 B; render diff print 0.000164 /
web q80 0.000466; pdffonts KR only, no SC.

Awaiting independent proofread. No insert/commit/push; index.json untouched.
