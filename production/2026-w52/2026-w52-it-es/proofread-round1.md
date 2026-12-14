# Proofread round 1 (self) — 2026-w52-it-es — 2026-12-14

Builder self-check only. This is NOT a FINAL certification; an
independent full proofread round is still required before delivery.

## Scope checked

- Core identity: four SHA-256 recomputed, match dispatch; freeze
  baseline 8/8; core SVGs unchanged after baseline run.
- Explanation layer: every bridge (21), every exercise note (150;
  126 translated to Spanish, 24 verb-form/arithmetic notes kept
  Italian per W51 precedent), type/instruction labels, band/furniture,
  IN BREVE, E TU? tails, P7 error explanations + FRASI glosses,
  LETTERE disclosure, RISPOSTE headers, ABSTRACT — read in source
  and again in exported text.md / P8 answers.
- Core layer: freeze diff adjudicated string by string class —
  removed strings are Italian explanation/furniture only; no article,
  headline, stem, key, caption, table or TO-FILL string removed.
  Registry keys identical to core except ex. 150 parenthetical.
- Answers: p8.py compare CLEAN (150/150 noted, keydiff=[]);
  numbering 1–150 continuous, page/level/type counts match core.
- Dates/weekdays: `date -d` Europe/Rome re-verified 21–27 Dec 2026
  (Mon–Sun) and anchors 28/31 Dec, 1/2/6/7 Jan.
- Geometry: occlusion 0 flags, boxtitle 0/0/0, spill 0 SPILL,
  head_check PASS, build zero FLOW OVERFLOW/HEAD TOO WIDE/NOSPACE.
- Visual: all 8 cards inspected — no overflow, overlap, footer
  invasion, clipped furniture or broken image; Spanish furniture
  (kicker, bands, ESERCIZI heads, chart/schedule heads, RISPOSTE)
  fits; P8 answers end above footer (last baseline 2536.40 units).
- Text layer: print == web and slim == fat, plain + layout,
  byte-identical; render diff worst 0.000045 (print) / 0.000312
  (web) ≤ 0.0005.
- TO-FILL: exactly 11 markers in text.md and in SVGs, verbatim.

## Findings

0 issues found in this self-check round. No fixes, no rebuild.
Retained-by-design (not findings): Italian verb-form grammar notes,
«Soggetto + verbo» notes, P6 congiuntivo trigger notes, gloss word
lists, captions/credits and facts boxes in Italian (core layer,
W51 precedent).
