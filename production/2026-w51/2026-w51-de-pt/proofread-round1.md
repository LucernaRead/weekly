# Proofread round 1 — 2026-w51-de-pt (self-proofread)

**Verdict: 0 issues. Round complete, edition ready for independent
proofread / insert.**

Date: 2026-12-09 ~19:40–19:55 UTC. Proofreader: de-pt fan-out agent
(self-proofread; this is NOT the independent round the SOP requires
before insert).

## Method
- Viewed all 8 rendered cards at full size (`cards/*.png`), P8 keys
  region at 2× (`scratch-…/qc-p8-keys-left.png`,
  `qc-p8-keys-right.png`).
- Read the full exported text (`2026-w51-de-pt.text.md`, 1,503 lines)
  end to end: headlines, all article paragraphs, boxes, all 150
  exercises, MUSTER, all 150 answers.
- Re-checked every answer against the article text (not just the
  registry): multiple-choice letters, cloze words, matching pairs,
  sentence-building word order, rewrite forms, arithmetic.
- Re-verified every date/weekday pair with `date -d`
  (Europe/Berlin): 14.12 Mon, 15.12 Tue, 16.12 Wed, 17.12 Thu,
  18.12 Fri, 19.12 Sat, 20.12 Sun, 8.12 Tue, 11.12 Fri, 13.12 Sun,
  21.12 Mon, 24.12 Thu, 2.12 Wed, 7.12 Mon, 1.12 Tue — all correct.
- Re-checked image credits against `assets/CREDITS.md` (5 images,
  all PD/CC0, printed credits match the cards).
- Mechanical gates (see WEEKLY-KIT.md): run 0 overflow, verify rc=0,
  freeze diff rc=0, p8 compare CLEAN, occlusion audit 0 flags.

## Layout (all 8 pages viewed)
- No overflow, no overlap, no clipped text, no footer intrusion on
  any page. Exercise flows end well clear of the 2560 bottom
  (worst P3-ex 2287, P8-keys 2327).
- P1: masthead, subtitle, tagline, top strip, "Mais na página 3",
  word of the week, BLITZQUIZ caption — all correct; Advent wreath
  photo + caption clean.
- P2: RECHNEN rule sits clear below `Jahr.` (dy floor 1545, rule
  1533, ~15 clear — verified visually); gloss box, UND SIE box,
  matching block all clean.
- P3: exercises start lower than de-en (Portuguese bridges wrap
  longer) but end 273 clear; image + caption + DER TIPP clean.
- P4: results table (11 rows + footnote) clean; matching options
  wrap correctly; no collisions.
- P5: Bitcoin bar chart (58.900 / 40.800 / 48.500) clean; gloss,
  vocab, etvous clean.
- P6: Entlastungsbetrag comparison + bar chart (131 vs 393) clean.
- P7: three lesson columns, toolbox, reader letters, golden
  sentences (8, verbatim per verify), clinic (4 pairs) — all clean;
  next-issue band clean.
- P8: band + SCHLUSSTEST line in Portuguese; MUSTER 100 words;
  ANTWORTEN header in Portuguese; keys legible at 2×, flow ends
  2327, clear of the footer; item 150 present and intact
  (`offene Aufgabe (frei bewerten)`).

## Portuguese explanation layer (checked in full)
- All bridges, glosses, vocab lists, tb explanations, clinic notes,
  etvous boxes, furniture (footer, page line, top strip, subtitle,
  tagline, P8 band, MUSTER label, ANTWORTEN header, `Opções:`) in
  European Portuguese, `tu` forms; `andebol` used for handball.
- No residual English anywhere on the cards (verify forbidden-terms
  check passed, incl. the added English markers).
- Spelling/accents checked: `Explicações`, `Semanário`, `Quarto
  Advento`, `andebol`, `Glühwein`, `Wintersonnenwende` glosses,
  `Reescreve os rumores com „sollen“`, clinic notes — all correct.

## Facts & answers (re-checked, not just registry-matched)
- 12. Spieltag: 9 games, 27 goals — re-added from the results table
  (4+4+2+2+3+3+1+7+1 = 27) ✓. Table points: Dortmund 27, Bayern 26,
  Leverkusen 25, Freiburg 24, Leipzig 22 ✓.
- Arithmetic: 2×25=50, 2×33=66, 2×17=34, 2×22=44, 10+50%=15,
  393−131=262, 393 = 3×131 exactly ✓.
- Bitcoin: 58.900 → 40.800 = −31% in 3 days ✓ (chart + text agree).
- Advent 2026: 29.11 → 24.12 = 26 days ✓; solstice Mon 21.12,
  21:50 ✓.
- Matching sets 25–28, 52–55, 141–144: all pairs correct.
- Sentence building 43–46, 133–136: word order correct (verb 2nd
  position; separable `an` at the end).
- Rewrites 137–140: time-first forms correct; 139 passive
  (`Über die Pflege wird am 18. Dezember vom Bundesrat entschieden`)
  correct.
- Dialogue 145–149: person agreement correct (1st person ich-forms,
  2nd person machst).
- MUSTER: 100 words (verify-counted), all dates inside it correct
  (8.12 Tue, 11.12 Fri, 19.12 Sat, 20.12 Sun, 2.12 Wed, 18.12 Fri).

## Checked, core-frozen — NOT findings (German core, untouched by
## this fan-out; keys verified byte-identical to core-de)
- P4 C (Komparativ) items 57/58 compare against 13. Spieltag
  fixtures (Dortmund–Augsburg, Hamburg–Schalke) that are not printed
  in the P4 results table; the key notes (18.30 > 15.30) are
  internally consistent and frozen from core-de (round 5, 0 issues).
  Flagging only so the coordinator knows it was looked at — no
  change made, none proposed.
- P1 lead sentence em-dash construction is core-de's wording,
  frozen; unchanged.

## Issues found: none.
