# FIX-LOG — 2026-w53-it-nl (proofread round 2, F1–F5)

Fixer round, 2026-12-21. Coordinator-adjudicated fixes only; Italian
frozen layer untouched. Not published; no git/insert/index.json change;
not self-certified FINAL — a fresh full independent proofread round is
still required.

## Fixes applied (source replace with count assertions)

- F1 ×4: «vóór 31 december» → «uiterlijk op 31 december»
  (content12.py P1 IN HET KORT MANOVRA; content56.py answers 89, 100;
  content8.py answer 125).
- F2 ×1: answer 74 «De liedjes van Sanremo zijn met 25 en geheim» →
  «De liedjes van Sanremo: het zijn er 25 en ze zijn geheim»
  (content56.py).
- F3 ×1: ABSTRACT.txt «150 oefeningen op de onderwerpen» →
  «150 oefeningen bij de onderwerpen» (still one line, no ASCII
  double quotes).
- F4 ×3: «Koppel aan de definitie» → «Koppel de woorden»
  (content12.py ex. 25–28, content34.py ex. 52–55, content8.py
  ex. 141–144).
- F5 ×1: P4 section C «Vul aan met de vergrotende trap.» →
  «Vul aan met de vergrotende of overtreffende trap.» (content34.py).

## Rebuild

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE / 0 NOSPACE.
- Render under atomic lock `tools/render.lock.d` (owner.txt written and
  read back; MemAvailable 620,120 kB ≥ 500 MB; own lock released):
  8 cards + print PDF + web PDF (`tools/webpdf.py`).
- `tools/flate_to_jpeg.py --quality 80` on both PDFs: 7 image streams
  swapped in each; pdftotext text byte-identical pre/post both PDFs.
- `dump_reg.py`: registry 150; text export 1,864 lines, 51,334 B.
- `checks.py`: PASS (TO-FILL 11, footer ×8, badge ×1, page lines 1–8,
  forbidden strings 0).

## Gates re-run (logs in scratch-fix-it-nl/)

- Freeze diff core-vs-edition: added CJK only U+3000 ×35; added Latin
  439 strings (Dutch explanation layer).
- `p8.py extract`: 150/150. `p8.py compare`: CLEAN, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- Occlusion audit: 0 flags, NEW vs core 0 (selftest OK).
- Boxtitle: 24 titles, 202 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- Spill sweep: 29 boxes, 99 candidates, 0 SPILL, 99 OBSERVE.
- Style check rc=0: 8 pages, P8 min font 9.75 pt, badges 141
  (A2 43 / B1 68 / B2 30), mismatches none, visible CJK 0.
- PDF edge scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web: plain byte-identical (52,526 B);
  `-layout` byte-identical (114,935 B).
- All 8 cards visually inspected: F1 on P1 (IN HET KORT) and P8
  answers 89/100/125, F2 answer 74, F4 at 25–28 / 52–55 / 141–144,
  F5 on P4 section C — all on the page, no overflow or overlap;
  P8 answers end above the footer.

## New four SHA-256

- Print PDF `La-Lucerna-VOL10-it-nl.pdf`: 455,185 B
  `ae0ba7bd330b3a7e71513b883708ad85e9b5a72e7709085adba4da0b9fb569ec`
- Web PDF `La-Lucerna-VOL10-it-nl.web.pdf`: 377,437 B
  `c5ef6ceba0bbb7f80c611ce3012dc72170ddee93b7a090a94f53cf92130c7859`
- Text `2026-w53-it-nl.text.md`: 51,334 B
  `b71c7af60a4ab6fff6fa6503459ed7180bd59a2c551e446b4e14de914d4b4c41`
- `ABSTRACT.txt`: 387 B
  `ad0ab2362eb12184d7c6abf669545c47aac0cd408ede946621cdf0a16c5bad20`

WEEKLY-KIT.md §5 updated to these values.
