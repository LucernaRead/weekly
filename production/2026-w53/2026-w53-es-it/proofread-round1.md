# Proofread round 1 (builder self-pass) — 2026-w53-es-it

Scope: full visible text (exported .text.md, 1,991 lines) read page by
page; all 8 cards inspected visually; 150 answer notes checked against
stems/core; registry vs core registry; weekdays `date -d`
Europe/Madrid; mechanical gates (freeze baseline+diff, p8
extract+compare, occlusion, boxtitle, spill, style, pdf_edge_scan,
pdftotext print/web plain+layout, pdffonts). Builder self-check only,
NOT self-certified FINAL; independent proofread still required.

## Findings (2, both fixed, whole issue re-rendered, gates re-run)

1. P2 FLOW OVERFLOW [P2-feature] need 187 bottom 1540 (Italian gloss
   box 4 lines + LAS UVAS item wrapping to 3 lines). Fixed by
   shortening the P2 gloss (omino di carta / seme) and the 2,95 box
   parenthetical (bianca online più economica); flow now ends
   1519/1540, zero warnings.
2. P5 box title "TRES PROPÓSITOS　Tre propositi" ink width 402.2px >
   box inner width 386.5px (title touching box edge on the card).
   Shortened to "TRES PROPÓSITOS　Propositi" (359.4px); P5 card
   re-inspected clean.

## Checked, no change

- Italian explanation layer throughout: badge/footer/gloss prefix per
  tables.py furniture (it/es); type and instruction names per W52
  es-it convention; accents (giovedì, lunedì, perché, già) verified in
  notes, bridges, glosses and the P7 sentence translations.
- Spanish core text unchanged: freeze diff added CJK = 8, all U+3000;
  removed strings are Chinese explanation, re-wrap fragments, core
  masthead subtitle (replaced by pairing badge) and footer furniture.
- Answers: registry keys identical to core except 137/138 (Italian
  translation model answers) and 150 (open-task label); p8 compare
  CLEAN, keydiff=[137, 138]; levels/pages/types counts as core.
- Sentences of the week 8/8 verbatim, each twice in exported text.
- TO-FILL 11 printed spots verbatim, no result pre-written; reader
  letters: editor example + Italian disclosure, promise to VOL.11.
- Dates/weekdays all match `date -d` (28 Mon, 30 Wed, 31 Thu Dec;
  1 Fri, 2 Sat, 3 Sun, 5 Tue, 6 Wed, 7 Thu, 14 Thu Jan; 25 Jul 2027
  Sun). Numbers in Italian notes match the Spanish text (42.000 max,
  40.000 popular, 19:55/19:56, 1.286/+5,3%/18.004, +3,5%, 67,
  20/10/0, IPC 4,0/2,6).
- Cards P1–P8: no overflow, overlap, footer intrusion or
  caption/image mismatch; P8 lowest answer baseline y=2536.4,
  clearance 59.6px above footer rule.
- ABSTRACT Italian single line, no ASCII double quotes.
