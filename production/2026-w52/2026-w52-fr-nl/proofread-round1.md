# Proofread round 1 — builder self-check, W52 fr-nl (VOL.9)

Builder self-check, 2026-12-14. NOT a FINAL certification; independent proofread still
required. Scope: all visible Dutch explanation text read against the frozen French core
(text.md + expl.py), all 8 cards viewed, gates re-run, dates checked with
`TZ='Europe/Paris' date -d` (21 Mon – 27 Sun Dec 2026, 6 Jan 2027 Wed, 18 Apr 2027 Sun).

## Checks
- French core layer frozen: content*.py byte-identical to core-fr (cmp); freeze baseline
  8/8; freeze diff added CJK 14, all U+3000. Only expl.py (Dutch), svglib _D5_READER
  latin, render.py PDF name differ.
- Dutch layer: furniture/badge/footer/page line per W51 fr-nl; gloss terms shown in French
  original form with Dutch gloss; answer notes Dutch, keys unchanged (p8 compare CLEAN,
  noted 121/150 = core, keydiff [150] translated writing label only).
- Deadline semantics: no vóór/voor + deadline date; parcel line uses
  `uiterlijk op deze dag` (inclusive) for Tuesday 22 Dec express deadline, matching core.
  `vóór Kerstmis`-type strict-before phrasing avoided entirely in this layer.
- No Dutch note mistranslates a French example or contradicts a correction: Q91
  `aussi importante`, Q103/Q134 indicatif after « il est prévu que », clinic notes
  (élu → élue; les vacances → commencent; pourraient; Noël 25 déc.) all agree with keys.
- TO-FILL 10 markers verbatim in text.md, SVG and pdftotext (list in KIT).
- Gates: run.py TOTAL 150 zero warnings; occlusion 0 flags; boxtitle 0 DEFECT;
  spill 0 SPILL; pdftotext print/web byte-identical 48,385 B; print q80 diff worst
  0.000137, web q85 diff worst 0.000141 (q80 web 0.000524 over gate, q85 pre-authorised).
- Cards p1–p8 viewed: no overflow, overlap, footer intrusion or tofu; badge + footer
  pairing visible; image credits as core.

## Fixes made during build (before this round)
1. head_outils HEAD TOO WIDE → core form `BOÎTE À OUTILS` (W51 fr-nl same fix).
2. boxtitle DEFECT ×2 → agenda_sub `Het programma van 21–27 december`;
   mots_photo séance line `een film op een vast uur`. Rebuilt and re-gated green.

## Verdict
Self-check clean; no remaining issue found by the builder. This is not FINAL —
awaiting a fresh independent proofread round.
