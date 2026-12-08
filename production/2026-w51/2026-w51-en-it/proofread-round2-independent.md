# Independent proofread — round 2 — 2026-w51-en-it

- **Edition:** 2026-w51-en-it (target=en, native=it)
- **Proofer:** independent proofreader (fresh agent, skeptical view; did not build or cascade this edition)
- **Date:** 2026-12-07
- **Scope:** full SOP §8 round on the rendered product (SOP: `goals/lucernaread-social-media-operations/hidden_files/w51/SOP-2026-w51.md`), plus fresh verification of all five cascade fixes (E1–E4, P7) against core build 7 and fresh sources
- **Method:** every cascade claim re-measured independently; all gates re-run in a scratch copy of the edition (never in the edition dir); all 8 cards viewed at full scale; full print text layer read end to end (2,321 lines); every date/weekday, figure and name in the four fixes re-checked against fresh web sources searched today
- **Gate logs:** `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-en-it-r2-dec07/`

## 1. SHAs and sizes measured on disk (all match the claimed values exactly)

| File | Size (B) | sha256 |
|---|---|---|
| `The-Lucerna-VOL8-en-it.pdf` (print) | 16,615,083 | `fc02bb9a16f9e6330007b37474f59e8cc892da6bb8f7fb6030a42fb5ac016641` |
| `The-Lucerna-VOL8-en-it.web.pdf` (web) | 1,841,599 | `d05352b8bc52fb67feef4aa0a1ceca14d4614ca19c68d7ba49189548708cd8c0` |
| `2026-w51-en-it.text.md` | 51,864 | `ab9b7c82c4920d51b9422f567239ed9e3ec1d8a5a4fe4a653bbdc7907cf3c8a9` |

No SHA/size mismatch — no issue here. (Re-verified at the end of the round: unchanged.)

## 2. Cascade fixes — all five verified fresh, none taken on trust

Baseline: core `core-en` build 7, independently proofread FINAL (round 4, 2026-12-07 19:37, 0 issues).

### E1 — "three days" → "two days" ✓ FIXED AND CORRECT

- Old wording `three days` / `in tre giorni`: **0×** across all `content*.py` + `ABSTRACT.txt` + both PDF text layers (plain and -layout).
- New wording present in all 5 spots: `content34.py:17` lede ("open two days apart") + same-paragraph closing ("Two films, two days — and one very busy cinema."), `content7.py:52` golden sentence, `content7.py:69` Q102 stem, `ABSTRACT.txt` ("due grandi film in due giorni", 1×).
- Q102 key `films` unchanged (registry + printed P8 key both `films`).
- Fresh sources searched today: Screen Daily UK-Ireland calendar (Wed Dec 16 — Avengers: Doomsday; Fri Dec 18 — Dune: Part Three); Radio Times (Doomsday "Wednesday 16 December", Dune "Friday 18 December", "within just a couple of days of each other"); ornapo (Doomsday "Wednesday 16 December, two days before Dune: Part Three on 18 December"). Dec 16 (Wed) / Dec 18 (Fri) confirmed by `date -d`. Two days apart is correct.
- The fixed lines are byte-identical to core build 7 (`content34.py:17`, `content7.py:52` — `cmp` IDENTICAL).

### E2 — Ashes sentence, whole-sentence replacement ✓ FIXED AND CORRECT

- Old sentence (`comes in, and Mark Wood is out with a knee injury`): **0×** in source + both PDF text layers.
- New sentence in `content34.py:106`, byte-identical to core build 7 line 106 (`cmp` IDENTICAL): "England have made one change: Josh Tongue comes in for Gus Atkinson. Mark Wood is already out of the rest of the series with a knee injury."
- Present in full in both PDF text layers (split across pdftotext's column-interleaved lines, all fragments present in order: "England have made one / change: Josh Tongue comes in for Gus / Atkinson. Mark Wood is already out / of the rest of the series with a knee / injury.").
- Fresh sources searched today: mrcricketuae ("Tongue comes in place of Gus Atkinson… have already lost the services of Mark Wood due to the recurrence of a left knee injury"); cricketaddictor ("Josh Tongue has replaced Gus Atkinson for the upcoming Adelaide Test", "England have made one change… with seamer Josh Tongue replacing Gus Atkinson"). Third Test Dec 17–21 Adelaide confirmed; Dec 17 Thu / Dec 21 Mon confirmed by `date -d`.

### E3 — WHY ADELAIDE? box ✓ FIXED AND CORRECT

- Old wording (`under lights`, `evening session is the hardest`): **0×** in source + both PDF text layers.
- New wording in `content34.py:117`, byte-identical to core build 7 line 117 (`cmp` IDENTICAL): "The third Test is played in daylight, with a red ball — and the first session, in the Adelaide heat, is the hardest time to bat." Present verbatim in both PDF text layers (whitespace-normalized match).
- Fresh sources searched today: usfijitimes match preview (first ball 10am local, sessions 10am–5pm; "only the third time since 2015 that a red Kookaburra will be employed at the ground"; "the past two [Adelaide Tests] have been day-night affairs" — i.e. this one is not); topbettingsites ("Unlike the pink-ball day-night Tests previously associated with the venue, this fixture will be a conventional daytime match using the red ball"). Daylight + red ball is correct.

### E4 — "more than double the 750,000" ✓ FIXED AND CORRECT

- Old wording (`That is double the 750,000`): **0×** in source + both PDF text layers.
- New wording in `content56.py:17`, byte-identical to core build 7 line 17 (`cmp` IDENTICAL): "That is more than double the 750,000 it reported at the end of June." Present 1× in both PDF text layers.
- Arithmetic re-checked: 1,536,000 / 750,000 = **2.048** — more than double. 1,059,000 + 477,000 = 1,536,000.
- Fresh source searched today: Meta Newsroom, "One-year update on Meta's compliance with Australia's social media ban", dated Dec 6, 2026 (about.fb.com): Instagram 1,059,000 / Facebook 477,000 / TOTAL 1,536,000; "a significant increase on the more than 750,000 reported in our August 2026 update, which covered removals up to 30 June 2026". (One secondary source tables the June figure as 756,000; 1,536,000 / 756,000 = 2.032 — still more than double, so the wording holds either way.) The paper's "accounts, not children" caveat is also in the article ("the numbers count accounts, not children").

### P7 — 8th golden-sentence attribution ✓ FIXED (rendering only)

- `content7.py:60-61`: golden-quote line height 1.42 → 1.32, attribution 1.40 → 1.30. No text changed on P7. Core still 1.42/1.40 — the change is edition-only, as intended.
- Measured in the shipped `svg/p7-lang.svg`: **8 attributions, all at x=538.5** (middle column), y=1614.08, 1747.32, 1880.56, 2013.80, 2147.04, 2280.28, 2413.52, **2546.76**. The 8th, `—— From page 3 of this issue.`, sits directly below the 8th quote `“The race is open — and the songs are already playing.”` (y=2463.72/2494.74) in the same column — exactly the claimed position (x=538.5, y=2546.76).
- Drills column top is clean: `THE DRILLS` at y=228.0, bridge `Riempi gli spazi con:…` at y=274.5–333.95, first drill at y=394.675. No stray attribution at x=989.
- 8 quotes + 8 attributions, one-to-one (pages 1, 2, 3, 4, 5, 6, 6, 3 — matching the gold list).
- Confirmed visually on the full-scale P7 card: the 8th attribution is under its quote; the drills column starts cleanly with THE DRILLS. Round 1's blocking issue is gone.
- Flow effect confirmed: `run.py` P7-main flow end 1919 → **1871** (the claimed ~48 px rise).

## 3. Gates re-run independently

| Gate | Result |
|---|---|
| `run.py` re-run (scratch copy) | rc=0, zero warnings, **TOTAL 150**; no FLOW OVERFLOW / HEAD TOO WIDE. Log: `run-r2.log` |
| Freeze reproduction (my re-run SVGs vs shipped SVGs) | **8/8 byte-identical**. (Re-run in scratch; shipped SVGs untouched) |
| SVG change scope (cascade claim: only p3/p4/p5/p7 changed) | Confirmed by mtime: p1/p2/p6/p8 SVGs are 16:48–16:50 (pre-fix build), p3/p4/p5/p7 are 19:47 (post-fix). Only the four claimed pages re-rendered |
| `tools/freeze.py diff` core build 7 vs edition | rc=0; per-page counts identical to round 1's diff; added CJK is only U+3000 ideographic spaces (9 total, 1–2/page). Every added/removed string reviewed: all are Italian explanation-layer / furniture / P8 key-note translations; no article paragraph, stem, key, caption, chart figure or model-text line differs. Log: `freeze-diff-r2.log/json` |
| `tools/p8.py extract` | **75/150 noted** (same set as baseline). Log: `p8-extract-r2.log/json` |
| `tools/p8.py compare` core vs edition P8 | rc=0, **EXTRA_ONLY, missing=[], extra=[41], keydiff=[150]** — exactly the pre-cascade baseline, no new extras. Log: `p8-compare-r2.log/json` |
| `tools/occlusion_audit.py` | Selftest OK, **0 flags on edition, 0 NEW vs core**. Log: `occlusion-r2.log/json` |
| `tools/spill_sweep.py` | **0 SPILL** (36 boxes, 154 candidates, all OBSERVE). Log: `spill-r2.log` |
| `tools/boxtitle_check.py` | **0 DEFECT**, 22 titles, 196 body lines. Log: `boxtitle-r2.log` |
| `pdftotext` print vs web | **Byte-identical, 46,648 B** (plain; 101,350 B with `-layout`, also identical). Web PDF carries a real text layer. Files: `print-r2.txt`, `web-r2.txt` |
| `.text.md` diff vs core | **408 changed lines, all reviewed** — every change is furniture, gloss, instruction, type name, or registry note; no fix line appears (E1–E4 lines are identical to core). File: `diff-core-vs-it-r2.txt` |
| Three-way key check (a) registry vs core | **149/150 keys identical**; only Q150 differs (translated open-question label, adjudicated precedent). Type diffs are all expected Italian type-name translations; page/level identical; numbering continuous 1–150. Counts match KIT: by page 10/17/18/18/18/18/12/39; A2 58 / B1 68 / B2 24. Logs: `registry-it-r2.json`, `registry-core-r2.json` |
| Three-way key check (b) registry vs P8-SVG printed keys | **150/150 exact** (my own para-aware SVG parse: 4 columns x=88/538.5/989/1439.5, sequential scan for `N. ` markers). Q41 `c`, Q58 `b`, Q71 `accounts`, Q80 `Young people are going online.` (no "still"), Q106 `would`, Q150 translated label. Log: `printed-keys-r2.json`, script `parse_p8_r2.py` |
| Three-way key check (c) key-in-article | 39 complete-the-sentence + golden-sentence keys, **0 missing** from the text export |
| P8 measurements (from SVG, confirmed visually) | Min font **15.0 units = 11.25 pt**; **max answer baseline y=2558.78** (TRUE last baseline from the SVG, not the flow cursor 2532); footer hline y=2596 → **37.2 px clean gap**. P8 level chips core = edition (A2 6 / B1 12 / B2 4) |
| TO-FILL T1–T6 | Each exactly once in text.md and in the print layer, boxed, unfilled |
| Residue scan | No `W51` / `2026-w51` / `proofread` / `SOP` / `TODO` / `FIXME` / `Page N of 8` / English `Note: ` in the print layer; `Pagina N di 8` once per page (8×). The 2 `cover` hits are the English verb "covers" in target content. VOL.9 mentions are all legitimate reader-facing next-issue references |
| Model text | Byte-identical to core (517 chars); 99 words by the builder's counter (101 naive split minus 2 standalone em-dash tokens); H WRITING says 80–100 words |
| F-MAIL | P7 Readers' Corner promise + disclosure in Italian; example-letter body stays English, signed "— A reader, somewhere in the world." — no reader letter invented |
| Politics | No international politics in content (Man City verdict, Woolworths breach, Australia under-16 ban, Bank of England, Buffett obituary are domestic stories / non-political; target is English) |

## 4. Visual inspection — all 8 cards viewed at full scale

- **P1: clean.** Masthead, headline, article, TO-FILL T1/T2 boxes boxed and unfilled, searches chart, quiz, Wembley photo with caption + credit, footer clean.
- **P2: clean.** "WHAT IS ON THIS WEEK?" confirms the E1 dates (Avengers Wed Dec 16, Dune Fri Dec 18). Mill Stream photo with caption + credit.
- **P3: clean.** E1 fix visible in print ("open two days apart… Two films, two days — and one very busy cinema."). TO-FILL T3 boxed. Rialto Theatre photo with caption + credit.
- **P4: clean.** E2 fix visible ("Josh Tongue comes in for Gus Atkinson. Mark Wood is already out of the rest of the series with a knee injury."). E3 fix visible in the WHY ADELAIDE? box. TO-FILL T4/T5 boxed. Ashes urn photo with caption + credit.
- **P5: clean.** E4 fix visible ("That is more than double the 750,000…"). Alexandra Palace photo with caption + credit. Q65 options consistent (key D = 1,536,000).
- **P6: clean.** TO-FILL T6 boxed. Chart figures internally consistent (14M / 10.3M unverified / 4% / ~75% / 64 of 65 / £2,166 +26% / £100). "The six results above will be filled in before printing" = T1–T6 (core round-3 adjudication holds).
- **P7: clean — round-1 issue fixed** (see §2 P7). 8 mottos + 8 attributions one-to-one; drills column top clean.
- **P8: clean.** Battery Q112–150, model text, ANSWERS block, footer gap confirmed visually; last answer line ends well above the footer.

## 5. Full text read

Read the whole print text layer end to end (2,321 lines, `print-r2.txt`) in addition to the card views. No spelling, grammar, punctuation, or factual error found. All 150 printed answers spot-checked against the registry and the articles they test (including every Q whose stem or options touch the four fixes: Q28–33, Q46–55, Q64–72, Q82–87, Q100–107, Q112–150). Key answers re-verified: Q102 `films`, Q120 C (114), Q121 B (Sun Dec 13), Q122 C (Fri Dec 18), Q123 B (Wed Dec 16), Q124 A (Sat Dec 19), Q125 B (Dec 17), Q126 D (14M), Q145 Wednesday (opening day), Q150 open question.

## 6. Adjudications verified (all hold)

- **extra=[41]:** Italian `tormentone c` = 12 chars, so it prints; core `catchphrase c` = 13, so it does not. Arithmetic confirmed; acceptance stands. (Printed P8 key Q41 = `c`.)
- **keydiff=[150]:** translated Q150 open-question label, identical to the W50 en-it precedent. Acceptance stands.
- **Q58 `punteggio b` = 11 chars; Q106 `would + verb` = 12 chars** — both present and correct (printed keys verified).
- **Q71 key `accounts` unchanged; Q80 has no "still"** — both verified in registry and printed keys.
- **P6 note "The six results above will be filled in before printing":** resolved — "six results" is the six TO-FILL boxes (T1–T6), all of which appear earlier in reading order than the note; adjudicated in core `proofread-round3.md`. Not an issue.
- **Freeze diff identical to round 1's:** explained, not a discrepancy — core builds 5/6/7 landed between round 1's diff (17:33 UTC, against the then-current core) and the cascade, so the pre-fix edition matched the then-core on the fix lines and the post-fix edition matches build 7 on the same lines. The current diff is the valid gate and it is clean.

## 7. Notes (not issues, not counted)

- **No `checks.py` exists for W51.** The task's "checks.py PASS" refers to no file present in `tools/` or the edition dir; core-en `WEEKLY-KIT.md:184` records the same ("no checks.py exists for core-en"). The constituent gates (occlusion, p8 extract/compare, freeze repro, print/web text compare, P8 font size, P8 chip counts) were each run directly and all pass. `tools/gates.py` is hardcoded for W47 nl editions and is not applicable here.
- **`.text.md` export header line** ("Edition `2026-w51-en-it` — English text with Italian explanations…") is the standard export format — the identical line is in `2026-w50-en-it.text.md`. Not a defect.
- **Round-1 observation on the old Ashes sentence** (juxtaposition readable as Tongue replacing Wood) is resolved by the E2 rewrite, which is now byte-identical to core build 7.
- **Git state:** `git status` in `weekly-git` shows `production/2026-w51/core-en/` and `production/2026-w51/2026-w51-en-it/` as untracked (`??`) — pre-existing state. I made no modifications to any edition source file; this report file is the only file I wrote in the edition dir, as ordered by the task. No commit, no push, no git command run.

## 8. Summary

Zero defects. All five cascade fixes verified fresh against core build 7 and fresh sources; round 1's blocking P7 issue is fixed and visually confirmed; every mechanical gate re-run green; all 150 keys verified three ways; all 8 cards visually clean; full text read with no errors.

**Verdict: FINAL — 0 issues.**
