# Proofread round 3 (fixer self-check) — 2026-w53-es-it

NOT FINAL — self-check by the fix-round3 fixer; a fresh full
independent proofread round is still required (SOP §8.4). This
record does not self-certify.

Scope: verify the two coordinator-ruled fixes landed correctly and
nothing else moved; re-run all mechanical gates; inspect all 8
cards. The rest of the issue was already covered by the full
independent round 2, and is provably unchanged since: P1–P7 SVG
byte-identical to the round2 build (hashes in WEEKLY-KIT.md), and
the exercise registry diff vs round2 is exactly two lines
(notes 88 and 148; stems, keys, levels, pages, types unchanged).

## Fixes verified in the printed text

- Note 88 (text.md line 1907): "88. B — Prezzo all'origine: detto
  da un agricoltore, non media / ufficiale" — Italian preposition
  now correct ("said by a farmer", matching P6 "un agricultor
  decía vender… a 1,50 euros el kilo" and the chart footnote).
  Old "detto di un agricoltore" occurs 0 times in source and text.
- Note 148 (text.md lines 1982–1983): "148. A — ¿dónde está la
  Puerta del Sol? = dov'è la Puerta del Sol (la / piazza)?" —
  matches the stem "—¿Dónde está la ___ del Sol? (A. Puerta ·
  B. Liga)" and key A. Old "¿dónde está la plaza?" occurs 0 times.
  Note wraps to two lines; P8-keys flow ends y=2533 (bottom 2560),
  lowest answer baseline y=2535.6, footer rule y=2596 — no footer
  intrusion (occlusion_audit 0 flags, card P8 visually clean).

## Checks

- run.py TOTAL 150, zero warnings; by page 10/18/18/18/18/18/12/38,
  by level A2 43 / B1 79 / B2 28, MODELO 83 words. checks.py PASS
  (badge x1, footer x8, TO-FILL 11, CJK ideographs 0, abstract
  1 line no quotes). TO-FILL count in text.md: 11, unchanged.
- freeze diff: added CJK 8, all U+3000; added Latin 457.
- p8 compare CLEAN, keydiff=[137, 138]; extract 150/150.
- occlusion 0 flags / NEW 0; boxtitle 0/0/0; spill 0 SPILL
  (152 OBSERVE as in core); style rc=0, P8 min font 10.12pt;
  pdf_edge_scan 0 TOUCH / 0 NEAR.
- pdftotext print vs web byte-identical (plain 52,969 B, -layout
  118,149 B); both PDFs 8 pages 1462.5x2025 pt; pdffonts all
  embedded/subset/unicode (print Newsreader/UnifrakturMaguntia/
  Noto CJK SC subsets; web Lucerna* subsets).
- Flate q80: text byte-identical raw vs compressed (both PDFs);
  max render diff print 0.000138 / web 0.000142 ≤ 0.0005.
- Cards P1–P8 each inspected: no overflow, overlap, footer
  intrusion, or image/caption mismatch; P2 gloss box, P5
  "TRES PROPÓSITOS　Propositi" title, P8 answer block all inside
  their frames.

## Conclusion

Both round2 findings are fixed as ruled; no other change was made
and no new issue was found in this self-check. Verdict: ready for
a fresh full independent proofread round; NOT FINAL until that
round returns zero findings.

New four SHA: text 51,920 B b35287df…; print 544,612 B
7c27e436…; web 296,868 B 6a968303…; ABSTRACT 314 B 60377f5a…
(unchanged). Full hashes in fix-round3.md / WEEKLY-KIT.md.
