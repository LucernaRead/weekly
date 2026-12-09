# WEEKLY-KIT — 2026-w51-pt-ko

Edition: Portuguese target × Korean reader, VOL.8, week 14–20 December 2026.
Slug `2026-w51-pt-ko`.

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-pt/`
  (FINAL, independent round 3, 0 issues). Core print PDF 9,428,192 B, sha256
  `92d1c24bf0577ec7e20f0427b5ccf8bac417ce79e120183c19bca7731c7ebb69`;
  core web PDF 935,690 B, sha256
  `eb48e43608a34ddeda5d843154f65fb8f633c54b34756c7f4d8176106e12d0e5`;
  core text.md 48,277 B, sha256
  `9b5d1ff2ee037c1a3a02d5d4a6afb342af17c650a590a3e2ccd14bc776cd9c7e`;
  core ABSTRACT.txt 418 B, sha256
  `5ae24b740e552644aa8148d7cb052c8bbf168fc76270f8db1f267595c905b855`.
  150 exercises A2 48 / B1 71 / B2 31; model text 100 words.
  Lead: «Dois gigantes do cinema em dois dias» (Dunesday: Avengers Wed 16/12,
  Dune Thu 17/12; 13th-salary 2nd instalment Fri 18/12; Mega da Virada).
  1 TO-FILL (see below).
- Reference: W51 en-ko fan-out (Korean furniture conventions: footer forms,
  gloss prefix `해설 — `, P8 separator `— 제 {n} 면 —`, type names) and the
  W51 pt-en fan-out (map/applier design, gate scripts; same core, 206-entry
  map reused as the translation inventory).
- Scratch (this build):
  `hidden_files/w51/scratch-fanout-pt-ko-dec08/` (map.json, gen_map_ko.py,
  adapt_scripts.py, apply_map.py, dump_core_reg.py, export_text_fanout.py,
  three_way_check.py, three_way_b3.py, measure_junctions2.py,
  crop_junctions.py, apply_d2b.py, check_text_edits.py,
  check_target_identity.py, core-registry.json, registry.json, build.log,
  freeze.log, freeze-diff.json, freeze-core/, p8-extract.json,
  p8-compare.json, occlusion.json, boxtitle.log, spill.log,
  three_way_check.log, three_way_b3.log, junctions2.json, print.txt,
  web.txt, print-layout.txt, web-layout.txt, p8-measure.log).

## Build

- Copied the core's build sources (content12/34/56/7/8.py, bslib4.py,
  svglib.py, run.py, render.py, dump_reg.py, assets/) then applied a
  203-entry whole-literal translation map (scratch `map.json`, applied by
  `apply_map.py` with per-entry count verification; aborts without writing
  on any count mismatch; compile check). Map sources: the pt-en map's 206
  old strings + counts (same core), minus 3 dropped entries and with the
  furniture entries re-aimed at the Korean-reader precedent (see below).
  No edition `.py`/`.md` build source was hand-edited; every text change
  went through the map. Dropped vs pt-en: idx 1 `_D5_READER "cjk"→"latin"`
  (core-pt already `"cjk"`, correct for a Korean reader); idx 6
  `"VOL. 8 OITAVA EDIÇÃO"` (ko-native precedent keeps the target-language
  ordinal); idx 8 `"14 A 20 DE DEZEMBRO DE 2026"` (ko-native precedent keeps
  the target-language date strip).
- Korean furniture (en-ko precedent): footer left
  `A Lucerna　포르투갈어 주간지 VOL.8　본문은 포르투갈어　해설은 한국어`;
  footer right `제 {n} 면 / 총 {total} 면`; gloss prefix `해설 — `; P8
  separator `— 제 {n} 면 —`; masthead line
  `TODA SEMANA EM PORTUGUÊS　매주 포르투갈어로`; learners' line
  `포르투갈어 본문　한국어 해설 — 한국 독자를 위한 판`; kicker
  `포르투갈어 주간지　VOL.8　O CINEMA　O 13º　A MEGA DA VIRADA`
  (only the language-name part translated, PT topic words kept).
  Type names: 문장 완성 / 객관식 / 단어 연결하기 / 문장 만들기 / 참/거짓 /
  다시 쓰기 / 글쓰기; instr `"Complete"` → `"빈칸 채우기"`,
  `"Responda"` → `"답하기"`,
  `"Ligue a palavra à definição"` → `"단어와 뜻 연결하기"`.
  "Multishow" → 멀티쇼; "Mega da Virada" → 메가 다 비라다;
  "Bolsa Família" → 보우사 파밀리아.
- run.py: rc=0, zero warnings, TOTAL 150 exercises, MODEL 100 words.
  Flow ends: P1-headline 1672/1828; P1-tv 2184/2300; P1-quiz 2559/2560;
  P2-feature 1409/1540; P2-ex 2338/2580; P3-main 1477/1560; P3-ex 2467/2580;
  P4-main 1069/1080; P4-ex 2457/2580; P5-main 879/1560; P5-ex 1794/2580;
  P6-main 959/1520; P6-ex 2445/2580; P7-a2 1220/1560; P7-b1 1154/1560;
  P7-b2 1217/1560; P7 image ends ~1659.5; P7 col3 1633.4; P8-ex 949/1252;
  P8-keys 2387/2560 (flow cursor; true last baseline 2537.09, see Gates).
- 150 exercises; by page 10/18/18/18/18/18/12/38; A2 48 / B1 71 / B2 31.
  Types (translated names): 문장 완성 74, 객관식 49, 단어 연결하기 12,
  문장 만들기 7, 참/거짓 3, 다시 쓰기 4, 글쓰기 1.
- Print PDF: `Lucerna-VOL8.pdf` — 13,151,765 B, sha256
  `2f4bc6e00dd94ff46399c7c3af386315b7bb46ed05ea7175a78d049995fc551d`.
- Web PDF: `Lucerna-VOL8.web.pdf` — 1,308,710 B, sha256
  `b796f4620fdb16b5fec83484db19abbb79ac6fc7711b0635816f77c498698631`
  (via `tools/webpdf.py svg/ …`; 51,314 text bytes).
- Text export: `2026-w51-pt-ko.text.md`, 52,848 B, sha256
  `cac8981cf263205b50a6787b87ac8d9f150474e65e0752e8d280fc9d6f7c8e9d`
  (exported from the build sources, not from the PDF).
- ABSTRACT.txt: Korean, 403 B, sha256
  `b9be4fcfa2da951f0173eef92f80218913e4dacb9316babefb86643d55381fec`
  (single line, no ASCII double quotes; masthead name, target-language
  name, A2–B2, 150 exercises; topics: Avengers/Dune, 13th salary,
  Mega da Virada, Palmeiras penta, Fuvest 2nd phase, covid rising).

## Gates (final render, 2026-12-08 22:13–22:16 UTC)

- run.py: zero warnings. dump_reg.py: registry 150, same page/level/type
  breakdown as the core.
- Freeze baseline (this edition): 8/8 SVGs byte-identical
  (self-reproduction).
- Freeze diff core-vs-edition (adjudicated per item, Korean edition):
  added CJK 3,540 chars (all Korean explanation layer); added Latin 287
  strings — all adjudicated legitimate: Portuguese headwords quoted inside
  Korean glosses/notes (e.g. `a estreia = `, `quina — `, `· desconto`,
  `(pretérito perfeito) `, `«quando», «se», «quem» `, `Papai Noel`,
  `«Merry Old Santa Claus», 1881`), furniture run fragments (`VOL.8`,
  `VOL.9`, `VOL.7`), and P8 answer keys with Korean notes. Removed strings
  are all PT explanation-layer strings (instructions, captions, type names,
  learners' line, P8 notes); no article text removed. U+3000 standalone
  nodes removed 3–6/page are run-merging only: U+3000 chars in SVGs core 73
  vs edition 74, all present.
- p8 extract: noted set 150/150. p8 compare vs core: CLEAN, missing=[],
  extra_count=0, keydiff=[150] (Q150 prints `✓ <note>` by design, same as
  pt-en). **Core-p8 note:** the on-disk core SVG
  `core-pt/svg/p8-avaliacao.svg` (sha256 `2e39c005…`) is STALE — it holds
  only 38 local answers (regenerated standalone 2026-12-07 15:16–15:18,
  after the 15:05 fix2 gates passed 150/150); it does NOT match the core
  KIT's recorded FINAL hash `aba91276…` nor the shipped core PDFs (verified
  by pdftotext: all 8 `— Página N —` separators + answers 1–150 present).
  The core's sources are unaffected (this build from them yields 150).
  The compare above ran against the freeze-baseline regenerated core P8
  (scratch `freeze-core/build-copy/svg/p8-avaliacao.svg`, sha256
  `aba91276…`, exactly the KIT hash), the same workaround pt-en used.
  The stale on-disk core SVG was NOT modified (core is read-only);
  reported to the coordinator for a decision.
- Geometric occlusion audit: 0 flags (selftest OK, all 6 planted classes
  fired). Boxtitle: 20 titles, 467 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal. Spill sweep: 31 boxes, 94 candidates, 0 SPILL, 94 OBSERVE.
- Registry: 150; by page/level/type as above; keydiff vs core: [] (all
  keys stay Portuguese; only `type`/`note` translated).
- Three-way key check: (a) registry vs core 150/150; (b) registry vs
  printed keys 150/150; (c) key-in-article (first word) 64 checked,
  0 missing. three_way_b3: 73 multi-char keys checked, 0 missing from
  the print-PDF answers region; Q150 present (space-stripped).
- pdftotext print vs web: byte-identical, 51,314 bytes (raw and `-layout`).
  8 pages in both PDFs, 1462.5 × 2025 pts.
- Target-content identity (text level, `.text.md` vs core): only the
  legitimate header lines differ (title form; reader language `Korean
  (ko)`). The 39 Portuguese→Portuguese near-duplicate pairs reported by
  `check_text_edits.py` are export-format artefacts only (line-wrap width,
  `EXERCISE:` / `MATCH:` prefixes, `Pág. N` concatenation in the core
  export) — no article, stem, key or model-text word changed.
- D2 junctions (measured on the final render cards): 164 junctions, 0 at
  ≤1 px, 0 unmeasured; min gap 4 px (p8 `«Pai Natal», ` → `브라질에서는`),
  distribution 4–28 px. Plain D2 (ported verbatim from core-ko) stands;
  D2b was prepared (`apply_d2b.py` in scratch) but NOT applied — no
  evidence for it. The 4 px worst junction is a normal inter-word space,
  confirmed on the full-card view.
- P8 min font (PyMuPDF on the print PDF, p. 8): 10.125 pt (min), 34.5 pt
  (max) — same as the core. P8 true last baseline (not the flow cursor):
  SVG max non-footer text y = 2537.09 (PDF span origin 1902.82 pt; page
  height 2025 pt; footer at SVG 2624 / PDF 1968.0). The flow cursor
  (2387) understates it because columns end at different heights; the
  last line is answer 144's wrapped note tail in column 3. 22.9 SVG units
  of headroom below the 2560 guide.
- Render: lock claimed attempt 6 at 22:13:15Z (previous holder pt-it,
  released first; 1,792 MB available at render time), 8 cards 22:13–22:14,
  print PDF 22:15, web PDF 22:16; lock released by owner 22:16:08Z.
- Proofread round 1 (self): full read of the exported text + visual read
  of all 8 rendered cards — see `proofread-round1-self.md`.
  **Verdict: 0 issues found in self round 1. NOT FINAL — an independent
  proofread round is still required before publication.**

## Fixes

- **D2 (render path, edition's `svglib.py` copy only).** Core-pt's
  `svglib.py` has NO D2 fix. Plain D2 ported verbatim from core-ko's
  `svglib.py` via map entry 0 (trailing-space runs advance by unkerned
  per-char width sum). Source strings never edited. Evidence: 164/164
  junctions measured on the final render cards, 0 at ≤1 px (min 4 px).
  D2b (per-glyph rounded sum) was adapted and kept in scratch
  (`apply_d2b.py`) but not applied — the plain-D2 evidence does not call
  for it.
- **No content fixes.** The self round-1 proofread found no article,
  exercise, key or note error to fix. No target-content line was changed
  from the core: `check_target_identity.py` reports 0 uncovered differing
  core lines.
- **Core-p8 stale SVG (observation, not a fix).** See Gates above. The
  core was not modified; the finding is reported to the coordinator.

## TO-FILL (1, verbatim from the core)

- P3 Prêmio Multishow 2026 winners (ceremony Wed 9 Dec, after 7 Dec press
  time). Printed text carries
  `[TO-FILL: vencedores do Prêmio Multishow 2026, 9 de dezembro]`.
- W50 pt promises (7, all fulfilled in the core): 4th Advent candle
  Sun 20/12 (purple); summer Mon 21/12 17h50 (VOL.9-week preview); Enem
  reapplication Tue 15 + Wed 16/12; cinema Thu 17/12; Encontro de Natal
  Sat 26/12 (VOL.9 preview); Christmas Fri 25/12 (VOL.9 preview); reader
  letters (example + disclosure, promise passes to VOL.9, nothing invented).

## Contents

- P1 Dunesday lead + numbers + word of the week `a estreia` + lightning
  quiz 7–10. P2 13th salary + Bolsa Família (Life) 11–28. P3 Sandy &
  Junior return + Multishow (Culture) 29–46. P4 Palmeiras penta, end of
  season (Sport) 47–64. P5 Fuvest + Enem (Youth) 65–82. P6 Covid rising
  (Deep Read) 83–100. P7 Language: Natal dates / pretérito perfeito /
  futuro do subjuntivo (Language) 101–112. P8 Assessment + all 150 answers
  (Complete 113–120, General 121–128, Reading 129–132, Sentences 133–136,
  Rewrite 137–140, Words 141–144, Cinema 145–149, Writing 150 + model
  text 100 words).
