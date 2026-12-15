# FIX log — 2026-w52-ru-fr byline re-render (2026-12-14)

Defect (proofread-round2, blocking): print PDF, web PDF and 8 cards
were stale — old long byline «De la rédaction de Lucerna　Niveau de
lecture : …» on pages 1, 2, 3, 5, 6, while current source/SVG print
the short form. Adjudication: short form «Rédaction de Lucerna
Niveau : …» (p4 «Rédaction sportive de Lucerna　Niveau : B1»).
Content unchanged; no equivalence argument used.

## Re-render provenance

Clean re-render from current source, one edition, under the shared
render lock `/home/hatch/workspace/weekly-git/tools/render.lock.d`
(atomic mkdir claim + owner.txt, tight polling, only own lock
released): claimed 2026-12-14T22:31:28Z, released 22:39:00Z.
MemAvailable 1,476,960 kB at claim; 867,452 kB before render.py;
983,140 kB before webpdf; 1,027,576 kB before flate (gate ≥500 MB).

- `run.py` rc=0, TOTAL 150 (A2 41 / B1 84 / B2 25; by page
  10/18/18/18/18/18/12/38), no FLOW OVERFLOW / HEAD TOO WIDE.
- `render.py` rc=0: 8 cards re-rendered, print raw 2,510,594 B.
- `tools/webpdf.py svg` rc=0: web raw 1,300,284 B, 64,662 text bytes.
- `tools/flate_to_jpeg.py` print q80 → 779,075 B; web q85 (retained)
  → 599,439 B.

## Gates (re-run on the re-render)

- occlusion_audit svg: selftest OK, 0 flags.
- boxtitle_check: 80 titles, 807 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep: 39 boxes, 173 candidates, 0 SPILL.
- p8.py compare --total 150: core 150 noted, edition 150 noted,
  CLEAN, missing=[] extra_count=0 keydiff=[].
- Render diff raw vs compressed (mean abs, 72 dpi): print q80 worst
  p1 0.000192; web q85 worst p1 0.000190; gate 0.0005 PASS both.
- Print 8 pages, web 8 pages, 1462.5×2025 pt each.
- pdftotext print = web byte-identical, 64,662 B each
  (sha256 71f690313a6b9ab9f6751d63d49e9e54ea3eeb250b4803d0af507e0d7254fc08).
- Byline per page, print and web identical: p1/p2 «Rédaction de
  Lucerna / Niveau : A2», p3 «… Niveau : A2 → B1», p4 «Rédaction
  sportive de Lucerna / Niveau : B1», p5 «… Niveau : B1»,
  p6 «… Niveau : B2»; long form absent (0 hits for
  «De la rédaction» and «Niveau de lecture»).
- P8 minimum font 9.75 pt; last answer baseline 1908.0 pt; footer
  baseline 1968.0 pt; page height 2025 pt.
- 8 cards viewed full-page: short byline visible p1/2/3/5/6,
  sportive p4; no overflow, overlap, footer invasion, or
  caption/image mismatch (St Basil p1, Bolotnaïa rink p2, Morozko p7).
- TO-FILL 19 unchanged; core-ru four SHA verified unchanged.

## New four SHA (SHA-256, lowercase)

- text `2026-w52-ru-fr.text.md` 69,674 B (unchanged)
  `c7433b618c7ee01c7fca08e9f16b35cddf1c33bd14be2f84e243496dfe564f3a`
- print `Lucerna-VOL9-ru-fr.pdf` 779,075 B
  `95caef36ce089124ec2903f145c79ac878fa70a52ab1ef1e50152893ad8f00ae`
- web `Lucerna-VOL9-ru-fr.web.pdf` 599,439 B
  `5398d4787678c0c02db1c5469fc69296c6bba070f3968bc2d78c22b72ec468ae`
- `ABSTRACT.txt` 598 B (unchanged)
  `ffe95888893cc162b825affd64aac5e343232dcf3d0252dd1f58165e33ad5317`

WEEKLY-KIT.md / SYNC-LOG.md updated (equivalence claim removed).
Scratch cleaned. No insert/commit/push; weekly-direct untouched.
NOT FINAL — fresh full independent proofread round still required.
