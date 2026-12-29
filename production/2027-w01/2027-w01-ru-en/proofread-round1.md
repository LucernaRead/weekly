# Proofread round 1 (builder self-check) — 2027-w01 ru-en (VOL.11)

Builder self-check only. NOT FINAL, not independent. A fresh independent
proofread round with zero findings is still required before publish.

## What was checked

- Core: proofread-round2-independent.md begins FINAL (zero findings); core four
  SHA recomputed, matched dispatch/core KIT exactly (text 4fc7d225…); core
  directory unmodified.
- Full English explanation layer read against the Russian core in the exported
  text.md and registry: masthead badge, bylines, glosses/bridges (Note —),
  word boxes, captions/credits, exercise instructions and type labels, all
  150 answer notes, error-clinic notes, reader-letter disclosure, golden-phrase
  comments, answers furniture, footer. No Russian explanation residue found
  (no «Пояснение» in sources or PDF text; exercise-type words all English).
- All 150 keys/pages/levels compared with core registry (dump_reg both):
  identical; essay key label translated only. P8 printed-note set CLEAN 150/150.
- Facts/dates: weekdays verified with `date -d` (2027-01-04 Mon, 01-07 Thu,
  01-10 Sun); no new facts introduced in the English layer.
- Golden phrases: 8, each ×2 in SVG text (check_core), English comments with
  (Page 1)–(Page 7) sources.
- Mechanical gates on final SVG/PDFs: run.py TOTAL 150 zero warnings;
  occlusion 0 flags; boxtitle 0 DEFECT/OBSERVE/marginal; spill 0 SPILL;
  freeze baseline 8/8, diff added CJK only U+3000 ×47, added Latin 450;
  pdftotext print = web byte-identical (61,281 B); P8 min font 9.75 pt,
  answer 150 origin y=1651.93 pt; web render diff max 0.000274 (q88).
- All 8 final cards viewed full-page. No overflow, overlap, footer intrusion
  or clipped English line seen.

## Defects found and fixed

- P1 word box: English line crossed the horizontal rule (occlusion LINEX
  «Christmas.», first builder). Shortened to «Not to confuse: Святки come
  after Christmas.»; gates re-run clean.
- Web PDF flate q80 render diff 0.000533 > 0.0005 gate; re-flated at q88,
  diff 0.000274, text layer unchanged.

## Retained / adjudicated

- Russian side-box bodies and titles, dialogue, tables, chart labels and band
  subtitles stay Russian (core layer, sibling precedent); headings bilingual.
- TO-FILL 6 carried verbatim from core (see WEEKLY-KIT.md); none filled or invented.
- Reader-letter disclosure kept complete in English: no real letters or essays
  received, editorial examples, call renewed for VOL.12.

## Conclusion

Builder self-check complete; edition ready for independent proofread.
Not FINAL.
