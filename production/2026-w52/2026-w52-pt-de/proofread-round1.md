# Proofread round 1 (builder self-check) — 2026-w52-pt-de, 2026-12-14

**Not FINAL** — independent proofreading follows (SOP §8.4). This is the
builder's own round only.

Scope: full visible text of all 8 pages (cards viewed one by one after the
final render + 1,357-line text export read), all 150 answer notes checked
against stems/keys, German explanation layer read for spelling, grammar
and agreement with the Portuguese it explains; furniture, captions,
contents list, cross-references and page numbers checked; dates/weekdays
verified with `date -d` (America/Sao_Paulo: 21 Mon, 25 Fri, 26 Sat, 31 Thu,
2027-01-01 Fri — as printed).

Findings (all fixed, see FIX-LOG.md):
- F1 P2 gloss FLOW OVERFLOW — German gloss shortened; rebuild clean.
- F2 Q134 registry key had been translated (note string = key string) —
  caught by `p8.py compare` keydiff; key restored, keys 150/150 = core.
- F3 P5 facts-box line had been translated (note string = facts line) —
  caught on card P5; line restored; systematic occurrence audit of all
  200 map entries found no further core-content hit.

After fixes: rebuild zero warnings (TOTAL 150), all gates re-run green,
8 cards re-viewed (P5 after F3; others unchanged by F3), print/web
pdftotext byte-identical (plain and -layout), TO-FILL exactly 2 in print
text, leakage scan clean (TODO/FIXME/VOL.7/W51 absent; the single VOL.8
mention is the reader-letter disclosure, correct), no U+FFFD in text export.

Conclusion: self-check clean. **Not a FINAL certification.**
