# Proofread round 2 — independent (W53 nl-ru, VOL.10)

Verdict: NOT FINAL

Independent full round on the rendered edition (8 cards viewed
full-size, P1 numbers/gloss, P5 ZO DOE JE MEE, P7 letters box +
golden sentences, P8 stems 137–140 and all answer notes
magnified; Cyrillic seam geometry scan over all 8 SVGs against
the cards). Builder self-proofread (round 1) not relied on.

## Findings (must fix, then a fresh full round)

### A. Cyrillic/Latin/digit seams glued (space advance eaten)
Ink-gap measured on cards; normal blank at these sizes is
~7 px (20 pt P1) / ~5 px (13.5 pt P8). Found:
1. P1 DE WEEK IN CIJFERS: «(F1с 12 лет)» — gap 3 px; reads
   "F1c". Should be «(F1 с 12 лет)».
2. P8 answer notes 10, 48, 125: «3 января в21:00» — gap 0.
3. P8 note 30: «в 12-й раз, наSBS6» — gap 2 px.
4. P8 note 31: «с 23:00 до00:00» — gap 0.
5. P8 note 32: «в часе с 22:00 до23:00» — gap 0.
6. P8 note 49: «вZonhoven (Бельгия)» — gap ~2 px.
7. P8 note 51: «там же, вThialf» — gap 0.
8. P8 note 65: «2 января, в20:30» — gap 0.
9. P8 note 139: «Scheveningen. —Обратите внимание» — gap 0
   after the dash.
10. P8 stems 139/140: «в Схевенингене→ ___» and
    «разрешение-исключение→» — arrow glued to the last word
    and the stem-final period swallowed (137/138 Dutch stems
    correctly print «af. →» / «niet. →»).
Fix in the seam/advance handling (trailing-space run measured
trimmed), not by hand-spacing single strings; re-scan whole
book. Related minor: extra-wide seams (blank 9–12 px at
13.5 pt) in P8 notes 3/121 («категории  F1»), 38, 44, 93, 95,
99, 136 — same mechanism, opposite sign.

### B. P7 golden-sentence Russian incomplete / text≠print
11. «Alleen F1 mag nog: sterretjes, knalerwten, trektouwtjes
    en kleine fonteintjes, het hele jaar door en vanaf
    12 jaar.» is rendered «Только F1: бенгальские огни,
    хлопушки и фонтанчики.» — trektouwtjes, "het hele jaar
    door" and "vanaf 12 jaar" dropped. Restore a complete
    translation (shorten elsewhere if space is tight).
12. «Maandag 28 december is de finaledag van het NK
    Allround & Sprint in Thialf in Heerenveen.» rendered
    «Понедельник, 28 декабря, — финалы NK в Thialf.» —
    Allround & Sprint / Heerenveen / finaledag dropped.
13. Print and .text.md diverge on P7: letters-box Russian
    (print «Настоящих писем нет: печатаем пример; обещание —
    на VOL.11.» / «Присылайте тексты — VOL.11!» vs text.md
    longer, different wording) and golden translations
    (text.md fuller). One source of truth; re-export text.md
    from the final print strings (or vice versa).

### C. Russian explanation defects
14. P8 note 149: «Едят олиболлены и смотрят шоу» for answer
    B «Ik eet oliebollen en kijk naar de show» — person
    mismatch. Should be «Ем олиболлены и смотрю шоу» (or
    impersonal «Олиболлены и шоу»).
15. P8 note 100: «Подл. + глагол + имен. часть» for «Oudjaar
    voelt dit jaar anders» — anders is an adverb, not a
    nominal part. Relabel (e.g. «+ наречие»).
16. P2 gloss «carbidschieten карбид» (and P2 four-words box
    «Карбид: традиция…», notes 13/21/92 «Карбид…») glosses
    the activity as the substance; answer 26 correctly has
    «стрельба карбидом». Align gloss to «стрельба карбидом».
17. P4 gloss «de titelverdediger — чемпион» drops
    "defending"; use «действующий чемпион».
18. Minor style (fix with the above): P8 note 33 «Weijers
    записывался в роттердамском Oude Luxor» → «запись — в
    роттердамском Oude Luxor»; P7 «Начать с малого лучше,
    чем обещать большое» → «Начинать с малого лучше, чем
    давать большие обещания»; P4 bridge «финалы по конькам»
    → «финалы по конькобежному спорту».

## Verified clean (this round)
- Four SHA recomputed, all match builder/KIT: text 63,911 B
  d4e3511c…510be; print 1,162,620 B 0b57772e…b4e9; web
  748,108 B 644e3541…d31d; ABSTRACT 1,023 B 7dc229a5…602e.
- Mechanical gates re-run by me: occlusion_audit edition 0
  flags, core 0, NEW 0 (selftest OK); boxtitle_check 25
  titles 0 DEFECT/0 OBSERVE/0 marginal; spill_sweep 26 boxes
  0 SPILL (67 OBSERVE, all neighbouring furniture/gloss);
  style_check 8 pp, P8 min font 10.12 pt, CJK visible 0,
  badges 144 Latin-only, no mismatches (fills outside
  palette are the frozen chart/photo colours); pdf_edge_scan
  8 pp 0 TOUCH 0 NEAR; p8 compare --total 150 CLEAN,
  missing=[] extra=0 uncertain=[], keydiff=[137,138];
  freeze diff added CJK 9 (all U+3000), added Latin 140 —
  spot-adjudicated: run-split fragments of frozen Dutch
  headwords/keys, Russian lines containing Dutch citations,
  furniture; no new Dutch body text. Dutch core otherwise
  frozen; sole Dutch change is P1 Russian tagline furniture.
- pdftotext print vs web byte-identical (61,928 B); pdfinfo
  8 pages both, 1462.5×2025 pt; pdffonts all embedded +
  ToUnicode.
- 150 answers re-verified against stems/text/chart:
  numbering continuous, levels/pages consistent; 137/138
  nl→ru keys correct («В этом году Нидерланды сами
  фейерверки не запускают» / «Бенгальские огни можно, а
  ракеты-фейерверки нельзя»); 139/140 Russian stems, Dutch
  keys frozen and correct; 150 open writing, note-set equal
  to core, model 90 words; arithmetic (45, 88, 9, 30+15)
  correct. No answer depends on a TO-FILL.
- TO-FILL: 8 printed markers, same order as core
  (T1 T2 T3 T4 T2 T5 T6 T1), none pre-written.
- Russian layer read page by page: вы-address throughout
  (ты-forms 0), no Chinese explanation residue (CJK visible
  0), Russian date/time style (31 декабря, 21:00),
  «единственно верного ответа нет» (P8 H), «по 31 января
  включительно» (P5, matches core "tot 31 januari").
  Furniture verbatim from W52 nl-ru with VOL.9→VOL.10
  (НИДЕРЛАНДСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.10, «Страница N из 8»,
  «Прим. — », «ELKE WEEK IN HET NEDERLANDS РАЗ В НЕДЕЛЮ»,
  tagline). Gloss headwords occur in page body.
- Dates/weekdays re-checked with date -d (Europe/Amsterdam):
  24 Dec Thu, 28 Dec Mon, 30 Dec Wed, 31 Dec Thu, 1 Jan Fri,
  2 Jan Sat, 3 Jan Sun, 4 Jan Mon, 8 Jan Fri, 31 Jan Sun —
  all as printed.
- ABSTRACT: Russian, single line, no ASCII double quotes,
  exercise-frame wording («150 упражнений, где темы недели
  служат материалом»), De Lucerna VOL.10, A2–B2, 150.
  Excerpt seed in KIT verbatim vs published donor nl-en
  frontmatter; exercises=150. No internal semantics on the
  printed surface (TO-FILL markers excepted, as designed).
- 8 cards: no overflow/overlap/footer intrusion; photos and
  Dutch captions/credits match (gracht, oliebollen baker,
  cabaret, veldrijden 1987, London snow, Binnenhof 1934,
  cat + alarm clock, fountain pen).

NOT FINAL until A–C are fixed and a fresh full independent
round passes with zero findings. No files changed by me
except this report; no git/insert; index.json untouched.
Scratch/QC: hidden_files/w53/scratch-proof-nl-ru/ (qc/).
