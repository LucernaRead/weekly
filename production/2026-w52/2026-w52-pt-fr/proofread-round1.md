# Proofread round 1 (builder self-check, NOT FINAL) — 2026-w52-pt-fr

Builder self-proofread of the French explanation layer against core-pt
(round-3 independent FINAL). This is not a final verdict; an independent
proofreading round follows.

## Scope checked

- All 199 map entries (426 replacements) read in context: furniture,
  gloss boxes (25 headwords, P2–P6) + P1 vocabulary bridge, instruction
  labels and type names, exercise bridges, « Et vous ? » prompts (P2–P5),
  photo captions (P1/P2/P3/P5/P7/P8), P7 teaching bridges, word of the
  week (P1+P7), reader-letter label + editor's disclosure, P8 answers
  head + open-question bridge, all 150 answer notes (registry dump read
  1–150), ABSTRACT.txt.
- Portuguese core layer untouched: registry keys 150/150 identical to
  core, p8 keydiff empty, freeze-diff removed strings eyeballed page by
  page (all Portuguese explanation originals; no article/stem/key text
  removed). Two same-string collisions context-scoped: Q134 key
  « O Natal é na sexta, 25. » stays Portuguese (Q146 note is French);
  P5 fact-box line « Em Portugal, as aulas voltam na segunda, 4 de
  janeiro. » stays Portuguese (Q68 note is French).
- Dates/weekdays verified with `date -d`: 21 Dec 2026 Monday, 24 Thu,
  25 Fri, 26 Sat, 31 Thu, 16 Wed, 17 Thu, 1 Jan 2027 Friday — French
  notes match. Numbers rechecked against core: 44,6 %, 0,4 %, 35 %,
  R$ 103,7 milliards, 250 vols, 88 jours, 79 % + 19 % = 98 %, écart
  60 points, 1 sur 50 063 860, 15 kilomètres, 55 mille places.
- French typography: « guillemets » with spaces, space before ; : ! ?,
  decimal comma, « 1er janvier », « à 11 h », vous form throughout
  (W51 pt-fr convention). No ASCII double quotes in ABSTRACT.txt
  (single line).
- TO-FILL: both core placeholders present verbatim on P4 (SVG count 2,
  text.md count 2, seen on the P4 card); no exercise depends on them.
- Visual: all 8 cards viewed. No overflow, overlap, footer intrusion
  or clipped caption.

## Findings and fixes (in-map, rebuilt, re-rendered)

1. Build 1: `FLOW OVERFLOW [P8-keys]` (keys flow ended y=2589, bottom
   2560) — French answer notes longer than the Portuguese. 24 notes
   shortened in the map (facts unchanged); rebuild keys flow ends
   y=2476, zero warnings.
2. P2 « Et vous ? » box: the colon wrapped to the start of a line.
   Prompt shortened in the map; P2 card re-viewed after re-render.

## Retained, with reason

- Core-layer Portuguese that looks like explanation: P8 stems
  « Verdadeiro ou falso? » (×3), page references « (Página N) » (×6),
  matching definitions (rights), section/box heads, band subtitles —
  identical in core and in the pt-en fan-out; core layer, not translated.
- « Note — » gloss prefix and type names follow W51 pt-fr
  (Complétez la phrase / Choix multiple / Vocabulaire / Construction de
  phrases / Réécrivez / Vrai ou faux / Écriture).
- freeze-diff added CJK = 1 × U+3000 (P1 masthead furniture spacing,
  same benign artifact as pt-en).

## Verdict

Self-check CLEAN after the two fixes above. NOT FINAL — independent
proofreading round still required (SOP §8).
