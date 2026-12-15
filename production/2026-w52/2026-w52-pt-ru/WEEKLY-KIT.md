# WEEKLY KIT — 2026-w52-pt-ru (fan-out from core-pt, VOL.9), issue week 2026-12-21 – 2026-12-27

**Status:** built, rendered, all gates green; independent round 2
(`proofread-round2-independent.md`) returned 10 Russian-layer
findings, all fixed plus same-class sweep (FIX-LOG.md R2), rebuilt
and re-rendered; **not final** — a fresh whole zero-finding
independent round is required (SOP §8.4). No insert, no commit,
no push, no index.json change (per brief; parent handles those).

Fan-out of core-pt (round-3 independent FINAL, whole round zero
findings; core four SHA re-verified — see SYNC-LOG.md). Only the
explanation layer was translated to Russian (map.json, 199 entries,
426 replacements, two-phase apply); all Portuguese target content is
byte-identical to the core — registry keys 150/150 match core, zero
key changes. Takeover: previous builder drained while waiting for
the render lock; translation/gates inherited and re-verified,
render + spacing fixes F1–F2 done in takeover.

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green
  `#37402f`, olive `#46581f`, goose-yellow `#f6e08e`; Newsreader
  (Latin) + Noto Sans (Russian explanation) + Noto Serif (serif
  Russian boxes, F1) embedded. Masthead: `A Lucerna` (Portuguese
  feminine article, SOP §1). Head lines: `VOL. 9　ДЕВЯТЫЙ ВЫПУСК` /
  `ТЕКСТЫ НА ПОРТУГАЛЬСКОМ　ОБЪЯСНЕНИЯ НА РУССКОМ` /
  `21–27 ДЕКАБРЯ 2026 ГОДА` /
  `ПОРТУГАЛЬСКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.9　ЛЕТО　РОЖДЕСТВО　MEGA DA VIRADA`.
  Foot line: `A Lucerna　ПОРТУГАЛЬСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.9　ТЕКСТЫ НА
  ПОРТУГАЛЬСКОМ　ОБЪЯСНЕНИЯ НА РУССКОМ`; page line: `Страница {n} из 8`.
- 8-page ladder (§4) and contents identical to core-pt: P1 capa
  «Natal de chinelo» / P2 vida (ceia, panetone) / P3 cultura
  (Gramado, Lisboa, Multishow) / P4 esporte (férias no Brasil, Liga
  Portugal, São Silvestre) / P5 jovens (cinema, férias) / P6
  aprofundamento (El Niño, varejo, Mega) / P7 língua (datas,
  ir+infinitivo, futuro do subjuntivo) / P8 avaliação e respostas.
- 150 exercises, unified numbering, P8 answers from the registry
  (§5); Q150 prints `150. ✓ Текст-образец ниже (86 слов)` by design.
- Images: same PD/CC0 files as core (credits/md5 in core KIT §7);
  captions in Russian, credit lines as core.
- Print PDF: CairoSVG render + `flate_to_jpeg.py --quality 80`.
  Web PDF: `tools/webpdf.py` + same JPEG pass; text layer
  byte-identical to print (plain and `-layout`). Web q80 render diff
  within gate, no q85 needed (below).

## Translation scope

- Russian: masthead/foot/page furniture, gloss prefix `Пояснение`,
  all glosses and bridges, exercise instructions and type names
  (Дополнить предложение 74 / Выбрать ответ 49 / Подобрать слово 12 /
  Составить предложение 7 / Верно или неверно 3 / Переписать 4 /
  Написать 1), all 150 answer-key notes, photo captions,
  word-of-the-week explanation, four «А вы?» prompts, P7 word box,
  reader-letter label/disclosure, ABSTRACT.txt.
  `feriado prolongado` glossed uniformly «длинные выходные».
- Portuguese (byte-identical): articles, headlines, stems, options,
  match definitions, keys, facts, box/section titles, P7 teaching
  paragraphs and error clinic, example letter, model text, next-week
  strip, both TO-FILL markers verbatim.

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-pt-ru`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-pt-ru`;
round-2 fix scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fix-pt-ru`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Render lock: `/home/hatch/workspace/weekly-git/tools/render.lock.d`
(driver `render_driver.py` in scratch: tight foreground poll, atomic
mkdir claim, ≥500 MB available gate, release only own lock).

```
./venv/bin/python run.py            # TOTAL 150, zero warnings
./venv/bin/python dump_reg.py
./venv/bin/python <scratch>/export_text.py   # -> 2026-w52-pt-ru.text.md
./venv/bin/python <scratch>/render_driver.py # render.py + webpdf.py + flate q80 x2
# gates (from weekly-git/tools/)
./venv/bin/python freeze.py baseline --build ../production/2026-w52/core-pt \
  --core-svg ../production/2026-w52/core-pt/svg --out <scratch>/freeze-baseline-core
./venv/bin/python freeze.py diff --core-svg ../production/2026-w52/core-pt/svg \
  --edition-svg ../production/2026-w52/2026-w52-pt-ru/svg --json <scratch>/freeze-diff-fix2.json
./venv/bin/python p8.py compare --core-p8 ../production/2026-w52/core-pt/svg/p8-avaliacao.svg \
  --edition-p8 ../production/2026-w52/2026-w52-pt-ru/svg/p8-avaliacao.svg --total 150
./venv/bin/python occlusion_audit.py ../production/2026-w52/2026-w52-pt-ru/svg \
  --core ../production/2026-w52/core-pt/svg
./venv/bin/python boxtitle_check.py ../production/2026-w52/2026-w52-pt-ru
./venv/bin/python spill_sweep.py ../production/2026-w52/2026-w52-pt-ru
```

## Measurements (2026-12-14, final build after round-2 fixes R2)

- Print PDF: `A-Lucerna-VOL9.pdf` · **1,226,750 B** · 8 pp ·
  1462.5×2025 pt · sha256
  `9333695e10927aff1c871217857a2f1f7334a89c6ca39866502785f2db2c5eaa`
- Web PDF: `2026-w52-pt-ru.web.pdf` · **663,786 B** · 8 pp ·
  **60,449 bytes of text** · sha256
  `216a8a97b10b5709542c9caab23f3017a66c52df7255d8d406076bb4235a9b04`
- Text layer: print vs web pdftotext 60,449 B each, diff 0 (plain);
  120,522 B each, diff 0 (`-layout`). TO-FILL in print text: exactly 2.
  Web flate q80 render diff vs uncompressed web PDF (PyMuPDF 72 dpi,
  mean abs diff): mean 0.000156, max page 0.000469 — within the
  0.0005 gate at q80, no q85 needed (q85 pre-authorised, unused).
  Print q80: mean 0.000086, max 0.000159.
- text.md: **59,930 B**, sha256
  `728a2f5aa3ff7450634e7a11fcd9dff4d174b9882ae7c2edb43093d8337f8bc6`
- ABSTRACT.txt: **669 B** (Russian, single line, no ASCII double
  quotes), sha256
  `dca743d56a1dfe6cde5a364b543452e479991534fbc3fd64f598ea43f8697999`
- Registry: TOTAL 150; A2 48 / B1 71 / B2 31; by page
  10/18/18/18/18/18/12/38; model words 86.
- Flow ends (final): P1 headline 1728/1828, tv 2184/2300, quiz
  2559/2560; P2 feature 1512/1540, ex 2338/2580; P3 main 1420/1560,
  ex 1765/2580; P4 main 1049/1080, ex 2066/2580; P5 main 1476/1560,
  ex 1802/2580; P6 main 1491/1520, ex 2450/2580; P7 a2 1285, b1 1190,
  b2 1217 (/1560); P8 ex 910/1252, keys col 3 y=2539/2560. Zero FLOW
  OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- P8 answer min font **9.9 pt** (13.2 px, lowered from core 13.5 px
  in R2 so restored qualifiers fit; SOP §1.1 floor 9.75 pt).
  Lowest non-footer baseline 1915.3 pt (Q76); footer baseline 1968 pt.
- Render (final): lock claimed 2026-12-14T21:31:37Z (1,683 MB
  available), render rc 0 21:34:27Z, lock released by owner.
- SVG sha256: p1 `e0ae5a8a3b8ca92e2bdf578f4a4790ef8647c33d9a30bc17f419e6ed58a5886a`
  · p2 `55783db355307a0319e252b0cc550ef9ac538e4f3b86a66d11e3f1876cc220d1`
  · p3 `0cfe9576f43ad9ee5dab0d8c6e9f2618dbdeec83bdb1522845f98d72d3b37d2a`
  · p4 `7c327dc1445e361f5a3c95dcef0a1683815b0b99918102d7bd0245f01d24745f`
  · p5 `a508a53635d33b48d3190c918714dc741bace671ce7255600e9f30afc9f304c4`
  · p6 `cb68ac24ec836cdd7c40454c63d4d6ea6e25333e17ab8e26d53b3c967b9a4c43`
  · p7 `166f78c000004089d09f00281e8e6b78101852eeff0d9b9f6b6d7d2243cc6e8a`
  · p8 `319c897fdd2d8b994c58b4ebabb283704ba55b63e0eb193f5e41569823c64dd9`

## Gate results (final build)

- `run.py`: rc 0, zero warnings, TOTAL 150 (levels/pages/types above).
- `freeze.py baseline` (core): **8/8 SVGs byte-identical**, core
  integrity re-hash unchanged.
- `freeze.py diff` (core vs edition): added CJK = 1 × U+3000 (P1
  head-line separator); added Latin strings 275, all Russian-layer
  re-wrap fragments / retained Portuguese terms. Source
  string-multiset audit: 421 replacements in content*.py + bslib4.py,
  every removed core string covered by map.json, every added string
  contains Cyrillic — no article, stem, option or key string removed.
- `p8.py compare`: **CLEAN** (150/150 noted, missing=[], extra=0,
  keydiff=[]).
- `occlusion_audit.py`: **0 flags** (selftest OK, 6 classes fired;
  core 0; NEW vs core 0).
- `boxtitle_check.py`: **0 DEFECT**, 0 OBSERVE, 0 marginal (20
  titles, 337 body lines).
- `spill_sweep.py`: **0 SPILL**, 64 OBSERVE (below-threshold
  candidates, same class as core).
- pdftotext print vs web: byte-identical (above). pdffonts (web):
  Newsreader, UnifrakturMaguntia, Noto Sans, Noto Serif, Noto
  Sans/Serif CJK SC embedded, all subset + ToUnicode.
- Visual: all 8 cards viewed on the final render — no overflow,
  overlap, truncation or footer intrusion; Cyrillic word spacing
  clean after F1–F2 (head line, serif boxes, captions, P8 notes);
  images and Russian captions match; TO-FILL markers visible on P4
  as in core.
- Leakage scan: TO-FILL exactly 2; no TODO/FIXME; single VOL.8
  mention is the correct reader-letter disclosure, VOL.10 is the
  next-week strip.

## TO-FILL (carried from core, verbatim)

1. **P4 Intercontinental final result** (Paris Saint-Germain ×
   Mamelodi Sundowns, Wed 16 December, after the 14 December press
   time): `[TO-FILL: resultado da final da Copa Intercontinental, 16 de dezembro]`
2. **P4 Liga Portugal results 21, 22 and 27 December**:
   `[TO-FILL: resultados da Liga Portugal, 21, 22 e 27 de dezembro]`
   No exercise depends on either result. Fill at closing review from
   official sources (FIFA / Liga Portugal).

## Files

- `2026-w52-pt-ru.text.md` (59,930 B) · `A-Lucerna-VOL9.pdf` (print) ·
  `2026-w52-pt-ru.web.pdf` (web, text layer) · `ABSTRACT.txt` (669 B)
- `WEEKLY-KIT.md` (this file) · `SYNC-LOG.md` · `FIX-LOG.md` (F1–F2, R2) ·
  `proofread-round1.md` (builder self-check, NOT FINAL)
- `svg/` (8), `cards/` (8 PNG), `assets/`, `content*.py`, `bslib4.py`,
  `svglib.py` (`_D5_READER="ru"`, D2 trailing-space fix, F1 serif
  Cyrillic routing, F2 unkerned run measurement), `run.py`,
  `render.py`, `dump_reg.py`, `gates_core.py` (core copy, Portuguese
  checks — not re-run for this fan-out)
- Scratch (own, cleaned of large intermediates): map.json (199
  entries), gen/apply/fix scripts, build/gate/render logs.
