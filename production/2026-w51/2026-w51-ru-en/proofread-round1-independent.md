# Independent proofread round 1 — 2026-w51-ru-en

Proofreader: independent (round 1), 2026-12-07. Method: fresh check from
scratch — rebuilt the edition in a scratch copy (`hidden_files/w51/
scratch-proof-ru-en-dec07/build/`), re-ran every gate myself with
`tools/venv/bin/python`, read the full 878-line `2026-w51-ru-en.text.md`
end to end, compared the target layer against core-ru element by element,
and visually inspected all 8 rendered cards (byte-identical to the shipped
`cards/`, verified by sha256). The builder's self-proofread (`proofread-
round1.md`, FIX-LOG F1) was used only as a pointer, never as evidence.

Reference: W50 ru-en (`production/2026-w50/2026-w50-ru-en/`) for pair
precedent; core-ru (`production/2026-w51/core-ru/`, palladium-fixed build).

## 1. Target layer vs core-ru (Russian text)

- `run.py` in scratch copy: rc=0, zero FLOW OVERFLOW / HEAD TOO WIDE,
  TOTAL 150 (A2 41 / B1 84 / B2 25), by page 10/18/18/18/18/18/12/38 —
  identical counts to the core registry.
- Rebuilt SVGs: 8/8 sha256-identical to the shipped edition SVGs
  (`e6e0d93d…`, `10c37b8f…`, `8e607c32…`, `c58fdeb2…`, `f450774f…`,
  `7a8b8658…`, `0694eb83…`, `d096c0cc…`); re-rendered cards 8/8
  byte-identical to shipped `cards/`; re-rendered print PDF sha256
  `8540d85268bbdd2631ab68b36089120d68eec8331a2b488e27d5334a132ecdde`
  matches WEEKLY-KIT.md; web PDF `81153a89…` and text.md `d00cf02e…`
  also match the KIT.
- `freeze.py baseline` (edition self-reproduction): 8/8 byte-identical.
- `freeze.py diff` vs core, adjudicated with my own run of the
  adjudication (map.json, builder's adjudicate script repointed at my
  fresh diff): bad_removed=0, bad_added=0. Added Latin strings 383
  (KIT says 382 — the +1 is the `Nature Communications.` fragment of
  the known palladium sentence, see §Palladium; added Cyrillic strings
  are only the palladium fragment `Работа` and the whitelisted Morozko
  caption fragments). Removed Cyrillic strings: none longer than 120
  chars, i.e. no article text removed.
- Independent cross-check on the text exports: Cyrillic lines in
  `2026-w51-ru-en.text.md` vs `2026-w51-ru-core.text.md` — the only
  article-length line differing is the palladium paragraph (known
  error); every other differing line is explanation layer (headings,
  type names, notes, answer-key glosses).
- Registry vs core registry (my own dump, `registry.json`): keys
  identical except #150 (translated label, legitimate — see §2);
  ex. 71 key `трилогия` unchanged; type-name mapping exact for all
  150 (Дополните→Sentence completion 54, Выберите→Multiple choice 55,
  Сопоставьте→Matching 20, Составьте→Sentence building 12,
  Перепишите→Rewrite 4, Перефразируйте→Paraphrase 4,
  Сочинение→writing 1 — lowercase `writing` matches the W50 ru-en
  precedent, `2026-w50-ru-en.text.md:699`).
- P5 title `«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО` is 24pt bold in both
  core and edition (SVG `p5-molodezh.svg`, y=738.5, fs=24.0,
  font-weight 700, Noto Sans) — same size as core. See §4 for its
  +40.3px overflow (inherited, observe only).
- PDFs: print and web both 8 pages.

## 2. Explanation layer (English)

Full fresh read of `2026-w51-ru-en.text.md` (878 lines) plus the
registry dump of all 150 notes:

- **No untranslated quantity notes.** ex. 15 note is `11 days`
  (`content12.py` e.ex line; the article's `11 дней` on the P2 feature
  is untouched target text). All 150 notes scanned: every note is
  either fully English, a `Russian headword = English gloss`, a
  `Russian verb → form` pair, or a match-set `«Russian» letter` note —
  the established forms. No Cyrillic-only note remains.
- Notes are correct and idiomatic British English throughout, e.g.
  `34 venues`, `16 medals`, `44.66 seconds`, `9,000 square metres`,
  `50,000 roubles`, `2.46 billion`, `in a thousand tonnes of water`,
  `Washington v Calgary 10:3`, `skates for hire`, `to the Bolshoi
  Theatre`, `to the VDNKh rink`, `the dative case`, `the perfective
  aspect`, `«а» marks a contrast`, `have a nice day`.
- Exercise framework: type names, `instr` lines (`Read the text on
  page N and choose the right answer.`, `Fill in with words from page
  N.`, `Put the words in the right order.`, `Join the two sentences
  into one.`, `Look at the calendar and the chart, then answer.`),
  `Answers on page 8 — find the exercise by its number`, P8 title
  `TEST AND ANSWERS` + right note `Each answer comes with a one-line
  note in English ✓ marks the writing task` — all English, correct.
- P7 disclosure: `No real letters had arrived — these are editorial
  examples. The promise carries over to VOL.9.` — English, correct.
  The `(пример от редакции)` tags inside the two example letters are
  kept in Russian, matching the W50 ru-en precedent
  (`2026-w50-ru-en.text.md:613,617,619`).
- P7 phrases box: 8 quotes verbatim from their articles, page tags
  1, 1, 2, 3, 4, 4, 5, 6 — verified against the article text on each
  page. ERROR CLINIC glosses correct (`Dates take the genitive:
  «17 декабря».`, `«На каток» — where to? «На катке» — where?`,
  `Metel comes from the verb «мести» (to sweep): the snow sweeps
  like a broom.`, `«Чемпионат» is the subject, so it comes first.`).
- P6 chart disclaimer: Russian kept + English appended — `This is a
  practice survey made up by the editors for the exercises — not real
  statistics.` Chart bars 34/27/21/18 sum to 100; ex. 86 (27%) and
  ex. 87 (18%) agree with the chart; ex. 83 (2 days off) and ex. 84
  (5 working days) agree with the calendar.
- Weekdays verified with `date -d`: 14 Dec 2026 Monday, 15 Dec
  Tuesday, 17 Dec Thursday, 18 Dec Friday, 19 Dec Saturday,
  20 Dec Sunday, 30 Dec Wednesday, 11 Jan 2027 Monday — all
  weekday claims in the issue agree (ex. 113 note `Monday 14
  December`; P6 calendar 14 пн–20 вс with 19–20 highlighted as
  weekend; P8 model text Thu 17 / Fri 18 / Sat 19 / Sun 20 Dec).
- Model text (P8 §H): exactly 86 words by count; ex. 150 key/note
  `(Open task; model text below)` / `See the model text in section H
  of this page (86 words)` correct.
- ABSTRACT.txt: English, one line, practice framing, VOL.8, 17
  December, levels A2–B2, 150 exercises — correct, no ASCII double
  quotes.
- `check_core.py` (run on the scratch build copy): golden quotes
  8×2, gloss fails 0, orphan line-starts [], same-baseline
  collisions 0.

## 3. Geometry — occlusion, baselines, cards

- `occlusion_audit.py` on the edition SVG dir: selftest OK, **0
  flags**.
- **P8 last baseline, measured on the rendered card (not flow
  cursor):** last non-footer text baseline in `p8-test.svg` is
  y=2547.277 (`120. B — 10 January`, 13pt); on the rendered PNG the
  lowest ink row below y=2400 is 2549 (descenders of that line),
  zero dark pixels in rows 2560–2595, footer hline at y=2596 —
  48.7px clear, inside the 2560 guide. Builder's 2547.3 confirmed.
- **P5-ex:** flow cursor y=2594 is a trailing-gap artifact — the
  flow is built with bottom=2580 (`content56.py:72`, same in core)
  and the cursor sits one gap below the last placed line. Last
  exercise body baseline measured in the SVG is y=2557.225
  (`«Чебурашка 3» / выходит / 1 января → ___`, ex. 82); on the
  rendered PNG the lowest ink row in that column is 2561 (4px of
  descender below the 2557.2 baseline — 18 dark pixels in rows
  2560–2561, none below). No FLOW OVERFLOW warning, occlusion 0
  flags. See Observations for the 1px descender note.
  - Why ex. 82 sits at the bottom here but in the right column in
    the core (y=1699): the English section-D instr `Put the words
    in the right order.` is one line where the Russian `Составьте
    правильные предложения из слов.` wraps to two, shifting the
    column up ~30px so ex. 82 fits in the middle column. A
    legitimate translation consequence, not a defect.
- Cards visually inspected, all 8 (from the scratch re-render,
  byte-identical to shipped cards): P1 masthead/headline/lead/
  TRY IT NOW/IN THE NEWS/THIS ISSUE/THE WORD/NUMBERS/weather
  TO-FILL/IN BRIEF/QUICK QUIZ/footer; P2 feature/dates rail/OVER TO
  YOU/rink photo + caption/WORDS OF THE WEEK/exercises A–D; P3
  feature/GLOSS notes/short-list rails/exercises A–D; P4 feature/
  KORNEV / OVECHKIN rails/First Channel Cup + KHL tables with
  TO-FILL scores/closing para/exercises A–D; P5 feature/film rails/
  exercises A–D (ex. 82 legible just above the footer, no contact);
  P6 feature/week calendar/FOR & AGAINST/day-by-day strip/practice
  chart with bilingual disclaimer/exercises A–C; P7 three language
  columns/Pushkin portrait + caption/ERROR CLINIC/WORD OF THE WEEK/
  readers' letters + disclosure/SENTENCES OF THE WEEK/NEXT ISSUE
  band; P8 test A–H/model text/ANSWER KEY by page/Morozko
  illustration + caption/footer. No overlaps, no spill, no orphan
  line, no clipped text on any page.

## 4. boxtitle_check + spill_sweep

- `boxtitle_check.py` on the edition: 71 titles, 705 body lines,
  1 OBSERVE + 1 item it labels DEFECT. `spill_sweep.py`: 35 boxes,
  198 candidates, **0 SPILL**, 198 OBSERVE.
- P1 [BODY] observe +16.7px (right), text `2026 ` — inherited from
  core (tool's own core_over=16.7; the `2026 ` element is identical
  in core and edition: x=1829.7, y=1224.0, 18.5pt Newsreader).
  Observe, do not fix.
- P5 [TITLE] +40.3px (right), text `КТО` — the tool labels this
  DEFECT with `regression vs core (core -78.0px)`. **That core
  comparison is wrong, verified independently:** I extracted every
  text element inside the box (1439.5, 696.5, 422.5, 442.0) from
  both SVGs — all 46 elements are identical (same box geometry,
  same 24pt bold title `«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО` at the same
  coordinates, last `КТО` at x=1853.3, y=738.5). The ink right edge
  is therefore the same in both, so the +40.3px overflow is
  **inherited from the core, same shape** — observe, do not fix, per
  the task instruction. On the rendered P5 card the title visibly
  runs past the cream box edge onto white paper, but it is not
  clipped and overlaps nothing (≈48px clear of the page edge).
  The tool's `core -78.0` figure must come from matching a different
  box in the core; it does not survive a direct element comparison.
- Apart from those two inherited items: **0 DEFECT**.

## 5. D2 — Cyrillic↔Latin junctions

- `junction_check.py` re-run on the shipped SVG + cards: **136
  space-intended junctions checked, min rendered gap 4px, 0 below
  1px, 0 unmeasured — PASS** (gap histogram: 4px ×2, 5px ×22,
  6px ×43, 7px ×33, 8px ×27, 9px ×5, 10px ×2, 17–18px ×2).
- The two tightest (4px) junctions visually verified at 4×
  magnification on the rendered cards: P6 gloss line `hereditary
  information · летопись` (baseline y=298) and P8 ex. 149
  `___! (A. дня · B. покупок)` (baseline y=463) — clear daylight
  between the scripts in both, no touching, no eaten space.

## 6. P8 keys, PDFs, freeze, TO-FILL

- `p8.py compare` core vs edition P8: **CLEAN, 150/150 noted,
  missing=[], extra_count=0, keydiff=[]**.
- `pdftotext -layout` print vs web PDF: **byte-identical**
  (112,728 B each).
- `freeze.py baseline`: 8/8 byte-identical (see §1).
- TO-FILL ×10, verbatim, none filled: counted 10 in the core
  text.md, 10 in the edition text.md, 10 in the edition SVG, 10 in
  the core SVG — Grand Prix Final results, First Channel Cup results
  + 4 table score slots, KHL derby score, `Ёлки 13` first-week box
  office, Moscow weather 14–20 Dec, `Щелкунчик` ice-show reviews /
  box office.

## Palladium date (known, cascade pending)

- The P6 feature article (first paragraph, last sentence) still
  carries the old wording: `Работа вышла 2 декабря в журнале
  Nature Communications.` — `2026-w51-ru-en.text.md:469`;
  rendered on the P6 card, left column, first paragraph; SVG
  `p6-razbor.svg` (segmented as `Работа` + `…Nature
  Communications.`).
- Correct wording (per task): `О работе сообщили 2 декабря: она
  вышла в журнале Nature Communications 11 сентября.` — the paper
  was published 11 September 2026 in Nature Communications; 2
  December is the Skoltech news date. The core already carries the
  correct sentence (verified in `core-ru/2026-w51-ru-core.text.md`
  and core `p6-razbor.svg`); the sentence occurs exactly once in
  this edition, so the cascade fix is a single-sentence replacement.
- This is the known error and is **not** counted in the verdict.
  (Side effect, for the record: it is also why my fresh freeze
  diff counts 383 added Latin strings vs the KIT's 382 — the extra
  string is the `Nature Communications.` segmentation fragment of
  this sentence.)

## Observations (not defects, not counted)

- O1 — P5 title overflow +40.3px: inherited from core, identical
  shape (see §4). Visible on the card, not clipped, overlaps
  nothing. Observe only.
- O2 — P1 `В ЭТОМ НОМЕРЕ` line `Стр. 8 Тест и все ответы все`:
  the trailing `все` is the core issue-list tuple's level field,
  byte-identical target text inherited from the core. Observe only.
- O3 — P5 ex. 82 descenders reach PNG row 2561, 1px past the 2560
  guide line (baseline 2557.225 is inside the guide; the P5-ex
  flow's own bottom is 2580 by construction; no overflow warning,
  no occlusion flag). Normal 20pt descender extent. Observe only.
- O4 — P1 [BODY] +16.7px observe (`2026 `): inherited from core.
  Observe only.

## Verdict

**Verdict: FINAL — 0 issues.**

No new issues found. The only defect present is the known palladium
date sentence (§Palladium date), excluded from the count per the task
and pending the cascade fix. All gates re-run fresh and green:
run.py rc=0 / 150 exercises, freeze baseline 8/8, freeze diff
bad_removed=0 / bad_added=0, p8 compare CLEAN 150/150, occlusion
audit 0 flags, boxtitle 0 DEFECT apart from the inherited P5 +40.3px
(verified same-shape as core), spill sweep 0 SPILL, junction check
136 junctions min 4px / 0 below 1px, pdftotext print vs web
byte-identical, TO-FILL ×10 verbatim, all 8 cards visually clean.
No commit, no push, no edition files modified (report file only).
