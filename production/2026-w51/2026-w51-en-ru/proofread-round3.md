# Proofread — round 3 (independent, on the rendered product)

Edition: 2026-w51-en-ru (English target, Russian explanations), VOL.8, week Dec 14–20, 2026.
Method: independent — I did not build or cascade this edition. All 8 rendered cards
(`cards/*.png`, 1950×2700, post-cascade render 22:31 UTC 2026-12-07) opened and read in
full; SHAs re-measured; E1–E4 re-verified in sources, `.text.md`, both PDF text layers
(raw + layout), the shipped SVGs, and on the cards; P7 geometry measured from the SVG
and P8 last baseline measured from PDF span origins; all gates re-run with
`tools/venv/bin/python`; weekday/date pairings checked with `date -d`.
Source of truth: FINAL core `core-en` build 7. No edition source was edited; no commit
or push. Scratch: `hidden_files/w51/scratch-proof-en-ru-r3-dec07/`.

## 1. SHAs / sizes — all match the claim

| File | Size | SHA-256 | Claim |
|---|---|---|---|
| `The-Lucerna-VOL8-en-ru.pdf` | 16,788,940 | `9595200fe06ddfe12ae79d082a4ce088f1c653ccdf833fd1b4bd30605d58d66f` | match |
| `The-Lucerna-VOL8-en-ru.web.pdf` | 1,950,792 | `60ed374e1f7ca4f360fce93a4dc6f7143cfdd97e8308d37bc09d481dc0cb81be` | match |
| `2026-w51-en-ru.text.md` | 58,004 | `730c20e12d44ab170db8af398d2f032bb55d30bb05f44b2df695d21019f35e50` | match |
| `ABSTRACT.txt` | 566 | `8516c63887003bc15466eda94a6ed4abb4639a9f1aeae49792de91ec57ee8491` | unchanged |

## 2. Cascade fixes E1–E4 — verified verbatim against core-en build 7

- **E1** — `three days` 0× in all five content files, `.text.md`, ABSTRACT, and both PDF
  text layers (raw and `-layout`). `two days` 4× in `.text.md` and in both PDF layers:
  lede `open two days apart`, closing `Two films, two days — and one very busy
  cinema.`, P7 golden sentence, Q102 stem. Core lines byte-identical
  (`content34.py:17`, `content7.py:52`; Q102 stem differs from core only in the
  instruction word — `Заполните` vs core `Fill in` — which is the Russian layer).
- **E2** — `England have made one change: Josh Tongue comes in for Gus Atkinson. Mark
  Wood is already out of the rest of the series with a knee injury.` present in
  `content34.py:106`, `.text.md:451`, P4 SVG (lines y=973.38/1009.86/1046.34/1082.82),
  and in both PDF layers (split across pdftotext line fragments by the 3-column
  interleave; verified fragment-by-fragment and read in full on the P4 card).
  `content34.py:106` byte-identical to core. No `comes in, and Mark` / `Mark Wood is
  out of the rest` (without `already`) anywhere.
- **E3** — `The third Test is played in daylight, with a red ball — and the first
  session, in the Adelaide heat, is the hardest time to bat.` present in
  `content34.py:117`, `.text.md`, P4 SVG (WHY ADELAIDE? box, y=758.80/788.90/819.00),
  and 1× in both PDF layers (whitespace-normalised). `content34.py:117`
  byte-identical to core. `under lights` 0× everywhere.
- **E4** — `That is more than double the 750,000 it reported at the end of June.`
  present in `content56.py:17`, `.text.md:563`, P5 SVG (y=832.50/868.98), and in both
  PDF layers (same interleave note as E2). `content56.py:17` byte-identical to core.
  `That is double the` 0× everywhere. Arithmetic: 1,536,000 / 750,000 = 2.048.
- **P1 caption (stale-export correction)** — `.text.md:91` now reads `Относительный
  интерес, не цифры.`, matching the shipped `svg/p1-front.svg` (y=1244, x=1461.5–
  1799.3) and the P1 card. The stale wording `Относительный интерес, а не точное
  число запросов.` is 0× everywhere.

## 3. P7 golden-sentence fix — measured from the rendered SVG

All 8 quotes whole in the middle column (x=538.5, serif 23.5, line step 31.02 px =
23.5 × 1.32), each attribution directly below its quote at x=538.5, fs 19.0.
Nothing golden in the drills column (x>900); drills column top clean
(`THE DRILLS` y=228, then the bridge line, then Q100).

| # | Quote (first line y) | Attribution y | Source |
|---|---|---|---|
| 1 | Guilty on 114 charges… (1525.04) | 1608.08 | P1 |
| 2 | Schools break up on Friday… (1658.28) | 1741.32 | P2 |
| 3 | Two films, two days… (1791.52) | 1874.56 | P3 |
| 4 | England must win in Adelaide… (1924.76) | 2007.80 | P4 |
| 5 | A ban can close an account… (2058.01) | 2141.05 | P5 |
| 6 | Fourteen million names… (2191.24) | 2274.28 | P6 |
| 7 | A rate rise is not only a number… (2324.48) | 2407.52 | P6 |
| 8 | The race is open — and the songs are already playing. (2457.72 / 2488.74) | **2540.76** | P3 |

8th attribution at x=538.5, y=2540.76 — directly under its quote, **19.24 px inside
the 2560 guide**; 8/8 attributions in-column. Quotes read normally at 1.32 on the
card: no clipping, no overlap, no cramped appearance. On the card the whole block
reads cleanly and the footer is clear.

## 4. P8 last baseline — measured from PDF span origins

pypdf `visitor_text` on print-PDF page 8 (page 1462.5×2025 pt; SVG y =
(2025 − pdf_y)/0.75): max non-footer baseline **SVG y=2558.78** (`выплата
государства` / `£2 166) · 87. D (` / `December 15.`), **1.22 px inside the 2560
guide**. Footer baselines at y=2624 are exempt by design. Matches the SVG
`<text y>` values (2558.78 / 2558.78 / 2556.02) claimed in round 2.

## 5. Card-by-card inspection (all 8 read in full)

- **P1 (front):** `GUILTY ON 114 CHARGES!`, `THREE FINALS, TWELVE DAYS`, SEARCHES
  caption `Относительный интерес, не цифры.`, TO-FILL T1 + T2 verbatim, LIGHTNING
  QUIZ 7–10, Wembley photo + caption, footer `Страница 1 из 8`. Clean.
- **P2 (life):** `Schools Break Up on Friday – and Christmas Begins`, THE CALENDAR,
  DID YOU KNOW?, AND YOU?, SAY IT phrases, exercises 11–27, Mill-Street photo.
  Clean. (AND YOU? spacing re-checked visually; space node present per round 2.)
- **P3 (culture):** E1 reads in full in the lede and closing; TO-FILL T3 verbatim;
  COMING SOON dates (Dec 16 / 18 / 19) intact; Rialto photo. Clean.
- **P4 (sport):** E2 + E3 read in full; WHY ADELAIDE? box complete; TO-FILL T4 +
  T5 verbatim; Ashes photo collage. Clean.
- **P5 (youth):** E4 reads in full; THE BAN IN NUMBERS (1,536,000 / 1,059,000 /
  477,000) intact; Q65 options intact; Ally Pally photo. Clean.
- **P6 (deep):** `Fourteen Million Names`, THE BANK TO-FILL T6 verbatim, READ THE
  CHART, exercises 82–99. Clean.
- **P7 (lang):** See §3. ERROR CLINIC 108–111, TOOLBOX, READERS' CORNER, model
  letter, Johnson portrait all intact. Clean.
- **P8 (test):** Cloze 112–119, MC 120–132, reading, sentences, paraphrase, words,
  dialogue 145–149, writing box + MODEL (99 words), ANSWERS for 1–150. Clean.

No overflow, overlap, clipped text, orphan, or wrong image on any card.

## 6. Fresh fact check (against the core)

Weekday/date pairings verified with `date -d` (all 2026 unless noted): Dec 6 Sun
(verdict), Dec 7 Mon (jungle final, issue to press), Dec 10 Thu (ban anniversary),
Dec 11 Fri (darts start), Dec 12 Sat (Strictly semi-final, cloze Saturday), Dec 13
Sun (SPOTY), Dec 15 Tue (Dune previews), Dec 16 Wed (Avengers, inflation figures),
Dec 17 Thu (third Test starts, Bank Rate noon), Dec 18 Fri (schools break up, Dune,
counting week starts), Dec 19 Sat (Strictly final, Matchweek 16 starts),
Dec 21 Mon (solstice, Test ends, NI holiday starts), Dec 24 Thu (counting ends),
Dec 25 Fri (Christmas Day), Jan 1 2027 Fri (NI holiday ends), Jan 3 2027 Sun (darts
final), Jan 4 Mon (schools back), Jan 5 Tue / Jan 6 Wed (Scotland back),
Nov 19 Thu (GTA VI), Nov 5 Thu (Bank Rate rise), Dec 1 Tue (Buffett died),
Dec 4 Fri (Woolworths disclosure), Dec 5 Sat (Ireland beat Poland). All consistent
with the articles, exercises, and keys. Cloze day sequence (Mon Dec 7 → Tue → Wed →
Sat Dec 12 → Sun Dec 13) is consistent.

Spot-checked keys against articles: Q7 C (Dec 6), Q8 B (114), Q9 A (Mon Dec 7),
Q10 D (Dec 13), Q21 A (Mon Dec 21), Q22 C (one snowflake), Q23 B (Tue Jan 5 / Wed
Jan 6), Q28 D (Dec 16), Q29 A (Dec 18), Q30 D (Dec 19), Q31 C (Dec 24), Q32 D
(Dec 25), Q33 C (75th), Q46 B (Dec 17), Q47 A (2–0), Q48 D (Australia keep Ashes),
Q50 A (31 points), Q51 D (4:30 p.m.), Q64 A (Thu Dec 10), Q65 D (1,536,000),
Q66 B (81%), Q67 C (Nov 19), Q68 A ($3.79bn), Q69 D (£1m), Q82 D (14m),
Q83 B (4%), Q84 C (75%), Q85 D (64 of 65), Q86 A (£2,166), Q87 D (£100),
Q90 C (Dec 17 noon), Q91 B (Dec 1), Q92 B (Greg Abel), Q93 A (what changed).
All correct; no wrong-key found.

## 7. Gates — all re-run by me, all green

- `run.py` (scratch copy only): RC 0, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE
  TOO WIDE; TOTAL 150; MODEL 99 words. Registry 150; by page 10/17/18/18/18/18/12/39;
  by level A2 58 / B1 68 / B2 24; **keydiff vs core `[]`**.
- `freeze.py baseline` (core build 7): **8/8 SVGs byte-identical**; core SVGs unchanged.
- `freeze.py diff` core → edition: TOTAL added Latin 148, added CJK 9× U+3000 —
  identical to the build-2 state claimed.
- `p8.py extract`: noted set **74/150** (same set as core). `p8.py compare`: **CLEAN**,
  missing=[], extra=0, keydiff=[].
- Three-way printed keys: printed P8 keys (150, all numbers 1–150 present) vs
  registry keys vs print-PDF answers block — **150/150**. The only registry/printed
  difference is #150 (`open question` printed vs `open question — see the writing
  box; model text in the box` in the registry), which is byte-identical to core's
  printed #150.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired), **0 flags**.
- `boxtitle_check.py`: 22 titles, 356 body lines, **0 DEFECT**, 0 OBSERVE, 0 marginal.
- `spill_sweep.py`: 36 boxes, 203 candidates, **0 SPILL**, 203 OBSERVE.
- `pdftotext` print vs web: **byte-identical**, 51,107 B raw / 105,429 B layout.
  Web PDF carries a real text layer.
- TO-FILL ×6 present, unfilled (T1–T6), in sources, `.text.md`, and both PDF layers.

## 8. Reader-facing checks

- **150 exercises:** registry 150, `.text.md` answers 150 (each number once, keys
  match the registry exactly — parsed and compared 1–150, zero mismatches).
- **ABSTRACT.txt:** single line, Russian, 566 B, SHA unchanged (§1).
- **Title:** reader-facing headlines carry no masthead name (e.g. `City Guilty on 114
  Charges`, `Two Films, One Final`). The `.text.md` first line (`# The Lucerna ·
  VOL.8 — 14–20 December 2026`) is the shared export header, byte-identical in
  core-en and every en-* edition — not an edition title.
- **No internal labels on reader-facing pages:** no week numbers, language codes,
  file names, or process language on the cards; only normal furniture (VOL.8, dates,
  `Страница N из 8`). The six TO-FILL boxes are the expected unfilled placeholders.
- **Pairing badge visible:** P1 masthead `АНГЛИЙСКИЙ ЕЖЕНЕДЕЛЬНИК · VOL.8 · CITY ·
  SPOTY · THE JUNGLE` + `АНГЛИЙСКИЙ ТЕКСТ　ПОЯСНЕНИЯ НА РУССКОМ — ВЫПУСК ДЛЯ
  РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ`; every page footer `Английский текст　Пояснения на
  русском`.
- **Explanations fully in Russian:** all instruction lines (`Заполните`,
  `Перепишите`, `Подберите слова`, `Исправьте`, `Прочитайте…`, `Дополните…`),
  all `Прим.` glosses, and all answer notes are Russian; zero English instruction
  strings (`Fill in` / `Rewrite` / `Match the` / `Correct the` / `Read the`: 0×).
  English on the pages is the target-language article/exercise text, as designed.

## Notes (checked, not issues)

- P6 “The six results above will be filled in before printing” = the six TO-FILL
  boxes (T1–T6), all earlier in reading order — adjudicated and accepted in core
  round 2; wording is core build 7 verbatim.
- The round-1 independent proofreader's E2/E3 suggested wordings differ from core
  build 7; the cascade follows core verbatim per the coordinator brief, as do all
  other en-* editions. Not a discrepancy.
- SVG change scope (p3/p4/p5/p7 only; p1/p2/p6/p8 byte-identical) could not be
  re-verified from git — the edition directory is untracked (`??`) in this clone —
  but nothing in any direct check contradicts it: p1/p2/p6/p8 cards match the
  round-1/round-2 descriptions and all measured values reproduce.
- P5 Ally Pally photo: a two-letter sliver (`CE.`) of the source photo's own printed
  caption is visible at the bottom-left edge — part of the public-domain source
  photograph, adjudicated negligible in core round 2.

## Issue list

None.

**Verdict: FINAL — 0 issues.**
