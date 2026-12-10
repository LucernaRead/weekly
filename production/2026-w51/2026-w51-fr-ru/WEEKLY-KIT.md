# WEEKLY-KIT — Le Lucerna · French Weekly VOL.8 · Russian (ru) explanations

- Target language: French (fr); reader native language: Russian (ru); VOL.8, N. 8.
- Issue week: Monday 14 December – Sunday 20 December 2026; slug week `2026-w51`; frontmatter week `2026-W51`; weekStart `2026-12-14`, weekEnd `2026-12-20`. Press time: 7 December 2026.
- Masthead: `Le Lucerna`. Format: 8 pages, 1950×2700, 4 columns, footer pairing visible on every page, P1 pairing badge visible.
- Exercises: 150 (P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42), levels A2 51 · B1 76 · B2 23. P8 answers all generated from the registry; printed notes 121/150 (`tools/p8.py extract`, same design as the core). P8 section E is French→French reformulation (core-frozen `stem_e1`–`stem_e5`).
- Word lists: 3 gloss groups + word lists (festival, sport, TV); 8 golden sentences, all verbatim from this issue's P1–P6 (core-verified 8/8, counts 2/3/4/4/2/4/4/2); model text « Mon Noël » 88 words, inside the 80–100 requirement. All identical to the core; only the explanation layer is Russian (ru).
- Explanation layer: `expl.py`, 309 keys (key set and order identical to the core and to fr-en; `stem_e1`–`stem_e5` frozen French, byte-identical to the core), all written natively in Russian (not translated via another language), 0 CJK characters. 174 keys reuse the W50 fr-ru Russian value verbatim (their French source is byte-identical between the W50 and W51 cores); 135 keys are new translations for this week (generator `hidden_files/w51/scratch-fanout-fr-ru-dec09/gen_expl.py`). Furniture from the W50 shipped fr-ru strings (same as `tools/tables.py furniture ru --target fr --week 2026-W51`): badge `ТЕКСТЫ НА ФРАНЦУЗСКОМ　ОБЪЯСНЕНИЯ НА РУССКОМ — ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ`, footer `Le Lucerna　ФРАНЦУЗСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.8　ТЕКСТЫ НА ФРАНЦУЗСКОМ　ОБЪЯСНЕНИЯ НА РУССКОМ`, page line `Страница {n} из {total}`, gloss prefix `Пояснение — `, vol_line `VOL. 8　№ 8`, strapline `HEBDOMADAIRE EN FRANÇAIS　КАЖДУЮ НЕДЕЛЮ — НАСТОЯЩАЯ ЖИЗНЬ`, subtitle `VOL.8　БЮДЖЕТ, ОГНИ, МИСС ФРАНЦИЯ`.
- **Russian (non-CJK reader, no CJK font issue):** `svglib.py` is the core's with one line changed (`_D5_READER` `"cjk"` → `"ru"`); the D5 ru branch routes Latin+Cyrillic to Noto Sans (Medium 500 / Bold 700) in the sans role and italic Cyrillic to Noto Sans Italic. The serif role falls to Noto Serif CJK SC for Cyrillic (571 chars: subtitle + mots lists + a few serif glosses) — identical to the W50 shipped fr-ru print PDF (540 chars); the W51 core and W50 fr-ru svglib.py both define `_SERIF` as NotoSerifCJK. Freeze diff vs core: 28 added CJK characters, all U+3000 (fullwidth-space separators inside heading strings) — 0 Han/Kana/Hangul in the rendered product.
- **Proofread round 1 (2026-12-10, full round on the rendered product): FINAL — 0 issues.** (see `proofread-round1.md`).

## 1. Contents

Contents identical to the core (`core-fr` WEEKLY-KIT §1): lead Budget 2027 — 49.3 or the void, deadline Thu 17 December midnight (art. 47); Téléthon 83 819 032 €; Ligue 1 matchday 13, 21 goals, PSG 32 points top; P2 Christmas bonus 15 December (RSA, 152.45–442.11 €), Cofidis survey, school holidays 19 December–4 January, ADP strike warning 17–20 December (a warning, not a strike), flu (Île-de-France + Hauts-de-France epidemic, A(H1N1)pdm09), Strasbourg Christmas market; P3 Fête des Lumières Lyon (5–8 December, 27 works, 20 venues, 14 nationalities), Notre-Dame six Tabouret windows (7 December), Miss France 2027 preview (12 December, 31 candidates), 16 December double feature (Avengers: Doomsday, Dune Part Three); P4 Ligue 1 J13 all 9 scores + table, J14 preview (11–13 December), women's handball Euro (Bleues 30-17 Poland, semi-finals 18 December, final 20 December Katowice), PSG Intercontinental Cup final (16 December, Doha), Coupe de France round of 32; P5 Star Academy (Brieuc out 5 December, 9 pupils left, special prime Friday 11 December), youth grand oral postponed to 15 January 2027, Borloo youth plan expected; P6 budget deep dive (CMP failure 26 November, Senate solemn vote 9 December, 2027 presidential polls Ipsos 3 December / Ifop 27–30 November / Minute News average), 2026 climate (average 15 °C, hottest year on record); P7 language (A2 passé composé / futur simple; B1 superlative / futur simple; B2 « il est prévu que + subjonctif » / « si + conditionnel »; 8 golden sentences; error clinic 4 items; readers' letters column with editor's example + disclosure; VOL.9 teaser); P8 assessment (42 + writing 150 « Mon Noël » + all 150 answers, notes 121/150).

Facts, sources and images (7 public-domain pictures in the layout): see core KIT §3–§4 — not repeated here; nothing changed.

## 2. W50 promises honoured (as in the core)

Identical to core KIT §2: Téléthon total honoured (P1/P2); Ligue 1 J13 honoured (P1/P4); J14 results TO-FILL; Miss France 2027 winner TO-FILL; Senate 9 December vote TO-FILL + 17 December deadline as schedule; Fête des Lumières round-up honoured (attendance TO-FILL); handball final TO-FILL; Star Academy 5 December honoured (P5) + 11 December prime TO-FILL; no real reader letter arrived by press time — P7 carries the editor's example + disclosure (F-MAIL rule: only letters the user sends directly count), promise carried to VOL.9; 2027 presidential polls conditional (Ipsos 3 December / Ifop 27–30 November / Minute News average used, sources + dates given).

## 3. Build and reproduction

Build directory: `production/2026-w51/2026-w51-fr-ru/` (copied from core `core-fr`: `*.py` + `assets/`; only `expl.py` replaced with the Russian layer, `render.py` BASE path + print PDF name `La-Lucerna-VOL8-fr-ru.pdf`, `svglib.py` `_D5_READER` → `"ru"`; `checks.py` copied from the fr-en donor — it does not exist in core-fr — and adapted to the Russian badge/footer/page lines, with the fr-pt word-boundary fix for the forbidden list). Edition-local size patches (W50 precedent, measured with the edition `text_w` before writing): `content7.py` `head_outils` 27→23 pt (450.6 > 422.5), `content56.py` `head_lire` 25→22 pt (431.1 > 422.5); `content8.py` P8 keys 15→14 pt (W50 precedent, SOP §1.1 step-4 concession). Build and gate interpreter: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.

Reproduce:

```bash
cd /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-fr-ru
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/*.svg
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py      # -> cards/*.png + La-Lucerna-VOL8-fr-ru.pdf (under the shared render lock)
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL8-fr-ru-web.tmp.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py La-Lucerna-VOL8-fr-ru-web.tmp.pdf La-Lucerna-VOL8-fr-ru-web.pdf --quality 80
```

`.text.md` exported from the build sources with the core exporter (`hidden_files/w51/scratch-core-fr-dec07/export_fr_w51.py`, header `Le Lucerna　ФРАНЦУЗСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.8` / `Week of 14–20 December 2026　150 exercises　A2–B2　Text in French　Explanations in Russian`): `2026-w51-fr-ru.text.md`, 58,332 bytes, 550 entries, 150 exercises. The exporter was used directly (no `append_answers.py` — it has a fullwidth `（` detection bug that can corrupt item 150; the exporter writes the whole file; item 150 verified intact: "150. Открытый вопрос — баллы указаны в рамке письменного задания, образец — в рамке рядом (Оценивается по указанным пунктам)").

Deliverables (build r2/r3, final, rendered 2026-12-10 ~09:42 UTC — see §5):
- Print PDF: `La-Lucerna-VOL8-fr-ru.pdf` — 14,997,660 bytes, SHA-256 `523316fa8471b3a7568632cb3ba224a48e82e6f688595d6ac1945c6311a47816`, 8 pages, 1462.5 × 2025 pts. (Not shipped in the commit per the file-set rule; kept as the render master.)
- Web PDF: `La-Lucerna-VOL8-fr-ru-web.pdf` — 644,016 bytes (< 7 MB), SHA-256 `ff5cc46222da453d235aa1122b20a0f5f8998ccc585f6dc8486936cfb48944ab`, 8 pages; print/web pdftotext byte-identical (59,167 bytes each). Slimmed, see `SLIM-LOG.md`.
- `.text.md`: `2026-w51-fr-ru.text.md`, 58,332 bytes, SHA-256 `ec2e1de065e96beb901823de54709ac3dd8900d79685abedae59670953079071` (550 entries, 150 exercises, answers 1–150 present).
- `ABSTRACT.txt`: one line of Russian, no ASCII double quotes. 528 bytes, SHA-256 `709f11cdf086aaa52b609ae0a5973273db533b66de9cd6f733f2f2b016b54810`.

## 4. Gate outputs (measured, build r2/r3)

- `run.py` (build r2): exit 0, zero `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`; TOTAL 150 (by page 10/15/18/18/17/18/12/42; by level A2 51 · B1 76 · B2 23). P1-headline ends 1794/1812 (core-identical), P8-keys ends 2081/2560, Atget image placed at y=2091.2.
- `tools/freeze.py diff` vs core-fr: TOTAL added CJK characters 28 (all U+3000, fullwidth-space separators in heading strings) / added Latin strings 236 — the Russian explanation layer (expected; "unexpected" here only means added vs core).
- `tools/p8.py extract --total 150`: printed notes 121/150 (design value 121). `p8.py compare` vs core: **CLEAN** (`missing=[]`, `extra_count=0`, `keydiff=[150]` — #150 is the translated writing label).
- `tools/occlusion_audit.py`: **0 flags** (selftest 6 classes all fired, clean controls silent).
- `checks.py` (edition self-checks: 8 golden sentences verbatim with core-identical counts 2/3/4/4/2/4/4/2, badge, footer VOL.8 ×8, no literal TO-FILL/week codes/`cover`/TODO in SVG text (word-boundary matching, fr-pt fix), `Страница {n} из 8` on all 8 pages): PASS.
- Registry three-way check (`three_way_check.py` in scratch, adapted from the preserved fr-pt copy): (a) registry keys vs core 149/150 identical — #150 alone differs, and it is the translated writing label (`writing_key`), not an answer key; (b) registry vs printed P8 keys 150/150 parsed, 149/150 exact (only #150 short label); (c) key-in-article check 28 checked, 0 missing. Ex. 71 key `Dune` unchanged vs core. THREE_WAY PASS.
- Print vs web text layer: byte-identical (59,167 bytes each; `pdftotext`, one explicit input file each).
- Web PDF slimming: `flate_to_jpeg.py --quality 80`, 1,582,906 B -> 644,016 B; pdfimages 7/7 jpeg, pikepdf 7/7 DCTDecode; render diff (PyMuPDF 100 dpi, pre-slim web vs slimmed web) worst 0.000206, all ≤ 0.0005. See `SLIM-LOG.md`.
- P8 minimum font size: 10.50 pt print and web (PyMuPDF; W50 fr-ru SOP §1.1 step-4 concession, same value as W50 shipped — the 11.25 pt target is not met for the ru reader, by the established concession).
- **Fonts (print PDF, `pdffonts`): Newsreader + UnifrakturMaguntia + Noto Sans (Medium/Bold, WinAnsi + CID for Cyrillic); CJK faces are Noto CJK SC subsets used only for the U+3000 separators plus the serif-role Cyrillic (see header note) — no CJK text in the edition.** No reader-locale font issue (Russian reader; Cyrillic has no locale variants in these faces).

## 5. Build history (r2/r3 = final; one fix round)

- r1 (2026-12-10, build): `run.py` exit 0, TOTAL 150, but 2 defects — P1-headline `FLOW OVERFLOW` ×3 (g1 gloss box 1 line too tall at box width 386.5: RU 8 lines vs FR 7) and P8 `ATGET NOSPACE` (keys end y=2389, image needs ≤2170). Fixed, not shipped.
- r2 (2026-12-10, fix): g1 trimmed by one line (`une loi spéciale : текст, позволяющий работать без бюджета` → `текст на время без бюджета`, simulated 8→7 lines at box width); P8 keys 15→14 pt (W50 precedent, keys needed ~180 px). Re-run: zero warnings, P1-headline 1794/1812, P8-keys 2081/2560, Atget placed. All gates green on first re-run.
- r3/r4 (2026-12-10, rebuilds): registry capture ran two edition builds in one Python process; the second run reused the cached core `expl` module and overwrote `svg/` with core-French content (caught at once: P2-feature ended 901 = core value, not the fr-ru 1237, and P8-keys went NOSPACE again). Rebuilt in a fresh process (r3); registries re-captured in separate fresh processes each. Print PDF SHA-256 identical across the r2 and r3 renders (`523316fa…`), proving the rebuilds are byte-identical. Lesson: never run two edition builds in one Python process — `expl`/`svglib`/`bslib4` stay cached.
- Headings measured with the renderer's `text_w` before writing: `head_outils` 27→23 pt, `head_lire` 25→22 pt (both W50 precedent sizes); all fixed-slot headings within limits (head_cine 20 pt ≈332.8/400.5, head_chart 24 pt ≈427.7 in its 2-column box, head_teaser 24 pt ≈718.6 in its 2-column box, head_3dates 21 pt ≈348.7/404.5).
- **P5 `cine_note` (preempted, not a fix round)**: written date-last from the first draft — `« Avengers: Doomsday » и « Dune : troisième partie », в кино со среды 16 декабря.` — to preempt the orphaned-`».` defect class fixed in fr-ko r5→r6. Verified visually on the P5 card: no orphan.
- Render lock: the shared lock dir was found stale-empty (directory present, no `owner.txt`, no `render.py` process) twice, 09:32 and 09:42 UTC; removed only after verifying no owner and no process, then took the lock (09:32:17Z, 09:42:14Z) and released conditionally. 5-second foreground polling was used between attempts.

## 6. Notes carried over (not defects)

- P8 printed notes 121/150: `PRINT_NOTES` design (29 questions have no parenthetical note but all answers print), identical to the core.
- P8 answer notes are the short form (slot-length limit; the core French notes were short phrases, the fan-out notes keep the key word/date/number); answer keys themselves are byte-identical to the core (three-way check (a) 149/150 + #150 translated label).
- P8 section headers A/B/E (`TEXTE À TROUS`, `CHOIX MULTIPLE`, `REFORMULATION`) are hardcoded French in `content8.py` — the same in every edition including fr-en (verified against the fr-en P8 render); the reader-language words appear beside them where `expl.py` supplies them (`C LECTURE Чтение`, `D PHRASES Фразы`, `F LES MOTS Слова`, `G DIALOGUE Диалог`, `H ÉCRITURE Письмо`, `MODÈLE Образец`).
- Frozen facts (core FINAL, fan-out must not change): CMP failure 26 November, Ligue 1 J13 results as honoured; Téléthon total, J14 results, Miss France 2027 winner, Senate 9 December vote follow-up, Fête des Lumières round-up, women's handball Euro final, Star Academy 5/11 December primes as planned / VOL.8-pointing.
- TO-FILL: 9 items, core KIT §9 (Senate 9 December vote; Ligue 1 J14 results; Miss France winner; Star Academy 11 December prime; handball semi-finals/final; PSG Doha final; budget decision 17 December; Coupe de France round of 32; Fête des Lumières 2026 attendance). No literal `TO-FILL` string in the SVGs, `.text.md`, or printed text (grep 0).
- P2 weather box: the core's TO-FILL carried over verbatim; no temperatures invented.
- F-MAIL: P7 carries the editor's example + disclosure (no real letter arrived by press time); no reader letter invented.
- P3 `DATES À RETENIR` lists 5, 7, 8, 16, 12 (not chronological) — core order, frozen; not changed.
- P6 `LE CALENDRIER` carries the post-freeze fill note (`Голосование в Сенате 9 декабря и решение 17 декабря будут дополнены.`) — same standing formulation as fr-nl/fr-ko/fr-pt; the Dec 9 Senate vote result and Dec 17 decision are schedule/deadline items, results pending (W50 promises list).
- P7 Vaugelas image slot: `.text.md` exporter stub-insert applied (same as core exporter).
- P2-feature column imbalance (observation): the g2 gloss box moved to column 2 (Russian glosses run ~1 line longer), so column 1 ends at y=1250/1540. No warning, no overlap, no cut text — the flow's normal behaviour.
- The `svglib.py` diff vs the core is 1 line (`_D5_READER` `"cjk"` → `"ru"`). No kinsoku wrap (Russian reader needs none).

## 7. Proofread

See `proofread-round1.md` (full round on the rendered product, 2026-12-10): 0 issues found.

**Verdict: FINAL — 0 issues.**
