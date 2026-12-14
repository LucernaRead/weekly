# Builder self-check round 1 — 2026-w52-it-fr (not FINAL)

Builder self-check, 2026-12-14. This is not an independent proofread
and does not certify FINAL; a fresh independent full round is still
required before publishing.

Scope checked: SOP and fan-out brief read in full; core-it KIT and
proofread-round3-independent (FINAL) read; W51 it-fr KIT as reference
convention. Core four SHA recomputed before starting — matched
dispatch exactly. All visible text P1–P8 read (text.md 1,788 lines);
all 150 answer keys/notes read against stems; dates/weekdays
re-verified with `date -d` Europe/Rome; all 8 cards visually
inspected; mechanical gates rerun (see WEEKLY-KIT Measurements).

## Findings during the round

1. P8-keys flow overflowed (y=2559 > bottom 2552): four French
   answer notes (6, 80, 100, 133) wrapped to two lines. Shortened
   in French; rebuild ends y=2484, all answers one line.
2. Answer note 120 was still Italian («Tre film nuovi escono il
   25 dicembre» — distinct from the P3 wording, missed by the map).
   Translated («Trois nouveaux films sortent le 25 dicembre»),
   rebuilt, re-rendered, P8 card re-inspected, gates rerun green.
3. bslib4 match_set instruction comment initially broke the line
   (syntax error on first build); fixed before any SVG was produced
   from it.

## Final-state checks

- French explanation layer: furniture (bilingual headings, French
  footer «HEBDOMADAIRE ITALIEN VOL.9 TEXTE EN ITALIEN EXPLICATIONS
  EN FRANÇAIS», Page N sur 8), gloss notes (Note — …), exercise
  instructions/types (Complète / Choix multiple / Associe les mots
  à leur définition / Forme des phrases / Vrai ou faux / Corrige /
  Écrire), answer notes, P7 error glosses and quote glosses,
  reader-letter disclosure — all French, native wording. Italian
  retained only where it is core or example: articles, headlines,
  exercise bodies/options, match definitions, word lists, captions
  (target-language per SOP §6), verb-form answer examples, model
  text, «E tu?» prompts (instruction sentence in French).
- Month names in French answer notes keep Italian form (dicembre,
  gennaio, febbraio) following the W51 it-fr convention (French
  weekday + Italian month, matching the printed core dates).
- Answers: numbering 1–150 continuous, page separators
  «— Page N —», p8 compare CLEAN 150/150, keydiff none.
- TO-FILL: 11 markers, verbatim, none pre-filled.
- Gates: freeze baseline 8/8; freeze diff added CJK 44 = U+3000
  only; occlusion 0 flags (selftest fired); boxtitle 0/0;
  spill 0 SPILL; pdftotext print/web byte-identical (plain and
  -layout); JPEG q80 text identical, render diff ≤0.000312;
  P8 min font 9.75 pt, last answer baseline 1902.30 pt.
- Cards P1–P8: no overflow/overlap/truncation/footer intrusion;
  images and Italian captions match core; credits printed.

Conclusion: builder self-check complete, no open findings in the
final state. Not FINAL — independent proofread required.
