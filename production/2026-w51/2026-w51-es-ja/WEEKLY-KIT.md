# WEEKLY KIT — The Lucerna Spanish Weekly, VOL.8 (2026-W51, 14–20 Dec 2026)

Fan-out edition (target=es, reader=ja). 8 pages, 150 exercises, levels A2–B2.
Completed 2026-12-08 by the W51 es-ja completion builder (build 5) and the
fix agent (build 7 is final). Build 6 fixes three P8 answer notes
(notes 14/45/135) found by the coordinator's cross-edition check; see
FIX-LOG.md, fix4. Build 7 fixes the round-2 «Stranger Things» date error
(anniversary reframe) plus the Q78 stem, found by the independent
proofreader (round 2) and the es-pt round-5 proofreader; see FIX-LOG.md,
fix5. No commit, no push in this task. Spanish body text,
numbers, facts and answer keys are frozen from the core — only the
explanation layer was written in Japanese (glosses, notes, furniture,
answer notes, section instructions, captions). TO-FILL items are kept
verbatim.

## Spec

- Masthead: VOL.8, week of December 14 to December 20, 2026. Frontmatter
  vol = 8 (production/volumes.json, VOL.8 already allocated for 2026-W51).
- Structure (SOP §4): P1 lead + hot list + contents + briefs; P2 life;
  P3 culture; P4 sports; P5 youth; P6 deep-read + charts; P7 language
  column (3 levels) + error clinic + word of the week + reader letters +
  sentences of the week + next-issue preview; P8 assessment + writing +
  all answers.
- Exercises: 150 total; by page 10 / 18 / 18 / 18 / 18 / 18 / 12 / 38;
  by level A2 48 / B1 74 / B2 28; by type: 文を完成させなさい 47,
  選択問題 52, 語彙の組み合わせ 16, 文を作りなさい 7,
  文型を変えなさい 6, 正誤問題 4, 空所補充（選択問題） 13, 翻訳 4,
  作文 1. Unified registry numbering 1–150; P8 answers
  registry-generated. MCQ key distribution (n=52): unchanged from core.
- P8 model text: 99 words («Mi semana de Navidad»).
- P8 answers minimum font: 10.12pt (13.5 SVG units; same as the core).
- Reader language: Japanese (ja). Explanations fully in Japanese;
  excerpt in Spanish, shared across natives; abstract = practice
  framing, in Japanese. Pairing badge visible on masthead
  ("スペイン語週刊 VOL.8 本文はスペイン語 解説は日本語").

## Contents

Same as the core (target content byte-identical — see "Target identity"
below). P1 El Gordo draw Tue 22 Dec 9:00 Teatro Real (2.87bn euros,
400,000 per décimo); P2 Christmas markets (Plaza Mayor, Santa Llúcia
since 1786, Belén fair), lights, ice rink; P3 Goya nominations Tue 15
Dec 11:00 (232 features), Forqué awards Sat 19 Dec IFEMA, Avengers:
Doomsday Thu 17 Dec, Dune: Part Three Fri 18 Dec, Granada European
Capital of Culture 2031; P4 La Liga matchday 16 (Fri 11–Mon 14 Dec),
matchday 17 (Sat 19–Sun 20 Dec), Copa del Rey round of 32 (Tue 15–Thu
17 Dec), Champions matchday 6 (Tue 8–Wed 9 Dec); P5 Benidorm Fest songs
Thu 17 Dec (18 songs, final Sat 30 Jan 2027), Stranger Things vol. 2
a year ago (Thu 25 Dec 2025); Fri 25 Dec 2026 is the anniversary rewatch; P6 investiture (election 29 Nov, Cortes constituted Wed 23
Dec, investiture 15–20 Jan, absolute majority 176/350), Christmas food
basket +8.6%, pensions, retirement age 67 from 1 Jan 2027; P7 future
simple / lottery words / words of the year, error clinic, word of the
week (corazonada), reader letters (editor's example + disclosure,
promise rolled to VOL.9), 8 sentences of the week quoted verbatim from
this issue, NEXT WEEK VOL.9 preview; P8 cloze 8 + MCQ 8 + reading 4 +
sentence building 4 + translation 4 + matching 4 + admin dialogue 5 +
writing 1.

## TO-FILL (19 spots, all open at press time, all boxed, carried over verbatim)

- RAE director, 2nd vote Thu 10 Dec (P1 BREVES).
- Goya nominations, Tue 15 Dec 11:00 (P3 box).
- Forqué winners, Sat 19 Dec (P3 box).
- Jornada 16 results, 11–14 Dec (P4 article + P4 results box).
- Champions matchday 6 results, 8–9 Dec (P4 article + P4 results box).
- P4 fixtures note, final bare [TO-FILL] (results of J16 + Champions).
- P6 result box (10 spots): box title, official 29-N result head,
  participation, PP votes/seats, PSOE votes/seats, Vox votes/seats,
  absolute-majority (176)? question.
- Pensions, definitive figure Tue 15 Dec (P6 basket box).

## Target identity (fan-out proof)

- Registry vs core registry: 147/150 match on (page, level, key);
  keydiff=[137, 138, 150] — 137/138 are the two legitimate Japanese
  translation-exercise keys (137 "火曜日はエル・ゴルドの抽選日です。",
  138 "木曜日は歌が聴けます。"); 150 is the open-question pointer
  rendered in Japanese ("自由回答 — モデル文はこのページの下にあります").
  DECISION (kept, not frozen): Q150's key IS reader-facing — it appears
  in the text export (text.md:1383, "150. [B1] 作文 — 自由回答 — …"),
  so freezing the core's Chinese string would leak Chinese into this
  edition's reader-facing text. (es-en froze it in Chinese and its
  text.md:1383 still carries the Chinese string; that is a wart in
  es-en, not a rule to follow.) Export cross-check and three-way
  check (a) agree.
- P8 printed keys (from the P8 SVG): 150/150, registry vs printed
  150/150, missing=[] (Q150 prints only its note by design:
  "150. ✓ モデル文はHセクションを参照（99語）").
- p8.py extract: noted set 150/150 (core 150, edition 150); compare vs
  core: CLEAN, missing=[], extra_count=0, keydiff=[137, 138].
- freeze.py diff core vs edition: TOTAL added CJK 3532; TOTAL added
  Latin strings 93 (unexpected 93). The 93 are the Japanese
  explanation layer's Latin fragments (re-wrapped Spanish strings and
  P8 answer-key line prefixes — same Spanish words, new line breaks)
  plus the Q140 note run (see FIX-LOG.md, fix3). No Spanish content
  lost. Net-lost Latin strings vs the core are ONLY: the masthead
  "LUCERNA SPANISH WEEKLY" on every page (replaced by the Japanese
  masthead "スペイン語週刊", verified present in the P1 SVG); "belén"
  ×1 on P2 (it was embedded in the core's Chinese reader-letter
  prompt and is katakana ベレン in Japanese: "家ではベレンを飾りますか");
  P8 note attributions (core Chinese notes citing article titles,
  replaced by Japanese notes). Keys themselves preserved.
- Source diff edition vs core (content*.py, bslib4.py): translation map
  (scratch map.json + translations.py) plus the fixes in FIX-LOG.md.
  Keys, stems, bodies, article text untouched.

## Translation scope (Japanese explanation layer)

- Exercise instructions (空所を埋めなさい, 文を作りなさい, 翻訳,
  作文, 書き換えなさい, 単語と意味を合わせなさい, 正誤を判断しなさい,
  etc.), glosses (解説 – …), P8 key notes, section instructions,
  masthead tagline (毎週 スペイン語で読むスペイン語), footer
  (本文はスペイン語 解説は日本語), "— PÁGINA {n} —" separators kept in
  Spanish (page furniture), type names (see Spec), "解答は8ページ",
  "レベルは混ざっています。番号で探しなさい", "各解答に日本語の解説を
  1文 ✓ = モデル文", "解答 — ページ別に整理 番号で探しなさい".
- Kept in Spanish: all article text, stems, bodies, headlines, keys
  (except 137/138/150 — see above), model text, writing prompt,
  TO-FILL boxes, example letter text, captions, P7 teaching paragraphs,
  "— PÁGINA {n} —" separators, "LA PALABRA DE LA SEMANA" /
  "CARTAS DE LOS LECTORES" / "FRASES DE LA SEMANA" / "LA PRÓXIMA
  SEMANA" furniture heads (with Japanese gloss where the core had a
  Chinese one).

## §3 Build log

Build history (full detail in FIX-LOG.md): build 1 → fix1 (P1 BREVES
box height, 4 boxtitle defects, P2 title, P7 gloss, matching
instruction) → build 2 → build 3 (render 09:31–09:35 UTC) → fix2
(D2 junction, Q140 note 〜 removal) → build 3b/4 (SVGs re-run 09:43–
09:44; build-4 render interrupted by the 09:45 runtime restart drain)
→ completion builder re-ran run.py (build 4, SVGs byte-identical to
build 3b) and all SVG gates fresh → build-4 render + slim
(10:02:44–10:04:50 UTC) → D2 FAIL on the fresh PDF (−0.61pt at the
Q140 junction) → fix3 (one extra space after '=' in the Q140 note)
→ build 5 (run.py 10:10:18 UTC, all gates re-run fresh) → build-5
render + slim (10:14:55–10:17:32 UTC) → all PDF gates PASS. Final
build is 7: fix4 (P8 notes 14/45/135 — see FIX-LOG.md) → build 6
(run.py 10:30:52 UTC, all gates re-run fresh) → build-6 render + slim
(lock claimed 10:49:18 UTC after 133 × 5 s waits, released 10:52:04
UTC) → all gates PASS → fix5 (Stranger Things anniversary reframe +
Q78 stem — see FIX-LOG.md) → build 7 (run.py 11:30:57 UTC, all gates
re-run fresh) → build-7 render + slim (lock claimed 12:13:27 UTC
after 222 × 5 s waits, released 12:16:54 UTC) → all gates PASS.
- FIX2 (2026-12-10, published-edition correction — see FIX2-LOG.md):
  the Japanese explanation layer was rendered in Simplified Chinese
  fonts (sweep: 817 wrong-glyph occurrences / 152 distinct chars;
  shipped web PDF 24 CJKSC subsets, 0 JP). Fix: this edition's own
  `svglib.py` only — `_sc_index` → `_jp_index` (TTC index 2 → 0),
  families `Noto Serif/Sans CJK SC` → `Noto Serif/Sans CJK JP`
  (`_IDX` verified 0 for all four TTCs). Full re-render, all gates
  re-run fresh, all green and identical to build 7 (freeze CJK 3537 /
  Latin 112, p8 CLEAN, occlusion 0, D2 PASS min 0.486 pt, P8 baseline
  1910.85 pt). Text export byte-identical to build 7; registry
  identical pre/post fix; all 150 answer keys unchanged. New SHAs:
  print 560,437 B `242769f3…`, web 740,310 B `891c9a0b…` (text and
  ABSTRACT unchanged). **Unresolved: 9 pre-existing true kinsoku
  violations** (build-7 geometry — lone ）/。 line starts, lines
  ending in （/「; visually confirmed on cards), NOT fixed here: the
  FIX2 brief's fix is the font defect only, and repairing them needs
  a `wrap()` kinsoku pull-down (nl-ja FIX4 pattern) — a separate fix
  for the coordinator to dispatch. The fresh proofread round must be
  told about them.
- FIX3 (2026-12-10, published-edition correction — see FIX3-LOG.md):
  the 9 kinsoku violations + 1 strict-note are FIXED by porting the
  nl-ja FIX4 `_NO_START` pull-down into this edition's `svglib.py`
  `wrap()` (edition copy only), extended with ：/；/〕 and a new
  `_NO_END` line-end pull-down for opening brackets （/〔/「/『.
  No source string changed; `.text.md` byte-identical (diff 0 lines);
  registry 0 differing entries; all 150 answer keys unchanged. Full
  re-render, all gates re-run fresh, all green (freeze CJK 3537 /
  Latin 112, p8 CLEAN, occlusion 0, D2 PASS min 0.486 pt, P8 baseline
  1910.85 pt, kinsoku re-scan 0 violations / 0 strict-notes on 1,417
  visual lines). New SHAs: print 560,460 B `8fcbf15f…`, web 740,331 B
  `f6c7bb18…` (text and ABSTRACT unchanged). One reflowed box item
  (P2 NAVIDAD #2) grows 3 → 4 lines, shifting the rest of its column
  down 28.56 units — absorbed, no overflow.

```
cd production/2026-w51/2026-w51-es-ja
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/dump_reg.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/three_way_check.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text_fanout.py
# render (memory + lock gated: free -m available >= 500 MB; claim the
# lock first — see fix scratch render7.sh; 5 s tight poll while held)
sh <fix-scratch>/render7.sh   # runs render.py (webpdf.py is internal),
                          # then jpeg_passthrough.py + font_dedup.py
                          # on the print PDF (slim), flate_to_jpeg.py
                          # on the web PDF (slim, NO font_dedup on web),
                          # with pdftotext identity checks at each step
# gates (from weekly-git/tools/; SVG gates in <fix-scratch>/gates7.sh,
# PDF gates in <fix-scratch>/pdf_gates7.sh)
./venv/bin/python freeze.py baseline --build ../production/2026-w51/core-es \
  --core-svg ../production/2026-w51/core-es/svg --out <fix-scratch>/freeze7
./venv/bin/python freeze.py diff --core-svg ../production/2026-w51/core-es/svg \
  --edition-svg svg/ --json <fix-scratch>/freeze-diff7.json
./venv/bin/python p8.py extract --p8 svg/p8-ejercicios.svg --total 150
./venv/bin/python p8.py compare --core-p8 ../production/2026-w51/core-es/svg/p8-ejercicios.svg \
  --edition-p8 svg/p8-ejercicios.svg --total 150
./venv/bin/python occlusion_audit.py svg/ --core ../production/2026-w51/core-es/svg
./venv/bin/python boxtitle_check.py . --json-dir <fix-scratch>
./venv/bin/python spill_sweep.py . --json-dir <fix-scratch>
./venv/bin/python style_check.py La-Lucerna-VOL8-es-ja.pdf svg/
./venv/bin/python pdf_edge_scan.py . --json-dir <fix-scratch>
./venv/bin/python <fix-scratch>/d2_check.py svg/ La-Lucerna-VOL8-es-ja.pdf --json <fix-scratch>/d2-7.json
./venv/bin/python <fix-scratch>/p8_baseline7.py   # P8 last baseline from PDF span origins
pdftotext La-Lucerna-VOL8-es-ja.pdf print.txt
pdftotext La-Lucerna-VOL8-es-ja-web.pdf web.txt   # must be byte-identical
```

## Gates — exactly as run (final build 7, all fresh, 2026-12-08)

Build-7 scripts live in the fix scratch
`hidden_files/w51/scratch-fix-es-ja-stranger-dec08/` (`gates7.sh`,
`render7.sh`, `pdf_gates7.sh`, `p8_baseline7.py`, `d2_check.py` copy).
Build-6 gate results are superseded; only p5 and p8 changed vs build 6
(p1–p4, p6, p7 SVGs byte-identical), and every gate below was re-run fresh on
the build-7 artifacts.

- run.py: rc=0; TOTAL 150; by level A2 48 / B1 74 / B2 28; by page
  10/18/18/18/18/18/12/38; MODELO 99 words; no FLOW OVERFLOW / HEAD
  TOO WIDE / NOSPACE lines in the log (count 0); ALL DONE.
  (The first build-7 run.py produced a FLOW OVERFLOW in [P8-keys] —
  the longer Q68 key gloss "…初配信された" wrapped the P8 note to two
  lines and pushed the flow end to y=2590. The gloss was shortened to
  "…初配信" — same meaning, terse style as the other key glosses —
  and run.py re-run: flow end back to y=2564, identical to build 6,
  count 0. See FIX-LOG.md, fix5.)
- dump_reg.py (scratch): rc=0; registry 150 entries. Registry diff vs
  build 6: exactly 2 entries, both notes only, keys unchanged — Q68
  "…12月25日に配信" → "…12月25日に初配信", Q69 "…12月31日木曜日…"
  → "…12月31日水曜日…". The Q78 stem change is not in the registry
  (no stem field); its key "esperando" is unchanged (verified in the
  registry and in the P8 SVG).
- three_way_check.py (scratch): rc=0. (a) registry keys vs core
  147/150, diff=[137, 138, 150] (adjudicated above); (b) printed keys
  from P8 SVG 150/150, registry vs printed 150/150, missing=[];
  Q150 prints "✓ モデル文はHセクションを参照（99語）";
  (c) key-in-article 150 checked, missing=[].
- freeze.py baseline: rc=0; 8/8 core SVGs byte-identical; core
  integrity intact.
- freeze.py diff: rc=0; TOTAL added CJK 3537; TOTAL added Latin
  strings 112 (unexpected 112); per-page added CJK p1 220 / p2 377 /
  p3 289 / p4 295 / p5 348 / p6 125 / p7 453 / p8 1430. Diff vs build 6
  is exactly the changed items: p1–p4, p6, p7 identical; p5 +4 CJK
  (fact-box "1年前の" +3, etvous "見直し" +1 — the 金/木 swap nets
  zero) and p8 +1 CJK ("初" in the Q68 note — the 木/水 swap in the
  Q69 note nets zero); Latin +18 from the reflowed Spanish strings
  (article para, fact box, shb, etvous, Q68 stem, Q78 stem). Net-lost
  Latin adjudicated above (masthead, "belén" ×1, P8 note
  attributions only).
- p8.py extract: rc=0; noted set 150/150 (edition and core).
  p8.py compare: rc=0; CLEAN, missing=[], extra_count=0,
  keydiff=[137, 138].
- occlusion_audit.py: selftest rc=0 (all 6 planted classes fired);
  audit rc=0; 0 flags; core 0 flags; NEW vs core 0.
- boxtitle_check.py: rc=0; 34 titles, 449 body lines, 0 DEFECT,
  2 OBSERVE, 0 marginal. P2 title over +134.0px (core +112.0px,
  inherited); P5 title over +17.7px (core +17.7px, inherited). Both
  land in empty next-column space (verified on the cards).
- spill_sweep.py: rc=0; 30 boxes, 106 candidates, 0 SPILL, 106 OBSERVE.
- style_check.py: rc=0; 8 pages; min fonts P1 11.62 / P2 12.75 /
  P3 11.62 / P4 12.75 / P5 11.62 / P6 12.75 / P7 11.62 / P8 10.12 pt;
  badges 138 total (A2 42 / B1 71 / B2 25), no mismatches, badge
  non-ASCII hits none.
- pdf_edge_scan.py: rc=0; 8 pages, 0 TOUCH, 0 NEAR.
- d2_check.py: rc=0; 74 spaced junctions, min ink gap 0.486 pt;
  4 junctions < 1.0 pt, all p8 '='→CJK (0.49 "a de Navidad = クリス"
  y=2174.6; 0.62 "— semifinal = 準決勝（複数）" y=2494.4; 0.63
  "o — favorito = 優勝候補" y=2524.0; 0.77 "investidura = 就任投票"
  y=2073.2) — all four verified clean on card crops (visible gaps;
  the sub-1.0pt numbers are a PyMuPDF-bbox artifact: the Newsreader
  '=' bbox is wider than its ink — pixel-level analysis of the Q140
  junction showed a true ink gap of ≈ +4.5pt where the bbox gap read
  −0.61pt). 9 unmatched SVG junctions (8× footer masthead "刊→V" at
  y=2624, 1× p8 header "✓ = モデル文" at y=1302 — the footer/header
  U+3000 separator lines are not matched as spaced junctions by the
  PDF-line alignment; not defects). D2 PASS. Identical to build 6.
- print==web text identity: pdftotext plain + -layout byte-identical
  at every step — slim (deduped) vs fat, deduped vs pre-dedup,
  print vs web, web slim vs web fat. All seven comparisons IDENTICAL.
- checks.py: NO edition-local checks.py exists for es-ja (verified:
  no checks.py in the edition dir). NO checks.py run is claimed.
  Key integrity is covered by three_way_check.py + p8.py compare
  above; there is no family keycheck tool that applies to this
  edition.
- Fresh P5 and P8 cards viewed in full (build-7 renders, 2026-12-08):
  article para reflows cleanly across cols 1–2 and ends within bounds
  (flow[P5-main] y=1214, bottom 1560); fact-box line fits its box
  (4 wrapped lines, box height auto-computed); shb/etvous rewatch
  lines clean; Q68 stem "se estrenó", Q69 note "水曜日", Q78 stem
  "Todos estaban" all render correctly; P8 keys end above the footer
  rule (last baseline 2547.80 SVG, identical to build 6); no
  overflow/overlap/footer intrusion. The other 6 cards are unchanged
  (SVGs byte-identical to build 6) and were viewed in full at build 6.

## §5 Final artifacts (build 7)

- P8 last baseline MEASURED (not the flow cursor): SVG text
  y=2547.80 (entry 150, "150. ✓ モデル文はHセクションを参照（99語）");
  PDF span origin y=1910.85 pt (= 2547.80 × 0.75); span yMin 1899.20 /
  yMax 1913.75 pt; deepest content ink bottom 1918.17 pt. Core last
  baseline 2454.58 (+93.22 SVG units — the Japanese notes are longer
  than the Chinese notes). Footer rule y=2596 SVG = 1947 pt; footer
  text y=2624 SVG = 1968 pt. Clearance: last baseline → footer rule
  48.2 SVG units (36.15 pt); last baseline → footer text 76.2 units
  (57.15 pt); deepest ink bottom → footer rule 28.83 pt.
  All numbers IDENTICAL to build 6 (the Q68/Q69 note changes net to
  zero in layout after the Q68 gloss shortening; measured fresh on
  the build-7 PDF with `p8_baseline7.py`, SVG→PDF cross-check
  1910.85 vs 1910.85 pt).
- Print PDF (slim): 560,460 bytes,
  sha256 8fcbf15fa237382da02d3ae5fb340b8e635421002c163220a991c663d743682a
  (FIX3, 2026-12-10; FIX2 slim was 560,437 bytes,
  sha256 242769f349b0dd4c0a269b41a4dc05859e255356925dd3651d792431634ba74a;
  fat intermediate 7,541,295 B; after jpeg_passthrough 6,282,469 B;
  after font_dedup 560,460 B — 4 CJK families merged across 8 pages,
  all JP).
- Web PDF (slim): 740,331 bytes,
  sha256 f6c7bb1830c200471e200c9053ba9b4de313c30638a5b1a94806da29965f6e86
  (FIX3, 2026-12-10; FIX2 slim was 740,310 bytes,
  sha256 891c9a0ba1025e83e7cbdc3578ece0e3afb16528f84ad51e592c8eb9eb7f17bf;
  fat intermediate 877,005 B; after flate_to_jpeg 740,331 B — 3
  images re-encoded at the same pixel dimensions, 0 skipped; NO
  font_dedup on web. Text layer byte-identical to the fat web PDF,
  plain + layout; render diff web-vs-slim worst 0.000149 ≤ 0.0005.
  See SLIM-LOG.md.)
- text.md: 55,737 bytes,
  sha256 78a5bd4e5a14b485824f04e9cb4020a197bf70ebd56739dc4d21e0d7f0eec7a6
  (1,383 lines; registry keydiff vs core [137, 138, 150]; +101 B vs
  build 6 = exactly the reframed strings: article para, fact box,
  shb, etvous + gloss, Q68 stem + note, Q69 note, Q78 stem).
- ABSTRACT.txt: 281 bytes (Japanese),
  sha256 c2e55f3a580ee27f42b7d260a2cb4b90ba4ec651b8b2369f46da59c45bb33b80
  (unchanged from build 6).
- Edition SVG hashes (build 7; p1–p4, p6, p7 identical to build 6, only p5
  and p8 changed vs build 6 — fix5):
  - p1-portada c7257d51c022a45cf50da82b7805706b50ff26d4bb90b06d1fbef491da0775db
  - p2-vida d0c441e49842a4e90a8d2ba783b5a584b4dd6b7c4794637f7ccc0d1b98a5bf27
  - p3-cultura 635359f8dba5c0f9bf83ce4cc523dc5eb6e2f09579a84131827397f81460ff28
  - p4-deporte 5684e83c36034f24f18171d6a9aadf2a72c0ec8d1a9ed8d45916ed5ac8ddaf38
  - p5-juventud 035eb8ada089c04f5516de9850bcff2e3fb45a076e0a0ab65954eecb050198bb
  - p6-afondo dcf2de9ad7d527623638d052cd904df19f882b7bbbb6bf2f04c4f76832533475
  - p7-lengua 4c8b79fb64329389b364f5f75aafec15c49c1dc899bf4d1c8a1ec094649b7ba9
  - p8-ejercicios 0084bc3880db651a876c63eb4e5c240008d8af03c40a932ade76dd9e88e81569
- Core SVG hashes (for reference): p1 b033ef0674645354b279af81d4ae123604e62a46815c29a5958a86ba83e221fc;
  p2 3e425bb1dd2e3d8435a9f47db78ae15c5034031c083a288b58ff5dc102739571;
  p3 55d49cf2d7ea053ca419c76ea1f02fa7fdcec16806e575897b1d3d03d39b3f20;
  p4 1f566725cdffd25b1f6d6c64745b56c568020345dec01556e13ad46b8a7867c7;
  p5 26308f935092ecc20d451941765fa364d80c70463abea8183c574e0f37c4cb4f;
  p6 eb77b14979e1950e7ba448e255ee8fd04fa84e585e1481842a716acda7c9264f;
  p7 9f477b634704eb77cb3838038bd5f4941d44484597af2ceba0af41a5e1b9da0d;
  p8 8cedb243ae0ac5544756c078d050bbacae7f903971324d40288c43f87ec27d5b.

## Proofread record

- Round 1 (completion builder self-pass, 2026-12-08): full read of the
  exported text (1,383 lines) + fact-check against 2026-12-08 sources
  + visual check of all 8 rendered cards — see proofread-round1.md.
  Result CLEAN; zero findings requiring changes. One observation
  recorded for the independent reader (P6 timeline lists the 15–20 Jan
  investiture before the King's consultation round, although the
  consultations come first; prose order is correct). Defects found and
  fixed during the build are in FIX-LOG.md. Independent proofread
  (round 2) to follow; this edition is NOT claimed FINAL.
- Note: round 1 was read on the build-4 text export; build 5 changed
  only the Q140 note (one added space, "hay que =  なければならない")
  and its line reflow. The build-5 text export was re-verified
  byte-identical to build 4 except that one space (55,641 → 55,642 B);
  the CLEAN verdict stands.
- Fix-6 self-proofread (fix agent, 2026-12-08): see
  proofread-fix6-dec08.md. Scope is the three note fixes only (notes
  14/45/135): verified in the edition sources, the registry, the
  text export, the P8 SVG text runs, and on the rendered P8 card at
  full resolution; whole-edition grep confirms no remaining occurrence
  of either error; all gates re-run fresh on build 6 (see Gates).
  Verdict CLEAN. Independent proofread (round 2) to follow; this
  edition is NOT claimed FINAL.
- Fix-7 self-proofread (fix agent, 2026-12-08): see FIX-LOG.md, fix5.
  Scope is the Stranger Things anniversary reframe + Q78 only:
  verified in the edition sources, the registry (exactly 2 note
  changes, all keys preserved), the text export, the P5/P8 SVG text
  runs, and on the fresh rendered P5/P8 cards at full resolution;
  whole-edition grep confirms no remaining "viernes 25 de diciembre
  llega", "¿qué pasará con Once", "12月25日金曜日", "12月31日木曜日",
  or "Todos están ___ el capítulo final"; all gates re-run fresh on
  build 7 (see Gates). Verdict CLEAN. This edition is NOT claimed
  FINAL (the round-2 verdict stands until the coordinator re-reads).

## Notes / incidents

- Render lock contention: the build-4 driver (started 10:01:23Z, pid
  13970, 1,576 MB available) waited 16 × 5 s on
  fix-zh-tw-ko-dongzhi-dec08-completion (pid 4430), claimed the lock
  10:02:44Z, render + slim clean, lock released 10:04:50Z. The
  build-5 driver (started 10:14:45Z, pid 21389, 1,370 MB available)
  waited 2 × 5 s on fix-es-pt-r2-dec08 (pid 17736), claimed the lock
  10:14:55Z, render + slim clean, lock released 10:17:32Z. The
  build-6 driver (started 10:38:03Z, pid 33924, 1,521 MB available)
  waited 133 × 5 s across five holders (es-it-correction-dec08,
  fix-es-fr-spill-dec08, fanout-es-zh-cn-dec08, es-ru-fix-r2-dec08,
  fix-es-pt-r3-dec08), claimed the lock 10:49:18Z, render + slim
  clean, lock released 10:52:04Z (fix-es-en-r3-dec08 claimed it 2 s
  later). Neither driver ever touched another holder's lock.
- Build-7 render took three drivers. (1) Started 11:26:07Z (pid
  63332), claimed 11:29:33Z, rendered the PRE-Q78 SVGs (the Q78 scope
  addition arrived 11:30:45Z, mid-render); render rc=0, released
  11:31:13Z — those PDFs were STALE (pdftotext: "Todos están" 1×,
  "Todos estaban" 0×) and were discarded, overwritten by driver (3);
  no gate was ever claimed on them. (2) Started 11:33:09Z (pid
  69646), killed by a runtime restart ~11:53:50Z (last log line
  attempt 246/480) before ever claiming the lock — no render happened.
  (3) Started 11:54:39Z (pid 1385), claimed 12:13:27Z after 222 × 5 s
  waits, render + slim clean, released 12:16:54Z. The final PDFs were
  verified to contain "Todos estaban" 1× / "Todos están" 0× in both
  print and web text. Lesson (again): a scope addition that lands
  mid-render invalidates that render — re-render and re-verify the
  PDFs; do not trust the earlier rc=0.
- The previous builder was killed by a runtime restart drain at
  2026-12-08 09:45 UTC mid-build (build 3b/4). The completion builder
  verified its state on disk, re-ran run.py (build 4, SVGs
  byte-identical to build 3b) and re-ran every gate fresh; nothing was
  taken on trust from the interrupted builder's partial logs.
- Print PDF slimming: the fat print PDF (7,546,109 B) is dominated by
  per-page CJK font subsets (4 families × 8 pages). jpeg_passthrough
  took it to 6,287,283 B; font_dedup merged the subsets to 560,340 B.
  Text layer verified byte-identical (plain + layout) at each step.
  Build 6: fat 7,545,780 B → jpeg_passthrough 6,286,954 B →
  font_dedup 560,127 B. Web PDF slimming (new in build 6):
  flate_to_jpeg re-encoded 3 images at the same pixel dimensions
  (fat 881,002 B → 744,328 B), text layer byte-identical; no
  font_dedup on web. Build 7: fat 7,547,120 B → jpeg_passthrough
  6,288,294 B → font_dedup 560,781 B; web fat 882,156 B →
  flate_to_jpeg 745,482 B, text layer byte-identical; no font_dedup
  on web.
- First gates6.sh run had a script error (dump_reg.py /
  three_way_check.py pointed at the new scratch dir, where those
  scripts do not live — RC=2 both, stale build-5 registry copy).
  The two steps were re-run fresh from the correct paths (RC=0) and
  the fixed gates6.sh was re-run end-to-end (all RC=0); see
  FIX-LOG.md process note. A gate that did not run is not a pass.
- Known non-defects carried over from the core (not fixed): P2/P5
  box-title overhangs are inherited-class (see boxtitle above). The
  P6 timeline ordering observation is recorded in proofread-round1.md.
- Repo AGENTS.md says rendered PDFs/SVGs/PNGs are NOT kept in
  production/ (reproducible; final web PDFs under issues/) — the
  edition build dir holds working renders per the W50 fan-out
  precedent and the parent task; nothing from this task was committed
  or pushed. index.json was not touched.

## Files

- Edition dir: /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-es-ja/
  (content*.py, bslib4.py, svglib.py, run.py, render.py, svg/, assets/,
  cards/, La-Lucerna-VOL8-es-ja.pdf, La-Lucerna-VOL8-es-ja-web.pdf,
  2026-w51-es-ja.text.md, ABSTRACT.txt, WEEKLY-KIT.md, FIX-LOG.md,
  proofread-round1.md, proofread-fix6-dec08.md)
- Fix-6 scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-es-ja-r2-dec08/
  (build6.log, gates7.sh/log, pdf_gates7.sh/log, render7.sh/log,
  registry6.json, dump_reg6.log, three_way_check6.log, freeze7/log,
  freeze-diff7.json/log, p8-extract6/core6.json/log,
  p8-compare6.json/log, occlusion6.json/log, boxtitle6.log,
  spill6.log, style6.log, edge6.log, d2-7.json/log, d2_check.py,
  p8_baseline7.py, p8-baseline6.log, export6.log,
  La-Lucerna-VOL8-es-ja.fat6.pdf, La-Lucerna-VOL8-es-ja.pre-dedup6.pdf,
  La-Lucerna-VOL8-es-ja-web.fat6.pdf, print6-*.txt, web6*.txt,
  edition-svg-build6.sha256, p8-crop-note14/45/135.png)
- Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-es-ja-dec08/
  (map.json, translations.py, apply_map.py, build_map.py, registry.json,
  registry5.json, build3.log, build4.log, build5.log, gates4.sh/log,
  gates5.sh/log, freeze4/5, freeze-diff4/5.json/log, p8-extract4/5,
  p8-compare4/5, occlusion4/5, boxtitle4/5.log, spill4/5.log,
  style4/5.log, edge4/5.log, d2-4/4b/5.log, d2-4/5.json,
  d2-140*.png, d2-navidad.png, d2-investidura.png, d2-semifav.png,
  render.log, render4.sh/log, render5.sh/log,
  La-Lucerna-VOL8-es-ja.fat4/5.pdf, La-Lucerna-VOL8-es-ja.pre-dedup4/5.pdf,
  print4/5-dedup.txt, print4/5-fat.txt, print4/5-prededup.txt,
  web4/5.txt, export_text_fanout.py, export4/5.log, three_way_check.py,
  three_way_check4/5.log, dump_reg.py, fix1.py, fix2.py, cjk-literals.json)
- FIX2 scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-correction-es-ja-dec09/
  (backup/ pre-fix text.md + ABSTRACT + 8 SVGs, registry-prefixed.json,
  registry.json, verify-es-ja.py/log, dump_reg-fix2.log,
  three_way-fix2.log, export-fix2.log, freeze-fix2/log,
  freeze-diff-fix2.json/log, p8-extract/compare-fix2.json/log,
  occlusion-selftest/fix2.log/json, boxtitle/spill/style/edge-fix2.log,
  d2-fix2.json/log, d2_check.py, p8-baseline-fix2.py/log, render-fix2.log,
  run-fix2.log, trial-run.log, print-fat/passthrough/slim.pdf,
  web-fat/slim.pdf, print/web-fat/slim.txt, renderdiff-web.log,
  kinsoku_esja.py/log/report, kinsoku-flags-board.png,
  scan_simplified_esja.py/log, jp_spotcheck_esja2.py, jp-spotcheck-2x.png,
  cards-contact.png)
- FIX3 scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-es-ja-kinsoku-dec09/
  (backup/ pre-fix text.md + ABSTRACT + 8 SVGs + both shipped PDFs,
  patch_svglib.py, simulate_wrap.py/log, trial-run.log,
  trial-svgdiff.log, svg_text_diff.py, run-fix3.log, verify-fix3.log,
  dump_reg.py/log, three_way_check.py/log, export-fix3.log,
  freeze-fix3.log, freeze-diff-fix3.json/log, p8-extract/compare-fix3.log,
  occlusion-selftest/fix3.log/json, boxtitle/spill/style/edge-fix3.log,
  d2-fix3.json/log, d2_check.py, p8-baseline-fix3.log, render-fix3.log,
  slim-web/print1/print2.log, print-fat/passthrough/slim.pdf,
  web-fat/slim.pdf, print/web-fat/slim.txt, renderdiff-web.log,
  renderdiff_web.py, kinsoku_esja_fix3.py/log/report, kinsoku-esja-lines.tsv,
  kinsoku-fix3-board.png, cards-contact-fix3.png, make_boards.py,
  scan_simplified_esja.py/log, registry.json)
