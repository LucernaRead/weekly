# Proofread round 1 — 2026-w51-en-fr (builder self-pass, 2026-12-07)

Target=en, reader=fr. Method: copy of the FINAL core-en sources, explanation
layer only translated into French (map.json, 159 entries; W50 en-fr
precedent + W51 en-es inventory). Target content byte-identical to the
core. Final build 3.

## Findings (2, both fixed pre-render)

- **F1 — `will + verbee` (content12.py:255, P2 bridge).** The bare map
  entry `will + verb` → `will + verbe` also matched inside the already-
  translated P2 bridge ("Réécris avec will + verbe (les promesses et
  les choses qui vont arriver)."), producing `will + verbee`. Fixed by
  exec Python replacement to `will + verbe`; map.json + make_map_fr.py
  corrected to the P8-specific literal
  `("B1", "The Bank will decide on December 17.", "will + verb",` →
  `… "will + verbe",` (count 1). Verified zero `verbee` in sources and
  in the exported text.md after rebuild. The P8 D note `will + verbe`
  is correct as translated — W50 en-fr content8.py uses the same form.
- **F2 — `le Ashes` → `les Ashes` (2 places).** P4 gloss and Q48 note
  ("un nul suffit à l'Australie pour garder les Ashes"). Fixed by exec
  Python replacement; verified zero `le Ashes` remaining in sources and
  text.md after rebuild.

## Checks performed (all green, final build 3)

- Registry: TOTAL 150; MODEL 99 words; by page 10 / 17 / 18 / 18 / 18 /
  18 / 12 / 39; by level A2 58 / B1 68 / B2 24; by type (French names)
  Compléter la phrase 33, Choix multiple 45, Réécrire 16, Associer les
  mots 20, Lecture de graphique 6, Compléter la phrase en or 6,
  Conditionnel 1, Passif 1, Corriger l'erreur 4, Texte à trous 8,
  Paraphrase 4, Dialogue 5, Rédaction 1. Zero FLOW OVERFLOW / HEAD TOO
  WIDE / BOX TITLE warnings.
- Core-vs-fr text.md diff: 203 removed / 205 added lines; every removed
  line audited — all explanation layer, export header metadata, or
  Answers appendix lines (keys preserved, notes translated). No article
  text, headlines, stems, or keys removed. All 205 added French lines
  read in full. Keys byte-identical except Q150 (translated label).
  Q71 key `accounts` unchanged. TO-FILL 6 (T1–T6, one each).
- Noted-set discipline held: P2–P5 match notes kept ≤ 12 chars where
  the core printed (`fermer c`, `marché d`, `solstice a`, `gel b`,
  `aperçu a`, `course d`, `urne c`, `nul a`, `total b`, `rival d`,
  `interdit c`, `compte b`, `obéir d`, `treble a`); non-printing core
  notes stayed non-printing in French (`blockbuster b` 13,
  `phrase culte c` 14).
- Freeze removed-strings audit (206 strings): all furniture, gloss
  fragments, instruction labels, Readers' Corner paras, or P8 key-line
  re-wrap fragments — no article text removed.
- Gates: freeze rc=0 (added CJK 9, all U+3000; added Latin 261);
  p8 extract noted 74/150 = core; p8 compare CLEAN (missing=[], extra=0,
  keydiff=[150]); occlusion 0 flags (selftest OK); boxtitle 0 DEFECT /
  0 OBSERVE; spill 0 SPILL; pdftotext print vs web byte-identical
  (47,011 bytes raw, 102,265 bytes -layout); three-way check
  (a) 149/150, (b) 142/150 with the same missing list as the core's own
  parse, (c) key-in-article 150/150, 0 missing; font minima 11.25pt
  whole-doc and P8 answers zone.
- All 8 cards visually checked (see WEEKLY-KIT.md): no overflow,
  overlap, or footer intrusion. P8 keys: last key baseline at SVG
  2558.8 — 1.2 units INSIDE the 2560 guide; footer rule at 2596, 37.2
  units clear; visually confirmed on the P8 bottom crop.
- P1 IN BRIEF: no spill (spill_sweep 0 SPILL; the W50 en-fr core-origin
  P1 spill is absent in the W51 core).

## Verdict

Round 1: CLEAN after the two fixes above (both verified post-rebuild).
READY FOR INDEPENDENT PROOFREAD.
