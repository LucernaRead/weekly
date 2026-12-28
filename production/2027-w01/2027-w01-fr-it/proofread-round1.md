# Proofread round 1 — builder self-check, 2027-w01 fr-it (VOL.11)

Not FINAL. Builder self-check only; awaiting independent proofread.

## Scope
- Full visible text read page by page (2027-w01-fr-it.text.md, 2,010
  lines) and all 8 cards viewed (p1-une … p8-exercices).
- Italian explanation layer checked item by item: glosses (Nota),
  vocabulary boxes, exercise instructions/bridges, grammar points,
  answer notes 1–150, band subtitles, footer/page line, ABSTRACT.
- All 150 answer keys re-derived against stems/articles/calendar;
  numbering 1–150 continuous; registry TOTAL 150 (A2 50 / B1 76 /
  B2 24; pages 10/15/18/18/17/18/12/42).
- Dates/weekdays verified TZ='Europe/Paris' date -d (1 Jan Fri,
  4 Jan Mon, 6 Jan Wed, 10 Jan Sun, 9 Feb Tue, 11/25 Apr Sun).
- Cross-references checked (sommaire pages/levels, risposte a pagina 8,
  page pointers); P7 golden sentences verbatim from P1–P6 articles
  (core-verified, core layer unchanged).
- Residual-language scan: 0 CJK ideographs in text.md; no French
  explanation residue (French remaining is core text, bilingual section
  titles, matching-definition options as in core, captions/credits).
- TO-FILL: 9 markers, identical in text.md / print PDF / web PDF.
- Cards: no overflow, overlap, footer intrusion or truncated text;
  images match captions/credits (Galeries Lafayette CC0, Serre
  Chevalier PD, galette CC0, Concarneau port PD).

## Mechanical gates
- run.py TOTAL 150, zero warnings; re-run 8 SVGs byte-identical.
- freeze baseline 8/8; freeze diff added CJK 17 = U+3000 separators
  only; p8 compare CLEAN 121=121, keydiff=[150]; occlusion 0 flags;
  boxtitle 0 DEFECT/0 OBSERVE; spill 0 SPILL / 113 OBSERVE.
- pdftotext print vs web byte-identical (49,268 B); print q80 render
  diff max 0.000281, web q90 max 0.000374 (q80 0.000652 > gate).
- P8 min answer font 11.25 pt, last baseline 1896.77 pt.

## Findings
Zero findings in the Italian explanation layer and layout. No changes
made in this round. Retained as printed (core design): bilingual
French/Italian section titles; matching definitions in French;
answer-note style "Il Concarneau ospita il PSG" (ex. 65).
