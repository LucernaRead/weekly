# FIX-LOG — 2027-w01 es-pt (VOL.11) builder layout fixes

Three fixes during the build, before render (scratch fix1.py/fix2.py,
count-asserted replaces):

- P2-feature FLOW OVERFLOW: Portuguese box parentheticals wrapped
  extra lines (ended y=1698, bottom 1540). Shortened six P2 strings
  in content12.py; flow returned to the core value 1535/1540.
- boxtitle_check 2 DEFECT: P3 box title "LA TRILOGÍA DE ALCOY　Trilogia"
  over by 1.8px and P5 "LA SEMANA JOVEN　Semana jovem" over by 19.6px.
  Shortened the Portuguese glosses to "Trio" / "Jovens"; 0 DEFECT.
- P6 band subtitle "Loteria" corrected to European Portuguese
  "Lotaria".

Rebuilt after each fix (TOTAL 150, zero warnings), text re-exported,
all gates re-run, then rendered under the lock. No other source
changes after the map application. Core untouched.

## Round-2 independent fixes (2026-12-28)

proofread-round2-independent.md NOT FINAL, 2 Portuguese-layer
findings; Spanish core untouched, TO-FILL 11 retained:

- content34.py P4 exercise D bridge: "(present perfect)" ->
  "(pretérito perfeito composto)" (count-asserted replace).
- content56.py answer note 68: "Online abre em geral a 6 de jan.
  à noite" -> "...à tarde" (count-asserted replace).

Rebuilt run.py (TOTAL 150, MODELO 83, zero FLOW OVERFLOW / HEAD TOO
WIDE; P4-ex flow end unchanged y=1865), text re-exported
(51,647 B), re-rendered under render lock (claimed
2026-12-28T16:43:41Z, avail 3,156 MB, rc=0, own lock released).
All gates re-run green: checks PASS (TO-FILL 11), freeze diff
430 added Latin / 8 added CJK all U+3000, p8 extract 150/150 +
compare CLEAN missing=[] extra=0 keydiff=[137,138],
occlusion_audit 0 flags NEW vs core 0, boxtitle 48 titles
0 DEFECT, spill_sweep 0 SPILL, style_check rc=0, pdf_edge_scan
0 TOUCH/0 NEAR, pdftotext print vs web byte-identical 52,641 B,
8+8 pages; cards p4/p8 viewed, new strings in place, no overflow.
Old strings absent from source/SVG/text/PDF.

Post-fix four SHA-256:
- text 2027-w01-es-pt.text.md 51,647 B
  d41dfdcce755f59df5892ef8c0c1fe978c2260ab50b7a8940ce52bed4a08b18e
- print La-Lucerna-VOL11-es-pt.pdf 537,537 B
  8489ffe91b387df54b24b0a2ff8cdb5d7d7ea6c4a9f090370491dc7707dbac62
- web La-Lucerna-VOL11-es-pt-web.pdf 302,360 B
  d0d20bf371a1615b6d088945c101dc8876c60268ac95222e1355608dac9df6d1
- ABSTRACT.txt 281 B (unchanged)
  a3d326b54a6df9868db6653c819a6b488d35466df26cfeb950d58c090f7b3e12
Not published, no git. Fresh full independent proofread required.
