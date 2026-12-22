# Proofread round 1 (builder self-check) — 2026-w53-de-pt

NOT FINAL. Builder self-proofread only; a fresh full independent
round is required before FINAL (SOP §8.4).

## Scope checked
- Full text export read page by page (P1–P8, all 150 exercises and
  the P8 answer key): Portuguese explanation layer clean, no residual
  German explanation layer; German core text, prompts, keys and notes
  unchanged (registry non-type diffs = 0, p8 note-set CLEAN).
- Glossed terms all occur in the article text on the same page
  (Schanze/Ticket/Feiertag/Silber P1; Urlaub/Umtausch/Kassenzettel/
  Gutschein/Kulanz P2; Gottesdienst/Segen/Sketch/Dialekt/Wachs/
  Glücksbringer P3; Gesamtwertung/gesetzt/Verlängerung/
  Weihnachtstabelle/Silvesterlauf P4; Vorsatz/vornehmen/sparsam/
  weiterbilden/Umfrage P5; billigen/Entwurf/Feinstaub/Debatte P6).
- Answers spot-recomputed against articles/charts: 9 days, 3,80,
  70 Cent, 14 days, 55/44/41 %, 31/30/30/29 points, 393/quarter,
  2.050 t, 14,60 vs 13,90 — all match the printed key.
- Weekdays verified with `date -d` Europe/Berlin (28 Mon, 29 Tue,
  31 Thu, 1 Fri, 2 Sat, 3 Sun, 5 Tue, 6 Wed, 8 Fri).
- 8 cards viewed in full: no overflow/overlap/footer intrusion,
  footers and page lines Portuguese 8/8, images/credits as core.
- TO-FILL: 10 markers, same order/wording as core, none pre-filled.
- ABSTRACT.txt: Portuguese, one line, no ASCII double quote, VOL.10,
  real themes, A2–B2, 150 exercícios feitos a partir dos temas
  desta semana.

## Findings and fixes during build
1. Map rule for the P7 phrase gloss "Geschäfte machen früher zu."
   also matched frozen P2 article text — caught by count (2 vs 1)
   before applying; rule context-qualified to the phrases tuple.
   Core text untouched.
2. Occlusion audit flagged 2 flags on P7 (LINEX+TEXTX): Portuguese
   toolbox/defer lines wrapped taller than German, pushing the
   NOCH EIN WORT box across the SÄTZE DER WOCHE rule. Shortened
   five toolbox glosses, the defer line and the word-box line
   (meaning kept, TO-FILL 8 marker verbatim); rebuilt, re-dumped,
   occlusion 0 flags, all other gates re-run green.

## Retained as-is (with reason)
- German box titles, captions, chart labels, P7 lesson paras,
  reader letter/invite, teaser, MUSTER: frozen core layer, same
  scope as published de-en and W52 de-pt.
- "UND SIE?" box titles kept German with Portuguese "tu" body,
  following W52 de-pt convention.
- P5/P8 bottom white space and P8 answers at 9.75 pt floor:
  inherited from core, noted in core KIT §9.

## Gates (final build)
run TOTAL 150 zero warnings; verify rc=0; freeze baseline 8/8,
diff added CJK 5 (all U+3000), 257 added Latin strings all
explanation/furniture; p8 compare CLEAN keydiff=[]; occlusion
0 flags; boxtitle 28 titles 0/0; spill 0 SPILL/88 OBSERVE;
pdftotext print=web 46,167 B byte-identical; q80 render diff
print worst 0.000087 / web worst 0.000370 (≤0.0005).
