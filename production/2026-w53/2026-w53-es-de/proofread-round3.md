# Proofread round 3 (fixer self-check) — La Lucerna VOL.10, es-de (2026-W53)

Self-check after the round-2 fix; NOT self-certified FINAL.
A fresh full independent round is still required (SOP §8).
Scope: affected page P8 read in full (prompts 113–150, model
text, all 150 answer notes in the exported text), P8 card
viewed full size, 150-key invariance checked mechanically,
all mechanical gates re-run (see FIX-LOG-round3.md).

## Finding from round 2 — fixed

- Note 148 now reads "148. A — ¿dónde está la Puerta del Sol?
  Wo ist die Puerta del Sol?", matching prompt
  "— ¿Dónde está la ___ del Sol? (A. Puerta · B. Liga)" and
  key A. Spanish half mirrors the prompt noun; German half
  "Wo ist die Puerta del Sol?" is correct (die, proper name
  retained). One printed line, column 4, no overflow.

## P8 full re-read

- Prompts 113–150, section heads A–H, model text (83 words,
  80–100 required) and answer notes 1–150 re-read in the
  exported text; no new mismatch, truncation or residue found.
  Notes 145–149 (EN LA TIENDA) each confirm their keyed noun/
  verb: 145 uvas, 146 cuesta, 147 martes 5, 148 Puerta del
  Sol, 149 cierra.
- 150 keys unchanged: registry dump diff vs pre-fix shows
  only the note field of 148; key column identical for all
  150. p8.py compare vs core CLEAN, keydiff=[137, 138]
  (Spanish→German translation keys, as before).
- Text diff vs pre-fix is exactly 1 line; SVG p1–p7
  byte-identical, only p8 changed — no other page affected.

## Gates (re-run by me)

run.py rc=0, no overflow warnings, TOTAL 150; freeze diff
456 added Latin / 13 added CJK (all U+3000); p8 extract
150/150, compare CLEAN; occlusion 0 flags NEW vs core 0;
boxtitle 0 DEFECT; spill 0; style_check rc=0 (P8 min font
10.12 pt, badges 141 mismatch 0, CJK visible 0);
pdf_edge_scan 0 TOUCH / 0 NEAR; pdftotext print vs web
53,488 B each, byte-identical.

## Four SHA-256 (after fix)

- text 52,464 B de9332d3bc456f6e6822045f5cdc6c7d67d2fc7a0cc2ade36b8b295650f4f81f
- print 552,676 B b7962ca04e3eb9232f46635f3701ae141b61c4645701bfd80f3cc5a316ec55d2
- web 304,967 B e80168ad90ad9aa73996bcc79ece2bb520c493708b11413c73f0f3b00473b669
- ABSTRACT 400 B b8b5a5b133161332819b8b666b5a830830eb27157ede7d2c228ccafcdd45e99a (unchanged)

Verdict: round-2 finding fixed, no new finding in this
self-check; not FINAL — independent full round required.
