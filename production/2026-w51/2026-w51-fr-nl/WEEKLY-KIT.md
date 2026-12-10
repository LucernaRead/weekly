# WEEKLY-KIT — Le Lucerna · French Weekly VOL.8 · Dutch (nl) explanations

- Target language: French (fr); reader native language: Dutch (nl); VOL.8, N. 8.
- Issue week: Monday 14 December – Sunday 20 December 2026; slug week `2026-w51`; frontmatter week `2026-W51`; weekStart `2026-12-14`, weekEnd `2026-12-20`. Press time: 7 December 2026.
- Masthead: `Le Lucerna`. Format: 8 pages, 1950×2700, 4 columns, footer pairing visible on every page, P1 pairing badge visible.
- Exercises: 150 (P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42), levels A2 51 · B1 76 · B2 23. P8 answers all generated from the registry; printed notes 121/150 (`tools/p8.py extract`, same design as the core). P8 section E is French→French reformulation (core-frozen `stem_e1`–`stem_e5`).
- Word lists: 3 gloss groups + word lists (festival, sport, TV); 8 golden sentences, all verbatim from this issue's P1–P6 (core-verified 8/8, counts 2/3/4/4/2/4/4/2); model text « Mon Noël » 88 words, inside the 80–100 requirement. All identical to the core; only the explanation layer is Dutch (nl).
- Explanation layer: `expl.py`, 309 keys (key set and order identical to the core and to fr-en; `stem_e1`–`stem_e5` frozen French, byte-identical to the core), all written natively in Dutch (not translated via another language), 0 CJK characters. Furniture from `tools/tables.py furniture nl --target fr --week 2026-W51` (badge `TEKSTEN IN HET FRANS　UITLEG IN HET NEDERLANDS — DE EDITIE VOOR NEDERLANDSTALIGE LEZERS`, footer `Le Lucerna　FRANS WEEKBLAD VOL.8　TEKSTEN IN HET FRANS　UITLEG IN HET NEDERLANDS`, page line `Pagina {n} van 8`, gloss prefix `Uitleg — `), plus W50 same-pair edition `2026-w50-fr-nl` conventions (`vol_line` `VOL. 8　NR. 8`, `strapline_mid` `HEBDOMADAIRE EN FRANÇAIS　ELKE WEEK, HET ECHTE LEVEN`, headings French + Dutch or Dutch-only per the W51 fr-ko pattern).
- **Dutch (Latin reader, no CJK font issue):** `svglib.py` is byte-identical to the fr-en donor (Latin reader, `_D5_READER="latin"`); no CJK TTC face selection. Freeze diff vs core: 16 added CJK characters, all U+3000 (fullwidth-space separators inside heading strings) — 0 Han/Kana/Hangul in the rendered product.
- **Proofread round 1 (2026-12-10, full round on the rendered product): FINAL — 0 issues.** (see `proofread-round1.md`).

## 1. Contents

Contents identical to the core (`core-fr` WEEKLY-KIT §1): lead Budget 2027 — 49.3 or the void, deadline Thu 17 December midnight (art. 47); Téléthon 83 819 032 €; Ligue 1 matchday 13, 21 goals, PSG 32 points top; P2 Christmas bonus 15 December (RSA, 152.45–442.11 €), Cofidis survey, school holidays 19 December–4 January, ADP strike warning 17–20 December (a warning, not a strike), flu (Île-de-France + Hauts-de-France epidemic, A(H1N1)pdm09), Strasbourg Christmas market; P3 Fête des Lumières Lyon (5–8 December, 27 works, 20 venues, 14 nationalities), Notre-Dame six Tabouret windows (7 December), Miss France 2027 preview (12 December, 31 candidates), 16 December double feature (Avengers: Doomsday, Dune Part Three); P4 Ligue 1 J13 all 9 scores + table, J14 preview (11–13 December), women's handball Euro (Bleues 30-17 Poland, semi-finals 18 December, final 20 December Katowice), PSG Intercontinental Cup final (16 December, Doha), Coupe de France round of 32; P5 Star Academy (Brieuc out 5 December, 9 pupils left, special prime Friday 11 December), youth grand oral postponed to 15 January 2027, Borloo youth plan expected; P6 budget deep dive (CMP failure 26 November, Senate solemn vote 9 December, 2027 presidential polls Ipsos 3 December / Ifop 27–30 November / Minute News average), 2026 climate (average 15 °C, hottest year on record); P7 language (A2 passé composé / futur simple; B1 superlative / futur simple; B2 « il est prévu que + subjonctif » / « si + conditionnel »; 8 golden sentences; error clinic 4 items; readers' letters column with editor's example + disclosure; VOL.9 teaser); P8 assessment (42 + writing 150 « Mon Noël » + all 150 answers, notes 121/150).

Facts, sources and images (7 public-domain pictures in the layout): see core KIT §3–§4 — not repeated here; nothing changed.

## 2. W50 promises honoured (as in the core)

Identical to core KIT §2: Téléthon total honoured (P1/P2); Ligue 1 J13 honoured (P1/P4); J14 results TO-FILL; Miss France 2027 winner TO-FILL; Senate 9 December vote TO-FILL + 17 December deadline as schedule; Fête des Lumières round-up honoured (attendance TO-FILL); handball final TO-FILL; Star Academy 5 December honoured (P5) + 11 December prime TO-FILL; no real reader letter arrived by press time — P7 carries the editor's example + disclosure (F-MAIL rule: only letters the user sends directly count), promise carried to VOL.9; 2027 presidential polls conditional (Ipsos 3 December / Ifop 27–30 November / Minute News average used, sources + dates given).

## 3. Build and reproduction

Build directory: `production/2026-w51/2026-w51-fr-nl/` (copied from core `core-fr`: `*.py` + `assets/`; only `expl.py` replaced with the Dutch layer, `render.py` BASE path + print PDF name `La-Lucerna-VOL8-fr-nl.pdf`; `checks.py` copied from the fr-en donor — it does not exist in core-fr — and adapted to the Dutch badge/footer/page lines). Build and gate interpreter: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.

Reproduce:

```bash
cd /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-fr-nl
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/*.svg
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py      # -> cards/*.png + La-Lucerna-VOL8-fr-nl.pdf (under the shared render lock)
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL8-fr-nl-web.tmp.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py La-Lucerna-VOL8-fr-nl-web.tmp.pdf La-Lucerna-VOL8-fr-nl-web.pdf --quality 80
```

`.text.md` exported from the build sources with the core exporter (`hidden_files/w51/scratch-core-fr-dec07/export_fr_w51.py`, header `Le Lucerna　FRANS WEEKBLAD VOL.8` / `Week of 14–20 December 2026　150 exercises　A2–B2　Text in French　Explanations in Dutch`): `2026-w51-fr-nl.text.md`, 51,555 bytes, 550 entries, 150 exercises. The exporter was used directly (no `append_answers.py` — it has a fullwidth `（` detection bug that can corrupt item 150; the exporter writes the whole file; item 150 verified intact: "150. Open vraag — de punten staan in het schrijfkader, het model in het kader ernaast (Beoordeeld op de punten)").

Deliverables (build r4, final, rendered 2026-12-10 ~07:33 UTC — see §5):
- Print PDF: `La-Lucerna-VOL8-fr-nl.pdf` — 14,716,161 bytes, SHA-256 `fa3008b38ac9e8f07e8391a5c05f91afd2ae6d8429e579b5a6bfd1a5a357a5dd`, 8 pages, 1462.5 × 2025 pts. (Not shipped in the commit per the file-set rule; kept as the render master.)
- Web PDF: `La-Lucerna-VOL8-fr-nl-web.pdf` — 381,906 bytes (< 7 MB), SHA-256 `ff8f0e7571284e8eb95a5efd8ab30113b2ac1f959c88411518eb5257f0c399d5`, 8 pages; print/web pdftotext byte-identical (51,794 bytes each). Slimmed, see `SLIM-LOG.md`.
- `.text.md`: `2026-w51-fr-nl.text.md`, 51,555 bytes, SHA-256 `49de79b0766cbb03d47750408b3f42cc78de37280bd4ded860decb404b0df2b8` (550 entries, 150 exercises, answers 1–150 present).
- `ABSTRACT.txt`: one line of Dutch, no ASCII double quotes. 328 bytes, SHA-256 `52dab932fe961b711be8d6cfb0c59627562db542c4731707c6efc636cfead1f2` — unchanged across all builds.

## 4. Gate outputs (measured, build r4)

- `run.py` (build r4): exit 0, zero `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`; TOTAL 150 (by page 10/15/18/18/17/18/12/42; by level A2 51 · B1 76 · B2 23). Flow ends: P7-B1 882/2560 (Vaugelas slot y0=898), P8-battery 1356/1485, P8-keys 2135.5/2560 (Atget image placed at y=2145.5, fits the ≤2170 limit with 34.5 px margin).
- `tools/freeze.py diff` vs core-fr: TOTAL added CJK characters 16 (all U+3000, fullwidth-space separators in heading strings) / added Latin strings 500 — the Dutch explanation layer (expected; "unexpected" here only means added vs core).
- `tools/p8.py extract --total 150`: printed notes 121/150 (design value 121). `p8.py compare` vs core: **CLEAN** (`missing=[]`, `extra_count=0`, `keydiff=[150]` — #150 is the translated writing label).
- `tools/occlusion_audit.py`: **0 flags** (selftest 6 classes all fired, clean controls silent).
- `checks.py` (edition self-checks: 8 golden sentences verbatim with core-identical counts, badge, footer VOL.8 ×8, no literal TO-FILL/week codes/`cover`/TODO in SVG text, `Pagina {n} van 8` on all 8 pages): PASS.
- Registry three-way check (`three_way_check.py` in scratch, adapted from the preserved fr-ko copy): (a) registry keys vs core 149/150 identical — #150 alone differs, and it is the translated writing label (`writing_key`), not an answer key; (b) registry vs printed P8 keys 150/150 parsed, 149/150 exact (only #150 short label); (c) key-in-article check 28 checked, 0 missing. Ex. 71 key `Dune` unchanged vs core. THREE_WAY PASS.
- Print vs web text layer: byte-identical (51,794 bytes each; `pdftotext`, one explicit input file each).
- Web PDF slimming: `flate_to_jpeg.py --quality 80`, 1,320,796 B -> 381,906 B; pdfimages 7/7 jpeg, pikepdf 7/7 DCTDecode; render diff (PyMuPDF 100 dpi, pre-slim web vs slimmed web) worst 0.000206, all ≤ 0.0005. See `SLIM-LOG.md`.
- P8 minimum font size: 11.25 pt print and web (PyMuPDF; SOP §1.1 target 11.25 pt).
- **Fonts (print PDF, `pdffonts` via webpdf.py log): Latin Newsreader/Newsreader-Sans + DejaVuSans/UnifrakturMaguntia; CJK faces are the webpdf subset stubs only (LucernaNotoSerifCJKSC etc., 18–24 KB each) — no CJK text in the edition.** No reader-locale font issue (Latin reader).

## 5. Fix record

- **r1 → r2 (build)**: `run.py` exit 0, TOTAL 150, but 4 warnings — `HEAD TOO WIDE` ×3 (P6-micro `head_comp6`, P7-outils `head_outils`, P7-clinic `head_clinic`) and `P8 ATGET NOSPACE` (keys end 2174.5, 4.5 px over the 2170 limit). Fix: 23 `expl.py` edits — `head_comp6` → `DE VERGELIJKENDE TRAP`, `head_clinic` → `FOUTENKLINIEK` (both now fit) plus other note/heading shortenings. Two warnings remained (see r2→r3). An exact P8-keys simulator was built alongside (`sim_keys.py` in scratch, replays the real `Flow`/`wrap()` code path; with TOP=1860 it reproduces the real build exactly) and used to design the r3 fix.
- **r2 → r3 (build)**: 2 warnings remained — `HEAD TOO WIDE [P7-outils]: BOÎTE À OUTILS　GEREEDSCHAP` (measured 487.1 px vs column width 422.5 px at 27 pt bold sans; `BOÎTE À OUTILS` alone is 235.6 px and fits; W50 fr-nl used the same over-wide string) and `P8 ATGET NOSPACE` (keys end 2174.5, 4.5 px over the 2170 limit). Fix: 20 P8 tail-note shortenings (exercises 95–150, designed after r2 and simulation-verified first with `sim_keys.py` — predicted 2135.5, real build 2135.5 exactly) + `head_outils` → `BOÎTE À OUTILS` (French only, the core's own form — the clean fix given the width measurement). Build r3: exit 0, zero warnings, P8 keys 2135.5, Atget placed.
- **r3 → r4 (gates)**: occlusion audit found 3 `[EDGE]` flags — Dutch heading second parts past the right page edge (P3 `DATA OM TE ONTHOUDEN` ink to x=2035.2, P4 `SPORT IN CIJFERS` to x=2019.7, P4 `SPORTWOORDEN` to x=1961.0; page edge 1950). Root cause: these headings render as one line (French + fullwidth space + Dutch) from x=1461.5, budget 488.5 px at 23 pt bold — the Dutch parts were too long. Fix (in-map, measured with the renderer's `text_w` first): `head_dates3` → `DATES À RETENIR　DATA` (314.8 px), `head_chiffres` → `LES CHIFFRES DU SPORT　CIJFERS` (436.0 px), `head_mots_tennis` → `LES MOTS DU SPORT　SPORT` (365.6 px). Build r4: exit 0, zero warnings, P8 keys 2135.5, occlusion 0 flags, all other gates re-green. Only p3/p4 changed.
- All fixes were simulation-first with the renderer's own `wrap()`/`text_w`, then rebuilt, re-rendered, and re-gated (occlusion 0, p8 CLEAN, checks PASS, three-way PASS, freeze totals tracked per round: CJK 16 / Latin 500 — the heading fixes changed only 3 Latin strings).
- **P5 `cine_note` (preempted, not a fix round)**: written date-last from the first draft — `« Avengers: Doomsday » en « Dune: troisième partie », vanaf woensdag 16 december in de bioscoop.` — to preempt the orphaned-`».` defect class fixed in fr-ko r5→r6. Verified visually on the P5 card: no orphan.

## 6. Notes carried over (not defects)

- P8 printed notes 121/150: `PRINT_NOTES` design (29 questions have no parenthetical note but all answers print), identical to the core.
- P8 answer notes are the short form (slot-length limit; the core French notes were short phrases, the fan-out notes keep the key word/date/number); answer keys themselves are byte-identical to the core (three-way check (a) 149/150 + #150 translated label).
- P8 section headers A/B/E (`TEXTE À TROUS`, `CHOIX MULTIPLE`, `REFORMULATION`) are hardcoded French in `content8.py` — the same in every edition including fr-en (verified against the fr-en P8 render); the reader-language words appear beside them where `expl.py` supplies them (`C LECTURE Lezen`, `D PHRASES Zinnen`, `F LES MOTS De woorden`, `G DIALOGUE Dialoog`, `H ÉCRITURE Schrijven`, `MODÈLE Model`).
- Frozen facts (core FINAL, fan-out must not change): CMP failure 26 November, Ligue 1 J13 results as honoured; Téléthon total, J14 results, Miss France 2027 winner, Senate 9 December vote follow-up, Fête des Lumières round-up, women's handball Euro final, Star Academy 5/11 December primes as planned / VOL.8-pointing.
- TO-FILL: 9 items, core KIT §9 (Senate 9 December vote; Ligue 1 J14 results; Miss France winner; Star Academy 11 December prime; handball semi-finals/final; PSG Doha final; budget decision 17 December; Coupe de France round of 32; Fête des Lumières 2026 attendance). No literal `TO-FILL` string in the SVGs, `.text.md`, or printed text (grep 0).
- P2 weather box: the core's TO-FILL carried over verbatim; no temperatures invented.
- F-MAIL: P7 carries the editor's example + disclosure (no real letter arrived by press time); no reader letter invented.
- P6-ex tight (core design); P2-ex 2419/2560 likewise tight — fill round must not add lines to these flows.
- P7 Vaugelas image slot: `.text.md` exporter stub-insert applied (same as core exporter).
- The `svglib.py` diff vs the fr-en donor is 0 lines (byte-identical). No kinsoku wrap (Latin reader needs none).

## 7. Proofread

See `proofread-round1.md` (full round on the rendered product, 2026-12-10): 0 issues found.

**Verdict: FINAL — 0 issues.**
