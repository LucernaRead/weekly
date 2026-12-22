# FIX-LOG — 2026-w53-nl-ru (proofread round 2, 18 findings, fixed 2026-12-21)

Source of findings: `proofread-round2.md` (independent, NOT FINAL).
Dutch core text untouched. All source edits by count-asserted Python
replace scripts (scratch-fix-nl-ru/fix_round2.py, plus the P7 golden
fit adjustment). No append_answers.py, no git/insert/publish.

## A. Cyrillic seam (general fix in svglib.py, Page.text render time)
Ported the es-ru rounds 2–3 general seam fix (FINAL-validated in
es-ru round 4), replacing the earlier closing-bracket-only merge:
in serif strings containing Cyrillic, every maximal segment of
spaces/punctuation/digits/symbols touching Cyrillic on either side
joins the Noto Serif run (noto_i when italic) — opening/closing
brackets, sentence period, dash, digits after a Russian word, the
space between a Latin and a Russian word, line-end segments alike.
Latin letters stay Newsreader, so Dutch-only strings are
byte-identical; characters Noto Serif lacks (→, ✓, U+3000) keep
their class (the period and space before the arrow join the
Cyrillic run, so the stem period shows). `_runs`/`text_w` untouched:
wrap geometry unchanged, run log identical except P4 col3 end
(1265.4 → 1296.0, the longer Russian bridge line). Anchored
seam-changed lines total by the unkerned advance CairoSVG renders.
No per-string compensation spaces anywhere.

Verification: whole-book character-geometry scan (PyMuPDF char
origins + fontTools glyph ink boxes; scratch-fix-nl-ru/seam_scan.py,
seam-final.txt): 1,329 Cyrillic-touching space pairs, ink gap
min 0.250 em, median 0.348 em, zero below 0.18 em; the only pairs
above 0.45 em are the letter-spaced masthead/kicker furniture
(by design). 7,052 no-space pairs, none overlapping below
−0.02 em. Magnified crops (scratch-fix-nl-ru/qc/after-*.png,
after2-*.png, after-wide-sheet.png) verify every flagged spot:
P1 «(F1 с 12 лет)»; P8 notes 10/48/125 «в 21:00», 30 «на SBS6»,
31 «до 00:00», 32 «до 23:00», 49 «в Zonhoven», 51 «в Thialf»,
65 «в 20:30», 139 «— Обратите внимание»; stems 139/140 period
visible before the arrow («Схевенингене. → ___»,
«разрешение-исключение. →»); extra-wide notes 3/121 «категории
F1», 38, 44 «№ 1», 93/95 «= …», 99, 136 all normal spacing.

## B. P7 golden sentences complete + text/print unified
- F1: «Разрешена только категория F1: бенгальские огни,
  хлопающие горошины, хлопушки на шнурке и маленькие фонтанчики
  — круглый год и с 12 лет.» (trektouwtjes, het hele jaar door,
  vanaf 12 jaar restored).
- NK: «28 декабря, понедельник: день финалов NK Allround &
  Sprint, Thialf, Херенвен.» (Allround & Sprint / Heerenveen /
  finaledag restored; worded to one printed line).
- Golden-section vertical gaps tightened 14→10 / 13→9 px so the
  completed translations clear the VOLGENDE WEEK box (occlusion
  audit caught the first attempt covering the last translation;
  after the fit adjustment, 0 flags).
- .text.md re-exported from the final print source (same exporter,
  registry re-dumped): letters-box Russian and golden translations
  now word-identical between print and text.md (verified
  whitespace-normalized against pdftotext; the full text.md diff
  vs the builder version is exactly the A–C wording changes plus
  the two letters-box lines aligning to print).

## C. Russian explanation fixes
- Note 149: «Ем олиболлены и смотрю шоу» (first person, Ik eet…).
- Note 100: «Подл. + глагол + наречие» (anders is an adverb).
- carbidschieten activity gloss: P2 gloss «carbidschieten
  стрельба карбидом», four-words box «Стрельба карбидом:
  традиция востока и севера», notes 13/21/92 «Стрельба карбидом
  …» (21 with feminine «разрешена»), matching answer 26.
- P4 gloss: «de titelverdediger — действующий чемпион».
- Style: note 33 «Weijers: запись — в роттердамском Oude Luxor»;
  P7 «Начинать с малого лучше, чем давать большие обещания.»;
  P4 bridge «финалы по конькобежному спорту».

## Rebuild and gates (all re-run, scratch-fix-nl-ru logs)
- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE, TOTAL 150.
  Render under atomic lock (own owner.txt verified, released;
  memory available 770 MB–2,028 MB ≥ 500 MB gate on the two
  renders); print/web JPEG q80 (print raw 2,937,409 →
  1,166,063 B; web raw 1,336,376 → 751,595 B).
- freeze baseline: core 8/8 SVGs byte-identical, core integrity
  re-hashed OK. freeze diff vs core: added CJK 9, all U+3000;
  added Latin 224 run-split fragments (moved seam run boundaries
  + Russian lines citing Dutch), no new Dutch body text.
- p8 compare --total 150: CLEAN, missing=[] extra=0
  uncertain=[], keydiff=[137, 138] only (139/140 Russian stems,
  Dutch keys frozen).
- occlusion_audit: selftest OK, edition 0 flags, core 0, NEW 0.
- boxtitle_check: 25 titles, 247 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal.
- spill_sweep: 26 boxes, 0 SPILL, 67 OBSERVE.
- style_check rc=0: 8 pages, P8 min font 10.12 pt, CJK visible
  0, badges 144 Latin-only, no mismatches.
- pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical (62,307 B each);
  compressed vs raw text identical both PDFs; render
  mean-abs-diff print 0.000085 (worst 0.000183), web 0.000141
  (worst 0.000303), both ≤ 0.0005; pdfinfo 8 pages,
  1462.5 × 2025 pt both; pdffonts all embedded + ToUnicode.
  P8 lowest answer baseline y=2553.0 px, footer rule 2596.
- TO-FILL: 8 printed markers, same order as core
  (T1 T2 T3 T2 T4 T5 T6 T1), none pre-written.
- 150 answers: registry diff vs builder shows only the six
  corrected notes (13/21/33/92/100/149); all 150 keys unchanged,
  numbering/levels/pages unchanged, model essay 90 words.
- 8 cards inspected full-size: no overflow/overlap/footer
  intrusion; P7 golden section complete and clear of the
  next-week box; seam spaces present throughout.

## New four SHA-256
- text `2026-w53-nl-ru.text.md`, 64,010 B:
  `700d8bb61652e963045ce3641c1dd55d2f4fee1943ec67f40c45870d01387f3a`
- print `De-Lucerna-VOL10.pdf`, 1,166,063 B:
  `e63011a9fb47b21607ad102656fa37ed01c39049c54ca4d70b30b7a610167111`
- web `De-Lucerna-VOL10-web.pdf`, 751,595 B:
  `a3d402a013439c6ccaba879f273d5f1e2dc76ba4f0aa1bfeb32a1ec72b5c08e3`
- ABSTRACT `ABSTRACT.txt`, 1,023 B (unchanged):
  `7dc229a5e8a830a11b6965873d961acabc3a38b0065b35eff24f785938fe602e`

Not FINAL: a fresh full independent proofread round is required.
No git/insert/publish performed.
