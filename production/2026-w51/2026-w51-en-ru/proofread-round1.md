# Proofread — round 1 (self, on the rendered product)

Edition: 2026-w51-en-ru (English target, Russian explanations), VOL.8, week Dec 14–20, 2026.
Method: all 8 rendered cards (`cards/*.png`, 1950×2700, final render 18:01–18:02 UTC
2026-12-07) opened and read in full, plus the gate measurements below.
Source: FINAL core `core-en` (independent round 3, 0 issues). Target-language content
(articles, exercises, keys, model text) byte-identical to the core — registry keydiff
`[]`, noted set 74 = core 74, no flips.

## Card-by-card

- **P1 (front):** Top strip `WEEKLY IN ENGLISH　Настоящая жизнь — на английском` clear of the
  date block; masthead; kicker `АНГЛИЙСКИЙ ЕЖЕНЕДЕЛЬНИК · VOL.8 · CITY · SPOTY · THE JUNGLE`
  fits; sub-kicker with visible word spaces. Lead `GUILTY ON 114 CHARGES!`, 3-column
  article, TO-FILL T1 (jungle) + T2 (SPOTY) verbatim, gloss
  `Прим.: a verdict = решение суда; guilty = суд говорит, что ты виновен.`
  SEARCHES box fits after the caption fix (`Относительный интерес, не цифры.`),
  IN THIS ISSUE list correct (p.2–p.8), WORD OF THE WEEK `verdict`, Wembley photo +
  Russian caption + PD credit, THREE FINALS / IN BRIEF, LIGHTNING QUIZ 7–10 with the
  Russian instruction line. Footer + `Страница 1 из 8` clean.
- **P2 (life):** `Schools Break Up on Friday – and Christmas Begins`, gloss box
  (`to break up / a market / the solstice`), Mill-Street image + Russian caption,
  THE CALENDAR, WHAT IS ON THIS WEEK?, DID YOU KNOW?, AND YOU? (Russian text, spaces
  verified by pixel measurement: 4 px ink gaps), SAY IT phrases, exercises 11–27.
  No invented weather: P2 carries no temperatures (core has none here). Footer clean.
- **P3 (culture):** `Two Films, One Final`, COMING SOON, STRICTLY FINAL TO-FILL T3 verbatim,
  gloss (`a blockbuster / a preview / a race`), Rialto image + caption, THE CINEMA,
  FIVE SENTENCES + bridge `Прим.: пять предложений – кто, где, что случилось, сюрприз, конец.`
  Exercises 28–45. Footer clean.
- **P4 (sport):** `England Must Win in Adelaide`, MATCHWEEK 16 TO-FILL T5 + THE THIRD TEST
  TO-FILL T4 verbatim, WHY ADELAIDE?, gloss (`the urn / a draw / aggregate`), Ashes urn
  image + caption, MATCHWEEK 16 table, ONE SCREEN TWO SCREENS + bridge. Exercises 46–63.
  Footer clean.
- **P5 (youth):** `A Year Without Social Media – and the Biggest Game Ever`, THE BAN IN
  NUMBERS, gloss (`a ban / an account / to comply`), Alexandra Palace image + caption,
  SPEAK UP AT ALLY PALLY, THE TREBLE + bridge, AFTER THE DARTS. Ex. 71
  `Meta removed 1,536,000 __.` present; key `accounts` unchanged. Exercises 64–81.
  Footer clean.
- **P6 (deep):** `Fourteen Million Names`, THE BANK TO-FILL T6 verbatim (no invented
  figures), gloss (`a breach / a database / the dark web`), READ THE CHART, WHAT TO DO
  AFTER A BREACH, THREE DECEMBER NUMBERS, A NAME IS A NUMBER + bridge, WHAT IS THE BANK
  RATE? + bridge. Exercises 82–99. Footer clean.
- **P7 (language):** WORDS verdict / breach, GRAMMAR passive / have done / two tenses /
  if + would, each with its `Прим. – …` gloss box; GOLDEN SENTENCES; THE DRILLS;
  THE TOOLBOX; Johnson portrait + caption; READERS' CORNER (editor's disclosure, no
  reader letter invented); AN EXAMPLE LETTER (`Dear Lucerna, I read the Woolworths
  story…` + editor disclosure); NEXT WEEK VOL.9. Exercises 100–111. Footer clean.
- **P8 (answers):** CLOZE 112–119 + `Варианты:`, MULTIPLE CHOICE 120, READING (Tom),
  SENTENCES 133–136, PARAPHRASE 137–138, WORDS 141–144, DIALOGUE 145–149, WRITING [B1]
  (80–100 words), MODEL (99 words), Library of Congress image + caption, ANSWERS with
  `Все ответы с короткими примечаниями (страницы 1–8)` and `— Страница N —` separators.
  Keys end at last baseline 2558.8, inside the 2560 guide, clear of the footer rule.
  Footer `Страница 8 из 8` clean.

## Spacing check (glyph gaps measured on the cards)

155 Latin/Cyrillic junctions measured by ink-column scan on the PNG cards
(`measure_card_gaps.py`). 144 clean (4–56 px). 11 at 0–1 px, all in the P8 keys
notes, all one pattern: `(word → translation)` (9×, gap 0) and `(word = Russian)`
(2×, gap 1). The 3.7-unit space advance is present in the source, in the SVG layout
(run ends with a space; next run starts after its advance) and in the build — the
0–1 px ink gap is glyph bearings consuming the advance (Newsreader `y` tail overhang,
Noto Sans CJK `→` negative left bearing, `=`/`ф` small bearings). Decisive check:
the FINAL core (round 3, 0 issues) renders the identical `(word →` junctions with the
identical 0 px ink gaps at the same positions (9/9 matching). This is the accepted
rendering of a 3.7-unit space at 15 pt, not a missing space. No W50-style defect
(advance absent) anywhere: all U+3000 separators, footers, top strip, sub-kicker and
gloss junctions measure real spaces. No render-path change, no source-note change.

## Gates (all green)

- Freeze baseline: 8/8 SVGs byte-identical to the build-2 freeze (p1 `4a55f53b…`
  after the SEARCHES caption fix; p2–p8 unchanged from build 1).
- P8 extract: 150/150 keys; p8 compare vs core CLEAN, missing=[], extra=0, keydiff=[].
- Three-way check: (a) registry keys vs core 150/150; (b) printed keys 150/150 by direct
  verbatim prefix check (the script's own parser reports 141/150 — same known parser
  limitation as en-de: 9 page-group boundary keys glue to the `— Страница n —`
  separators); (c) key-in-article 150/150, missing=[].
- Geometric occlusion audit: 0 flags (after the P1 SEARCHES caption fix).
- boxtitle_check: 0 DEFECT (22 titles, 355 body lines).
- Spill sweep (final SVGs): 0 SPILL, 201 OBSERVE.
- Font minima (print PDF): whole-doc minimum 11.25 pt (P8 answers), above the 9.75 pt floor.
- Print vs web PDF text: byte-identical (51,029 B).
- TO-FILL: 6/6 (T1–T6, one each), all carried verbatim from the core.
- Ex. 71 key `accounts` unchanged; Q150 key in English with Russian note
  `Оценка по содержанию`; model text 99 words, byte-identical to the core.
- Reader-facing pages: no internal labels, codes, week numbers, "cover", or
  language·country kickers. Excerpt in English, shared across natives; title carries
  no masthead name.

## Fixes made during this round

1. P1 SEARCHES caption overflowed the page edge (occlusion EDGE ×2, boxtitle +15.5 px):
   caption shortened to the W50 form `Относительный интерес, не цифры.` Rebuilt (build 2),
   re-rendered, occlusion + boxtitle re-run: 0 flags / 0 defects.

**Verdict: FINAL — 0 issues.**
