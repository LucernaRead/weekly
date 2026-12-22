Verdict: FINAL

# Proofread round 4 — independent (W53 nl-ru, VOL.10)

Fresh full round (sceptical) on the post-round-3-fix edition:
all visible text read page by page (Dutch core + Russian
explanation layer, .text.md in full), all 150 answers
re-verified against stems/articles/chart, 8 cards viewed
full-size, Cyrillic seam geometry re-scanned whole-book by my
own script in both directions plus magnified crops (P8 all
printed notes, P1, P7 golden/letters), mechanical gates
re-run by me. Builder/fixer self-reports not relied on.
Zero findings.

## Round-3 finding fixed

- `.text.md` standalone font-role lines: `grep -E '^(serif|sans)$'`
  = 0 (also `\bserif\b`/`\bsans\b` anywhere = 0). Other internal
  semantics grepped by class in .text.md: colour hex
  `#[0-9a-fA-F]{6}` 0, font names (Newsreader/Noto/Unifraktur) 0,
  colour constants (OLIVE/INK/PAPER/CREAM) 0, FLOW/OVERFLOW 0,
  scratch/proofread/freeze/occlusion/lint 0, True/False/None/
  undefined/`{{` 0, lorem/TODO/XXX/placeholder 0, cover/SOP/KIT 0.
  The only hits are the established export header (slug line and
  the content12/34/56/7/8.py source list), which is verbatim the
  same convention as published siblings (e.g. issues/2026-w53/
  2026-w53-en-de and W52 en-ru .text.md) — adjudicated not a leak.
  Single-word lines in .text.md are all legitimate furniture/
  headings/badges. Printed surface: no internal semantics
  (TO-FILL markers excepted, as designed); pdftotext has no
  serif/sans lines either.

## Verified clean (this round)

- Four SHA recomputed, match dispatch/KIT/FIX2-LOG exactly:
  text 63,898 B
  65475c601cb536a8e0f064331a32a5e29b95b91bd8a6e96f07b93a454d000fde;
  print 1,166,063 B
  e63011a9fb47b21607ad102656fa37ed01c39049c54ca4d70b30b7a610167111;
  web 751,595 B
  a3d402a013439c6ccaba879f273d5f1e2dc76ba4f0aa1bfeb32a1ec72b5c08e3;
  ABSTRACT 1,023 B
  7dc229a5e8a830a11b6965873d961acabc3a38b0065b35eff24f785938fe602e.
- Text vs print consistency: all 8 golden-sentence Russian
  translations and both letters-box Russian lines word-identical
  between .text.md and print (whitespace-normalized; letters
  second line confirmed in SVG text + card, pdftotext -layout
  interleaves columns only). Golden Dutch sentences excerpted
  verbatim from this issue with correct page attribution
  (P1/P1/P2/P3/P4/P5/P6/P5), translations complete incl.
  trektouwtjes/het hele jaar door/vanaf 12 jaar and
  NK Allround & Sprint/Heerenveen/finaledag.
- Cyrillic seams, both directions (my own whole-book scan of
  print PDF char boxes, scratch-reproof2-nl-ru/seam_scan.py,
  seam.txt): 1,329 Cyrillic-touching space pairs, ink gap
  min 0.222 em, median 0.260 em, zero below 0.18 em; only 4
  above 0.45 em — letter-spaced masthead/kicker furniture (3)
  and the deliberate P2 four-words title gap (0.504 em).
  Direction split: Cyrillic→Latin/digit 120 pairs min 0.254 em,
  Latin/digit→Cyrillic 109 pairs min 0.255 em, Cyrillic→Cyrillic
  743 pairs min 0.222 em — no glued or extra-wide seam either
  way. 7,053 no-space Cyrillic-touching pairs, none overlapping
  below −0.02 em (min 0.000). Magnified crops
  (qc/qc-p8-notes-a.png + qc-p8-notes-b.png covering all 150
  printed P8 notes, qc-p8-stems.png, qc-p1-mid.png,
  qc-p7-golden-letters.png) confirm normal spacing throughout,
  incl. notes 10/48/125 «в 21:00», 30 «на SBS6», 31 «до 00:00»,
  49 «в Zonhoven», 51 «в Thialf», 65 «в 20:30», 139 «— Обратите
  внимание», stems 139/140 period before arrow.
- Russian layer read page by page: вы-address throughout
  (ты/тебя/твой forms 0), no Dutch/Chinese explanation residue
  (CJK visible 0 in text and style_check), «единственно верного
  ответа нет» (P8 H), «по 31 января включительно» (P5),
  Russian date/time style (31 декабря, 21:00), gloss headwords
  all occur in their page body (P1–P6 checked by count),
  carbidschieten activity gloss «стрельба карбидом» consistent
  (P2 gloss, four-words box, notes 13/21/92, answer 26),
  note 149 first person, note 100 adverb label,
  titelverdediger «действующий чемпион». Furniture verbatim
  from W52 nl-ru with VOL.10 (НИДЕРЛАНДСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.10,
  «Страница N из 8», «Прим. — », top strip, tagline;
  P8 «— PAGINA n —» separators as in W52).
- Dutch core frozen: freeze baseline core 8/8 SVGs
  byte-identical, core integrity re-hashed; freeze diff
  core→edition added CJK 9, all U+3000 separators; added Latin
  224 strings (run-split fragments of frozen Dutch
  headwords/keys/credits and Russian lines citing Dutch, same
  count as round 3), no new Dutch body text; sole Dutch change
  is P1 Russian tagline furniture.
- Excerpt seed verbatim vs published donor nl-en frontmatter
  (three sentences, character-for-character, present in both
  donor md and this .text.md); exercises=150 in donor
  frontmatter and registry.
- 150 answers re-verified one by one against stems/articles/
  chart: stems numbered 1–150 continuous, answers 1–150
  continuous in .text.md registry section and printed P8,
  levels/pages consistent, arithmetic correct (45: 98−10=88,
  46: 9 songs, 87: 30+15=45), perfectum/past/modal/inversion
  keys correct, matching 25–28 and 141–144 correct, model
  essay 90 words, no answer depends on a TO-FILL. Note 138
  «Предложение со с. 2» is accurate (the sentence also stands
  on P2 «Twee: sterretjes mogen, pijlen niet.»; golden cites
  P1) — not a defect.
- p8 compare --total 150: CLEAN, missing=[] extra=0
  uncertain=[], keydiff=[137, 138] — adjudicated expected:
  core keys Chinese, edition keys correct Russian
  («В этом году Нидерланды сами фейерверки не запускают.» /
  «Бенгальские огни можно, а ракеты-фейерверки нельзя.»);
  139/140 Russian stems, Dutch keys frozen; 150 note-set equal.
- Mechanical gates re-run by me: occlusion_audit edition 0
  flags, core 0, NEW 0 (selftest OK); boxtitle_check 25 titles
  0 DEFECT/0 OBSERVE/0 marginal; spill_sweep 26 boxes 0 SPILL
  (67 OBSERVE, neighbouring furniture/gloss); style_check rc=0,
  8 pages, P8 min font 10.12 pt, CJK visible 0, badges 144
  Latin-only, no mismatches; pdf_edge_scan 8 pages 0 TOUCH
  0 NEAR. run.py run only in a scratch copy: zero FLOW OVERFLOW
  / HEAD TOO WIDE, TOTAL 150 (A2 46/B1 72/B2 32, pages
  10/18/18/18/18/18/12/38, model 90 words), reproduced SVGs
  byte-identical 8/8 to shipped.
- pdftotext print vs web byte-identical (62,307 B plain;
  123,794 B with -layout, also identical); pdfinfo 8 pages
  both, 1462.5×2025 pt; pdffonts all embedded + ToUnicode
  both PDFs.
- TO-FILL: 8 printed markers, identical strings and order in
  edition and core SVGs (T1 T2 T3 T4 T2 T5 T6 T1), none
  pre-written, matching KIT list.
- ABSTRACT: Russian, single line, no ASCII double quotes,
  591 chars; every item checked against the issue (sparklers,
  Erasmusbrug/Museumplein shows, oliebollen, carbidschieten,
  two cabaret shows, Top 2000 last hour, Scheveningen dive,
  NK finals in Thialf, darts world final, «Wie is de Mol?»,
  Dry January, De Lucerna VOL.10, Russian-reader framing,
  A2–B2, 150 exercises in exercise-frame wording, answers
  with Russian explanations).
- Dates/weekdays re-checked with date -d (Europe/Amsterdam):
  24 Dec Thu, 27 Dec Sun, 28 Dec Mon, 29 Dec Tue, 30 Dec Wed,
  31 Dec Thu, 1 Jan Fri, 2 Jan Sat, 3 Jan Sun, 4 Jan Mon,
  8 Jan Fri, 10 Jan Sun, 31 Jan Sun, 1 Aug 2026 Sat — all as
  printed. Facts consistent with trend-nl.md (fireworks ban
  F1-only from 12, €816,194 Rotterdam show, Top 2000 23rd in
  28, Jolene 98→10, lottery 30/15 mln + 200 MINI + 25
  millionaires, NOS Jaaroverzicht hedged as media reports).
- 8 cards viewed full-size: no overflow, overlap or footer
  intrusion; photos match Dutch captions/credits (frozen
  gracht, oliebollen baker, cabaret, veldrijden 1987, London
  snow, Binnenhof 1934, cat + alarm clock, fountain pen),
  all CC0/public-domain credits printed.

FINAL: one full independent round, zero findings. No files
changed by me except this report; no git/insert/publish.
Scratch/QC: hidden_files/w53/scratch-reproof2-nl-ru/ (qc/).
