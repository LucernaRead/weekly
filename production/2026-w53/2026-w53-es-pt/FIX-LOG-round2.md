# FIX LOG — 2026-w53-es-pt round2 (2026-12-22)

Fixer round on proofread-round2-independent.md (NOT FINAL, 3 findings).
Explanation layer only; Spanish frozen body untouched. Not published
(no insert/commit/push/index.json). A further full independent round
is required after this re-render (SOP §8.4); this log is not FINAL.

## Fixes (source replace, count==1 asserted each)

1. P4 LA CARRERA box, content34.py:139:
   `(internacional em vagas)` -> `(elite em duas vagas de partida)`
   (elite + two start waves, both qualifiers kept).
2. P8 answer note 96, content56.py:240:
   `0,1 pontos entre estimativa e valor final é normal` ->
   `uma diferença de 0,1 pontos entre estimativa e valor final é normal`
   (singular subject, agreement restored).
3. P2 LAS UVAS box, content12.py:174:
   `(a branca mais barata)` -> `(a branca mais barata online)`
   (online channel qualifier kept).

Whole-book sweep for the same classes: all 9 boxes re-read against
core-es glosses, all 150 answer notes re-read, Portuguese copula
agreement scanned (é/está/são/estão). No further distinguishing-
qualifier loss or subject/verb disagreement found; remaining box
glosses are abbreviations whose Spanish side carries the detail.
Note 148 kept: `¿dónde está la Puerta del Sol? Onde fica a Puerta
del Sol?`; `la plaza` occurs 0 times in .text.md.

## Rebuild / re-render

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE warnings;
  P4-main ended 1071/1080 (extra wrap line from fix 1), P8-keys
  2550/2560.
- export_text.py + checks.py PASS (TO-FILL 11, CJK ideographs 0,
  note148 Puerta del Sol, ABSTRACT 1 line no ASCII quotes).
- Render under tools/render.lock.d (atomic mkdir + owner.txt, queued
  behind fix-it-pt, released own lock only); MemAvailable 1564 MB
  at render start (>=500 MB gate). Print raw 2,373,174 B -> q80
  550,125 B; web raw 705,803 B -> q80 302,408 B.

## Gates (all re-run)

- freeze baseline: 8/8 core SVGs byte-identical, core unchanged.
- freeze diff: added CJK 9, all U+3000; added Latin strings 463.
  Spanish freeze AST check: every non-CJK core literal present at
  >= core multiplicity except 4 known furniture items (P1 masthead
  middle line, render.py docstring, 2 PDF filenames) — zero drift.
- p8.py compare: core 150 noted / edition 150 noted, CLEAN,
  missing=[] extra=0 uncertain=[], keydiff=[137,138] (Portuguese
  translation keys, expected). Note-set equality 150/150.
- occlusion_audit: selftest OK (6 planted classes), 0 flags,
  NEW vs core 0. boxtitle_check: 48 titles / 307 body lines,
  0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep: 38 boxes,
  148 candidates, 0 SPILL.
- style_check rc=0: 8 pages, paper #fbfaf6, badges 141 mismatch 0,
  CJK visible 0, P8 min font 10.12 pt. pdf_edge_scan: 8 pages,
  0 TOUCH / 0 NEAR.
- pdftotext print = web: 54,291 B each, cmp byte-identical.
- .text.md internal-semantics grep all classes 0 (SOP / proofread /
  occlusion / freeze / geometry / internal / saved, / wrap /
  placeholder / lorem / TODO case-sensitive / FIXME / core-es /
  scratch / lint / registry / fanout / in-map / keydiff / cover /
  excerpt / abstract / donor / insert / commit / push; lowercase
  `todo` hits are the Spanish word). No consecutive duplicate
  lines, no wrap-duplicate lines. TO-FILL 11.
- 8 cards viewed full size: no overflow/overlap/footer intrusion;
  fixes visible on P2 (online), P4 (elite em duas vagas de
  partida), P8 note 96 (uma diferença de 0,1 pontos ... é normal);
  note 148 Puerta del Sol intact.

## New four SHA-256

- text 2026-w53-es-pt.text.md: 53,286 B,
  cf797625e80dc205d718bb7d1610c2da0153a792c91cfa406012b7791ee8ffd9
- print La-Lucerna-VOL10-es-pt.pdf: 550,125 B,
  9ac4768ecdf6d6009fb7f772c2a2b687331f1f35ed14b480a3d4ebf46e8ffb07
- web La-Lucerna-VOL10-es-pt-web.pdf: 302,408 B,
  f51058720e71b2f1de47bdfda5342cc7b07bd576afb8500c57a4824397d8895b
- ABSTRACT.txt: 304 B (unchanged),
  eca3e532fb10bc0423765abe6a5987a6e771ac9af87c70b4c94cd34b73925a3f

WEEKLY-KIT §7 measurements updated to the post-fix values.
