# WEEKLY KIT — 2026-w53-pt-ru (fan-out from core-pt, VOL.10), issue week 2026-12-28 – 2027-01-03

**Status:** built, rendered, all gates green; independent proofread
round 2 (`proofread-round2.md`, NOT FINAL) found Cyrillic seam
geometry defects in both directions plus an ABSTRACT fact error —
both fixed and re-rendered 2026-12-21 (`FIX-LOG.md`); a fresh whole
zero-finding independent round is required before FINAL (SOP §8.4).
No insert, no commit, no push, no index.json change (per brief).

Fan-out of core-pt (round-6 independent FINAL, zero findings,
2026-12-21). Only the explanation layer was translated to Russian,
written natively (map.json, 197 entries, 429 replacements, two-phase
apply); all Portuguese target content is byte-identical to the core —
registry keys 150/150, stems/match sides AST-identical, zero key
changes (p8 keydiff=[]).

Core four SHA (recomputed read-only at start, match core KIT):
- text `2026-w53-pt-pt.text.md` 52,161 B `2a171e7997822e59ec742ca0adf1e23e86430944f2145cd4ff1094a517ddaa91`
- print `A-Lucerna-VOL10.pdf` 880,475 B `e76e468194caca20554f454a088aa3859e19c84e320eac86629447c1166b5780`
- web `2026-w53-pt-pt.web.pdf` 382,043 B `008da2f65459a74bfb7a369ba1682163b584de6a8f222e0573d8e7c93b9dbf4e`
- ABSTRACT `ABSTRACT.txt` 448 B `244e9be1cb7442987d0c938e9ffae1dac9b8f21c18a2cbd97a76548c47eb3c40`

Seed (pt family, for insert): exercises=150; excerpt «Na quinta, 31,
o Brasil vira o ano de branco, na areia. Em Copacabana, no Rio, são
13 palcos e mais de 70 shows gratuitos pela cidade.»

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green
  `#37402f`, olive `#46581f`, goose-yellow `#f6e08e`; Newsreader
  (Latin) + Noto Sans (Russian explanation) + Noto Serif (serif
  Russian) embedded. Masthead: `A Lucerna` (Portuguese feminine
  article, SOP §1).
- Russian furniture inherited verbatim from shipped W52 pt-ru
  (VOL.9→10; `tables.py` has no ru column): head lines
  `VOL. 10　ДЕСЯТЫЙ ВЫПУСК` /
  `ТЕКСТЫ НА ПОРТУГАЛЬСКОМ　ОБЪЯСНЕНИЯ НА РУССКОМ` /
  `28 ДЕКАБРЯ 2026 — 3 ЯНВАРЯ 2027` /
  `ПОРТУГАЛЬСКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.10　RÉVEILLON　MEGA　COPINHA` /
  `ТЕКСТЫ НА ПОРТУГАЛЬСКОМ　ОБЪЯСНЕНИЯ НА РУССКОМ — ВЫПУСК ДЛЯ
  РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ`. Foot line: `A Lucerna　ПОРТУГАЛЬСКИЙ
  ЕЖЕНЕДЕЛЬНИК VOL.10　ТЕКСТЫ НА ПОРТУГАЛЬСКОМ　ОБЪЯСНЕНИЯ НА
  РУССКОМ`; page line `Страница {n} из 8`; gloss prefix `Пояснение — `.
- 8-page ladder and contents identical to core-pt: P1 capa / P2 vida /
  P3 cultura / P4 esporte / P5 jovens / P6 aprofundamento / P7 língua /
  P8 avaliação e respostas. 150 exercises (A2 47 / B1 72 / B2 31; by
  page 10/18/18/18/18/18/12/38), answers from the registry;
  Q150 prints `150. ✓ Текст-образец выше (90 слов)`.
- Images: same PD/CC0 files as core (credits in core KIT); captions
  in Russian, credit lines as core.
- Print PDF: CairoSVG render + `flate_to_jpeg.py --quality 80`.
  Web PDF: `tools/webpdf.py` + same JPEG pass; text layer
  byte-identical to print (plain and `-layout`).

## Translation scope

- Russian: masthead/foot/page furniture, gloss prefix and all
  glosses/bridges, exercise instructions and type names
  (Дополнить предложение 74 / Выбрать ответ 49 / Подобрать слово 12 /
  Составить предложение 7 / Верно или неверно 3 / Переписать 4 /
  Написать 1), all 150 answer-key notes, photo captions,
  word-of-the-week explanation (P1+P7), four «А у вас?» prompts,
  P7 word box, reader-letter label/disclosure, ABSTRACT.txt.
  Open-question bridge uses the settled form «единственно верного
  ответа нет». Dates/times Russian style (31 декабря, 11:00, 20:45);
  inclusive deadlines «по 3 января включительно», «по 2 марта
  включительно»; decimal comma (15,80; 51,79 %); thousands grouped
  (R$ 1743; 1 из 50 063 860).
- Portuguese (byte-identical): articles, headlines, stems, options,
  match definitions, keys, facts, box/section titles, P7 teaching
  paragraphs and error clinic, example letter, model text, next-week
  strip, all 14 TO-FILL markers verbatim.
- Same-string collisions context-scoped so Portuguese originals
  survive: P5 facts box vs Q67/Q68 notes, Q134 key vs Q146 note,
  Q129–Q132 notes vs P8 reading text (quoted-note matching).

## svglib (edition-local)

W52 pt-ru svglib (`_D5_READER="ru"`: sans Latin+Cyrillic in Noto
Sans, serif Cyrillic in Noto Serif, D2 unkerned advance) plus the
generic Cyrillic seam fix (round-2 fix, `FIX-LOG.md`): every
maximal segment of spaces/punct/digits/symbols touching Cyrillic
on either side joins the Noto Serif run at render time (es-ru
seam-merge), the next run advances by the unkerned width, and a
space before «(» after a Cyrillic word is widened to 0.38em
(it-ru extra, capped 2.0px); the check mark advances at 0.60em.
The builder's ×1.028 whole-run seam compensation is deleted (it
over-corrected in proportion to run length: seam spaces up to
0.778em). `_runs`/`text_w` untouched, wrap geometry unchanged.
Whole-book scan after fix: Cyrillic-involved spaces ~0.26em,
9 > 0.45em all on the letter-spaced P1 head lines (0.46em),
next widest 0.383em (bracket extras); verified on enlarged crops
(P8 notes 6/16–20/30/48/78/81/83/91/107/122, P8 header,
P2/P3/P5/P7 seams) and all 8 cards.

P8 answer font 13.0 px = 9.75 pt (SOP §1.1 floor; core 13.5 px) so
the longer Russian notes fit; keys flow ends y=2493/2560.

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-pt-ru`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-pt-ru`
(map.json, gen_map.py, apply_map.py, export_text.py, render_driver.py,
three_way_check.py, qc/ crops, logs)
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`

```
python <scratch>/gen_map.py        # map.json (197 entries, sequential counts)
python <scratch>/apply_map.py      # two-phase verify-then-write, on a fresh core copy
python <scratch>/render_driver.py  # render lock + memory gate; run.py + export_text
                                   # + render.py + webpdf.py + flate q80 x2
# gates (from weekly-git/tools/)
python freeze.py baseline --build <edition> --core-svg <edition>/svg --out <scratch>/freeze-baseline-final
python freeze.py diff --core-svg <core-pt>/svg --edition-svg <edition>/svg --json <scratch>/freeze-diff-final.json
python p8.py compare --core-p8 <core-pt>/svg/p8-avaliacao.svg --edition-p8 <edition>/svg/p8-avaliacao.svg --total 150
python occlusion_audit.py <edition>/svg --core <core-pt>/svg
python boxtitle_check.py <edition>
python spill_sweep.py <edition>
python <scratch>/three_way_check.py
```

Render lock `tools/render.lock.d` claimed atomically (mkdir +
owner.txt verified own) for every render; memory available
1,008–1,547 MB at claim (≥500 MB gate); released only by owner;
foreign locks never touched. Final render 2026-12-22T00:50–00:56Z.

## Measurements (final build)

- Print PDF: `A-Lucerna-VOL10.pdf` · **1,176,946 B** · 8 pp ·
  1462.5×2025 pt · sha256
  `8b8e1661d991e17a06582a710191b86365a94e895330924d6f080b7b7712475c`
- Web PDF: `2026-w53-pt-ru.web.pdf` · **675,232 B** · 8 pp ·
  sha256 `bde43b8ff694b34a9e31d9bde7b23eea0fa57fce5ef37f6c1f6e34c2349728c4`
- Text layer: print vs web pdftotext 61,141 B each, byte-identical
  (plain); 120,091 B each, byte-identical (`-layout`). TO-FILL in
  print text: exactly 14. flate q80 render diff vs raw (PyMuPDF
  72 dpi mean abs): print mean 0.000045 / worst 0.000096; web mean
  0.000164 / worst 0.000469 — within the 0.0005 gate.
- text.md: **60,197 B**, sha256
  `8e36d3092d8bff2a1c5c6b69f5edb5b49085282456ea6b835c5d7e801d25642a`
- ABSTRACT.txt: **805 B** (Russian, single line, no ASCII double
  quotes; silent fireworks Fortaleza + São Paulo only), sha256
  `947eb3886362c99385088f10a6d8a44e5761e6350fd3d12f0f1d3cd34d99bad0`
- Registry: TOTAL 150; A2 47 / B1 72 / B2 31; by page
  10/18/18/18/18/18/12/38; model words 90.
- Flow ends (final): P1 headline 1822/1828, quiz 2559/2560;
  P2 feature 1512/1540, ex 2338/2580; P3 main 1486/1560, ex
  2092/2580; P4 main 1099/1105, ex 2121/2580; P5 main 1534/1560,
  ex 2185/2580; P6 main 1484/1520, ex 2421/2580; P7 a2 1315, b1
  1220, b2 1246 (/1560); P8 ex 931/1252, keys 2493/2560. Zero FLOW
  OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- P8 answer min font **9.75 pt** (PyMuPDF); Q150 baseline 1858.3 pt,
  footer baseline 1968 pt.
- SVG sha256: p1 `19c5a4eabb081f0f6fd7e2a8efe5a0fcd060a50859e9cd67a800345dea751e4a`
  · p2 `64ffd890b15e6ca8ddb82b766ce71da819b2154e4afa5f36401ec0ae423d49d8`
  · p3 `677b80989fe82374e74ec0cb7ff48c9ba90ebba10617f272754b6af7c2f89d1f`
  · p4 `6fc77c6c8ef45d7fef5b4d2f774174a49e209521012f7f9bd27933d44b43da10`
  · p5 `33f6158d1d5b196feeb582e753b669307a3afd551ab738e94ff7e89fac9f6673`
  · p6 `75f18342ff1ea6c90d4da798f1cd5ea7b5045ff144b4f880a49fc39f44d21b80`
  · p7 `36f9d81ed0e39ab1c329d775f77ed166b49ce7a41a70a1c337ab5510a90b1788`
  · p8 `7b318a11f1fb7d6c05bb65edaec09afef1fb87d782a4dad984f0f409b0098a24`

## Gate results (final build)

- `run.py`: rc 0, zero warnings, TOTAL 150.
- `freeze.py baseline`: **8/8 SVGs byte-identical** on re-run, core
  integrity re-hash unchanged.
- `freeze.py diff` (core vs edition): added CJK = 2 × U+3000 (P1
  head-line separators); removed strings are Portuguese explanation
  originals only (stems/keys proven identical by AST + p8 compare).
- `p8.py compare`: **CLEAN** (150/150 noted, missing=[], extra=0,
  uncertain=[], keydiff=[]) — note-set equality with core.
- `occlusion_audit.py`: **0 flags** (selftest OK, 6 classes fired;
  core 0, NEW vs core 0).
- `boxtitle_check.py`: 20 titles, 243 body lines, **0 DEFECT**,
  0 OBSERVE. `spill_sweep.py`: 31 boxes, **0 SPILL**, 61 OBSERVE
  (same count as core).
- Three-way check: stems/match diffs 0 (141 ex/match calls);
  TO-FILL in SVG 14 = core 14, same order; Portuguese explanation
  residue 0; pairing badge ×2 (P1 head) + footer ×8; page lines 8/8;
  gloss headwords 27/27 present in the text.
- pdftotext print vs web byte-identical (above). pdffonts (web):
  Newsreader, UnifrakturMaguntia, Noto Sans, Noto Serif, Noto
  Sans CJK SC embedded, all subset + ToUnicode.
- Visual: all 8 cards viewed in full on the final render; enlarged
  crops of the round-2 named spots (P8 notes 6/16–20/30/48/78/81/
  83/91/107/122, dash/bracket notes, P8 header, P2/P3/P5/P7 seams)
  — Cyrillic/Latin/digit/bracket/dash seams clean in both
  directions after the generic seam fix; whole-book geometry scan
  in `FIX-LOG.md`; no overflow, overlap, truncation or footer
  intrusion; images and Russian captions match.
- Leakage scan: no SOP/proofread/core-pt/placeholder/TODO in the
  printed text; VOL.9 only in the reader-letter disclosure, VOL.11
  only in the next-week strip.

## TO-FILL (14 markers / 13 items, carried verbatim from core, same order)

1. P1: Mega da Virada drawn numbers and winners (1 Jan).
2. P2: federal ponto facultativo start time, 31 Dec.
3. P3: substitute act for Jorge & Mateus in Salvador.
4. P3: Lisbon metro minimum services / transport plan, 31 Dec.
5. P4: São Silvestre champions and times, 31 Dec.
6. P4: Copinha scores, 2 and 3 Jan.
7. P4: Benfica × Sporting derby result, 29 Dec.
8. P4: VOL.9 leftovers — Intercontinental Cup final result (16 Dec)
   and Liga Portugal results (21, 22, 27 Dec) [two markers].
9. P5: exact Brazilian release date of «Angry Birds 3» (31 Dec/1 Jan).
10. P6: minimum-wage decree in the Diário Oficial.
11. P6: STF judgment on the 42-hour week.
12. P6: official time/programme of the 5 Jan inauguration ceremony.
13. P4 note: summary of the 29/31 Dec and 2/3 Jan results (items 5–7).
No exercise depends on any of these results; nothing pre-written.

## Files

- `2026-w53-pt-ru.text.md` (60,197 B) · `A-Lucerna-VOL10.pdf` (print) ·
  `2026-w53-pt-ru.web.pdf` (web, text layer) · `ABSTRACT.txt` (805 B)
- `WEEKLY-KIT.md` (this file) · `SYNC-LOG.md` · `FIX-LOG.md`
  (round-2 fix) · `proofread-round1.md` (builder self-check,
  NOT FINAL) · `proofread-round2.md` (independent, NOT FINAL)
- `svg/` (8), `cards/` (8 PNG), `assets/`, `content*.py`, `bslib4.py`,
  `svglib.py` (`_D5_READER="ru"`, generic seam fix above), `run.py`,
  `render.py`, `dump_reg.py`, `gates_core.py` (core copy, Portuguese
  checks — not re-run for this fan-out)
- Scratch: map.json (197 entries), gen/apply/export/render scripts,
  three_way_check.py, qc/ crops, build/gate/render logs.
