FINAL — 2026-w52-ru-en independent proofread round 2: one complete round, zero issues.

# Proofread round 2 (independent) — 2026-w52-ru-en

Edition: Russian target × English reader, VOL.9, week 21–27 December 2026.
Core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-ru/`
(FINAL round 4). Read in full before proofreading:
`/home/hatch/workspace/weekly-direct/SOP.md`, the W52 proofreader brief,
this edition's WEEKLY-KIT.md, proofread-round1.md (builder self-check),
SYNC-LOG.md, trend-ru.md and the ru section of w51-promises.md.
No file was modified except this report; no insert/commit/push.

## Scope actually covered (full round, no sampling)

- All 8 rendered cards viewed at full size (p1–p8 PNGs): no overflow,
  overlap, clipped box title, footer collision or image/caption mismatch.
  P1 St Basil's snow photo, P2 Bolotnaya rink pavilion, P7/P8 Bilibin
  Morozko illustration all match their English captions and credits.
- `2026-w52-ru-en.text.md` read in full (910 lines), including every
  English gloss, bridge, byline, caption, word list, exercise instruction
  and all 150 answer notes.
- All 150 answers re-checked one by one against stem, article, chart and
  calendar (incl. 610 − 357 = 253; 21–25 Dec = 5 working days,
  26–27 Dec = 2 days off; match sets 25–28, 39–42, 57–60, 75–78,
  141–144). Numbering continuous 1–150 in exercises and in the P8
  answer list; contents page numbers, levels and cross-references agree.
- Source diff core vs edition read line by line for content12/34/56/7/8,
  bslib4 and render (svglib.py, run.py, ru_textmd.py, check_core.py and
  assets identical): every changed line is explanation-layer only.
  No Russian article, headline, stem, key, side-box body or TO-FILL line
  was altered; the only key-side change is the #150 writing label form,
  as in the core compare below.

## Findings

None. In particular, the points singled out for this edition:

- Russian core layer frozen. freeze.py diff core-vs-edition: added CJK
  is 50 characters, all U+3000 separators; the 455 added Latin strings
  are the English explanation layer (verified against the source diff
  above — bylines, `Note — ` glosses, bridges, captions/credits,
  bilingual band/box titles, exercise type names and instructions,
  registry notes, P7 clinic/etymology/disclosure/golden-sentence
  glosses, P8 furniture, footer `Page N of 8`). Removed strings are the
  Russian explanation layer and re-wrapped core lines.
- Explanation layer fully English, no Russian explanation residue:
  no `Пояснение`, `2026-w52`, `W52` or `TODO` in extracted print text.
  Russian that remains is core text (articles, stems, options, match
  lefts/rights, side boxes, golden quotes, model text) or Russian
  headwords being glossed, each with its English definition.
- English notes do not mistranslate the Russian examples and do not
  contradict the corrections: P7 error clinic (genitive «25 декабря»,
  «на ёлку» where-to vs «на ёлке» where, «с Новым годом», plural
  «каникулы начнутся»), etymology (ниша → нишевый), reader-letter
  disclosure (no real letters, editorial examples, promise to VOL.10)
  and the 8 golden-sentence companion glosses all match the core
  glosses in meaning, including order and deadline semantics
  (e.g. decorating finishes 22 December vs the tree standing until
  20 January; holidays 31 December–10 January, back 11 January;
  Year of the Goat from 6 February 2027; train stops in date order
  21/22/24/26 December, Vologda 30 December).
- TO-FILL: 19 markers, byte-identical to core (extracted and compared
  as a list), none filled, none added; 19 also in extracted print text.
- P8 note set equal to core: p8.py extract 150 of 150; p8.py compare
  CLEAN, missing=[] extra_count=0 uncertain=[] keydiff=[].
- Cyrillic↔Latin junctions: 0 direct junctions in SVG text nodes;
  bilingual titles use the U+3000 separator and render with a visible
  gap on all 8 cards; no stuck or overlapping script boundary seen.
- Dates/weekdays re-verified with `date -d`, Europe/Moscow:
  21 Dec 2026 Monday, 22 Tuesday, 23 Wednesday, 24 Thursday,
  25 Friday, 26 Saturday, 27 Sunday, 28 Monday, 30 Wednesday,
  31 Thursday; 1 Jan 2027 Friday, 7 Jan Thursday, 10 Jan Sunday,
  11 Jan Monday, 14 Jan Thursday, 20 Jan Wednesday, 6 Feb Saturday.
  All printed weekday/date pairings agree, incl. answer 113
  `Monday 21 December`.
- Mechanical gates re-run by me: occlusion_audit.py svg — selftest OK,
  0 flags; boxtitle_check.py — 80 titles, 804 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal; spill_sweep.py — 39 boxes, 0 SPILL,
  174 OBSERVE (all adjacent headings/body, visually confirmed not
  spills); check_core.py — golden 8 (8th on P7 only, as core), BAD 0,
  gloss fails 0, orphan line-starts [], same-baseline collisions 0.
- PDFs: print and web both 8 pages, 1462.5 × 2025 pts; pdftotext
  plain byte-identical (63,641 B each) and `-layout` byte-identical
  (126,558 B each); web fonts embedded (Newsreader, Noto Serif/Sans
  for Cyrillic, UnifrakturMaguntia, CJK SC subsets only for U+3000).
- ABSTRACT.txt: English, one line (485 B incl. trailing newline),
  no ASCII double quote; names VOL.9, the issue's real topics,
  A2–B2 and 150 exercises.
- W51 ru promises: 25 December Kremlin tree covered, New Year /
  «Чебурашка 3» / «Песня года» previewed for VOL.10, holidays covered,
  reader-letter solicitations (skates; games and «Алиса») kept with
  the no-real-letters disclosure carried to VOL.10.

## Four SHA re-verified (all match dispatch and KIT)

Core: text `f8295e3261b1a7f9b5f3df1f1a9f317e4e00e6bd14e494b7bdcfdde1cc9e09f5`
74,591 B; print `4c965ecf258129daf4c1e80f4e26e9a53850d41f7a68c14021f1739b4a187ae2`
596,250 B; web `15ea7954970013a9504dcbd29ef151a4161aaeee9d3731d6084c3e4f2c666fba`
569,015 B; ABSTRACT `72a2bceb9ea8fed7e6fcf9909c3b4181a0bed7a4486941742bee148903c000dc`
700 B.

Edition: text `1895cd6554e05e791652bfa16e1e6af8d6d598bb044156d6b7035100b50ded0f`
69,640 B; print `af2190a3b4932abb7e21e1d8d8da69ddd3b8b76e15b2b31cd31683a1a8e6a297`
869,462 B; web `e0929e6ec102f0c9589e6d768eba89f7cdfd0ec041d0fa020fcedb3180b5c9c7`
600,665 B; ABSTRACT `9266c585f3c460f45e8e4272fa350c189559e3d0e76d88e95aa59fac38129c2b`
485 B.

## Verdict

FINAL. One complete independent round (8 cards + full text.md +
150 answers + all gates above) found zero issues.
