# Proofread round 1 (builder self-check) — 2027-w01 ru-fr (VOL.11)

Builder self-check only. NOT FINAL, not independent. A fresh independent
proofread round with zero findings is still required before publish.

## What was checked

- Core: proofread-round2-independent.md begins FINAL (zero findings); core four
  SHA recomputed at start and end, matched dispatch/core KIT exactly; core
  directory unmodified.
- Full French explanation layer read against the Russian core in the exported
  text.md and registry: masthead badge, bylines, glosses/bridges (Note —),
  word boxes, captions/credits, exercise instructions and type labels, all
  150 answer notes, error-clinic notes, reader-letter disclosure, golden-phrase
  comments, answers furniture, footer. No Russian explanation residue found
  (no «Пояснение» in PDF text; exercise-type words all French).
- All 150 keys/pages/levels compared with core registry (dump_reg both):
  identical; essay key label translated only. P8 printed-note set CLEAN 150/150.
- Facts/dates: weekdays verified with `date -d` Europe/Moscow (4 Jan Mon …
  10 Jan Sun, 11 Jan Mon, 14 Jan Thu, 31 Dec Thu); no new facts introduced in
  the French layer; source qualifiers retained (P1 source line, P6 federal
  figures line, note 146 «jusqu'au 10 janvier inclus»).
- Golden phrases: 8, each ×2 in SVG text (check_core), French comments with
  (Page 1)–(Page 7) sources.
- Mechanical gates on final SVG/PDFs: run.py TOTAL 150 zero warnings;
  occlusion 0 flags; boxtitle 0 DEFECT/OBSERVE/marginal; spill 0 SPILL;
  freeze baseline 8/8, diff added CJK only U+3000 ×47; seam scan 119
  boundaries, min true ink gap 3.15 px; pdftotext print = web byte-identical
  (61,777 B); P8 min font 9.75 pt, answer 150 origin y=1630.79 pt.
- All 8 final cards viewed full-page; enlarged crops viewed (P1 masthead,
  P7 clinic, P8 seam). No overflow, overlap, footer intrusion or clipped
  French line seen.

## Defect found and fixed

- P1 word box: French line wrapped across the horizontal rule (occlusion
  LINEX «après Noël.»). Shortened, map reapplied from core sources, rebuilt,
  gates re-run clean on the final build.

## Retained / adjudicated

- Russian side-box bodies and titles, dialogue, tables, chart labels and band
  subtitles stay Russian (core layer, W53 precedent); headings bilingual where
  they fit.
- TO-FILL 6 carried verbatim from core (see WEEKLY-KIT.md); none filled or
  invented.
- Reader-letter disclosure kept complete in French: no real letters or essays
  received, editorial examples, call renewed for VOL.12.

## Conclusion

Builder self-check complete; edition ready for independent proofread.
Not FINAL.
