# FIX-LOG — 2026-w53-it-fr (published-edition correction, P7 Note)

Date: 2026-12-22. Fixer self-check only, not FINAL; fresh independent
re-proof still required. Not published by this fix (no insert/commit/
push/index.json change); correction commit is the publisher's step.

## Finding closed

P7 B1 column Note had dropped the second core trigger «è bello che»
(core-it: `Nota — dopo «spero che», «è bello che» si usa il
congiuntivo presente: sia, faccia, vinca.`).
- Before: `Note — après «spero che», le subjonctif présent : sia,
  faccia, vinca.`
- After: `Note — après «spero che» et «è bello che», le subjonctif
  présent : sia, faccia, vinca.`
- Source: `content7.py:33`, count-asserted replace (old 1 / new 0
  before; 0 / 1 after). Explanation layer only; Italian frozen text
  and core untouched; no layout change (B1 flow still ends
  y=1151.19, Manzoni image + caption retained, no NOSPACE).

## Re-render

Whole edition, serial: run.py (TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO
WIDE / NOSPACE) -> dump_reg.py (text 1,868 lines, 51,667 B) ->
checks.py PASS -> render.py under atomic lock
`/home/hatch/workspace/weekly-git/tools/render.lock.d` (owner.txt
written/read back, claimed try 1, MemAvailable 689,660 kB >= 500 MB;
only own lock released) -> flate_to_jpeg q80 both PDFs (7 image
streams swapped each; pdftotext byte-identical pre/post both).
Print fat 1,858,573 B -> 456,200 B; web fat 1,393,977 B -> 378,472 B.

## Gates rerun (logs in qc/)

- Freeze baseline: 8/8 core SVGs byte-identical, core unchanged.
- Freeze diff rc=0: added CJK 45 (all U+3000), added Latin 441.
- p8.py extract 150/150; compare CLEAN, missing=[], extra_count=0,
  uncertain=[], keydiff=[].
- Occlusion audit: selftest OK, 0 flags, NEW vs core 0.
- Boxtitle: 24 titles, 201 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- Spill sweep: 29 boxes, 98 candidates, 0 SPILL, 98 OBSERVE.
- pdftotext print = web byte-identical: plain 52,860 B, layout
  113,796 B; both 8 pages, 1462.5x2025 pt. Both triggers present in
  pdftotext and .text.md (`spero che` x6, `è bello che` x2).
- .text.md internal-semantics grep: all classes 0; sole `sans` hit
  is the French word in answer 103 (`A mezzanotte, sans «alle»`).
  Adjacent duplicate `SPORT` x2 is the bilingual band (same word in
  Italian and French), pre-existing, not a wrap duplicate.
- P7 card + B1 crop viewed: Note shows both triggers, no overflow/
  overlap/footer intrusion, Manzoni image + caption present. Only
  P7 SVG/card changed vs previous KIT values.

## New four SHA-256

- Print PDF `Lucerna-VOL10-it-fr.pdf`: 456,200 B
  `c1a4ee7b7cf2a7951cfcdedbdb6a168993a770b02e9ecfad2dface6f597a13f0`
- Web PDF `Lucerna-VOL10-it-fr.web.pdf`: 378,472 B
  `2e42415ba3410a08971fdcd5ebd4fbc116fc69a0631838906ad1b09b2d9e9ae1`
- Text `2026-w53-it-fr.text.md`: 51,667 B
  `5efe9f3fc4ea58f7bcf7d079c0cf808944aa0a39718e18b6abfd19d0895641c7`
- `ABSTRACT.txt`: 341 B (unchanged)
  `594b5a3368a2829c75c290fe62b66120ba82daf15e6f5e454698fff6d6f95f86`

WEEKLY-KIT.md §5/§6 updated to these values; §9 records the
correction.
