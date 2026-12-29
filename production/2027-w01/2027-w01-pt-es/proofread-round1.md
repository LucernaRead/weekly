# proofread-round1 — 2027-w01-pt-es (builder self-check, NOT FINAL)
- 8 cards viewed page by page: no overflow, overlap, footer intrusion; Spanish glosses/bridges/instructions/notes/captions/furniture throughout; Portuguese core, stems and keys intact.
- Answers 1–150 spot-checked against registry via p8.py compare CLEAN (150=150, keydiff=[]); AST bodies 150/150 identical to core, paras 0 diffs.
- Gates: run.py TOTAL 150 zero warnings; freeze baseline 8/8; freeze diff added CJK 1 (U+3000); occlusion 0 flags; boxtitle 0 DEFECT; spill 0 SPILL; pdftotext print=web byte-identical (51 935 B), unchanged by JPEG q80.
- Dates: 2027-01-04 Monday, 2027-01-10 Sunday (date -d). TO-FILL 14 markers present as designed.
- Findings during build, fixed and re-gated: P4-main/P8-keys overflow (shortened Spanish gloss/notes), instr overlap TEXTX x3 ("Relaciona"), 3 substring hits in core facts/reading reverted.
- Self-check only; no FINAL self-certification. Independent round required.
