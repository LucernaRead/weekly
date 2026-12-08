# Proofread — round 1 — 2026-w51-en-ko

Edition: English target × Korean reader, VOL.8, week 14–20 December 2026.
Scope: full visual read of all 8 rendered cards (build 4 / render 4,
`cards/p1-front.png` … `p8-test.png`, 1950×2700), plus the text-level
target-identity check and the D2 junction measurement on the final render.

## Read

- **P1 (front).** Masthead, kicker `영어 주간지　VOL.8　CITY　SPOTY　THE JUNGLE`
  (well spaced, inside the page), learners' line `영어 본문　한국어 해설 — 한국 독자를
  위한 판`, lead `City Guilty on 114 Charges`, TO-FILL T1 (jungle) and T2 (SPOTY)
  boxes present with tags, gloss `참고: a verdict = 법원의 결정; guilty = 법원이 유죄라고
  판결한 것.`, word of the week `판결. A verdict ends the argument — or starts the
  appeal.`, searches rail, IN BRIEF, LIGHTNING QUIZ. Footer left
  `The Lucerna　영어 주간지 VOL.8　본문은 영어　해설은 한국어`, right `제 1 면 / 총 8 면`.
  No overflow, no overlap.
- **P2 (life).** Gloss `해설 — to break up = 방학하다; …`, THE CALENDAR box,
  SAY IT strip, exercises A–D with Korean instructions (문장 완성 / 다시 쓰기 /
  객관식 / 단어 연결하기). Weather content is the core's own article text
  (Met Office, "several degrees above average") — no temperatures invented.
  Footer `제 2 면 / 총 8 면`.
- **P3 (culture).** Article reads `open two days apart` (core wording, restored
  in build 4 — see Fixes). TO-FILL T3 present. COMING SOON box, FIVE SENTENCES
  with `참고: 다섯 문장 — 누구, 어디서, 무슨 일이, 반전, 결말.` Footer
  `제 3 면 / 총 8 면`.
- **P4 (sport).** Article reads `Josh Tongue comes in for Gus Atkinson. Mark Wood
  is out of the rest of the series with a knee injury.` (core wording, restored
  in build 4 — see Fixes). TO-FILL T4 and T5 present. `해설 — the urn = 애시스
  경기의 작은 우승컵; …`, `참고: 짧은 문장이 살아 있는 영어입니다 — …`. Footer
  `제 4 면 / 총 8 면`.
- **P5 (youth).** THE BAN IN NUMBERS box, ex. 71 `Meta removed 1,536,000 __.`
  (key `accounts`, unchanged). `해설 — a ban = 무언가를 막는 규칙; …`,
  `참고: treble 20 = 60점; treble 20 세 번 = 180점, 완벽한 차례.` Footer
  `제 5 면 / 총 8 면`.
- **P6 (deep read).** TO-FILL T6 present. READ THE CHART box, `해설 — a breach =
  컴퓨터 시스템 침입; …`, `참고: 이름은 숫자입니다 — 누군가 훔치기 전까지는.`,
  `참고: 금리는 가격입니다 — 돈을 빌리는 가격.` Footer `제 6 면 / 총 8 면`.
- **P7 (language).** WORDS/GRAMMAR/GOLDEN SENTENCES/ERROR CLINIC (`고치세요`)
  all in Korean furniture. READERS' CORNER carries the VOL.7→VOL.8 promise
  paragraph in Korean; AN EXAMPLE LETTER carries the editor's example letter
  verbatim in English plus the Korean disclosure that it is written by the
  editor to show the shape and is not a reader's letter. THE DRILLS bridge
  `빈칸에 넣으세요: verdict / Christmas / films / …` wraps to the top of
  column 3 (`Adelaide / phone / mortgage / would / were.`) — full list present
  on the page, same column-flow behaviour as the core. Footer `제 7 면 / 총 8 면`.
- **P8 (test).** Battery A–H complete, MODEL text 99 words, ANSWERS with all
  8 page separators `— 제 N 면 —`, keys flow ends y=2552/2560 (inside the guide).
  Q150 key reads `주관식 문제 — 글쓰기 상자를 보세요. 모범 글은 상자 안에 있습니다
  (내용 점수로 채점)`. Footer `제 8 면 / 총 8 면`.

## Checks done in this round

- Target-content identity (text level, `.text.md` vs core): after the two
  fixes below, the only English→English differences are the two legitimate
  header lines (title form, reader language `Korean (ko)`). All article
  text, exercise stems, keys and model text are byte-identical to the core.
- Ex. 71 key: `accounts` — unchanged vs core.
- TO-FILL: 6, T1–T6, each boxed once, verbatim from the core.
- No internal labels, language codes, week numbers, "cover", or
  language·country kickers on any reader-facing page. Excerpt in English,
  shared across natives. Title contains no masthead name.
- D2 junctions (Korean/Latin): 34 measured on the final render, 0 at ≤1 px
  (min 7 px); the previously 0 px junction `(were/was + 과거분사` re-checked
  visually at 8× — clear space. No-space abutments (e.g. `will이`) are
  legitimate and render glued as designed.
- Gates on the final render: freeze baseline 8/8 (build 1); p8 extract
  82/150 noted, compare EXTRA_ONLY, missing=[], keydiff=[150];
  occlusion audit 0 flags (selftest OK); registry 150, by page
  10/17/18/18/18/18/12/39, A2 58 / B1 68 / B2 24; three-way (a) 149/150
  (only Q150 translated label), (b) 150/150 modulo two pdftotext ordering
  artefacts explained in the KIT, (c) 150/150 key-in-article, 0 missing;
  pdftotext print vs web byte-identical (47,672 bytes).

## Fixes made during this round

1. **Target-content restoration (2 article paragraphs).** The build had
   inherited two edits to target content (also present in the en-zh-cn
   fan-out): P3 `open three days apart` and P4 `Josh Tongue comes in, and
   Mark Wood is out with a knee injury.` Both reverted to the FINAL core
   wording in `content34.py` (`fix_target_content.py`), then rebuild (build 4)
   + re-render (render 4) + full re-gate. Text-level check now clean.
2. **D2/D2b render-path fixes** (earlier in this build, in the edition's
   `svglib.py` copy only): D2 trailing-space advance fix ported from core-ko,
   then D2b per-glyph rounded advance sum (CairoSVG rounds glyph advances to
   whole pixels; PIL measures fractional). Verified by measurement: 34/34
   junctions ≥7 px on the final render.

**Verdict: FINAL — 0 issues.**
