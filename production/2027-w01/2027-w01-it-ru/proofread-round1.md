# Proofread round 1 (builder self-check, NOT FINAL) — 2027-w01-it-ru

Scope: full self-proofread of the Russian explanation layer against the frozen
Italian core; all 8 cards viewed; all gates run by the builder.

Checks done:
- Core four SHA recomputed; dispatch text SHA matches on disk. Core layer
  byte-unchanged (freeze baseline 8/8; freeze diff removed strings are the
  Italian explanation layer only; added CJK 34 chars, all U+3000).
- Russian furniture/badge on masthead and every footer; bylines, glosses,
  notes, captions, credits, exercise instructions and all 150 answer notes
  in Russian; no Italian explanation remnants (grep Nota/Pagina/Livello/
  SPIEGAZIONI/dominio pubblico: none).
- Answer keys unchanged vs core (p8 compare CLEAN, keydiff=[]); numbering
  1–150 continuous; levels/types as core; writing model 89 words.
- Dates/weekdays verified with date -d Europe/Rome (4 Mon – 10 Sun Jan 2027);
  TO-FILL 8 markers / 6 groups preserved verbatim, none filled, no answer
  depends on them.
- Gates: run TOTAL 150 zero warnings; occlusion 0 flags; boxtitle 0 DEFECT;
  spill 0 SPILL; pdftotext print=web byte-identical (120,260 B); q80 render
  diff ≤0.000207; P8 min answer font 9.75 pt, last baseline 1900.4 pt,
  footer 1968.0 pt.
- 8 cards viewed individually: no overflow, overlap, footer intrusion or
  tofu; Latin/Cyrillic seam spaces checked on P8 crop (five notes rephrased
  Russian-first; seam widening from W53 svglib active).
- Findings during build, all fixed and re-rendered: P4/P6/P8 flow overflow
  (shortened glosses/notes, P8-keys lh cap 1.08); 3 boxtitle DEFECTs (two
  titles reverted to Italian-only, one shortened); P4 E TU box spill
  (shortened); serif Cyrillic glued spaces (W53 svglib port).

Builder conclusion: ready for independent proofread. This round does NOT
certify FINAL.
