# FIX-LOG — 2026-w53-it-es (published-edition correction, P7 Nota)

Date: 2026-12-22. Fixer self-check only, not FINAL; fresh independent
re-proof still required. Not published by this fix (no insert/commit/
push/index.json change); correction commit is the publisher's step.

## Finding closed

P7 B1 column Nota had dropped the second core trigger «è bello che»
(core-it: `Nota — dopo «spero che», «è bello che» si usa il
congiuntivo presente: sia, faccia, vinca.`).
- Before: `Nota — tras «spero che», subjuntivo presente: sia,
  faccia, vinca.`
- After: `Nota — tras «spero che» y «è bello che», subjuntivo
  presente: sia, faccia, vinca.`
- Source: `content7.py:33`, count-asserted replace (old 1 / new 0
  before; 0 / 1 after). Explanation layer only; Italian frozen text
  and core untouched; no layout change (B1 flow still ends
  y=1151.19, Manzoni image + caption retained, no NOSPACE).

## Re-render

Whole edition, serial: run.py (TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO
WIDE / NOSPACE) -> dump_reg.py (text 1,853 lines, 51,615 B) ->
checks.py PASS -> render.py under atomic lock
`/home/hatch/workspace/weekly-git/tools/render.lock.d` (owner.txt
written/read back, claimed after 16 tries at 5 s polling,
MemAvailable 1,054,328 kB >= 500 MB; only own lock released) ->
flate_to_jpeg q80 both PDFs (7 image streams swapped each;
pdftotext byte-identical pre/post both). Print fat 1,859,283 B ->
456,910 B; web fat 1,394,719 B -> 379,214 B.

## Gates rerun (logs in qc/)

- Freeze baseline: 8/8 core SVGs byte-identical, core unchanged.
- Freeze diff rc=0: added CJK 36 (all U+3000), added Latin 361.
- p8.py extract 150/150; compare CLEAN, missing=[], extra_count=0,
  uncertain=[], keydiff=[].
- Occlusion audit: selftest OK, 0 flags, NEW vs core 0.
- Boxtitle: 24 titles, 201 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- Spill sweep: 29 boxes, 99 candidates, 0 SPILL, 99 OBSERVE.
- pdftotext print = web byte-identical: plain 52,810 B, layout
  112,530 B; both 8 pages, 1462.5x2025 pt. Both triggers present in
  pdftotext and .text.md (`spero che` x6, `è bello che` x2).
- .text.md internal-semantics grep, all classes 0; no adjacent
  duplicate lines.
- P7 card + B1 crop viewed: Nota shows both triggers, no overflow/
  overlap/footer intrusion, Manzoni image + caption present. Only
  P7 SVG/card changed vs previous KIT values.

## New four SHA-256

- Print PDF `Lucerna-VOL10-it-es.pdf`: 456,910 B
  `9302a02c89261caaae9288ff3ef5c96f05cf35ec068877e0abf2ea3c7e066490`
- Web PDF `Lucerna-VOL10-it-es.web.pdf`: 379,214 B
  `730ccdb4a3c02c1f4233bcaf76926a46556625bd547d45434ba44f6ed79769bf`
- Text `2026-w53-it-es.text.md`: 51,615 B
  `69b493b886b9aa58db8334d833ec5b8f2b4ba42122deb03591dd608361ba130d`
- `ABSTRACT.txt`: 350 B (unchanged)
  `481b70063379bd1c1585153a66d0998a884f30d70ccc1a6c848737838a396c23`

WEEKLY-KIT.md §5/§6 updated to these values; §9 records the
correction.
