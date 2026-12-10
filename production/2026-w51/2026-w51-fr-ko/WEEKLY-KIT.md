# WEEKLY-KIT — Le Lucerna · French Weekly VOL.8 · Korean (ko) explanations

- Target language: French (fr); reader native language: Korean (ko); VOL.8, N. 8.
- Issue week: Monday 14 December – Sunday 20 December 2026; slug week `2026-w51`; frontmatter week `2026-W51`; weekStart `2026-12-14`, weekEnd `2026-12-20`. Press time: 7 December 2026.
- Masthead: `Le Lucerna`. Format: 8 pages, 1950×2700, 4 columns, footer pairing visible on every page, P1 pairing badge visible.
- Exercises: 150 (P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42), levels A2 51 · B1 76 · B2 23. P8 answers all generated from the registry; printed notes 121/150 (`tools/p8.py extract`, same design as the core). P8 section E is French→French reformulation (core-frozen `stem_e1`–`stem_e5`).
- Word lists: 3 gloss groups + word lists (festival, sport, TV); 8 golden sentences, all verbatim from this issue's P1–P6 (core-verified 8/8, counts 2/3/4/4/2/4/4/2); model text « Mon Noël » 88 words, inside the 80–100 requirement (whitespace split 91 words, same counting as the core). All identical to the core; only the explanation layer is Korean (ko).
- Explanation layer: `expl.py`, 309 keys (key set byte-identical to the core and to fr-en; `stem_e1`–`stem_e5` frozen French, byte-identical to the core), all written natively in Korean (not translated via Chinese or English). `note_wrap` is `half`, gloss prefix is `해설 — `. Furniture from the W50 same-pair edition (2026-w50-fr-ko) — `tools/tables.py furniture ko --target fr --week 2026-W51` errors (`no established furniture column for native 'ko'`; established: _note, de, es, fr, it, nl, pt), so the W50 strings are used directly; badge `프랑스어 텍스트　한국어 해설 — 한국어 독자를 위한 판`.
- **Korean CJK (brief requirement, verified against W50 fr-ko): Noto Serif/Sans CJK KR for the explanation layer — never SC/TC/JP indexes.** `svglib.py` uses `_kr_index` (finds the TTC face whose name ends with "KR"; TTC face order JP=0 / KR=1 / SC=2 / TC=3 / HK=4, SOP appendix 2) with families `Noto Serif CJK KR` / `Noto Sans CJK KR`, `_D5_READER = "cjk"`. The W51 CJK sweep (2026-12-09) found 21 published editions with wrong-locale fonts, caused by taking the target language's locale by default — this edition sets the reader locale explicitly and verifies it with `pdffonts` (see §4). Korean needs no kinsoku wrap (no small-kana line-start rule; syllable-break wraps inside words are normal Korean typesetting). **0 Hanja in the explanation layer** (pure Hangul; see §4).
- **Proofread round 1 (2026-12-10, full round on the rendered product): FINAL — 0 issues.** (see `proofread-round1.md`).

## 1. Contents

Contents identical to the core (`core-fr` WEEKLY-KIT §1): lead Budget 2027 — 49.3 or the void, deadline Thu 17 December midnight (art. 47); Téléthon 83 819 032 €; Ligue 1 matchday 13, 21 goals, PSG 32 points top; P2 Christmas bonus 15 December (RSA, 152.45–442.11 €), Cofidis survey, school holidays 19 December–4 January, ADP strike warning 17–20 December (a warning, not a strike), flu (Île-de-France + Hauts-de-France epidemic, A(H1N1)pdm09), Strasbourg Christmas market; P3 Fête des Lumières Lyon (5–8 December, 27 works, 20 venues, 14 nationalities), Notre-Dame six Tabouret windows (7 December), Miss France 2027 preview (12 December, 31 candidates), 16 December double feature (Avengers: Doomsday, Dune Part Three); P4 Ligue 1 J13 all 9 scores + table, J14 preview (11–13 December), women's handball Euro (Bleues 30-17 Poland, semi-finals 18 December, final 20 December Katowice), PSG Intercontinental Cup final (16 December, Doha), Coupe de France round of 32; P5 Star Academy (Brieuc out 5 December, 9 pupils left, special prime Friday 11 December), youth grand oral postponed to 15 January 2027, Borloo youth plan expected; P6 budget deep dive (CMP failure 26 November, Senate solemn vote 9 December, 2027 presidential polls Ipsos 3 December / Ifop 27–30 November / Minute News average), 2026 climate (average 15 °C, hottest year on record); P7 language (A2 passé composé / futur simple; B1 superlative / futur simple; B2 « il est prévu que + subjonctif » / « si + conditionnel »; 8 golden sentences; error clinic 4 items; readers' letters column with editor's example + disclosure; VOL.9 teaser); P8 assessment (42 + writing 150 « Mon Noël » + all 150 answers, notes 121/150).

Facts, sources and images (7 public-domain pictures in the layout): see core KIT §3–§4 — not repeated here; nothing changed.

## 2. W50 promises honoured (as in the core)

Identical to core KIT §2: Téléthon total honoured (P1/P2); Ligue 1 J13 honoured (P1/P4); J14 results TO-FILL; Miss France 2027 winner TO-FILL; Senate 9 December vote TO-FILL + 17 December deadline as schedule; Fête des Lumières round-up honoured (attendance TO-FILL); handball final TO-FILL; Star Academy 5 December honoured (P5) + 11 December prime TO-FILL; no real reader letter arrived by press time — P7 carries the editor's example + disclosure (F-MAIL rule: only letters the user sends directly count), promise carried to VOL.9; 2027 presidential polls conditional (Ipsos 3 December / Ifop 27–30 November / Minute News average used, sources + dates given).

## 3. Build and reproduction

Build directory: `production/2026-w51/2026-w51-fr-ko/` (copied from core `core-fr`: `*.py` + `assets/`; only `expl.py` replaced with the Korean layer, `svglib.py` KR CJK subfont + `_D5_READER` `cjk`, `render.py` BASE path + print PDF name `La-Lucerna-VOL8-fr-ko.pdf`; `checks.py` copied from the fr-en donor — it does not exist in core-fr — and adapted to the Korean badge/footer/page lines). Build and gate interpreter: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.

Reproduce:

```bash
cd /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-fr-ko
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/*.svg (run ONLY in a scratch copy; never in the edition dir)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py      # -> cards/*.png + La-Lucerna-VOL8-fr-ko.pdf (under the shared render lock)
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL8-fr-ko-web.tmp.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py La-Lucerna-VOL8-fr-ko-web.tmp.pdf La-Lucerna-VOL8-fr-ko-web.pdf --quality 80
```

`.text.md` exported from the build sources with the core exporter (`hidden_files/w51/scratch-core-fr-dec07/export_fr_w51.py`, header `Le Lucerna　프랑스어 주간지 VOL.8` / `Week of 14–20 December 2026　150 exercises　A2–B2　Text in French　Explanations in Korean`): `2026-w51-fr-ko.text.md`, 51,714 bytes, 550 entries, 150 exercises. The exporter was used directly (no `append_answers.py` — the fr exporter writes the whole file; item 150 verified intact: 「150. 자유 작문 — 채점 포인트는 작문 상자 안에, 모범 답안은 옆 상자 안에 (요청한 포인트대로 채점)」).

Deliverables (build r6, fix round, rendered 2026-12-10 ~06:45 UTC — see §5;
r5 superseded by the P5 `cine_note` rewording; p1–p4/p6–p8 SVGs byte-identical
r5→r6, only p5 changed):
- Print PDF: `La-Lucerna-VOL8-fr-ko.pdf` — 17,079,854 bytes, SHA-256 `1185efa4a3d5162acb16e0cc727d3ee9bfc95e91ed5d966d7e13f8366e704cb7`, 8 pages, 1462.5 × 2025 pts.
- Web PDF: `La-Lucerna-VOL8-fr-ko-web.pdf` — 686,203 bytes (< 7 MB), SHA-256 `5139851aff448e3bde12d67ee39b4f089b85acc546c8c9f9239c5c8bfc72f563`, 8 pages; print/web pdftotext byte-identical (52,037 bytes each). Slimmed, see `SLIM-LOG.md`.
- `.text.md`: `2026-w51-fr-ko.text.md`, 51,714 bytes, SHA-256 `6ca403423b2c71aca10256e12448dde8b7e2c4be6c41e3c086d95d3d442004be` (550 entries, 150 exercises, answers 1–150 present).
- `ABSTRACT.txt`: one line of Korean, no ASCII double quotes. 343 bytes, SHA-256 `7ad939e396b8dc675a386b1e98fd056090b60694fbc0a972b25cf4d2eae49eea` — unchanged across all builds.

## 4. Gate outputs (measured, build r5)

- `run.py` (build r6, scratch copy): exit 0, zero `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`; TOTAL 150 (by page 10/15/18/18/17/18/12/42; by level A2 51 · B1 76 · B2 23). Flow ends: P1-headline 1794/1812, P1-budget 2208/2300, P1-quiz 2527/2560, P2-feature 871/1540, P2-ex 2419/2560, P3-main 2385/2560, P4-main 1481/2560, P4-micro 2441/2560, P5-main 1369/2560, P6-deep 1073/1300, P6-ex 2555/2560, P6-opinion 1188/1300, P6-micro 2168/2560, P7-A2 920 / B1 882 / B2 1052 / outils 928 (bottom 1150), P7-phrases 1637/1830, P7-clinic 2119/2268, P8-battery 1356/1485, P8-keys 1921/2560.
- `tools/freeze.py baseline`: **8/8 SVGs byte-identical** (verified on the r1 build by direct hash comparison of the freeze-baseline rebuild vs the edition SVGs; the r2–r5 changes were tracked by per-page SVG diff — only the named page changed each round).
- `tools/freeze.py diff` vs core-fr: TOTAL added CJK characters 2,687 / added Latin strings 268 — all added CJK are Hangul syllables + U+3000 (0 non-Hangul); the added Latin strings are the Korean notes' embedded French fragments and digits, same class as fr-ja's 278.
- `tools/p8.py extract --total 150`: printed notes 121/150 (design value 121). `p8.py compare` vs core: **CLEAN** (`missing=[]`, `extra_count=0`, `keydiff=[150]` — #150 is the translated writing label).
- `tools/occlusion_audit.py`: **0 flags** (selftest 6 classes all fired, clean controls silent).
- `checks.py` (edition self-checks: 8 golden sentences verbatim with core-identical counts, badge, footer VOL.8 ×8, no literal TO-FILL/week codes/`cover`/TODO in SVG text, `제 {n} 면 / 총 8 면` on all 8 pages): PASS (run in the scratch build copy).
- Registry three-way check (`three_way_check.py` in scratch): (a) registry keys vs core 149/150 identical — #150 alone differs, and it is the translated writing label (`writing_key`), not an answer key; (b) registry vs printed P8 keys 150/150 parsed, 149/150 exact (only #150 short label); (c) key-in-article check 28 checked, 0 missing. Ex. 71 key `Dune` unchanged vs core. THREE_WAY PASS.
- Print vs web text layer: byte-identical (52,037 bytes each; `pdftotext`, one explicit input file each).
- Web PDF slimming: `flate_to_jpeg.py --quality 80`, 1,625,093 B -> 686,203 B; pdfimages 7/7 jpeg, pikepdf 7/7 DCTDecode; render diff (PyMuPDF 100 dpi, pre-slim web vs slimmed web) worst 0.000206, all ≤ 0.0005. See `SLIM-LOG.md`.
- P8 minimum font size: 11.25 pt print and web (PyMuPDF; SOP §1.1 target 11.25 pt).
- **Korean fonts (print PDF, `pdffonts`): 24 KR faces (`LucernaNotoSansCJKKR-*` / `LucernaNotoSerifCJKKR-*`), 0 SC/TC/JP CJK faces** in print and web PDFs. Latin is Newsreader; symbols DejaVuSans/UnifrakturMaguntia.
- **Hanja scan (all 8 SVGs + `.text.md` + `ABSTRACT.txt` + `expl.py`): 0 Hanja in the rendered product.** The only CJK-ideograph hits: `三色蛾` inside the `<title>` of the inlined moth brand SVG, present identically (1×) in core-fr's P1 — not rendered text, false positive (same adjudication as W50 fr-ko); `九` in the `expl.py` docstring only ("KIT §九"), never rendered.
- **P8 keys wrap scan (all 8 page groups, simulated with the edition's own `wrap()`): 0 lines starting with closing punctuation** — clean after the r4/r5 fixes (see §5). The wrap tokenizer emits "." / ")" as separate tokens after CJK syllables, so a note ending in a CJK syllable + ")" can strand the ")" at a line start; fixed in-map by rewording (never by changing the renderer).

## 5. Fix record

- **r1 → r2**: occlusion audit found 3 `[LINEX]` flags on p1 — the rule at y=1844 grazed the tops of the one-line `mot_gloss` (`예산처럼, 크리스마스 전에.`, baseline y=1860.3, glyph tops ~1843.6). Fix (fr-ja r3→r4 precedent): `content12.py:117` gloss gap `wy + 10` → `wy + 16` (gloss baseline y=1866.3, tops ~1849.6, clear of the rule; bottom ~1866, image at y=1874). No text changed; r2 occlusion 0 flags.
- **r2 → r3 (self-review round 1)**: P2 ET VOUS box lone "." on its own line — `etvous_note` "…이야기해서 독자 편지란(7면)으로 보내세요." wrapped to 3 lines with the period alone on line 3 (wrap tokenizer emits "." as its own token after a CJK syllable). Fix: reworded to "…써서 독자 편지란(7면)으로 보내세요." (simulation-verified 2 lines, period attached; visually confirmed on the re-rendered P2 card). Only p2 changed.
- **r3 → r4 (self-review round 1)**: P8 key 28 note line starting with ")" — "28. Vrai (미스 프랑스, 12일)" broke as "(미스 프랑스, 12일" / ") 29. Faux …". Fix: note `n_vf3` reworded to "미스 프랑스 12월 12일" (also matches item 33's note wording); simulation-verified clean; visually confirmed at 2×. Only p8 changed.
- **r4 → r5 (self-review round 1)**: full 8-group keys wrap simulation found one more ")" line-start — P8 key 112 note "112. goûté (Goûter, 문맥에서)" broke as "(Goûter, 문맥에서" / ") 113. propose …". Fix: note `n_cloze4` reworded to "문맥상 goûter" (ends with the Latin word, so ")" attaches to the "goûter)" token and can never wrap alone); simulation-verified clean on all 8 groups; visually confirmed at 2×. Only p8 changed. (The same string "미스 프랑스, 12일" in `n_cl4`, item 108's note, renders clean on one line and was left unchanged.)
- All three fixes were simulation-first with the renderer's own `wrap()`, then rebuilt, re-rendered, and re-gated (occlusion 0, p8 CLEAN, checks PASS, three-way PASS, freeze totals tracked per round: CJK 2,690 → 2,687 → 2,688 → 2,687, Latin 264 → 264 → 267 → 268 — each delta exactly the reworded syllables/tokens).
- **r5 → r6 (fix round, 2026-12-10, proofread round 2 NOT FINAL — 1 issue)**: P5 "LE CINÉMA DU MERCREDI" box, Korean `cine_note` — the closing `».` orphaned alone on line 3. Fix: reworded to `« Avengers : Doomsday »와 « Dune : troisième partie », 12월 16일 수요일 개봉.` (titles first, date last; all facts kept); simulation-verified 2 lines, no orphan (widths [330.2, 367.8]); rebuilt, re-rendered, re-gated (occlusion 0, p8 CLEAN, checks PASS, three-way PASS, freeze totals unchanged CJK 2,687 / Latin 268); P5 box verified visually at 2×. Only p5 changed. See `FIX-LOG.md`.

## 6. Notes carried over (not defects)

- P8 printed notes 121/150: `PRINT_NOTES` design (29 questions have no parenthetical note but all answers print), identical to the core.
- P8 answer notes are the short form (slot-length limit; the core French notes were short phrases, the fan-out notes keep the key word/date/number); answer keys themselves are byte-identical to the core (three-way check (a) 149/150 + #150 translated label).
- P8 section headers A/B/E (`TEXTE À TROUS`, `CHOIX MULTIPLE`, `REFORMULATION`) are hardcoded French in `content8.py` — the same in every edition including fr-en (verified against the fr-en P8 render); the reader-language words appear beside them where `expl.py` supplies them (`C LECTURE 읽기`, `D PHRASES 문장`, `F LES MOTS 단어`, `G DIALOGUE 대화`, `H ÉCRITURE 작문`, `모범`, `선택지:`).
- Frozen facts (core FINAL, fan-out must not change): CMP failure 26 November, Ligue 1 J13 results as honoured; Téléthon total, J14 results, Miss France 2027 winner, Senate 9 December vote follow-up, Fête des Lumières round-up, women's handball Euro final, Star Academy 5/11 December primes as planned / VOL.8-pointing.
- TO-FILL: 9 items, core KIT §9 (Senate 9 December vote; Ligue 1 J14 results; Miss France winner; Star Academy 11 December prime; handball semi-finals/final; PSG Doha final; budget decision 17 December; Coupe de France round of 32; Fête des Lumières 2026 attendance). No literal `TO-FILL` string in the SVGs, `.text.md`, or printed text (grep 0).
- P2 weather box: the core's TO-FILL carried over verbatim; no temperatures invented.
- F-MAIL: P7 carries the editor's example + disclosure (no real letter arrived by press time); no reader letter invented.
- P6-ex only 5 px margin (core design, tight but green); P2-ex 2419/2560 likewise tight — fill round must not add lines to these flows.
- P7 Vaugelas image slot: `.text.md` exporter stub-insert applied (same as core exporter).
- Korean wrap: no kinsoku rule exists for Korean in this codebase; syllable-break wraps inside Korean words (e.g. "정부" split 정/부) are normal Korean typesetting, not defects. The only wrap defects fixed were lone-punctuation line-starts ("." / ")") in the Korean layer, fixed in-map by rewording (see §5).
- The `svglib.py` diff vs the fr-en donor is exactly 6 lines (`_sc_index` → `_kr_index`, face name ending `KR`, families `Noto Serif CJK KR` / `Noto Sans CJK KR`, `_D5_READER = "cjk"`). No kinsoku wrap added.

## 7. Proofread

See `proofread-round1.md` (full round on the rendered product, 2026-12-10): 0 issues found.

**Verdict: FINAL — 0 issues.**

**Proofread round 2 (2026-12-10, independent, fresh full round): NOT FINAL — 1 issue** (P5 `cine_note` orphaned `».`; see `proofread-round2.md`). Fixed in build r6 (see §5 / `FIX-LOG.md`); a fresh full round 3 is required before publish.
