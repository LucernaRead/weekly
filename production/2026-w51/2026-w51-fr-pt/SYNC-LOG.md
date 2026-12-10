# SYNC-LOG — 2026-w51-fr-pt

## Build r1 (2026-12-10, FINAL-candidate)

- Core: core-fr (frozen). Donor template: fr-en (same build recipe).
- `expl.py`: full Portuguese explanation layer, 309 keys, key set
  identical to core-fr/fr-en (verified by diff).
- `checks.py`: copied from fr-en donor, adapted to the PT badge
  (`TEXTOS EM FRANCÊS　EXPLICAÇÕES EM PORTUGUÊS — A EDIÇÃO PARA OS
  LEITORES PORTUGUESES`), footer (`SEMANÁRIO FRANCÊS VOL.8`), page
  lines (`Página N de 8`), and the 8 core golden sentences. One fix
  vs the donor: the forbidden-string check now uses word-boundary
  matching — the donor's naive substring count false-positived on
  Portuguese `TODOS` (contains `TODO`); the band string is the W50
  shipped form and is unchanged.
- `render.py`: BASE path + print PDF name only.
- `svglib.py`: `_D5_READER = "latin"` (Portuguese reader, no CJK).
- `content*.py`, `bslib4.py`, `run.py`: byte-identical to core-fr
  (except fr-en's content12.py title-size patch carried over from the
  donor, as in fr-nl/fr-ko/fr-ja).
- P5 `cine_note` written date-last from the first draft (fr-ko
  orphaned-`».` defect class preempted).
- Headings measured with the renderer's `text_w` before writing:
  head_outils French-only (`BOÎTE À OUTILS`, 443.4px vs 422.5px column
  with the PT suffix — same clean fix as fr-nl); all fixed-slot headings
  measured within limits.
- Gates (r1, all green): freeze CJK 22 (all U+3000) / Latin 479; p8
  extract 121/150, compare CLEAN (keydiff=[150]); occlusion 0 flags
  (selftest 6/6); checks.py PASS; three-way PASS (149/150 vs core,
  #150 only; 150/150 printed; 28/28 key-in-article).
- Render: 8 cards + print PDF (14,718,231 B) under lock
  `w51-build-fr-pt` (claimed 08:20 UTC, released after render).
- Web: webpdf.py tmp 1,322,852 B → `flate_to_jpeg.py --quality 80` →
  383,962 B; 7/7 JPEG, 0 Flate; print/web text byte-identical (52,148 B);
  worst render MAE 0.000206; P8 min font 11.25 pt.
- `.text.md` exported with the core exporter
  (`scratch-core-fr-dec07/export_fr_w51.py`, header title/sub via env
  vars); 51,885 B, 1,103 lines, 550 entries, 150 exercises, item 150
  intact. `ABSTRACT.txt` 332 B.
- Self-review round 1: **FINAL — 0 issues** (proofread-round1.md).
  No fix round needed.

## Final SHAs

- text: `344b5376484c43065ebf95d957c6690814dcd5270cf8c9c3cc1a4db2622d08a0`
  (51,885 B)
- print PDF: `4b36a9234096de65b4525420f935351d7405329c9efc2f2d650c70c5ed8a9ada`
  (14,718,231 B)
- web PDF: `395fced3a2d201e0e13bb807dbfe6d6049490d0476e903af23c5b2ac535f6028`
  (383,962 B)
- ABSTRACT: `f44b4fd0a67eaffb370e6b0cbc4a0cf9350f5a943dd6b0e6abfc117f68ace59d`
  (332 B)

## Handoff

- Ready for independent round-2 proofread, then publish. Unslimmed web
  tmp kept only in build scratch; exactly one `*web*.pdf` in the edition
  dir. Build scratch:
  `hidden_files/w51/scratch-fanout-fr-pt-dec09/` (logs, registry.json,
  registry-core.json, p8-extract.json, three_way_check.py, dump_reg.py,
  tmp web PDF, P8 2× crops).
