# Independent proofread round 1 — 2026-w51-ru-ja

Independent proofreader (not the builder), 2026-12-07 UTC. Fresh check of
the rendered成品 only: all 8 cards (`cards/*.png`, 1950×2700) viewed in
full, full read of `2026-w51-ru-ja.text.md` (879 lines), and every gate
re-run from scratch in
`hidden_files/w51/scratch-proof-ru-ja-dec07/build/` (a copy of the edition
sources; `run.py` was never executed in the edition directory). Reference:
W50 ru-ja (`production/2026-w50/2026-w50-ru-ja/`) and core-ru
(`production/2026-w51/core-ru/`, palladium fix already applied there).
All gate tools run with `tools/venv/bin/python`, never system python3.

## 1. Russian target layer vs core-ru

- **Pages:** print PDF 8 pages, web PDF 8 pages, core print PDF 8 pages.
- **Exercises:** `run.py` in the scratch copy: rc=0, TOTAL 150
  (A2 41 / B1 84 / B2 25; by page 10/18/18/18/18/18/12/38; model essay
  86 words), 0 `FLOW OVERFLOW` / 0 `HEAD TOO WIDE`. Matches core.
- **Stems:** all 130 body-exercise stems byte-identical to core
  (0 stem diffs, mechanical comparison of `text.md`).
- **Keys:** key head-words identical to core for all 130 body exercises;
  the single apparent diff (ex. 150, the essay) is only the translated
  instruction note — the essay has no key in either version.
  Ex. 71 key `трилогия` unchanged. Match-set items (20) agree with the
  core keys; `p8.py compare` vs core: **CLEAN**, missing=[] extra=0
  uncertain=[] keydiff=[].
- **Source diff:** `content*.py` vs core — every Cyrillic-changed line is
  an explanation-layer string (gloss/bridge/ex-note/type/instr/furniture,
  Russian headword kept + Japanese gloss) or a translated furniture
  string; no Russian article paragraph changed. `svglib.py`
  byte-identical to core; `ru_textmd.py` byte-identical.
- **Freeze:** scratch re-run reproduces all 8 edition SVGs
  byte-identical (8/8), and all 8 match WEEKLY-KIT §5 hashes
  (`b742bb116800fd09`, `585b90e1c55914e6`, `5ea444d668acde40`,
  `c32b873b8f67b21e`, `676a6c6940b1d029`, `95a6becfc22f696f`,
  `a2dcb437cc32a14e`, `cc11fd2dc18f7f29`). `freeze.py diff` core vs
  edition: added CJK is the Japanese explanation layer on every page;
  added Cyrillic on P1–P5 is 0; P6 added Cyrillic is only `Работа` and
  P7 only `метель`/`на`/`чемпионат` (re-wrap fragments of the same
  Russian words, removed side shows the line-start forms); P8 added
  Cyrillic is the Morozko caption strings (absent from the core SVG
  because the core skips the image — verified: core P8 SVG has 0
  `Морозко`, edition has the caption). P6 added Latin
  `Nature Communications.` is the palladium re-wrap fragment (see the
  separate section below); P7 added Latin `VOL.9` is the disclosure's
  volume reference; P8 added Latin is the printed key lines + the
  `(Wikimedia Commons)` credit.
- **P5 title:** the `КТО` box title runs are 24pt (`font-size="24"`,
  bold) in both edition and core; see §4 for the inherited overhang.

## 2. Japanese explanation layer

- Full read of `text.md` (879 lines): all notes, glosses, bridges,
  type labels, instructions, furniture, clinic notes, quote notes,
  P8 key notes are Japanese, correct and idiomatic. No Russian
  sentence left in the explanation layer (Russian appears only as
  headwords/quotations/article text, by design); no English
  explanation residue on any rendered page — Latin-only SVG strings
  are level codes (A2/B1/B2), answer letters, `VOL.8`/`VOL.9`,
  brand `Lucerna`, proper names (`VDNKh`, `bolshoi.ru`,
  `World Aquatics`, `GTA VI`, `Nature Communications`), Roman
  numerals inside Russian article text, and image credits.
  `Chart (practice data)` is a text-export label only; it does not
  appear in any SVG.
- **ABSTRACT.txt** (Japanese, one line): week 14–20 Dec 2026, practice
  framing (`練習問題150問`, `答えと日本語の解説付き`), topics match
  the issue. No ASCII double quotes.
- **Weekday/date pairings** re-checked with `date -d`: 14 Dec 2026 =
  Monday, 17 Dec = Thursday, 18 Dec = Friday, 19 Dec = Saturday,
  20 Dec = Sunday, 30 Dec = Wednesday, 11 Jan 2027 = Monday,
  10–13 Dec = Thu/Fri/Sat/Sun. All weekday words in the text match
  (`В четверг, 17 декабря`, `среда, 30 декабря`,
  `понедельник, 11 января 2027 года`, `Чт 10.12 / Пт 11.12 /
  Сб 12.12 / Вс 13.12 / Вт 15.12 / Ср 16.12 / Чт 17.12`, Masha week
  Thu–Sun 17–20 Dec, model essay Mon–Sun 14–20 Dec). No weekday error.
- **P7 disclosure** (Japanese, verified on the card): `本物の手紙は
  届きませんでした。ここは編集部の例です。約束はVOL.9に持ち越し
  ます。` — correct Japanese; `VOL.9` carry-over matches the next
  volume. No reader letter invented.
- **Answers appendix** (P8, text.md lines 730–879): keys 1–150 all
  present, in order, each agreeing with its body exercise; ex. 150
  points to the model essay (86 words, counted by `run.py`).
- **Keys spot-checked against articles:** ex. 49 `44,66` (European
  record), ex. 68 `2,46 миллиарда`, ex. 83 `B` (2 weekend days),
  ex. 84 `5` (weekdays), chart 34+27+21+18 = 100, ex. 125 `B`
  (Трусова — only Russian in the Grand Prix Final). All agree.

## 3. Geometry — occlusion, cards, P8 baseline

- **Occlusion audit** (`tools/occlusion_audit.py` on the edition
  SVGs): selftest OK (all 6 planted classes fired), **0 flags**.
- **Cards viewed, all 8:** no overflow, no overlap, no orphaned
  single-character line that loses meaning, footer clearance on every
  page. P2 word-card fix verified visually (`マネージュナヤ広場の
  無料ポストカード` is one line inside its box). P6 calendar
  (14–20, пн–вс) and chart bars (34/27/21/18%) render with 0% label
  coverage. P7 quotes clear of the preview box; Pushkin portrait +
  caption present. P8 Morozko illustration + Russian caption drawn.
- **P8 last baseline — measured on the rendered card, not the flow
  cursor:** the last key-line baseline in `p8-test.svg` is y=2557.448
  (key 82, `82. «Чебурашка 3» выходит 1 января. — 主語＋動詞＋時`);
  pixel probe of `cards/p8-test.png` gives lowest key ink row 2559
  and first footer ink row 2610 — 51px clear, inside the 2560 guide.
  (Builder's 2557.45 confirmed; my ink-row reading is 2559 vs their
  2560 — 1px, immaterial.) Flow cursor 2174.89 is not the last
  baseline, as the builder noted.
- **P5 last ink:** pixel probe of `cards/p5-molodezh.png` gives lowest
  ink row 2561, footer ink from 2610, ~49px clear. The flow cursor
  2594 is bookkeeping overshoot, not ink.
- **gates.py** (scratch copy): 17/17 PASS, rc=0 — footer+page 8/8,
  TO-FILL == 10, P1 top-strip gap 354.9px, 0 same-baseline collisions,
  0 page-frame crossings, min margins L/R/T/B 47.0/7.7/35.0/33.0,
  P6 chart labels 0% coverage, gloss items 21, P7 quotes 8 all ×2
  with page tags + notes, disclosure present, images+credits 3/3,
  P7 quotes clear of preview box (max baseline 2372.67), headline
  42 chars ≤ 56.
- **check_core.py** (scratch copy): GOLDEN 8, BAD 0, gloss fails 0,
  same-baseline collisions 0. Orphan line-starts 15 — all
  `」`-initial wraps on P7 clinic notes + P8 key notes; same class as
  W50 ru-ja (shipped with 14). Observed, not a defect.

## 4. boxtitle + spill (measured myself, not trusting the tool's "regression" line)

- **boxtitle_check.py on the edition:** P1 `[BODY] 2026 ` +16.7px
  OBSERVE; P5 `[TITLE] КТО` +40.3px DEFECT.
- **boxtitle_check.py on core-ru itself:** P1 `[BODY] 2026 ` +16.7px
  DEFECT; P5 `[TITLE] КТО` +40.3px DEFECT. Same magnitudes.
- **Direct SVG verification (the tool's "regression vs core
  (core -78.0px)" line is unreliable — it compares against the
  duplicate first `КТО` run):** P5 has two `КТО` runs, both
  byte-identical between edition and core (`x="1735.0"` and
  `x="1853.3"`, `y="738.5"`, 24pt bold); the overflowing one is the
  second run at x=1853.3 in both. The enclosing box rect is also
  byte-identical (`x="1439.5" y="696.5" width="422.5"
  height="442.0"`). P1 `2026 ` run at `x="1757.8" y="92"` is
  byte-identical in both. The geometry is inherited from the core,
  observe-do-not-fix, exactly as stated in the task. Real defects: 0.
- **spill_sweep.py on the edition:** 0 SPILL, 205 OBSERVE (all
  false positives — adjacent-section text above/below boxes).

## 5. D2 cross-script junctions (magnified on the cards, not just abutment counts)

- **P7 disclosure `は`→`V` (`約束はVOL.9に`):** source
  `content7.py:95` has no space — `約束はVOL.9に持ち越します。`
  — so there is no lost space to restore. SVG structure matches
  W50 exactly (CJK run ends / Latin `VOL.9` run starts at the same
  x; W50 has the identical junction with `VOL.8`). On the rendered
  P7 card (2× crop inspected): the glyphs are clearly separated and
  legible — my pixel probe finds ~3px clear ink gap at the <128
  threshold (the builder's "0px" was a char-bbox figure; the ink
  itself does not touch). Standard Japanese typesetting, no defect.
- **`И`→`（` (P7 title `ФРАЗЫ НЕДЕЛИ（今号の記事から一字一句）`):**
  2× crop inspected — clear space between `И` and `（`, no touching.
- **`h`→`の` (P8 key 131, `VDNKhのリンクへ`):** 2× crop inspected —
  `h` and `の` adjacent but separated and legible, no touching.
- No other cross-script junction shows eaten spaces or touching
  glyphs on any of the 8 cards.

## 6. P8 keys, PDFs, freeze, TO-FILL

- **P8:** `p8.py extract` 150/150 noted (set 1–150 complete);
  `p8.py compare` vs core CLEAN (missing=[] extra=0 uncertain=[]
  keydiff=[]). Order verified by reading the answers appendix
  1–150 in sequence.
- **Print vs web PDFs:** `pdftotext -layout` on both gives
  byte-identical output (108,021 B each; `cmp` identical).
- **Freeze:** 8/8 SVGs byte-identical on reproduction from the
  edition sources (see §1); freeze diff adjudicated per page (see §1).
- **TO-FILL ×10, verbatim, none filled:** 10 in `text.md`, 10 in the
  rendered SVGs, 10 in the core SVGs — Grand Prix Final results (P1),
  Moscow weather 14–20 Dec (P1), Navka `Щелкунчик` reviews/box
  office (P3), First Channel Cup scores ×3 + closing para (P4),
  KHL derby result (P4), `Ёлки 13` box office (P5). No invented
  temperatures, scores, or results anywhere.
- **Edition directory untouched by this proofread:** all `run.py` /
  gate runs were executed in the scratch copy; edition file mtimes
  are all ≤ 19:11 UTC (before this proofread started). No commit, no
  push, no edition file modified.

## Palladium date (known, cascade pending — NOT counted in the verdict)

- **Location (freshly verified on the rendered成品):**
  `content56.py:130`, `2026-w51-ru-ja.text.md:469`, and the P6 card
  (`cards/p6-razbor.png`, main article, column 1, paragraph 1, last
  sentence) all still read the old wording:
  `Работа вышла 2 декабря в журнале Nature Communications.`
- **Correct wording** (already in `core-ru/content56.py:130`, and
  core `svg/p6-razbor.svg` re-rendered to hash `b301ff2b5848bab6`):
  `О работе сообщили 2 декабря: она вышла в журнале Nature
  Communications 11 сентября.` — the paper was published
  11 September 2026; 2 December was the Skoltech news-release day.
- **Effect seen in my own freeze diff:** the P6 added/removed
  fragments are exactly this sentence re-wrapping (`Nature
  Communications.` / `Работа` added; `Communications 11 `,
  `Nature`, `О`, `она`, `работе`, `сентября`, `сообщили` removed),
  plus the translation layer. Nothing else on P6 differs from the
  core in a way that is not translation.
- **Cascade action:** apply the one-sentence patch to
  `content56.py:130`, re-run, re-render P6 only, re-verify the
  freeze diff and re-proofread P6. Excluded from the verdict per the
  task (pre-known, pre-decided cascade item).

## Observations (not defects)

1. **boxtitle P1 +16.7px / P5 +40.3px** — inherited core geometry,
   verified rect- and run-identical to core (§4). Observe, do not fix.
2. **Orphan `」`-initial line-starts (15)** — same class as W50
   ru-ja (shipped with 14). Observed, not fixed.
3. **Flow cursors vs ink** — P5-ex cursor 2594 vs last ink row 2561;
   P8-keys cursor 2174.89 vs real last baseline 2557.45. Bookkeeping
   overshoot, not ink. No action.
4. **P6-main column repack** — ends col 1/2 y=1153 vs core col 2/2
   y=387 (3-line Japanese gloss vs 4-line Russian gloss). Inside
   bottom 1180; no visual defect on the card.
5. **P2 ex. 11 option wrap** — `C. 35` wraps to its own line under
   the question. The Russian text is byte-identical to core, so the
   wrap is inherited core layout, not a translation defect.
6. **`Стр. 8 Тест и все ответы все`** (P1 contents list) — reads
   redundantly, but it is byte-identical to core-ru, so a fan-out
   must not change it. Inherited core wording, noted only.
7. **D2 `は`→`V` ink gap** — my probe reads ~3px clear ink gap,
   not the builder's "0px" char-bbox figure; conclusion agrees
   (clean, no defect).

## Verdict

**Verdict: FINAL — 0 issues.**
