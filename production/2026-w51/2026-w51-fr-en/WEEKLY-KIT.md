# WEEKLY-KIT — Le Lucerna · French Weekly VOL.8 · English (en) explanations

- Target language: French (fr); reader native language: English (en); VOL.8, Issue No. 8.
- Issue week: Monday 14 December – Sunday 20 December 2026; slug week `2026-w51`; frontmatter week `2026-W51`; weekStart `2026-12-14`, weekEnd `2026-12-20`. Press time: 7 December 2026.
- Masthead: `Le Lucerna`. Format: 8 pages, 1950×2700, 4 columns, footer pairing visible on every page, P1 pairing badge visible.
- Exercises: 150 (P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42), levels A2 51 · B1 76 · B2 23. P8 answers all generated from the registry; printed notes 121/150 (`tools/p8.py extract`, same design as the core). P8 section E is French→French reformulation (core-frozen `stem_e1`–`stem_e5`).
- Word lists: 3 gloss groups + word lists (festival, sport, TV); 8 golden sentences, all verbatim from this issue's P1–P6 (core-verified 8/8, counts 2/3/4/4/2/4/4/2 incl. P7 lesson + phrases-box repeats); model text « Mon Noël » 88 words, inside the 80–100 requirement (whitespace split 91 words, same counting as the core). All identical to the core; only the explanation layer is English (en).
- Explanation layer: `expl.py`, 309 keys, all written natively in English (not translated via Chinese); the 5 `stem_e1`–`stem_e5` keys are frozen French reformulation stems, byte-identical to the core. `note_wrap` is `half`, gloss prefix is `NOTE　`. Furniture follows the W50 same-pair edition (2026-w50-fr-en); badge `TEXT IN FRENCH　EXPLANATIONS IN ENGLISH — THE EDITION FOR ENGLISH-SPEAKING READERS`.
- **Proofread round 1 (2026-12-07, full round on the rendered product):
  FINAL — 0 issues** (see `proofread-round1.md`).

## 1. Contents

Contents identical to the core (`core-fr` WEEKLY-KIT §1): lead Budget 2027 — 49.3 or the void, deadline Thu 17 December midnight (art. 47); Téléthon 83 819 032 €; Ligue 1 matchday 13, 21 goals, PSG 32 points top; P2 Christmas bonus 15 December (RSA, 152.45–442.11 €), Cofidis survey, school holidays 19 December–4 January, ADP strike warning 17–20 December (a warning, not a strike), flu (Île-de-France + Hauts-de-France epidemic, A(H1N1)pdm09), Strasbourg Christmas market; P3 Fête des Lumières Lyon (5–8 December, 27 works, 20 venues, 14 nationalities), Notre-Dame six Tabouret windows (7 December), Miss France 2027 preview (12 December, 31 candidates), 16 December double feature (Avengers: Doomsday, Dune Part Three); P4 Ligue 1 J13 all 9 scores + table, J14 preview (11–13 December), women's handball Euro (Bleues 30-17 Poland, semi-finals 18 December, final 20 December Katowice), PSG Intercontinental Cup final (16 December, Doha), Coupe de France round of 32; P5 Star Academy (Brieuc out 5 December, 9 pupils left, special prime Friday 11 December), youth grand oral postponed to 15 January 2027, Borloo youth plan expected; P6 budget deep dive (CMP failure 26 November, Senate solemn vote 9 December, 2027 presidential polls Ipsos 3 December / Ifop 27–30 November / Minute News average), 2026 climate (average 15 °C, hottest year on record); P7 language (A2 passé composé / futur simple; B1 superlative / futur simple; B2 « il est prévu que + subjonctif » / « si + conditionnel »; 8 golden sentences; error clinic 4 items; readers' letters column with editor's example + disclosure; VOL.9 teaser); P8 assessment (42 + writing 150 « Mon Noël » + all 150 answers, notes 121/150).

Facts, sources and images (7 public-domain pictures in the layout): see core KIT §3–§4 — not repeated here; nothing changed.

## 2. W50 promises honoured (as in the core)

Identical to core KIT §2: Téléthon total honoured (P1/P2); Ligue 1 J13 honoured (P1/P4); J14 results TO-FILL; Miss France 2027 winner TO-FILL; Senate 9 December vote TO-FILL + 17 December deadline as schedule; Fête des Lumières round-up honoured (attendance TO-FILL); handball final TO-FILL; Star Academy 5 December honoured (P5) + 11 December prime TO-FILL; no real reader letter arrived by press time — P7 carries the editor's example + disclosure (F-MAIL rule: only letters the user sends directly count), promise carried to VOL.9; 2027 presidential polls conditional (Ipsos 3 December / Ifop 27–30 November / Minute News average used, sources + dates given).

## 3. Build and reproduction

Build directory: `production/2026-w51/2026-w51-fr-en/` (copied from core `core-fr`: `*.py` + `assets/`; only `expl.py` replaced, `svglib.py` `_D5_READER` `cjk` → `latin`, `render.py` BASE path + print PDF name `La-Lucerna-VOL8-fr-en.pdf`; `content12.py` one title-size patch, see §5). Build and gate interpreter: `~/workspace/weekly-git/tools/venv/bin/python`.

Reproduce:

```bash
cd ~/workspace/weekly-git/production/2026-w51/2026-w51-fr-en
~/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/*.svg (run ONLY in a scratch copy; never in the edition dir)
~/workspace/weekly-git/tools/venv/bin/python render.py      # -> cards/*.png + La-Lucerna-VOL8-fr-en.pdf (under the shared render lock)
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL8-fr-en-web.pdf
```

`.text.md` exported from the build sources with the core exporter (`hidden_files/w51/scratch-core-fr-dec07/export_fr_w51.py`, header `Le Lucerna　FRENCH WEEKLY VOL.8` / `Week of 14–20 December 2026　150 exercises　A2–B2　Text in French　Explanations in English`): `2026-w51-fr-en.text.md`, 50,996 bytes, 550 entries, 150 exercises.

Deliverables (rendered 2026-12-07 17:57–17:59 UTC, lock claimed 17:57:38Z, released 17:59:08Z; `render.py` rc=0, `webpdf.py` rc=0):
- Print PDF: `La-Lucerna-VOL8-fr-en.pdf` — 14,715,532 bytes, SHA-256 `cb7062c95fcab65082a9bd5a2260c72100f4fb96f7a21209c006ebd1c7aed178`, 8 pages, 1462.5 × 2025 pts.
- Web PDF: `La-Lucerna-VOL8-fr-en.web.pdf` — 1,320,178 bytes (< 7 MB), SHA-256 `972a835a343f9dc367296f26ab61168c47ec2af77100463e616651216fb6734a`, 8 pages; print/web pdftotext byte-identical (51,144 bytes each).
- `.text.md`: `2026-w51-fr-en.text.md`, 50,996 bytes, SHA-256 `69b627d71b7054234951ce6f8ef64ac11fe324941605e98c1ab92e8f5121facd` (550 entries, 150 exercises, answers 1–150 present).
- `ABSTRACT.txt`: one line of English, no ASCII double quotes (practice framing, never news framing). SHA-256 `5338bdcefceb5031404d50f7c82a94ce538cc3528912175b6a4a31e2eaeca5c3`.

## 4. Gate outputs (measured)

- `run.py` (build2, scratch copy): exit 0, zero `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`; TOTAL 150 (by page 10/15/18/18/17/18/12/42; by level A2 51 · B1 76 · B2 23). Flow ends: P1-headline 1794/1812; P1-budget 2208/2300; P1-quiz 2527/2560; P2-feature 901/1540; P2-ex 2540/2560; P3-main 2415/2560; P4-main 1803/2560; P4-micro 2441/2560; P5-main 1429/2560; P6-deep 1103/1300; P6-ex 2555/2560 (5 px margin, tight but green — same as core; do not add lines to P6-ex); P6-opinion 1188/1300; P6-micro 2168/2560; P7-A2/B1/B2/outils 920/882/1052/963 (bottom 1150); P7-phrases 1665/1830; P7-clinic 2119/2268; P8-battery 1356/1485; P8-keys 2096/2560 (inside the 2560 guide, measured on the rendered card).
- `tools/freeze.py baseline`: **8/8 SVGs byte-identical** (`freeze.log`).
- `tools/p8.py extract --total 150`: printed notes 121/150 (design value). `p8.py compare` vs core: **CLEAN** (`missing=[]`, `extra_count=0`, `keydiff=[150]` — #150 is the translated writing label).
- `tools/occlusion_audit.py`: **0 flags** (selftest 6 classes all fired, clean controls silent).
- `checks.py` (edition self-checks: 8 golden sentences verbatim with core-identical counts, badge, footer VOL.8 ×8, no literal TO-FILL/week codes/`cover`/TODO in SVG text, `Page N of 8` on all 8 pages): PASS (run in the scratch build copy).
- Registry three-way check (`three_way_check.py` in scratch): (a) registry keys vs core 149/150 identical — #150 alone differs, and it is the translated writing label (`writing_key`), not an answer key; (b) registry vs printed P8 keys 150/150 (prefix check; see proofread-round1.md §C for why exact equality is proven by `p8.py compare` instead); (c) key-in-article check clean. Ex. 71 key `Dune` unchanged vs core. THREE_WAY PASS.
- Print vs web text layer: byte-identical (51,144 bytes each; `pdftotext`, one explicit input file each).
- P8 minimum font size: 11.25 pt print and web (PyMuPDF; SOP §1.1 target 11.25 pt).

## 5. Fix record

- **HEAD TOO WIDE (build 1 → build 2)**: `head_budget3` English heading `THE BUDGET IN THREE SENTENCES` too wide at 23 pt → `content12.py:127` size 23 → 21 pt (same fix as W50 same-pair edition). Rebuilt in the scratch copy: 0 overflows. No other content-file change vs the core.
- P8-keys flow end 2096/2560 on build 2 (core: 2155/2560) — English notes shorter; inside the guide.

## 6. Notes carried over (not defects)

- P8 printed notes 121/150: `PRINT_NOTES` design (29 questions have no parenthetical note but all answers print), identical to the core.
- P8 answer notes are the short form (slot-length limit; the core French notes were short phrases, the fan-out notes keep the key word/date/number); answer keys themselves are byte-identical to the core (three-way check (a) 149/150 + #150 translated label).
- Frozen facts (core FINAL, fan-out must not change): CMP failure 26 November, Ligue 1 J13 results as honoured; Téléthon total, J14 results, Miss France 2027 winner, Senate 9 December vote follow-up, Fête des Lumières round-up, women's handball Euro final, Star Academy 5/11 December primes as planned / VOL.8-pointing.
- TO-FILL: 9 items, core KIT §9 (Senate 9 December vote; Ligue 1 J14 results; Miss France winner; Star Academy 11 December prime; handball semi-finals/final; PSG Doha final; budget decision 17 December; Coupe de France round of 32; Fête des Lumières 2026 attendance). No literal `TO-FILL` string in the SVGs, `.text.md`, or printed text (grep 0).
- P2 weather box: the core's TO-FILL carried over verbatim; no temperatures invented.
- F-MAIL: P7 carries the editor's example + disclosure (no real letter arrived by press time); no reader letter invented.
- P6-ex only 5 px margin (core design, tight but green); P2-ex 2540/2560 likewise tight — fill round must not add lines to these flows.
- P7 Vaugelas image slot: `.text.md` exporter stub-insert applied (same as core exporter).

## 7. Proofread

See `proofread-round1.md` (full round on the rendered product, 2026-12-07): 0 issues found.

**Verdict: FINAL — 0 issues.**
