# Self-proofread — 2026-w51-es-fr, BUILD 5 (round 1)

**Scope:** this is the FIRST self-proofread file for this edition. Build 4's
self-proofread was never written to a file; this round covers **build 5 only**
(the build-5 SVGs, text export, and shipped slimmed PDFs as rendered
2026-12-08). It does not retroactively cover build 4.

**Method:** full read of all 8 pages' SVG text (`review_text.txt` in the
fix scratch dir, 1,829 lines) + visual check of the rendered P1 BREVES box
on the shipped print PDF (full box crop + 2× crop of the last line).

## What was checked

- All 150 exercises present, numbered 1–150, keys consistent with the
  articles (spot-checked against the P1–P6 text: 7=B mardi 22, 8=C 125.000,
  22=B 23 décembre, 30=C 232 largometrages, 104=B tendré, 112=B 1er
  décembre, 137/138 French TRADUCE keys).
- French explanation layer throughout: instructions, glosses, P8 notes,
  type names, headers. No residual Chinese in any visible text
  (freeze: 8 added CJK, all U+3000 separators; style check: 0 CJK chars
  in visible text).
- Weekdays/dates consistent with the edition text (re-checked in build 4
  with `date -d` Europe/Paris; no date text changed in build 5).
- TO-FILL: 19 occurrences, all boxed, identical to the core.
- The three build-5 fixes, in the rendered output:
  - P1 BREVES box: "bajo la lluvia." inside the beige box, beige space
    below it before the box edge; quiz header 42 px clear (SVG-verified
    box bottom 2306, line baseline 2300.4, rule at 2312, header at 2348).
  - P8 key 45: "Granada será Capital Europea de la Cultura en 2031. —
    S + V + attribut + temps" (wraps to 2 lines, as before).
  - P8 key 135: "El sábado es la gala de los Forqué. — Temps + V +
    sujet" (one line).
- P7 quotes: all 8 Spanish quotes verbatim from P1–P6, French
  translations one line each; model text 99 words; readers' letter marked
  ejemplo with the bilingual disclosure.

## Findings

**Zero findings.** No defect found in this round; nothing changed as a
result of this proofread.

Notes (not defects, no action):
- P8 key 148 note reads "— ¿dónde está el mercado ? Où est le marché ?"
  — the space before "?" is French typographic convention, correct for a
  French note.
- P8 keys 43/44 notes use the compact form "S+V+temps" while key 45 uses
  the spaced "S + V + attribut + temps" — inconsistent spacing style
  between two P3 notes, pre-existing, both readable; not changed (the
  analyses themselves are correct: no object claimed in either).

## Verdict

**PASS — build 5 self-proofread: zero findings.** The edition is ready to
hand to the independent proofread.
