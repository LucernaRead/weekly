# Proofread round 1 — 2026-w53-pt-ru (builder self-check, NOT FINAL)

Builder's own full check of the final render. This is not an
independent round and does not certify FINAL; a fresh whole
zero-finding independent round is still required (SOP §8.4).

## Scope checked

- All 8 cards viewed in full; enlarged crops of P3/P5 captions, P7
  boxes, and all 150 P8 answer notes (Cyrillic/Latin/digit/bracket/
  dash seams both directions — clean after svglib seam fixes; two
  seam defects found and fixed during the build: space collapse at
  script boundaries, detached closing punctuation after Cyrillic).
- 150 answer notes read against stems/keys: keys byte-identical to
  core (p8 keydiff=[]), notes match their questions (dates, numbers,
  verb forms, match letters). Q150 prints the model-text note.
- Russian layer: furniture verbatim from shipped W52 pt-ru (VOL.10);
  gloss headwords 27/27 in the text; dates/times Russian style,
  weekdays verified; inclusive deadlines «по … включительно»;
  decimal comma, percent spacing, thousands grouping checked.
- Portuguese frozen layer: AST stems/match identical, TO-FILL
  14/14 verbatim same order, no Portuguese explanation residue.
- No internal semantics on reader surfaces (SOP/proofread/core-pt/
  placeholder absent); VOL.9 only in letter disclosure, VOL.11 only
  in next-week strip.
- Mechanical gates: see WEEKLY-KIT.md (freeze baseline 8/8, diff
  added CJK 2×U+3000 only, p8 CLEAN, occlusion 0 flags, boxtitle
  0 DEFECT, spill 0 SPILL, pdftotext print=web byte-identical,
  P8 min font 9.75 pt, jpeg q80 diffs within 0.0005).

## Findings

None open. Two build-time seam defects (above) were fixed and
re-verified on crops; final render is the one measured in the KIT.
