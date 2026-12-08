# WEEKLY-KIT — 2026-w51-ru-en

Edition: Russian target × English reader, VOL.8, week 14–20 December 2026.
Slug `2026-w51-ru-en`. First ru-family edition of W51.

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-ru/`
  (FINAL; build 2026-12-07). Core print PDF 17,000,656 B, sha256
  `3ef3447b5379cea97028ddfe198b5c5b70a9e4afd455f43abad437d32803891b`;
  core web PDF 2,454,802 B, sha256
  `b977da43c08aa451913af45ca410fa3764bb5e216f0aa6b618ca70a7d70f98b4`.
- Reference: W50 ru-en fan-out (same pair — native gloss prefix
  `Note — ` + footer forms copied from it).
- SOP: `hidden_files/w51/SOP-2026-w51.md`.
- Scratch (this build): `hidden_files/w51/scratch-fanout-ru-en-dec07/`
  (map.json, apply_map.py, build*.log, render.log, registry.json,
  core-registry.json, checks.py, three_way_check.py, junction_check.py,
  adjudicate_diff.py, p8-extract.json, freeze-diff.json, print.txt,
  web.txt, dump-cjk.log, occlusion-fix1.json).

## Build

- Copied the core's build sources (content12/34/56/7/8.py, bslib4.py,
  svglib.py, run.py, render.py, dump_cjk.py, ru_textmd.py, check_core.py,
  assets/) unchanged, then applied a 212-entry global + 13-entry scoped
  literal translation map (scratch `map.json`, applied by `apply_map.py`
  with per-entry count verification; the applier aborts without writing
  on any count mismatch; scoped entries applied per file in descending
  occurrence order). Diff vs core is symmetric per file (content12 63/63,
  content34 138, content56 156, content7 88, content8 102, bslib4 13,
  render 4, run 2; svglib.py identical): only explanation-layer lines
  changed.
- run.py: rc=0, zero FLOW OVERFLOW / HEAD TOO WIDE, TOTAL 150 exercises,
  MODEL 86 words. Flow ends: P1-headline col 2/2 y=1539; P1-snow y=2161;
  P1-quiz col 3/3 y=2521; P2-feature y=615; P2-ex y=2341; P3-feature
  y=501; P3-ex y=1883; P4-main y=829; P4 tables end 1690.22; P4-ex
  y=1990; P5-feature col 1/2 y=1434; P5-ex col 2/3 y=2594 (bottom 2580 —
  last glyph inside the 2560 guide, last exercise body line y=2557.2,
  occlusion audit 0 flags); P6-main y=387; P6 chart ends 1794; P6-ex
  y=2248; P7-a2 y=1127, b1 y=1154, b2 y=1154; P7 pushkin ends 1577.45;
  P7 col3 ends 1755.86; P8-ex y=929; P8-keys col 3/3 y=2217.77;
  P8 morozko ends 2559.37.
- 150 exercises; by page 10/18/18/18/18/18/12/38; A2 41 / B1 84 /
  B2 25. Types (translated names): Sentence completion 54, Multiple
  choice 55, Matching 20, Sentence building 12, Rewrite 4, Paraphrase 4,
  writing 1.
- Print PDF: `Lucerna-VOL8-ru-en.pdf` — 678,365 B, sha256
  `55572017616b88cc528d75cbb02192d3067e99e1d6feb94708db1ca9e97f942c`
  (SLIM: render.py fat 19,705,162 B → `tools/jpeg_passthrough.py`
  A4×150 PPI q80 → 724,706 B → `tools/font_dedup.py` → 678,365 B;
  pdftotext of the slim PDF is byte-identical to the fat PDF's
  text layer, 112,783 B layout / 58,945 B plain. Fix 2, 2026-12-08.
  Pre-fix fat PDF was 19,705,128 B, sha256
  `8540d85268bbdd2631ab68b36089120d68eec8331a2b488e27d5334a132ecdde`.)
- Web PDF: `Lucerna-VOL8-ru-en.web.pdf` — 2,785,282 B, sha256
  `e93048b664a87565d862b3f5c57b4e34977e2bc969c5c37a9deb01208b1e76d6`
  (via `tools/webpdf.py svg/ …`; 58,945 text bytes).
- Text export: `2026-w51-ru-en.text.md`, 65,389 B, sha256
  `a17edfd8777973315492ed15769c35279f6017df9c49b3f6eb58bf08f8b5dec9`
  (exported from the build sources via `ru_textmd.py`, not from the PDF;
  150 exercises, 288 blocks).
- ABSTRACT.txt: English, one line, practice framing, no ASCII double
  quotes (372 B, sha256
  `c954e6ef4590b10b2433925998a798001a3bb5beef980ba7d8596a12c35bee45`).

## Gates (final render, 2026-12-07 19:22:29Z; re-run after fix 2, 2026-12-08 — see FIX-LOG.md)

- run.py: rc=0, zero warnings.
- freeze.py baseline (edition self-reproduction): 8/8 byte-identical.
- freeze.py diff vs core: adjudicated PASS — bad_removed=0,
  bad_added=0 (added Latin strings 382, all English explanation layer;
  added CJK is only U+3000 separators, 50 chars; the Morozko caption on
  P8 is drawn in this edition and skipped in the core by the same
  conditional code).
- p8.py extract: 150/150 noted; compare vs core CLEAN, missing=[],
  extra_count=0, keydiff=[].
- occlusion_audit.py: selftest OK, 0 flags.
- checks.py PASS: 8 golden quotes ×2, top strip ×1, footer ×8,
  TO-FILL 10, no forbidden strings, `Page N of 8` ×1 each.
- Three-way key check PASS: registry vs core 149/150 (only #150, the
  writing label, legitimately translated); registry vs printed keys
  149/149; key-in-article 150 checked, 0 missing; ex. 71 key `трилогия`
  unchanged.
- pdftotext print vs web: byte-identical (112,783 B layout; 58,945 B plain).
- dump_cjk.py: 75 hit lines, all U+3000 separators only.
- Junction-spacing check PASS: 137 space-intended Cyrillic↔Latin
  junctions, min rendered gap 4 px, 0 below 1 px.
- P8 last baseline y=2547.3 (`120. B — 10 January`), footer hline 2596,
  48.7 px clearance.

## Translation decisions

Translated into English (W50 pair precedent): gloss prefix
`Пояснение｜` → `Note — `; exercise type names (Дополните→Sentence
completion, Выберите→Multiple choice, Сопоставьте→Matching,
Составьте→Sentence building, Перепишите→Rewrite,
Перефразируйте→Paraphrase, Сочинение→writing); `instr` values
(Вставьте→Fill in, Составьте→Build the sentence, Перепишите→Rewrite,
Перефразируйте→Paraphrase, Сочинение→Write, Соедините даты→Match the
dates, Соедините пары→Match the pairs); registry notes (`X — definition`
→ `X = English`; verb forms `X — Y` → `X → Y`; dates `17 декабря`→
`17 December`; names transliterated); match-set notes (drop ` — `,
romanize/translate headword, keep letter); box/band titles bilingual
with U+3000 separator; exercise-header `Answers on page 8` notes;
P8 title + right note; P6 chart disclaimer (Russian kept + English
appended); F-MAIL disclosure; footer (`Lucerna RUSSIAN WEEKLY VOL.8
Russian text English explanations`) and page (`Page {n} of {total}`).

Kept Russian (byte-identical to core): section heads, band subtitles,
article paras, captions + credits, TO-FILL box bodies, P7
language-column paras, golden quotes, example letters, model text,
match-set lefts, `— СТРАНИЦА N —` separators, exercise stems and keys
(except the #150 writing label, translated). No badge line (W51 P1 has
the banner at y=470, no room at y=614; the top strip carries the
identification). `О ЧЁМ ПИШУТ IN THE NEWS` set at 24pt, not 27pt
(W50 fix2 lesson). NOTE_RIGHT = RIGHT − 10 ported from W50 (PIL
under-measures end-anchored notes ~5px); used only for the P1 quiz note
+ the 5 exercise-header `Answers on page 8` notes.

## TO-FILL ×10 (carried over verbatim, none filled)

- Grand Prix Final results, Chongqing 10–13 Dec.
- First Channel Cup results 9–13 Dec.
- KHL derby Dynamo–Spartak 15 Dec 19:30 (score).
- `Ёлки 13` first-week box office.
- Moscow weather 14–20 Dec.
- `Щелкунчик` (Navka ice show) first-week reviews / box office.
- (4 further score slots in the First Channel Cup table.)

## Standing rules honoured

- F-MAIL: no real letters had arrived; the editor's example letters +
  disclosure are printed, in English framing; no reader letter invented.
- 14 Dec 2026 is a Monday (verified with `date -d`); P8 ex. 113 note
  `Monday 14 December` is correct.
- No commit, no push (parent handles insertion).

## Proofread record

- Self-proofread round 1: `proofread-round1.md` in this directory.
  One defect found and fixed: F1 ex. 15 note `11 дней` → `11 days`
  (see `FIX-LOG.md`); all affected gates re-run green after the fix.
- Independent proofread round 1: `proofread-round1-independent.md`
  — FINAL, 0 issues, but it predates fix 2 (the palladium sentence
  was a known pending cascade fix at the time).
- Fix 2 (2026-12-08): ru palladium date correction, `content56.py:130`
  (see `FIX-LOG.md`); builder self-check
  `proofread-fix2-builder-selfcheck.md` (builder self-check only —
  NOT FINAL, NOT independent). All gates re-run green after the fix.
- Independent proofread round 2: pending (this edition is ready for it).
