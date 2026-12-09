# Proofread round 1 — self — 2026-w51-de-it

Proofreader: fan-out builder (self). Date: 2026-12-09 (UTC).
Core: core-de, FINAL, proofread round 5, 0 issues (verdict
`proofread-round5.md:129`). This round checks the Italian reader layer
only; the German core layer is frozen and was not re-proofread for content
(except the carry-over checks below).

## Scope

- Full read of `2026-w51-de-it.text.md`, lines 1–1501 (all 8 pages +
  Answers 1–150), in three passes (1–400, 401–800, 801–1200, 1201–1501).
- All 8 rendered cards viewed at full-page scale: `p1-front.png` …
  `p8-uebungen.png`.
- 2× crops: P8 keys tail (`crop-p8-keys-tail.png`), P2 RECHNEN rule
  (`crop-p2-rechnen-rule.png`) — both in the scratch dir.

## Findings

**New defects: none.** Every Italian explanation, furniture string and
instruction was read against its German source context; all are correct,
idiomatic Italian, consistently applied (formal Lei in UND SIE;
`Nota —` gloss prefix; `Risposte a pagina 8`; `Testo modello (100 parole)`).

Checks that came back clean, item by item:

- German articles, exercise stems, options, matching words, keys AND
  notes, MUSTER text, captions, heads, box titles/items, chart labels,
  table rows, P7 lesson paragraphs/examples, clinic wrong/right sentences,
  `label`/`invite`/reader letter, teaser, P8 writing prompt, `— SEITE n —`
  separators: byte-identical to core (registry freeze 150/150, keydiff `[]`).
- Darts names on the P5 card: Martin Schindler (seed 12), Mario
  Vandenbogaerde, Ricardo Pietreczko vs Daniel Klose, Luke Littler —
  spellings verified 2026-12-08 against the PDC 2027 World Championship
  field/draw (dartsnews.com). José Marques exists in the field but core-de
  never names him; no issue.
- Q150: printed P8 key `150. offene Aufgabe (frei bewerten)` (read at 2×)
  agrees with text.md Answers line 150
  (`150. [B1] Scrittura — offene Aufgabe (frei bewerten)`). The de-family
  print path prints no ✓ for the writing exercise; this is the correct
  form, not a missing ✓.
- Fullwidth punctuation (U+FF00–U+FFEF) in text.md + all 8 SVGs: none;
  U+FF1A count 0. U+3000 in text.md is 67, all legitimate furniture
  separators.
- Section heads: all 41 head/box/band/title literals from the core sources
  present in text.md, 0 missing; 112 section heads in my text.md = 112 in
  de-fr's.
- Weekday/date pairs re-verified with `date -d` (Europe/Berlin):
  14 Dec Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun;
  8 Dec Tue, 11 Dec Fri, 13 Dec Sun, 21 Dec Mon, 24 Dec Thu — all match
  the edition's claims.
- P4 gloss: 6 lines, ends cleanly above the results table (F1 class does
  not occur in Italian).
- P2 F2 fix verified visually at 2×: RECHNEN rule clearly below `Jahr.`.
- P8 keys tail at 2×: `…149. A (schaue 1. Person) · 150. offene Aufgabe
  (frei bewerten)` ends well above the footer with clear space.
- P3 word bank complete in the SVG (`Wintersonnenwende · Pfand` present).

## Inherited cosmetics (from core-de, not repaired — core layout)

- **N1** — P3 word-bank split across the column flow (core round-1 note,
  cosmetic).
- **N2** — P1 KURZ & GUT last line `Mittwoch, 2. Dezember. (Seite 5)`
  +10.40px below its box (spill scan: 1 SPILL / 75 OBSERVE; core's own
  scan: 1 SPILL / 74 OBSERVE, identical coordinates). Visible bottom-right
  on the P1 card; core layout, not repaired.
- **N3** — P2 section headers sit at column bottoms (same class as de-fr;
  cosmetic, no text is cut).

## Verdict

**CLEAN — 0 new issues.** Self-proofread only; NOT FINAL. An independent
proofread round follows and decides FINAL.
