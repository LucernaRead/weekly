# WEEKLY-KIT — Le Lucerna · French Weekly VOL.8 · German (de) explanations

- Target language: French (fr); reader native language: German (de); VOL.8, Ausgabe Nr. 8.
- Issue week: Monday 14 December – Sunday 20 December 2026; slug week `2026-w51`; frontmatter week `2026-W51`; weekStart `2026-12-14`, weekEnd `2026-12-20`. Press time: 7 December 2026.
- Masthead: `Le Lucerna`. Format: 8 pages, 1950×2700, 4 columns, footer pairing visible on every page, P1 pairing badge visible.
- Exercises: 150 (P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42), levels A2 51 · B1 76 · B2 23. P8 answers all generated from the registry; printed notes 121/150 (`tools/p8.py extract`, same design as the core). P8 section E is French→French reformulation (core-frozen `stem_e1`–`stem_e5`).
- Word lists: 3 gloss groups + word lists (festival, sport, TV); 8 golden sentences, all verbatim from this issue's P1–P6 (core-verified 8/8, counts 2/3/4/4/2/4/4/2); model text « Mon Noël » 88 words, inside the 80–100 requirement (whitespace split 91 words, same counting as the core). All identical to the core; only the explanation layer is German (de).
- Explanation layer: `expl.py`, 309 keys (key set byte-identical to the fr-en donor; `stem_e1`–`stem_e5` frozen French, byte-identical to the core), all written natively in German (not translated via Chinese or English). `note_wrap` is `half`, gloss prefix is `HINWEIS　`. Furniture from `tools/tables.py furniture de --target fr --week 2026-W51` and the W50 same-pair edition (2026-w50-fr-de); badge `FRANZÖSISCHER TEXT　DEUTSCHE ERKLÄRUNGEN — DIE AUSGABE FÜR DEUTSCHSPRACHIGE LESER`.
- **Proofread round 1 (2026-12-09, full round on the rendered product): FINAL-candidate — 0 issues** (see `proofread-round1.md`; 4 items found across builds r1–r4, all fixed and re-gated).

## 1. Contents

Contents identical to the core (`core-fr` WEEKLY-KIT §1): lead Budget 2027 — 49.3 or the void, deadline Thu 17 December midnight (art. 47); Téléthon 83 819 032 €; Ligue 1 matchday 13, 21 goals, PSG 32 points top; P2 Christmas bonus 15 December (RSA, 152.45–442.11 €), Cofidis survey, school holidays 19 December–4 January, ADP strike warning 17–20 December (a warning, not a strike), flu (Île-de-France + Hauts-de-France epidemic, A(H1N1)pdm09), Strasbourg Christmas market; P3 Fête des Lumières Lyon (5–8 December, 27 works, 20 venues, 14 nationalities), Notre-Dame six Tabouret windows (7 December), Miss France 2027 preview (12 December, 31 candidates), 16 December double feature (Avengers: Doomsday, Dune Part Three); P4 Ligue 1 J13 all 9 scores + table, J14 preview (11–13 December), women's handball Euro (Bleues 30-17 Poland, semi-finals 18 December, final 20 December Katowice), PSG Intercontinental Cup final (16 December, Doha), Coupe de France round of 32; P5 Star Academy (Brieuc out 5 December, 9 pupils left, special prime Friday 11 December), youth grand oral postponed to 15 January 2027, Borloo youth plan expected; P6 budget deep dive (CMP failure 26 November, Senate solemn vote 9 December, 2027 presidential polls Ipsos 3 December / Ifop 27–30 November / Minute News average), 2026 climate (average 15 °C, hottest year on record); P7 language (A2 passé composé / futur simple; B1 superlative / futur simple; B2 « il est prévu que + subjonctif » / « si + conditionnel »; 8 golden sentences; error clinic 4 items; readers' letters column with editor's example + disclosure; VOL.9 teaser); P8 assessment (42 + writing 150 « Mon Noël » + all 150 answers, notes 121/150).

Facts, sources and images (7 public-domain pictures in the layout): see core KIT §3–§4 — not repeated here; nothing changed.

## 2. W50 promises honoured (as in the core)

Identical to core KIT §2: Téléthon total honoured (P1/P2); Ligue 1 J13 honoured (P1/P4); J14 results TO-FILL; Miss France 2027 winner TO-FILL; Senate 9 December vote TO-FILL + 17 December deadline as schedule; Fête des Lumières round-up honoured (attendance TO-FILL); handball final TO-FILL; Star Academy 5 December honoured (P5) + 11 December prime TO-FILL; no real reader letter arrived by press time — P7 carries the editor's example + disclosure (F-MAIL rule: only letters the user sends directly count), promise carried to VOL.9; 2027 presidential polls conditional (Ipsos 3 December / Ifop 27–30 November / Minute News average used, sources + dates given).

## 3. Build and reproduction

Build directory: `production/2026-w51/2026-w51-fr-de/` (copied from the fr-en donor `2026-w51-fr-en`: `*.py` + `assets/`; only `expl.py` replaced with the German layer, `content12.py` restored to the core version — head size 23 for `DER HAUSHALT IN DREI SÄTZEN`, as in W50 fr-de — `render.py` BASE path + print PDF name `La-Lucerna-VOL8-fr-de.pdf`; `svglib.py` `_D5_READER` stays `latin`). Build and gate interpreter: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.

Reproduce:

```bash
cd /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-fr-de
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/*.svg
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py      # -> cards/*.png + La-Lucerna-VOL8-fr-de.pdf (under the shared render lock)
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL8-fr-de.web.tmp.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py La-Lucerna-VOL8-fr-de.web.tmp.pdf La-Lucerna-VOL8-fr-de.web.pdf --quality 80
```

`.text.md` exported from the build sources with the core exporter (`hidden_files/w51/scratch-core-fr-dec07/export_fr_w51.py`, header `Le Lucerna　FRANZÖSISCHE WOCHENZEITUNG VOL.8` / `Woche vom 14. bis 20. Dezember 2026　150 Übungen　A2–B2　Text auf Französisch　Erklärungen auf Deutsch`): `2026-w51-fr-de.text.md`, 51,732 bytes, 550 entries, 150 exercises. The exporter was used directly (no `append_answers.py` — the fr exporter writes the whole file; item 150 verified intact after every export: `150. Offene Frage — Punkte im Schreibkasten, Modelltext gegenüber (Bewertet nach den verlangten Punkten)`).

Deliverables (final build r4, rendered 2026-12-10 00:41 UTC, lock claimed and released by trap; `run.py` rc=0, `render.py` rc=0, `webpdf.py` rc=0):
- Print PDF: `La-Lucerna-VOL8-fr-de.pdf` — 14,719,829 bytes, SHA-256 `cad685d8e666ca4af1b716ee5ef320a69f783364331a0a3107a73a0fbb6182b4`, 8 pages, 1462.5 × 2025 pts.
- Web PDF: `La-Lucerna-VOL8-fr-de.web.pdf` — 385,596 bytes (< 7 MB), SHA-256 `1153ba48e5574c164dd6a3d836653a890c0fc4cbea55427d93a95b0e9629c08e`, 8 pages; print/web pdftotext byte-identical (52,023 bytes each). Slimmed, see `SLIM-LOG.md`.
- `.text.md`: `2026-w51-fr-de.text.md`, 51,732 bytes, SHA-256 `a45a1dca7e2be9b5bae8fd1a5ded81bb8dfe133139a469ea7b83d0148fab2230` (550 entries, 150 exercises, answers 1–150 present).
- `ABSTRACT.txt`: one line of German, no ASCII double quotes. 330 bytes, SHA-256 `6ebc98bde6d9319e3f5dc2373e5b921bfbc29a38fd8037ed10275ae635069635`.

## 4. Gate outputs (measured, final build r4)

- `run.py` (build r4): exit 0, zero `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`; TOTAL 150 (by page 10/15/18/18/17/18/12/42; by level A2 51 · B1 76 · B2 23). Flow ends: P1-headline 1794/1812; P1-budget 2208/2300; P1-quiz 2527/2560; P2-feature 1207/1540; P2-ex 2540/2560; P3-main 2514/2560; P4-main 1803/2560; P4-micro 2441/2560; P5-main 1399/2560; P6-deep 1133/1300; P6-ex 2555/2560 (5 px margin, tight but green — same as core; do not add lines to P6-ex); P6-opinion 1248/1300; P6-micro 2168/2560; P7-A2/B1/B2/outils 920/882/1052/963 (bottom 1150); P7-phrases 1637/1830; P7-clinic 2119/2268; P8-battery 1356/1485; P8-keys 2116/2560 (Atget image placed at y=2126).
- `tools/freeze.py diff` vs core: added CJK 27, **all U+3000** (the furniture separator, same as core furniture); added Latin strings 496 — adjudicated: every added fragment traces to the German explanation layer or the German `.text.md` (the only 24 fragments absent from `.text.md` are the German footer/page-line furniture: `ERKLÄRUNGEN AUF DEUTSCH`, `Seite N von 8`, `TEXT AUF FRANZÖSISCH`); every removed fragment traces to the French explanation layer or the core `.text.md` (the only 24 absent are the French footer/page-line furniture). No unexplained French/CJK additions. (`freeze-diff.json` in scratch.)
- `tools/p8.py extract --total 150`: printed notes 121/150 (design value). `p8.py compare` vs core: **CLEAN** (`missing=[]`, `extra_count=0`, `keydiff=[150]` — #150 is the translated writing label).
- `tools/occlusion_audit.py`: **0 flags** (selftest 6 classes all fired, clean controls silent). Initial r2 run had 2 real flags (P6 chart_note overflow) — fixed, re-run 0 flags.
- `checks.py` (edition self-checks: 8 golden sentences verbatim with core-identical counts, badge, footer VOL.8 ×8, no literal TO-FILL/week codes/`cover`/TODO in SVG text, `Seite N von 8` on all 8 pages): PASS.
- Print vs web text layer: byte-identical (52,023 bytes each; `pdftotext`, one explicit input file each).
- Web PDF slimming: `flate_to_jpeg.py --quality 80`, 1,324,486 B -> 385,596 B; pdfimages 7/7 jpeg, pikepdf 7/7 DCTDecode; render diff (pdftoppm 100 dpi, pre-slim web vs slimmed web) worst 0.000204 (P1), all ≤ 0.0005. See `SLIM-LOG.md`.
- P8 minimum font size: 11.25 pt print and web (PyMuPDF; SOP §1.1 target 11.25 pt).

## 5. Fix record

- **HEAD TOO WIDE (build r1 → r2)**: `head_outils` `BOÎTE À OUTILS　WERKZEUGKASTEN` too wide at 27 pt → `WERKZEUGKASTEN` (W50 fr-de convention). Rebuilt: 0 warnings.
- **P8 Atget NOSPACE (build r1 → r2)**: keys ended y=2194, Atget slot test failed, photo missing. Shortened 25 German P8 notes + the writing key (meanings unchanged; e.g. `n_comp1` → `Prämie: 152,45–442,11 €`). Rebuilt r2: keys end y=2116, Atget placed. No answer key changed.
- **P6 chart_note overflow (build r2 → r3, occlusion audit)**: German single-line note ran past the chart box into MICRO-DRILLS (LINEX + TEXTX). `chart_note` → `Die Abstimmung vom 9. Dezember und die Entscheidung vom 17. Dezember folgen.` Rebuilt r3: audit 0 flags.
- **P5 bridge_match5 widow (build r3 → r4, visual card check)**: `Ordne jedes Fernsehwort seiner Definition zu.` wrapped, orphaning `zu.` at the top of column 3. `bridge_match5` → `Ordne die TV-Wörter den Definitionen zu.` (one line). Rebuilt r4: widow gone, P5 card re-viewed clean. `.text.md` re-exported; item 150 re-verified intact.

## 6. Notes carried over (not defects)

- P8 printed notes 121/150: `PRINT_NOTES` design (29 questions have no parenthetical note but all answers print), identical to the core.
- P8 answer notes are the short form (slot-length limit; the fan-out notes keep the key word/date/number); answer keys themselves are byte-identical to the core (p8.py compare CLEAN except #150 translated label).
- Frozen facts (core FINAL, fan-out must not change): CMP failure 26 November, Ligue 1 J13 results as honoured; Téléthon total, J14 results, Miss France 2027 winner, Senate 9 December vote follow-up, Fête des Lumières round-up, women's handball Euro final, Star Academy 5/11 December primes as planned / VOL.8-pointing.
- TO-FILL: 9 items, core KIT §9 (Senate 9 December vote; Ligue 1 J14 results; Miss France winner; Star Academy 11 December prime; handball semi-finals/final; PSG Doha final; budget decision 17 December; Coupe de France round of 32; Fête des Lumières 2026 attendance). No literal `TO-FILL` string in the SVGs, `.text.md`, or printed text (grep 0).
- P2 weather box: the core's TO-FILL carried over verbatim; no temperatures invented.
- F-MAIL: P7 carries the editor's example + disclosure (no real letter arrived by press time); no reader letter invented.
- P6-ex only 5 px margin (core design, tight but green); P2-ex 2540/2560 likewise tight — fill round must not add lines to these flows.
- P7 Vaugelas image slot: `.text.md` exporter stub-insert applied (same as core exporter).
- P2 feature-flow whitespace below the flu paragraph is the core layout (feature ends y=1207/1540), not a defect.

## 7. Proofread

See `proofread-round1.md` (full round on the rendered product, 2026-12-09/10): 0 issues found in the final round.

**Verdict: FINAL-candidate — 0 issues.**
