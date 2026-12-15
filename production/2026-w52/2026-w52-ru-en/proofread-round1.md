# Proofread round 1 — builder self-check, 2026-w52-ru-en

Builder self-check only. NOT independent, NOT FINAL.

## Scope checked

- Core FINAL verdict and four SHA re-verified before building; match
  dispatch exactly.
- Full read of the English explanation layer in the exported text
  (`2026-w52-ru-en.text.md`, 150 exercises, 304 blocks): glosses,
  bridges, bylines, captions, word lists, exercise instructions,
  registry notes, P7 clinic/etymology/disclosure/golden glosses,
  P8 writing bridge and answers furniture, footer/page lines.
- All 150 registry notes checked against their keys (registry dump):
  dates, numbers, names and definitions agree with the Russian stems
  and articles; verb-form notes use `infinitive → form`; definition
  notes use `headword = English`.
- Weekdays verified with `date -d` (Europe/Moscow): 21 Dec 2026
  Monday, 22 Tuesday, 23 Wednesday, 24 Thursday, 25 Friday,
  26 Saturday, 27 Sunday, 28 Monday, 30 Wednesday, 31 Thursday;
  1 Jan 2027 Friday, 7 Jan Thursday, 10 Jan Sunday, 11 Jan Monday,
  6 Feb 2027 Saturday. Printed dates/weekdays agree, incl. ex. 113
  note `Monday 21 December`.
- Golden sentences: 8, each ×2 (8th on P7 only, as core), BAD 0.
- TO-FILL: 19 markers in SVG and in extracted print text, verbatim
  from core, none filled.
- 8 cards viewed at full size: no overflow, overlap, clipped title
  or footer collision; P8 Morozko caption sits above the footer rule.
- Mechanical gates: see WEEKLY-KIT.md §Gates (run TOTAL 150 zero
  warnings; check_core clean; occlusion 0; boxtitle 0 DEFECT;
  spill 0 SPILL; p8 extract 150/150, compare CLEAN keydiff=[];
  freeze baseline 8/8; freeze diff added CJK only U+3000;
  pdftotext print = web byte-identical).

## Findings

1. FIXED before final render — boxtitle DEFECT on first build:
   bilingual P4 box title `СЛОВА СПОРТА　SPORTS WORDS` overflowed its
   box by +16.9 px. Title reverted to Russian-only (W51 side-box
   precedent); sources restored from core, map regenerated and
   re-applied, all gates re-run green (boxtitle 0 DEFECT).
2. No other defects found in the English layer. Russian core text
   was not re-proofread here (core round-4 independent FINAL) and
   was not modified: source diff vs core is symmetric and confined
   to explanation-layer lines.

## Verdict

Builder self-check complete; edition ready for independent
proofread. This round does not certify FINAL.
