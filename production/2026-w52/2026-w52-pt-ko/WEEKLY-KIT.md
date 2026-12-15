# WEEKLY KIT — 2026-w52-pt-ko (fan-out from core-pt, VOL.9), issue week 2026-12-21 – 2026-12-27

**Status:** built, rendered, all gates green; builder self-proofread
round 1 done with 9 takeover fixes; independent round 2 NOT FINAL
(5 items) fixed 2026-12-15 (`proofread-round2-independent.md`,
`FIX-LOG.md`);
**not final** — a fresh independent proofreading round follows
(SOP §8.4). No insert, no commit, no push, no index.json change
(per brief; parent handles those).

Fan-out of core-pt (round-3 independent FINAL; core four SHA re-verified
before work — see SYNC-LOG.md). Only the explanation layer was translated
to Korean (map-ko.json, 200 entries, 427 replacements, two-phase apply);
all Portuguese target content is byte-identical to the core — registry
keys 150/150 same strings, P8 keydiff=[]. The first builder was drained
waiting for the render lock (no PDFs/KIT/proofread); the takeover builder
re-audited, fixed, re-ran gates, and rendered (2026-12-15).

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green
  `#37402f`, olive `#46581f`, goose-yellow `#f6e08e`; Newsreader (Latin)
  + Noto Serif/Sans CJK **KR** face (`svglib.py` `_kr_index`, CJK
  `-kern` measurement fix, closing-punctuation wrap guard). Masthead:
  `A Lucerna` (Portuguese feminine article, SOP §1). Head lines:
  `VOL. 9　제9호` / `매주 포르투갈어로　본문은 포르투갈어, 해설은 한국어` /
  `2026년 12월 21일–27일` /
  `포르투갈어 주간지　VOL.9　O VERÃO　O NATAL　A MEGA DA VIRADA`.
  Foot line: `A Lucerna　포르투갈어 주간지 VOL.9　본문은 포르투갈어　해설은 한국어`;
  page line: `제 {n} 면 / 총 8 면`.
- 8-page ladder (§4) and contents identical to core-pt: P1 capa «Natal de
  chinelo» / P2 vida (ceia, panetone) / P3 cultura (Gramado, Lisboa,
  Multishow) / P4 esporte (férias no Brasil, Liga Portugal, São
  Silvestre) / P5 jovens (cinema, férias) / P6 aprofundamento (El Niño,
  varejo, Mega) / P7 língua (datas, ir+infinitivo, futuro do subjuntivo)
  / P8 avaliação e respostas.
- 150 exercises, unified numbering, P8 answers from the registry (§5);
  Q150 key `Texto modelo abaixo` (same string as core), note
  `모범 답안은 아래 (86단어)`.
- Images: same PD/CC0 files as core (credits/md5 in core KIT §7);
  captions in Korean, credit lines as core.
- Print PDF: CairoSVG render + `flate_to_jpeg.py --quality 80` +
  `font_dedup.py`. Web PDF: `tools/webpdf.py` + flate q80 (q85 also
  measured, see Measurements); text layer byte-identical to print.

## Translation scope

- Korean: masthead/foot/page furniture, gloss prefix `해설`, all glosses
  and bridges, exercise instructions and type names (문장 완성 74 /
  선택 49 / 어휘 12 / 문장 만들기 7 / 참/거짓 3 / 바꿔 쓰기 4 / 작문 1),
  all 150 answer-key notes, photo captions, word-of-the-week explanation,
  four «당신은요?» prompts, P7 word box, reader-letter label/disclosure,
  ABSTRACT.txt. `feriado prolongado` = 연휴 (Fri holiday + weekend).
- Portuguese (byte-identical): articles, headlines, stems, options,
  match definitions, keys, facts, box/section titles, P7 teaching
  paragraphs and error clinic, example letter, model text, next-week
  strip, both TO-FILL markers verbatim.

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-pt-ko`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-pt-ko`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Render lock: `/home/hatch/workspace/weekly-git/tools/render.lock.d`
(driver `render_locked.py` in scratch: tight foreground poll, atomic
mkdir claim, ≥500 MB available gate, release only own lock).

```
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-pt-ko/export_text.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python -u /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-pt-ko/render_locked.py
# gates (tools in /home/hatch/workspace/weekly-git/tools/)
freeze.py baseline --build ../production/2026-w52/core-pt --core-svg ../production/2026-w52/core-pt/svg --out <scratch>/freeze-baseline-takeover
freeze.py diff --core-svg ../production/2026-w52/core-pt/svg --edition-svg ../production/2026-w52/2026-w52-pt-ko/svg
p8.py compare --core-p8 ../production/2026-w52/core-pt/svg/p8-avaliacao.svg --edition-p8 ../production/2026-w52/2026-w52-pt-ko/svg/p8-avaliacao.svg --total 150
occlusion_audit.py ../production/2026-w52/2026-w52-pt-ko/svg --core ../production/2026-w52/core-pt/svg
boxtitle_check.py ../production/2026-w52/2026-w52-pt-ko
spill_sweep.py ../production/2026-w52/2026-w52-pt-ko
```

## Measurements (2026-12-15, final build)

- Print PDF: `A-Lucerna-VOL9.pdf` · **1,027,116 B** · 8 pp ·
  1462.5×2025 pt · sha256
  `845996614dccd1ad793c009882ffba25601b1702ed1e701a1cfa267af7ba88a8`
  (raw 9,678,804 → flate q80 5,143,705 → font_dedup 1,027,116;
  render mean-abs-diff raw vs slim worst page 0.000160).
- Web PDF: `2026-w52-pt-ko.web.pdf` · **777,990 B** · 8 pp ·
  **54,640 bytes of text** · sha256
  `c4813087b880a26c159acd718269fd10e4d2033673c614a655abdddabed35a4e`
  (raw 1,840,854 → flate q80 777,990; worst-page render diff 0.000469,
  within the 0.0005 gate at q80, so q80 shipped; q85 measured
  792,296 B, worst 0.000118, not needed).
- Text layer: print vs web pdftotext 54,640 B each, diff 0 (plain);
  110,758 B each, diff 0 (`-layout`). TO-FILL in print text: exactly 2.
- text.md: **54,513 B**, sha256
  `90fcb01f254934fa75ff6498bd293b9b7d0efcc1c4eacf756437bd32ff4670ff`
  (title line: A Lucerna 포르투갈어 주간지 VOL.9 — Natal de chinelo …)
- ABSTRACT.txt: **560 B** (Korean, single line, no ASCII double
  quotes), sha256
  `1cfc7d844f0cea217b5d89d1235cf7add436b93e107736fc13ff11ddec09b5b4`
- Registry: TOTAL 150; A2 48 / B1 71 / B2 31; by page
  10/18/18/18/18/18/12/38; model words 86.
- Flow ends (final): P1 headline 1728/1828, tv 2184/2300, quiz
  2559/2560; P2 feature 1483/1540, ex 2338/2580; P3 main 1331/1560,
  ex 1765/2580; P4 main 959/1080, ex 1830/2580; P5 main 1416/1560,
  ex 1802/2580; P6 main 1431/1520, ex 2421/2580; P7 a2 1285, b1 1190,
  b2 1217 (/1560); P8 ex 910/1252, keys col 3 y=2460/2560. Zero FLOW
  OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- P8 answer min font **10.125 pt** (PyMuPDF print PDF p.8; floor
  9.75 pt, = core). Footer baseline 1968.0 pt; keys tail ends above it.
- Junction scan (print PDF, round-2 fix): 691 CJK↔Latin no-space
  junctions, min bbox gap −0.77 pt (was 739 / −3.03 pt; remaining
  negatives are em-dash/particle bbox artefacts, advances positive).
  D2/D2c/D2d junction guard ported into `svglib.py` (trailing-space
  and CJK runs advance by max(per-glyph rounded, unkerned) sum;
  no-space Hangul junctions keep ≥1.2 px ink gap) — footer
  해설은 한국어, voltar. 부정사, tiver. 시각, «quem» 뒤에는,
  Theater 객석, começar 현재형 all visually separated on cards.
- Render: round-2 fix re-render under lock (owner
  w52-pt-ko-round2fix, avail 1,318 MB at claim, atomic mkdir),
  render.py + webpdf.py + flate q80/q85 + font_dedup rc 0, q80
  chosen (worst 0.000469 ≤ 0.0005; q85 worst 0.000118 recorded),
  lock released by owner.
- SVG sha256: p1 `7031cc60c27f2d4bac9fdf8e98e31784b9e278a0ad164dee669af8267c51e88f`
  · p2 `53a2be200da30f31bf83cd48426f251d68607988e026f314100960612fff13f5`
  · p3 `5603665a57ce372c4c7358f8a6b75598fa336524c81d82b72506ddc35ca0d20f`
  · p4 `82d49117ad9b8ca21e88664af0ed4586142972b2689bf1ca8619a6c1aff3601e`
  · p5 `3b9c7a156001598af12aac9ca21861c0af2667095ec49d1556e3739cc3bf4004`
  · p6 `89517d21e3b9ecab57091f01a09a7792170cca9bbe7aa00f837b977036661414`
  · p7 `db5e72f3c0c212582c1abb1473e83c45fdaf29ac8d4a2070f6c7c7e6932e3a8d`
  · p8 `7effe5fcafec7b35309368b6d80060023aa1f234236d15563c5b8df851c91c71`

## Gate results (final build)

- `run.py`: rc 0, zero warnings, TOTAL 150 (levels/pages/types above).
- `freeze.py baseline` (core): **8/8 SVGs byte-identical**, core
  integrity re-hash unchanged.
- `freeze.py diff` (core vs edition): added CJK 3,406 chars (Korean
  explanation layer), added Latin strings 294 (re-wrap fragments /
  furniture). Identical-to-core string audit: every remaining
  Portuguese string is core layer (article/stem/option/key/title/
  credit/TO-FILL); no explanation leak (`Vamos praticar` absent).
- `p8.py compare`: **CLEAN** (core 150 noted, edition 150 noted,
  missing=[], extra=0, keydiff=[]).
- `occlusion_audit.py`: **0 flags** (selftest OK; core 0; NEW 0).
- `boxtitle_check.py`: **0 DEFECT**, 0 OBSERVE, 0 marginal (20 titles,
  437 body lines).
- `spill_sweep.py`: **0 SPILL**, 84 OBSERVE (core class).
- pdftotext print vs web: byte-identical (above). pdffonts print/web:
  Newsreader, UnifrakturMaguntia, Noto Sans/Serif CJK **KR** only —
  0 SC/TC/JP faces.
- Visual: all 8 cards viewed after the final render — no overflow,
  overlap, truncation or footer intrusion; badges/footers clear of
  image frames and right edge; Korean glosses/captions fit; images and
  credits match; TO-FILL markers visible on P4 as in core; P7 VOL.10
  disclosure unbroken; P8 answers legible to the footer.
- Leakage scan: TO-FILL exactly 2; no TODO/FIXME; `Vamos praticar` /
  긴 주말 / R$ 6.00 absent from sources.

## TO-FILL (carried from core, verbatim)

1. **P4 Intercontinental final result** (Paris Saint-Germain × Mamelodi
   Sundowns, Wed 16 December, after the 14 December press time):
   `[TO-FILL: resultado da final da Copa Intercontinental, 16 de dezembro]`
2. **P4 Liga Portugal results 21, 22 and 27 December**:
   `[TO-FILL: resultados da Liga Portugal, 21, 22 e 27 de dezembro]`
   No exercise depends on either result. Fill at closing review from
   official sources (FIFA / Liga Portugal).

## Files

- `2026-w52-pt-ko.text.md` (54,513 B) · `A-Lucerna-VOL9.pdf` (print) ·
  `2026-w52-pt-ko.web.pdf` (web, text layer) · `ABSTRACT.txt` (560 B)
- `WEEKLY-KIT.md` (this file) · `SYNC-LOG.md` · `FIX-LOG.md` ·
  `proofread-round1.md` (builder self-check, NOT FINAL)
- `svg/` (8), `cards/` (8 PNG), `assets/`, `content*.py`, `bslib4.py`,
  `svglib.py`, `run.py`, `render.py`, `dump_reg.py`, `gates_core.py`
  (core copy, Portuguese checks — not re-run for this fan-out)
- Scratch `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-pt-ko/`:
  map-ko.json (200 entries), gen/apply/fix scripts, build/gate/render
  logs, freeze/p8/occlusion/boxtitle/spill outputs, junction scanner,
  pdf_diff.py, fat/slim PDF intermediates.
