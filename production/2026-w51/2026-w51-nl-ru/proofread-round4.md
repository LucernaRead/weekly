# Proofread round 4 — W51 nl-ru (independent, fresh)

- Edition: `2026-w51-nl-ru` (target NL, reader RU), VOL.8, week 14–20 December 2026
- Agent: independent proofreader, round R4
- Date: 2026-12-09 (UTC)
- Basis: SOP `hidden_files/w51/SOP-2026-w51.md` (read in full); FIX3-LOG.md read first, then
  every claim re-verified from the files — nothing taken on trust.
- Work dirs: edition dir only read (nothing edited there except this report);
  scratch `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-ru-r4-dec08/`
  (build copy + core copy for run.py / check_ru.py / registry dumps; all gate logs).
- Tools: repo tools in `/home/hatch/workspace/weekly-git/tools/` run with
  `tools/venv/bin/python` throughout. No re-render was needed; the render lock was
  never claimed, touched, or waited on (lock dir empty). No commit, push, lint
  `--write`, or index.json edit. No disk-quota failure occurred (45 GB free at start).

**Verdict: NOT FINAL — 1 issue(s).**

## Issue 1 — P7 grammar paragraph missing from `2026-w51-nl-ru.text.md`

- **File:line:** `2026-w51-nl-ru.text.md` — missing paragraph that belongs after the
  P7 B1 gloss line (text.md line ~763, `zullen (будущее время); zullen + инфинитив …`).
  Source: `content7.py:35`.
- **What is wrong:** the printed P7 (SVG `svg/p7-taal.svg` and card `cards/p7-taal.png`,
  B1 column) contains the paragraph

  > Let op: zullen verandert met het onderwerp. Ik zal, jij zult, hij/zij zal, wij zullen,
  > jullie zullen, zij zullen. En in spreektaal zeg je vaak gaan + infinitief:
  > «Morgen ga ik naar de kerstmarkt.»

  The site body export `2026-w51-nl-ru.text.md` does not contain it at all
  (`hij/zij` 0× in text.md, 1× in `svg/p7-taal.svg`; `verandert met het onderwerp`
  0× in text.md). A fresh re-export with the FIX3 export script (`textmd_nl.py`,
  scratch `textmd-r4.md`) reproduces the shipped text.md body byte-for-byte
  except for the Answers section — i.e. the omission is systematic, not a stale file.
- **Root cause (proven with the script's own function):** `textmd_nl.py: is_prose()`
  returns `False` for this paragraph because `hij/zij` trips the D7
  letter-flanked-slash guard (`_path_slash` → True). Removing `hij/zij` makes the
  same paragraph pass. The guard was written to reject path-like strings
  (`assets/x`); a Dutch pronoun pair `hij/zij` is legitimate printed prose.
- **Why it matters:** `text.md` is the edition body the site renders (SOP §9 /
  repo AGENTS.md: titles, paragraphs and exercises in original order, exported from
  source). Website readers miss a grammar note that print readers get. The PDF
  itself is complete and correct; the defect is confined to `text.md`.
- **Fix prescription (do not fix in this round):**
  1. Fix the export script's slash guard (e.g. exempt letter-slash-letter pairs
     that are not path-like, or require a path-shaped context) — fix in the tool,
     not by hand-editing `text.md`.
  2. Re-export `2026-w51-nl-ru.text.md` from the fixed sources with
     `textmd_nl.py` + `append_answers.py`, re-run `--validate`, and confirm the
     new text.md differs from the current one by exactly this one inserted
     paragraph (plus nothing else).
  3. Re-verify: fresh `p8.py` / freeze diff unaffected (PDFs unchanged — no
     re-render, no new PDF SHAs); update the pinned `text` SHA/size in the
     repo md/index.json via the normal insert/lint flow when the edition is
     (re-)inserted.
  4. Sweep: the same guard will drop any future paragraph containing `hij/zij`,
     `en/of`, `zijn/haar`, etc. — check other W51 editions' exports for the same
     class of drop (this edition's systematic source-vs-SVG sweep found only this
     one paragraph; see "Completeness sweep" below).

## FIX3 verification (Q48 / Q124) — all confirmed correct

- Article (text.md:435, P4 card, both PDF text layers): "Feyenoord verloor
  verrassend met 1–0 bij hekkensluiter Willem II." Home-first score: Willem II 1,
  Feyenoord 0 — so option **B (1–0)** is correct; A (0–1) was wrong. FIX3's key
  change A→B is right, and the note "«Фейеноорд» — 1:0 на выезде" matches.
- `content34.py:161` (Q48): key `"B"`, note `"«Фейеноорд» — 1:0 на выезде"` ✓
- `content8.py:39` (Q124): key `"B"`, note `"«Фейеноорд» — 1:0 на выезде"` ✓
- Registry (`registry.json`, re-dumped fresh from sources — identical to shipped):
  Q48 key B / note 1:0; Q124 key B / note 1:0 ✓
- text.md Answers: line 1012 `48. B`, line 1020 `124. B`; no stale `48. A` / `124. A`
  anywhere in text.md ✓
- P8 SVG: `48. B — «Фейеноорд» — 1:0 на выезде`, `124. B — «Фейеноорд» — 1:0 на выезде` ✓
- Print + web PDF text layers: both contain `48. B — «Фейеноорд» — 1:0 на выезде`
  and `124. B — «Фейеноорд» — 1:0 на выезде`; zero `48. A` / `124. A` / `0:1 на выезде` ✓
- Q47 stays B: text.md:1012 `47. B`; registry key B, note "ПСВ выиграл на выезде у АЗ
  со счётом 2:1"; P8 printed `47. B — ПСВ выиграл на выезде у АЗ со счётом 2:1` ✓
  (article: PSV won 1–2 at AZ — away win, home-first 1–2 → B correct).
- Q62 untouched and correct: stem "Feyenoord won met 1–0 van Willem II. Waar of niet
  waar?" (P4 card + text.md:1012), key "Niet waar", note "«Фейеноорд» проиграл 0:1";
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

## Gates run from scratch (all logs in R4 scratch dir)

| Gate | Result |
|---|---|
| SHAs/sizes (see table below) | all 4 match expected post-FIX3 values |
| `run.py` (scratch build copy) | TOTAL 150, 0 `!!` overflow; A2 47 / B1 71 / B2 32; per page 10/18/18/18/18/18/12/38; model essay 98 words |
| SVG reproduction (build copy vs shipped) | 8/8 byte-identical; core copy vs shipped core 8/8 byte-identical |
| `freeze.py baseline` (core) | 8/8 SVGs byte-identical, rc=0; shipped core SVGs unchanged by the run |
| `freeze.py diff --strict-cjk` | rc=0; added CJK 0 on every page; TOTAL added Latin 146 — JSON identical to FIX3's freeze diff |
| `p8.py extract` | core 150/150, edition 150/150 |
| `p8.py compare` | **CLEAN**, missing=[], extra_count=0, uncertain=[], keydiff=[48, 124, 137, 138] |
| Registry threeway (fresh dumps) | dumped edition registry == shipped `registry.json`; vs core: page/level/type diffs []; keydiff [48, 124, 137, 138, 150] (150 = converted Q150 marker key, never printed) |
| `occlusion_audit.py` (selftest OK) | edition **0 flags**; core 0 flags; NEW vs core 0 |
| `boxtitle_check.py` | 32 titles, 476 body lines, **0 DEFECT, 1 OBSERVE** (P4 inherited `SPEELRONDE 16: NOG ONBEKEND` +40.5 px into blank margin) |
| `spill_sweep.py` | 26 boxes, 137 candidates, **1 SPILL**, 136 OBSERVE — the 1 SPILL is the inherited P2 `lijnnummers IC, ICD en S.` +7.77 px, verified on the card: lands on plain white paper, overlaps nothing. (Tool exits 1 when a SPILL exists; the SPILL is inherited, not new.) |
| `style_check.py` (print PDF + svg) | rc=0; P1–P7 min font 11.62 pt, P8 10.12 pt; paper #fbfaf6 present; VOL.4/VOL.5 count 0; CJK visible text 5 chars (`荷兰语周报` masthead); badges 144 total (A2 44 / B1 71 / B2 29), per page 10/15/18/18/18/18/12/35; badge mismatches none; badge non-ASCII none |
| `pdf_edge_scan.py` | 8 pages, **0 TOUCH, 0 NEAR** (min distances ≥35.3 pt) |
| `p8_baseline.py` | last content y_svg 2535.64 ≤ 2560; footer gap 88.36 px; answer font min 10.125 pt; last keys span `38. stembus — stembus =` |
| D2 `eaten_space_scan.py` | print 0 / web 0, sets identical, align ratio 1.0000, 8 intended Latin-CJK spaces |
| `check_ru.py` (full 150-key) | **CHECKS: PASS** — 137 PASS / 2 COMPUTED (Q46 `1981` = 2000−19; Q85 `70` = 41+29) / 10 ADJUDICATED (Q31, Q39, Q40, Q41, Q42, Q59, Q76, Q79, Q97, Q122 — same set as builder/FIX2/R3, evidence verified) / 1 EXEMPT (Q150) / 0 MISS / 0 UNCERTAIN; gloss fails 0; quote fails 0; chart bars [164, 116, 72, 48] PASS; cross-page grounded [32, 33, 45, 77] |
| pdftotext print vs web, `-layout` | **byte-identical** (118,577 B each) |
| pdftotext print vs web, plain | differ by exactly **1 byte**: one blank line (see Observation 1) |
| Web PDF slimming (`pdfimages -list`) | all 8 images `jpeg` (DCTDecode), 0 FlateDecode images; 591,706 B |

## SHA / size verification

| File | Size | SHA-256 | Expected |
|---|---|---|---|
| `2026-w51-nl-ru.text.md` | 45,563 B | `4c63445302e97d708534df2a7fde96e6664993e95d0a8e699441d234e5b62ffb` | match ✓ |
| `Lucerna-VOL8.pdf` (print) | 20,908,302 B | `93c019e156081ae11a08b5a4ca48a77316b89bc01bf4937741bcc73b6a7507e6` | match ✓ |
| `Lucerna-VOL8.web.pdf` (web, slimmed) | 591,706 B | `30240546e847282b8484b637f490422cb7a142a3a4ccec0a95d87ddc0f10f398` | match ✓ |
| `ABSTRACT.txt` | 495 B | `9823c544375cbb1967243730cfa7c307d68609ced3ccd320b56d45d7b5b85495` | match ✓ (unchanged) |

SHAs re-checked at the end of the round: unchanged. ABSTRACT.txt content sane
(Russian, VOL.8, 14–20 December 2026, topics, 150 exercises, A2–B2).

## Full text read (fresh, end to end, text.md lines 1–1021)

Read the whole file myself; spot-verified keys against stems beyond `check_ru.py`
(all 150 keys re-checked in the read; no discrepancies found):

- Weekdays all verify against the calendar (Europe/Amsterdam): 7 Dec Mon, 8 Dec Tue,
  12 Dec Sat, 13 Dec Sun, 14 Dec Mon, 15 Dec Tue, 16 Dec Wed, 17 Dec Thu, 18 Dec Fri,
  19 Dec Sat, 20 Dec Sun, 24 Dec Thu, 3 Jan 2027 Sun, 28 Feb 2027 Sun.
- Top 2000: top 10 Mon 7 Dec 17:00–18:00, full list Mon 14 Dec — P1 IN HET KORT and
  P3 agree; no internal contradiction.
- Standings after round 15: PSV 35, Ajax 32, Twente 30, Heerenveen 30, AZ 27,
  Feyenoord 26 — "Zes clubs, negen punten verschil" (35−26=9) ✓.
- Chart: 41+29+18+12=100 ✓; Q85 41+29=70 ✓; Q46 2000−19=1981 ✓.
- Q81 distinction correct: "Moët Dat Nou" is the best-listened *Dutch* song, not the
  most-streamed overall ("I Just Might") → Niet waar ✓.
- P7 "21 jaar Sinterklaasjournaal" vs P3 "ruim twintig jaar" — consistent.
- VOL.9 mentions (8×) are all forward references to next week's issue — correct.
- Q105 spaced colon intact: `content7.py:37` reads `wij + zullen: zullen horen`;
  fullwidth U+FF00–U+FFEF count in text.md = 0.
- `afscheid` 6×, `afsheid` 0× in text.md; double spaces 0; trailing-space lines 0.
- Answers 1–150 all present in text.md; Q150 renders
  `150. ✓ См. образец текста в части H (98 слов)`; model essay 98 words ✓.

## Cards viewed (all 8, myself)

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
  Q101–112 present. (The B1 "Let op: zullen verandert…" paragraph IS printed here
  — it is the text.md omission in Issue 1, not a print defect.)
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
   `-layout` extraction is byte-identical (118,577 B each). The same 1-byte difference
   exists between the current print PDF and FIX3's pre-slim web PDF, and the slimmed
   web PDF is plain-byte-identical to the pre-slim one — so slimming did not cause it
   and FIX3 did not introduce it. It is a block-segmentation artifact between the two
   PDF producers (CairoSVG print vs webpdf.py) at the Latin–CJK masthead boundary.
   It pre-existed R3's FINAL build (P1 SVG unchanged since then; both renderers
   deterministic). A sibling check shows nl-de (no CJK masthead line) is plain
   byte-identical, confirming the artifact is specific to the CJK furniture line.
   No text is lost, added, or reordered; no reader-visible effect. Not counted as an
   issue; if the pipeline ever needs plain-mode byte identity, the fix belongs in
   webpdf.py, not in this edition.
2. **Inherited items, verified still standing, not touched:** P2 spill +7.77 px;
   P4 boxtitle OBSERVE +40.5 px; p8 keydiff [137, 138] (reader-language keys);
   10 adjudicated keys (Q31, Q39–Q42, Q59, Q76, Q79, Q97, Q122); Q105 spaced colon;
   Q150 marker key.
3. **Completeness sweep (SVG vs text.md):** a systematic source-string sweep
   (498 distinct strings ≥25 chars; `svg_vs_textmd_r4.py`,
   `source_completeness_r4.py`) found exactly one genuine body-prose omission —
   Issue 1. All other "printed but not in text.md" strings are P8 answer notes
   (print-only by design; text.md carries keys only) or per-item `instr=` labels
   (`Заполните`, `Составьте предложение`, `Перевести на русский/нидерландский`),
   which the export omits consistently everywhere by design.

## What was NOT changed

Nothing in the edition dir was modified except this report. No source, SVG, card,
PDF, registry, or text.md file was edited. No publish, commit, or push. `run.py`,
`check_ru.py`, and the registry dumps ran only in scratch build/core copies; the
rebuilt SVGs were byte-identical to the shipped ones, so the edition is untouched.
The render lock was never claimed (lock dir was empty, no render process running).
