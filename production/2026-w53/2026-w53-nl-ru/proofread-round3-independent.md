# Proofread round 3 — independent (W53 nl-ru, VOL.10)

Verdict: NOT FINAL

Independent full round (fresh, sceptical) on the post-round-2-fix
edition: all visible text read page by page (Dutch core + Russian
explanation layer), all 150 answers re-verified against stems,
articles and chart, 8 cards viewed full-size, Cyrillic seam
geometry re-scanned whole-book by my own script plus magnified
crops (P1 numbers box, P7 golden sentences + letters box, P8 stems
137–140 and all printed answer notes), mechanical gates re-run by
me. Builder/fixer self-reports not relied on.

## Finding (must fix, then a fresh full round)

1. `.text.md` leaks 17 standalone font-role lines `serif` / `sans`
   (lines 99, 101, 153, 155, 157, 191, 297, 299, 301, 775, 777,
   779, 935, 937, 1009, 1011, 1143 of
   `2026-w53-nl-ru.text.md`). These are internal build semantics
   (the `"serif"`/`"sans"` font argument of content calls) exported
   into the site body text; they do not appear in the printed PDF
   (pdftotext has none) and in no published sibling: zero
   occurrences in every `issues/2026-w53/*/*.text.md` (incl.
   nl-de/nl-en/nl-it/it-ru) and in W52 nl-ru, and this is the only
   W53 production `.text.md` containing them. Fix the exporter /
   re-export so the lines are gone; the re-export must not change
   any other wording (golden sentences and letters box are
   currently word-identical print vs text, verified below).

No other findings. In particular all 18 round-2 findings are
fixed in the rendered product (see Verified clean).

## Verified clean (this round)

- Four SHA recomputed, match dispatch/KIT/FIX-LOG exactly:
  text 64,010 B
  700d8bb61652e963045ce3641c1dd55d2f4fee1943ec67f40c45870d01387f3a;
  print 1,166,063 B
  e63011a9fb47b21607ad102656fa37ed01c39049c54ca4d70b30b7a610167111;
  web 751,595 B
  a3d402a013439c6ccaba879f273d5f1e2dc76ba4f0aa1bfeb32a1ec72b5c08e3;
  ABSTRACT 1,023 B
  7dc229a5e8a830a11b6965873d961acabc3a38b0065b35eff24f785938fe602e.
- Cyrillic seams (round-2 A): my own whole-book character-geometry
  scan of the print PDF (PyMuPDF char boxes, scratch-reproof-nl-ru/
  seam_scan.py, seam-final.txt): 1,329 Cyrillic-touching space
  pairs (same count as fixer), ink/advance gap min 0.222 em,
  median 0.260 em, zero below 0.18 em; only 4 pairs above 0.45 em
  — letter-spaced masthead/kicker furniture (3) and the deliberate
  P2 four-words title gap (0.504 em, crop-checked, normal).
  7,053 no-space Cyrillic-touching pairs, none overlapping below
  −0.02 em; bracket/dash/period adjacency normal. Magnified crops
  (qc/qc-p1-cijfers.png, qc-p8-notes-a/b.png covering all P8
  printed notes, qc-p8-vertaling.png, qc-p7-golden.png) confirm:
  P1 «(F1 с 12 лет)», notes 10/48/125 «в 21:00», 30 «на SBS6»,
  31 «до 00:00», 32 «до 23:00», 49 «в Zonhoven», 51 «в Thialf»,
  65 «в 20:30», 139 «— Обратите внимание» all normally spaced;
  stems 139/140 print the sentence period before the arrow
  («Схевенингене. → ___», «разрешение-исключение. →»), brackets
  and dashes attached, no glued or extra-wide seams anywhere.
- P7 golden sentences (round-2 B): F1 translation complete
  (trektouwtjes «хлопушки на шнурке», het hele jaar door
  «круглый год», vanaf 12 jaar «с 12 лет»); NK translation
  complete (finaledag «день финалов», Allround & Sprint,
  Heerenveen «Херенвен»); all 8 golden translations verified
  against their Dutch sentences, each excerpted verbatim from
  this issue's articles with correct page attribution.
  Print vs .text.md word-identical (whitespace-normalized) for
  both golden translations and both letters-box Russian lines.
  Tightened golden spacing: no overflow/cover; VOLGENDE WEEK box
  clear (card + crop + occlusion 0).
- Russian corrections (round-2 C) in rendered product: note 149
  «Ем олиболлены и смотрю шоу» (first person); note 100
  «Подл. + глагол + наречие»; carbidschieten activity gloss
  «стрельба карбидом» at P2 gloss, four-words box («Стрельба
  карбидом: традиция востока и севера») and notes 13/21
  («обычно разрешена»)/92, matching answer 26; P4 gloss
  «de titelverdediger — действующий чемпион»; note 33, P7
  «Начинать с малого…», P4 bridge «финалы по конькобежному
  спорту» all as fixed.
- Russian layer read page by page: вы-address throughout
  (ты/тебя/твой forms 0), no Dutch/Chinese explanation residue
  (CJK visible 0), «единственно верного ответа нет» (P8 H),
  «по 31 января включительно» (P5), Russian date/time style
  (31 декабря, 21:00), gloss headwords all occur in page body.
  Furniture verbatim from W52 nl-ru with VOL.9→VOL.10
  (НИДЕРЛАНДСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.10, «Страница N из 8»,
  «Прим. — », «ELKE WEEK IN HET NEDERLANDS РАЗ В НЕДЕЛЮ»,
  tagline; P8 «— PAGINA n —» separators as in W52).
- Dutch core frozen: freeze baseline core 8/8 SVGs
  byte-identical, core integrity re-hashed; freeze diff
  core→edition added CJK 9, all U+3000; added Latin 224
  strings adjudicated in full — run-split fragments of frozen
  Dutch headwords/keys/credits and Russian lines citing Dutch,
  no new Dutch body text; sole Dutch change is P1 Russian
  tagline furniture.
- Excerpt seed verbatim vs published donor nl-en frontmatter
  (three sentences, checked character-for-character);
  exercises=150.
- 150 answers re-verified one by one against stems/articles/
  chart: numbering continuous 1–150 in text and answers,
  levels/pages consistent, arithmetic correct (45, 88, 9,
  30+15), model essay 90 words, no answer depends on a TO-FILL.
  Keys unchanged from core except the expected translation
  re-aim (next item).
- p8 compare --total 150: CLEAN, missing=[] extra=0
  uncertain=[], keydiff=[137, 138] — adjudicated expected, not
  a defect: core keys are Chinese («今年荷兰人不再自己放烟花。» /
  «仙女棒可以，火箭烟花不行。»), edition keys the correct Russian
  («В этом году Нидерланды сами фейерверки не запускают.» /
  «Бенгальские огни можно, а ракеты-фейерверки нельзя.»);
  139/140 Russian stems with Dutch keys byte-identical to core;
  150 note-set equal (✓).
- Mechanical gates re-run by me: occlusion_audit edition 0
  flags, core 0, NEW 0 (selftest OK); boxtitle_check 25 titles
  0 DEFECT/0 OBSERVE/0 marginal; spill_sweep 26 boxes 0 SPILL
  (67 OBSERVE, neighbouring furniture/gloss); style_check rc=0,
  8 pages, P8 min font 10.12 pt, CJK visible 0, badges 144
  Latin-only, no mismatches; pdf_edge_scan 8 pages 0 TOUCH
  0 NEAR. run.py run only in a scratch copy: zero FLOW OVERFLOW
  / HEAD TOO WIDE, TOTAL 150 (A2 46/B1 72/B2 32, pages
  10/18/18/18/18/18/12/38), reproduced SVGs byte-identical
  8/8 to shipped.
- pdftotext print vs web byte-identical (62,307 B each);
  pdfinfo 8 pages both, 1462.5×2025 pt; pdffonts all embedded
  + ToUnicode both PDFs.
- TO-FILL: 8 printed markers, identical strings and order in
  edition and core SVGs (T1 T2 T3 T4 T2 T5 T6 T1), none
  pre-written, values equal to core.
- ABSTRACT: Russian, single line, no ASCII double quotes;
  every fact checked against the issue (sparklers, Erasmusbrug
  and Museumplein shows, oliebollen, carbidschieten, two
  cabaret shows, Top 2000 last hour, Scheveningen dive, NK
  finals in Thialf, darts world final, «Wie is de Mol?», Dry
  January, De Lucerna VOL.10, A2–B2, 150 exercises in
  exercise-frame wording, answers with Russian explanations).
- Dates/weekdays re-checked with date -d (Europe/Amsterdam):
  24 Dec Thu, 27 Dec Sun, 28 Dec Mon, 29 Dec Tue, 30 Dec Wed,
  31 Dec Thu, 1 Jan Fri, 2 Jan Sat, 3 Jan Sun, 4 Jan Mon,
  8 Jan Fri, 10 Jan Sun, 31 Jan Sun, 1 Aug 2026 Sat — all as
  printed.
- 8 cards viewed full-size: no overflow, overlap or footer
  intrusion; photos match Dutch captions/credits (frozen
  gracht, oliebollen baker, cabaret, veldrijden 1987, London
  snow, Binnenhof 1934, cat + alarm clock, fountain pen).
- No internal semantics on the printed surface (TO-FILL markers
  excepted, as designed); the only internal-semantics leak is
  finding 1 in .text.md.

NOT FINAL until finding 1 is fixed and a fresh full independent
round passes with zero findings. No files changed by me except
this report; no git/insert/publish. Scratch/QC:
hidden_files/w53/scratch-reproof-nl-ru/ (qc/).
