# FIX-LOG — 2026-w52-it-nl

- Build 1 (2026-12-14): TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE /
  NOSPACE. Occlusion audit: 1 LINEX flag — P1 word-of-the-week Dutch
  line "Dinsdag 22 december, Inter–Lazio: wie wint, mag de Supercoppa
  omhooghouden." wrapped onto the rule at y=1864. Shortened to
  "Dinsdag 22 december: Inter–Lazio, wie wint?" (map.json updated).
  Rebuild: occlusion 0 flags, 0 NEW vs core.
- Registry diff vs core caught 2 untranslated answer notes whose
  wording differed from the sibling exercise (69 "Primogenito e
  Santamarea vincono tra i Giovani", 120 "Tre film nuovi escono il 25
  dicembre"). Translated, map.json extended, rebuilt; notes changed
  143/150 (unchanged: 44–46, 134, 136 formula labels "Soggetto +
  verbo…", 85–86 arithmetic — W51 precedent).
- Card inspection caught P7 reader-letter attribution still Italian
  ("— esempio della redazione"): its map pair had a leading quote
  character that never occurs, so the count was 0 and the pair was
  dropped. Audited all 227 map pairs: this was the only one that
  never landed. Fixed, rebuilt, gates rerun, re-rendered.
- Fix takeover (2026-12-14, after independent proofread round 2,
  NOT FINAL, 2 findings): predecessor fixer had already edited
  content56.py/content8.py and rebuilt svg/text.md before being
  killed by a restart drain; PDFs/cards were still pre-fix
  (print 140ac1ae… 433,400 B, web ffc98407… 363,337 B) and
  KIT/FIX-LOG unupdated. Verified on takeover and completed:
  1. P8 answer notes 89 and 125: "De manovra moet vóór 31 december
     worden goedgekeurd" → "…uiterlijk op 31 december…" (Italian
     "entro il 31 dicembre" includes 31 December). Deadline sweep
     of the whole Dutch layer: the only other "entro" note is 91,
     already "uiterlijk op 16 december"; no "vóór" remains in
     source, SVG, text.md or PDF text; frozen Italian "prima di
     Natale / prima della stampa" are strictly-before and correct.
  2. WEEKLY-KIT §7 freeze counts corrected to my own rerun (below).
  Rebuilt (run.py TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE /
  NOSPACE; dump_reg.py text export 1,788 lines), reran all gates,
  re-rendered under render.lock.d (acquired 20:07:34Z, available
  981 MB; only own lock removed): render.py + webpdf.py +
  flate_to_jpeg.py --quality 80 (print fat 1,384,012 → 433,386 B;
  web fat 1,065,982 → 363,317 B). Gates: freeze baseline 8/8
  byte-identical, core SVGs unchanged; freeze diff P1 +31/−17,
  P2 +41/−30, P3 +38/−29, P4 +36/−23, P5 +36/−28, P6 +34/−27,
  P7 +55/−42, P8 +172/−165 (P8 +2 vs round-2 rerun: each fixed
  note wraps one line longer), added CJK 37 all U+3000;
  p8 extract 150/150, compare CLEAN missing=[] extra_count=0
  uncertain=[] keydiff=[]; occlusion 0 flags, 0 NEW vs core
  (selftest fired); boxtitle 24 titles, 205 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal; spill 29 boxes, 78 candidates, 0 SPILL,
  78 OBSERVE; pdftotext print vs web byte-identical plain
  (49,192 B) and -layout (106,995 B), fat vs q80 text identical
  both PDFs; render mean-abs-diff vs fat worst page print
  0.000044, web 0.000311 (gate ≤0.0005, q80 kept, no q85);
  both PDFs 8 pages 1462.5×2025 pt, web fonts embedded/subset,
  P8 minimum span 9.75 pt; TO-FILL 11 in text.md, 11 in SVGs,
  11 in PDF text, verbatim; all 8 cards visually inspected —
  clean, notes 89/125 read "uiterlijk op 31 december", answers
  complete through Q150, clear of footer. Core four SHA
  re-verified unchanged. New edition four SHA in WEEKLY-KIT §1.
  Ready for a fresh full independent proofread round; not FINAL.
  No insert/commit/push.
