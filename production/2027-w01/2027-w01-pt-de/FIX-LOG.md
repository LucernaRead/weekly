# FIX-LOG — 2027-w01-pt-de (VOL.11)

Fixes to proofread-round2-independent.md (NOT FINAL, 2 German-layer
problems), applied 2026-12-28. Portuguese core untouched; TO-FILL 14
kept. Not published, no git. Not self-certified FINAL: awaiting a new
independent full round.

1. P8 answer 22 note translated to German: «Rabatt auf den niedrigsten
   Preis der letzten 30 Tage.» (same wording as answer 13). The
   Portuguese sentence remains only where it is core text (P2 article /
   VOCÊ SABIA? box).
2. Gloss corrected everywhere it prints (P1 bridge + word box, P7
   A PALAVRA + answer 103, P8 ex. 141 option b + answer 141):
   «o recomeço = der Neubeginn nach der Pause; a pausa = die
   Ferienpause.» (noun gloss; school/holiday break, not Ruhezeit).

## Gates re-run
- run.py: TOTAL 150, A2 47 / B1 72 / B2 31, pages 10/18/18/18/18/18/12/38,
  zero FLOW OVERFLOW / HEAD TOO WIDE.
- freeze diff vs core: added CJK 1 (U+3000 only), added Latin 418.
- p8 compare vs core: CLEAN, 150=150, missing=[] extra=0 keydiff=[].
- occlusion_audit: selftest OK, 0 flags. boxtitle_check: 20 titles,
  231 body lines, 0 DEFECT/OBSERVE/marginal. spill_sweep: 31 boxes,
  68 candidates, 0 SPILL, 68 OBSERVE.
- Render under render.lock.d (avail 2665 MB) + webpdf + flate_to_jpeg
  q80 both PDFs, 6 images swapped each; pdftotext print vs web
  byte-identical, 51 464 B; 8 pages. Cards p1/p7/p8 viewed: clean.
- TO-FILL markers in text.md: 14.

## Files & SHA256
- 2027-w01-pt-de.text.md — 50 457 B — 1edc01274eab30101f90e3f5ca9358b44fe8dc6087ff43c67a448c0b3737fb41
- A-Lucerna-VOL11.pdf — 689 236 B — 6e5c052c5045756c3d0eb22aa368f3fd3fa0a7a7c6413f5680e5ebb05f574a82
- 2027-w01-pt-de.web.pdf — 359 358 B — ae29c71da480e7834063471adb7a0e87345dd7e85e51d93a1135c3f014707fbf
- ABSTRACT.txt — 508 B — 06c5619aadfd2f54e06db21ebc1eced7ccdd9e6a9f01b5189e344de58cc548be
