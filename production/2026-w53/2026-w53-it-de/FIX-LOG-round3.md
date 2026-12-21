# FIX LOG round 3 — 2026-w53-it-de, VOL.10

Date: 2026-12-21. Fixer round 3, following independent proofread
round 2 (`proofread-round2-independent.md`, NOT FINAL, 4 findings).
All fixes in the German explanation layer; Italian core text frozen.
No git, nothing published, no self-certified FINAL.

## Pre-fix four SHA — verified, all matched the dispatch

- text 51,212 B `9c08d77c1a34b0080d300e97c50aada242a7926cf49379a6060d539f64aeb2d5`
- print 458,572 B `9e846ae102f742869c9244c0b92c397d4e88d9efb99bab2c4c566021dde3fc62`
- web 380,885 B `4785754e9cf51905a5239a6abe97c025a21ddff6b594d5d91202351f2846c0c6`
- ABSTRACT 441 B `77f174a9a138ab5e08c13c53a5210d879be407d70d451fce321da1071bde15f7`

## Fixes (source edits via exec Python replace, count-asserted)

1. P8 answer notes 14 / 87 / 123 — 91% denominator restored, all
   three: «91 % bleiben über die Feiertage in Italien» →
   «91 % derer, die über alle Feiertage verreisen, bleiben in
   Italien» (content12.py ex.14 note, content56.py ex.87 note,
   content8.py ex.123 note; matches core «Il 91% di chi parte per
   tutte le feste…»).
2. P4 HINWEIS gloss (content34.py): «la gara unica, das eine Spiel»
   → «la gara unica, das Einzelspiel».
3. P6 HINWEIS gloss (content56.py): «il maxiemendamento, Großantrag»
   → «il maxiemendamento, Maxi-Änderungsantrag».
4. P8 answer note 141 (content8.py): «brindisi = Glas um
   Mitternacht (b)» → «brindisi = Anstoßen um Mitternacht (b)».

Old strings verified absent from all .py sources and the text
export after the fix; new strings present (91% note ×3 in P8
answers 14/87/123).

## Rebuild

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE / 0 NOSPACE.
- Whole issue re-rendered under the render lock (atomic mkdir,
  owner.txt verified own, available 861 MB ≥ 500 MB, own lock
  released): 8 cards + print PDF + web PDF (tools/webpdf.py).
- `tools/flate_to_jpeg.py --quality 80` on both PDFs (7 image
  streams swapped in each; pdftotext text layer byte-identical
  pre/post in both; render mean-abs-diff at 72 dpi worst page
  print 0.000102, web 0.000267; gate ≤0.0005).
- `dump_reg.py`: registry 150, text export 1,876 lines.

## Gates re-run — all pass

- `checks.py`: PASS (8 FRASI quotes [1,1,2,2,1,1,1,1]; footer ×8;
  badge ×1; page lines 1–8 ×1; TO-FILL == 11; forbidden
  2026-w53 / W53 / TODO / standalone "cover" all 0).
- Freeze baseline (self-reproduction): 8/8 SVGs byte-identical
  (only p4/p6/p8 SVG hashes changed vs round 2, as expected).
- Freeze diff core-it vs it-de: added CJK only U+3000 ×49
  (7/6/6/7/6/6/8/3 by page); added Latin 479 strings = German
  explanation layer; no Italian article/headline/stem/key removed.
- `p8.py extract`: 150/150. `p8.py compare`: CLEAN,
  missing=[] extra_count=0 uncertain=[] keydiff=[].
- Occlusion audit: selftest OK (all 6 planted classes fired),
  0 flags, NEW vs core 0.
- Boxtitle check: 26 titles, 212 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal.
- Spill sweep: 29 boxes, 101 candidates, 0 SPILL, 101 OBSERVE
  (same adjudicated class as round 2).
- pdftotext print vs web: plain byte-identical (52,506 B);
  `-layout` byte-identical (114,538 B). Both PDFs 8 pages,
  1462.5×2025 pt, embedded text layer.
- P8 min answer font 9.75 pt (both PDFs); last answer baseline
  1902.3 pt, above the footer.
- Cards p4/p6/p8 visually inspected: P4 gloss «das Einzelspiel»
  inside the HINWEIS box; P6 «Maxi-Änderungsantrag» wraps inside
  the HINWEIS box; P8 notes 14/87/123 each one line with the
  denominator, note 141 «Anstoßen um Mitternacht», answers clear
  of the footer. No overflow/overlap.
- Gate logs: scratch
  `hidden_files/w53/scratch-fanout-it-de/fix-round3/`.

## New four SHA

- text `2026-w53-it-de.text.md` 51,297 B, 1,876 lines
  `3f81b41e62c6e3a56eafd28e5f22303767adcc778c5b37f82c12970959d289cd`
- print `La-Lucerna-VOL10-it-de.pdf` 458,449 B
  `694317994e69eb8566f6937f11412615f15d7d8609bfb056a94073160743ba3e`
- web `La-Lucerna-VOL10-it-de-web.pdf` 380,772 B
  `ad770cb7ed2af9007d334dba6b88d1ef412045ef8fccfc0bd60e6e4444aeb7ed`
- `ABSTRACT.txt` 441 B (unchanged)
  `77f174a9a138ab5e08c13c53a5210d879be407d70d451fce321da1071bde15f7`

Self-check in `proofread-round3.md` (not FINAL). A fresh full
independent proofread round is still required. Nothing published.
