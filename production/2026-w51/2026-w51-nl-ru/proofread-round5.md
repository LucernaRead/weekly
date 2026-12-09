# Proofread round 5 — W51 nl-ru (independent, fresh)

- Edition: `2026-w51-nl-ru` (target NL, reader RU), VOL.8, week 14–20 December 2026
- Agent: independent proofreader, round R5
- Date: 2026-12-09 (UTC)
- Basis: R4 verdict NOT FINAL (1 issue) + FIX4-LOG.md read first, then every
  claim re-verified from the files — nothing taken on trust.
- Work dirs: edition dir only read (nothing edited there except this report);
  scratch `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-ru-r5-dec08/`
  (build copy + core copy for run.py / check_ru.py / registry dumps; all gate logs).
- Tools: repo tools in `/home/hatch/workspace/weekly-git/tools/` run with
  `tools/venv/bin/python` throughout. No re-render was needed; the render lock was
  never claimed, touched, or waited on (lock dir empty). No commit, push, lint
  `--write`, or index.json edit. No disk-quota failure occurred (45 GB free at start).

**Verdict: FINAL — 0 issues.**

## FIX4 verification (R4 issue 1) — fixed and confirmed

- The P7 B1 grammar paragraph from `content7.py:35` is now present in
  `2026-w51-nl-ru.text.md` at line 763, **byte-identical** to the source
  string (verified by direct string comparison against the `b.para(...)`
  literal), followed by its blank separator line, in exact source order
  (between the B1 intro paragraph and the `zullen (будущее время); …` bridge
  line). `hij/zij` count in text.md: 1.
- The paragraph is printed on P7 (SVG `svg/p7-taal.svg`, card `cards/p7-taal.png`,
  B1 column) — tag-stripped normalised SVG text contains the full paragraph in
  order; the printed lines read "Let op: zullen verandert met het onderwerp.
  Ik zal, jij zult, hij/zij zal, wij zullen, jullie zullen, zij zullen. En in
  spreektaal zeg je vaak gaan + infinitief: «Morgen ga ik naar de kerstmarkt.»"
- Diff vs the pre-fix text.md is **exactly one paragraph added** (+ blank
  separator), nothing else: my fresh re-export with the UNFIXED tool
  (FIX3 scratch copy) is byte-identical to FIX4's pre-fix baseline
  (SHA `4c634453…62ffb`, the R4 pre-fix SHA), and diffing it against the
  shipped text.md gives exactly `762a763,764` — the paragraph + blank line.
- My fresh re-export with the FIXED tool
  (`scratch-fix-nl-ru-fix4-dec08/textmd_nl.py` + `append_answers.py`,
  label `Страница {}`, `--validate` OK, 150 entries, Answers payload 2299 chars)
  is **byte-identical to the shipped text.md**. Items 491 → 492. No other
  scratch copy of the export tool was used or touched.

## FIX3 verification (Q48 / Q124) — all confirmed correct again

- Article (text.md P4, P4 card, both PDF text layers): "Feyenoord verloor
  verrassend met 1–0 bij hekkensluiter Willem II." Home-first score: Willem II 1,
  Feyenoord 0 — so option **B (1–0)** is correct; A (0–1) was wrong. FIX3's key
  change A→B is right, and the note "«Фейеноорд» — 1:0 на выезде" matches.
- `content34.py:161` (Q48): key `"B"`, note `"«Фейеноорд» — 1:0 на выезде"` ✓
- `content8.py:39` (Q124): key `"B"`, note `"«Фейеноорд» — 1:0 на выезде"` ✓
- Registry (`registry.json`, re-dumped fresh from sources — identical to shipped):
  Q48 key B / note 1:0; Q124 key B / note 1:0 ✓
- text.md Answers: line 1014 `48. B`, line 1022 `124. B`; no stale `48. A` / `124. A`
  anywhere in text.md ✓ (lines shifted +2 vs FIX3 by the inserted paragraph)
- P8 SVG: `48. B — «Фейеноорд» — 1:0 на выезде`, `124. B — «Фейеноорд» — 1:0 на выезде` ✓
- Print + web PDF text layers: both contain `48. B — «Фейеноорд» — 1:0 на выезде`
  and `124. B — «Фейеноорд» — 1:0 на выезде`; zero `48. A` / `124. A` / `0:1 на выезде` ✓
- Q47 stays B: text.md Answers `47. B`; registry key B, note "ПСВ выиграл на выезде у АЗ
  со счётом 2:1"; P8 printed `47. B — ПСВ выиграл на выезде у АЗ со счётом 2:1` ✓
  (article: PSV won 1–2 at AZ — away win, home-first 1–2 → B correct).
- Q62 untouched and correct: stem "Feyenoord won met 1–0 van Willem II. Waar of niet
  waar?" (P4 card + text.md), key "Niet waar", note "«Фейеноорд» проиграл 0:1";
  P8 printed `62. Niet waar — «Фейеноорд» проиграл 0:1` ✓ (subject-first reading of
  the same loss; not wrong).
- Q48/Q124 stems unchanged on P4 and P8 cards: "Feyenoord verloor bij Willem II
  met... A. 0–1 · B. 1–0 · C. 1–1" ✓
- Core-nl untouched: fresh core registry dump still keys Q48/Q124 `A` with the
  Chinese note "费耶诺德客场 0–1 负于威廉二世" — the deliberate divergence, as designed.

## Marquês — still 0× everywhere

| Location | `Marquês` | `José Marques` |
|---|---|---|
| `2026-w51-nl-ru.text.md` | 0 | 1 |
| `content34.py` | 0 | 1 (line 126) |
| all 8 SVGs | 0 | 1 (P4 only) |
| print PDF text layer | 0 | 1 |
| web PDF text layer | 0 | 1 |

P4 card darts paragraph reads "Michael van Gerwen tegen José Marques" ✓.

## Gates run from scratch (all logs in R5 scratch dir)

| Gate | Result |
|---|---|
| SHAs/sizes (see table below) | all 4 match FIX4's claimed values |
| `run.py` (scratch build copy + core copy) | both rc=0, TOTAL 150, 0 `!!` overflow; A2 47 / B1 71 / B2 32; per page 10/18/18/18/18/18/12/38; model essay 98 words |
| SVG reproduction (build copy vs shipped) | 8/8 byte-identical; core copy vs shipped core 8/8 byte-identical |
| `freeze.py baseline` (core) | 8/8 SVGs byte-identical, rc=0; shipped core SVGs unchanged by the run |
| `freeze.py diff` | rc=0; added CJK 0 on every page; TOTAL added Latin 146 — JSON byte-identical to R4's freeze diff |
| `p8.py extract` | core 150/150, edition 150/150 |
| `p8.py compare` | **CLEAN**, missing=[], extra_count=0, uncertain=[], keydiff=[48, 124, 137, 138] |
| Registry threeway (fresh dumps) | dumped edition registry == shipped `registry.json`; vs core: page/level diffs []; type counts identical across reader languages; keydiff [48, 124, 137, 138, 150] (150 = converted Q150 marker key, never printed) |
| `occlusion_audit.py` (selftest OK) | edition **0 flags**; core 0 flags; NEW vs core 0 |
| `boxtitle_check.py` | 32 titles, 476 body lines, **0 DEFECT, 1 OBSERVE** (P4 inherited `SPEELRONDE 16: NOG ONBEKEND` +40.5 px into blank margin) |
| `spill_sweep.py` | 26 boxes, 137 candidates, **1 SPILL**, 136 OBSERVE — log byte-identical to R4's; the 1 SPILL is the inherited P2 `lijnnummers IC, ICD en S.` +7.77 px, verified on the card: lands on plain white paper, overlaps nothing. (Tool exits 1 when a SPILL exists; the SPILL is inherited, not new.) |
| `style_check.py` (print PDF + svg) | rc=0; P1–P7 min font 11.62 pt, P8 10.12 pt; paper #fbfaf6 present; VOL.4/VOL.5 count 0; CJK visible text 5 chars (`荷兰语周报` masthead); badges 144 total (A2 44 / B1 71 / B2 29), per page 10/15/18/18/18/18/12/35; badge mismatches none; badge non-ASCII none |
| `pdf_edge_scan.py` | 8 pages, **0 TOUCH, 0 NEAR** (min distances ≥35.3 pt) |
| `p8_baseline.py` | last content y_svg 2535.64 ≤ 2560; footer gap 88.36 px; answer font min 10.125 pt; last keys span `38. stembus — stembus =` |
| D2 `eaten_space_scan.py` | print 0 / web 0, sets identical, align ratio 1.0000, 8 intended Latin-CJK spaces |
| `check_ru.py` (full 150-key) | **CHECKS: PASS** — 137 PASS / 2 COMPUTED (Q46 `1981` = 2000−19; Q85 `70` = 41+29) / 10 ADJUDICATED (Q31, Q39, Q40, Q41, Q42, Q59, Q76, Q79, Q97, Q122 — same set as builder/FIX2/R3/R4, evidence verified) / 1 EXEMPT (Q150) / 0 MISS / 0 UNCERTAIN; gloss fails 0; quote fails 0; chart bars [164, 116, 72, 48] PASS; cross-page grounded [32, 33, 45, 77] |
| pdftotext print vs web, `-layout` | **byte-identical** (118,577 B each) |
| pdftotext print vs web, plain | differ by exactly **1 byte**: one blank line at line 10 (same known artifact as R4) |
| Web PDF slimming (`pdfimages -list`) | all 8 images `jpeg` (DCTDecode), 0 FlateDecode images; 591,706 B |

## SHA / size verification

| File | Size | SHA-256 | Expected |
|---|---|---|---|
| `2026-w51-nl-ru.text.md` | 45,763 B | `e8bc47aeceee3db27bd64e37367824bf837196870229f9af2b986317d3a23007` | match ✓ |
| `Lucerna-VOL8.pdf` (print) | 20,908,302 B | `93c019e156081ae11a08b5a4ca48a77316b89bc01bf4937741bcc73b6a7507e6` | match ✓ |
| `Lucerna-VOL8.web.pdf` (web, slimmed) | 591,706 B | `30240546e847282b8484b637f490422cb7a142a3a4ccec0a95d87ddc0f10f398` | match ✓ |
| `ABSTRACT.txt` | 495 B | `9823c544375cbb1967243730cfa7c307d68609ced3ccd320b56d45d7b5b85495` | match ✓ (unchanged) |

SHAs re-checked at the end of the round: unchanged. ABSTRACT.txt content sane
(Russian, VOL.8, 14–20 December 2026, topics, 150 exercises, A2–B2).

## Full text read (fresh, end to end, text.md lines 1–1023)

Read the whole file myself; spot-verified keys against stems beyond `check_ru.py`
(all 150 keys re-checked in the read; no discrepancies found):

- Weekdays all verify against the calendar (Europe/Amsterdam): 7 Dec Mon, 8 Dec Tue,
  12 Dec Sat, 13 Dec Sun, 14 Dec Mon, 15 Dec Tue, 16 Dec Wed, 17 Dec Thu, 18 Dec Fri,
  19 Dec Sat, 20 Dec Sun, 24 Dec Thu, 3 Jan 2027 Sun, 28 Feb 2027 Sun, 4 Jan 2027 Mon,
  1 Nov 2026 Sun, 30 Nov 2026 Mon, 1 Dec 2026 Tue, 4 Dec 2026 Fri, 6 Dec 2026 Sun,
  11 Dec 2026 Fri, 27 Dec 2026 Sun, 30 Dec 2026 Wed, 17 Jan 2027 Sun.
- Top 2000: top 10 Mon 7 Dec 17:00–18:00, full list Mon 14 Dec — P1 IN HET KORT and
  P3 agree; no internal contradiction.
- Standings after round 15: PSV 35, Ajax 32, Twente 30, Heerenveen 30, AZ 27,
  Feyenoord 26 — "Zes clubs, negen punten verschil" (35−26=9) ✓.
- Chart: 41+29+18+12=100 ✓; Q85 41+29=70 ✓; Q46 2000−19=1981 ✓.
- Q81 distinction correct: "Moët Dat Nou" is the best-listened *Dutch* song, not the
  most-streamed overall ("I Just Might") → Niet waar ✓.
- P7 "21 jaar Sinterklaasjournaal" vs P3 "ruim twintig jaar" — consistent.
- VOL.9 mentions are all forward references to next week's issue — correct.
- Q105 spaced colon intact: `content7.py:37` reads `wij + zullen: zullen horen`;
  fullwidth U+FF00–U+FFEF count in text.md = 0.
- `afscheid` 6×, `afsheid` 0× in text.md; double spaces 0; trailing-space lines 0.
- Answers 1–150 all present in text.md; Q150 renders
  `150. ✓ См. образец текста в части H (98 слов)`; model essay 98 words per run.py's
  own count (dashes counted as tokens; 96 without) ✓.

## Completeness sweep (SVG vs text.md) — R4's one genuine omission is gone

Re-ran R4's two sweep scripts against the new text.md. The diff vs R4's sweep
output is exactly the P7 paragraph and nothing else:

- `svg_vs_textmd`: 335 MISSING (R4) → 332 (R5); P7 went 40 → 37 sentences not in
  text.md; the 3 removed lines are exactly the 3 sentences of the fixed paragraph.
- `source_completeness`: the only diff vs R4 is the removal of `content7.py:35`
  from the PRINTED-BUT-NOT-IN-TEXTMD list.
- Every remaining flagged string was verified by hand to be a `note` argument of
  an exercise call (P8 answer note — print-only by design; text.md Answers carries
  keys only) or an `instr=` label (`Перевести на нидерландский`, omitted by design
  everywhere) or furniture/gloss formatting. Zero genuine body-prose omissions remain.

## Cards viewed (all 8, myself, at full resolution 1950×2700)

- **P1** — clean. Masthead, headline, article, agenda, contents, word of the week,
  Binnenhof photo + caption, IN HET KORT, quiz Q7–10. No overflow/overlap.
- **P2** — clean. Spill line verified on white paper; exercises Q11–28 present;
  Westertoren photo + caption.
- **P3** — clean. B word list `lijst · lichtkunstwerken · tijdslot · afscheid ·
  stembus` wholly in col 1; `afscheid` spelled correctly. Exercises Q29–46 present.
  Boat photo + caption.
- **P4** — clean visually. Q48 stem unchanged ("Feyenoord verloor bij Willem II
  met... A. 0–1 · B. 1–0 · C. 1–1"); Q47 stem B. 1–2; Q62 stem unchanged; darts
  paragraph reads `José Marques`; article reads "Feyenoord verloor verrassend met
  1–0 bij hekkensluiter Willem II". `SPEELRONDE 16: NOG ONBEKEND` title extends
  into blank margin (boxtitle OBSERVE, inherited, non-blocking). Exercises Q47–64
  present. 1912 team photo + caption.
- **P5** — clean. Island photo + caption, ZO DOE JE MEE box, gloss box, exercises
  Q65–82 present. B list `dj's · line-up · streamen · reünie · doneren · overleven`
  whole in col 1.
- **P6** — clean. Chart bars 41/29/18/12 with correct widths; cyclists photo +
  caption; `DE FATBIKE IN DRIE KENMERKEN` box; gloss box. C-list
  `minimumleeftijd · identificatieplicht · helmplicht · leverancier` sits whole
  (2 lines) at the top of the col-3 flow, followed by Q93–96 — no orphan, no split.
- **P7** — clean. All 3 levels, PAS OP! clinic (3 items), HET WOORD, BRIEVEN VAN
  LEZERS (Joris letter + disclosure), book photo + caption, ZINNEN VAN DE WEEK
  (8 quotes with Russian translations and page refs, all tight), VOLGENDE WEEK box.
  Q101–112 present. The B1 "Let op: zullen verandert…" paragraph is printed here
  and now also in text.md — the R4 omission is closed.
- **P8** — clean. All sections A–H, Q113–150. Answers block: "48. B —
  «Фейеноорд» — 1:0 на выезде" and "124. B — «Фейеноорд» — 1:0 на выезде"
  (also in the print PDF text layer; zero stale "48. A" / "124. A" anywhere).
  Q47 "47. B — ПСВ выиграл на выезде у АЗ со счётом 2:1", Q62 "62. Niet waar —
  «Фейеноорд» проиграл 0:1" both unchanged. No reflow: last content line still
  `38. stembus — stembus =`, footer clear. Pen/notebook photo above the ANTWOORDEN rule.

## Observations (non-issues, documented, no fix required)

1. **Plain-mode pdftotext differs by one blank line (print 59,354 B vs web 59,353 B).**
   The only difference is a single blank line at line 10 (between `De Lucerna` and the
   CJK masthead line `荷兰语周报`); non-whitespace content is byte-identical and the
   `-layout` extraction is byte-identical (118,577 B each). Same artifact as R4,
   pre-existing, block-segmentation between the two PDF producers at the Latin–CJK
   masthead boundary. No text lost, added, or reordered; no reader-visible effect.
2. **Inherited items, verified still standing, not touched:** P2 spill +7.77 px;
   P4 boxtitle OBSERVE +40.5 px; p8 keydiff [137, 138] (reader-language keys);
   10 adjudicated keys (Q31, Q39–Q42, Q59, Q76, Q79, Q97, Q122); Q105 spaced colon;
   Q150 marker key.
3. **FIX4 follow-up (out of scope, flagged not done):** the same slash-guard class
   could drop paragraphs in OTHER W51 editions. This round only verified nl-ru;
   other editions were not checked or touched per brief.

## What was NOT changed

Nothing in the edition dir was modified except this report. No source, SVG, card,
PDF, registry, or text.md file was edited. No publish, commit, or push. `run.py`,
`check_ru.py`, and the registry dumps ran only in scratch build/core copies; the
rebuilt SVGs were byte-identical to the shipped ones, so the edition is untouched.
The render lock was never claimed (lock dir was empty, no render process running).
The FIX4 scratch tool copy was used read-only; no other tool copy was modified.
