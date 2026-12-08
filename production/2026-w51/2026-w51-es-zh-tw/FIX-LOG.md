# FIX-LOG — 2026-w51-es-zh-tw (fan-out build, 2026-12-08)

## Pass 0 — translation map application (build 1)
- Extracted CJK inventory from the unmodified core copy: 255 distinct
  literals, 468 occurrences (`cjk-literals.json` in scratch).
- `translations.py` (253 bare-literal entries + EXTRA context entries,
  Traditional Chinese written fresh from the Spanish in Taiwan usage)
  → `build_map.py` → `map.json`: 260 entries, applied by `apply_map.py`
  (count-verified before writing, U+FFFD-checked, compile-checked).
  Two inventory literals are covered by EXTRA, not T: the bare `判断`
  (instr position, 4×) and the kicker literal (spacing entry). The
  extractor's `[\u4e00-\u9fff]` misses the one literal whose only CJK char
  is 。 (U+3002), `"entre el 15 y el 20。"` (content7.py clinic note),
  added as EXTRA with count 1.
- `造句` (14×: 7 type + 7 instr) maps to one word `造句`, so a plain
  entry. Type names per the W50 es-zh-tw same-pair precedent: 單選 /
  完成句子 / 詞語配對 / 判斷對錯 / 造句 / 句型轉換 / 克漏字單選 /
  翻譯 / 寫作. Kicker spacing measured with `svglib.text_w`: TC kicker
  text_w 1171.05 at 36pt serif bold, identical to the core zh-cn kicker,
  so spacing stays 11.5 (core total 1665.55 px).
- Build 1: run.py exit 0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE,
  MODELO 99 words. P7 col3 ends 1934.89 (core 1963.89 — the corazonada
  note and the letters-box note were written short from the start, so no
  P7 geometry fix pass was needed, unlike es-it/es-de). P8-keys flow
  cursor 2471/2560. 0 remaining Simplified-only chars in code lines
  (s2t check, see Pass 5).
- Gates on build 1: freeze baseline 8/8 (core integrity confirmed);
  p8 extract 150/150, compare CLEAN, keydiff=[137, 138];
  occlusion 0 flags; boxtitle 0 DEFECT, 2 OBSERVE (both inherited,
  identical to core); spill 1 SPILL (the inherited P1 BREVES
  `bajo la lluvia.`, fixed in Pass 2).

## Pass 1 — coordinator fixes (build 1 → build 2, `fix_coordinator.py`)
Two facts from the coordinator, each verified against the core sources
before writing (NOT copied from the core's Chinese notes):
1. P2 Q14 key / P8 note 14 (content12.py:264): La Navideña is at the
   Plaza de España — core content12.py:186 Spanish article: «La Navideña
   de la Plaza de España, en Madrid, abre hasta el 7 de enero» (P2 stem
   :265 agrees). The core's Chinese note said 马约尔广场 (Plaza Mayor) —
   WRONG: Plaza Mayor is a DIFFERENT market (27 Nov–31 Dec, 104 casetas,
   :183). Fixed to «西班牙廣場 Navideña 開到1月7日». The P7 quote gloss
   «馬約爾廣場市集11月27日開到12月31日» is CORRECT (Plaza Mayor market)
   and was NOT touched. `translations.py` + `map.json` updated to match.
2. P8 Q135 note (content8.py:65): «El sábado es la gala de los Forqué.»
   is copular — NO direct object; «el sábado» is a time adverbial,
   «la gala de los Forqué» is the subject/predicative complement. The
   core's Chinese analysis «主语 + 动词 + 宾语» is WRONG. Fixed to
   «時間狀語 + 繫動詞 + 主語». The scrambled-word prompt
   «el sábado / es / la gala de los Forqué → ___» is unchanged.
   `translations.py` + `map.json` updated to match.
- Build 2: TOTAL 150, 0 overflow; only p8 SVG changed vs build 1 (both
  fixes land in P8-printed notes; the P2 exercise body is the Spanish
  stem, unchanged).

## Pass 2 — coordinator fix 2 + BREVES spill (build 2 → build 3, `fix_coordinator2.py`)
1. P3 Q45 note (content34.py:106): «Granada será Capital Europea de la
   Cultura en 2031.» is copular — «será» takes no direct object;
   «Capital…» is the predicative complement (表語), «en 2031» a time
   adverbial. The core's Chinese analysis «主语 + 动词 + 宾语 + 时间»
   is WRONG. Fixed to «主語 + 繫動詞 + 表語 + 時間» (Taiwan usage).
   The scrambled-word prompt is unchanged. (The P8 note 45 prints from
   the same registry entry.) `translations.py` + `map.json` updated.
2. P1 BREVES spill (content12.py:144): `bajo la lluvia.` 10.40 px below
   the drawn box (bottom 2290). Verified the SAME spill exists in the
   core (build-2 spill sweep found exactly this one SPILL) — inherited,
   not a fan-out regression. Fixed in this edition only (core untouched),
   as es-it/es-de/es-ru/es-ko did: box height 416 → 432 (bottom 2306;
   next text at y=2348, 42 px clear). No P1 boxtitle fix was needed:
   boxtitle on build 2 is 0 DEFECT — the TC subtitle «數字» is the same
   width as the core's, unlike es-ko's Korean subtitle which overflowed.
- Build 3: TOTAL 150, 0 overflow; only p1 (BREVES box) and p8 (Q45 note)
  SVGs changed vs build 2.

## Pass 3 — D2 + D2b + D2c port (render path, build 3 → build 4)
- Core-es's svglib.py has only the D1 fix; the shared template carries
  the D2 defect (Latin/CJK space eaten at render — CairoSVG strips the
  trailing whitespace of a `<text>` element and draws without the raqm
  kerning PIL measured with). Ported D2 + D2b verbatim from W51 en-ko's
  svglib.py (which ported it from W51 core-ko) into the edition's
  svglib.py copy only (`apply_d2.py`; core untouched), then D2c
  (`apply_d2c.py`: trailing-space runs advance by
  `max(rounded-sum, kerned width)` — the D2b rounded sum still
  under-measures some short mixed runs by ~2 px, es-ko's P8 Q70/Q71
  lesson). Source strings never edited; only trailing-space runs affected.
- Build 4: TOTAL 150, 0 overflow; flow ends unchanged (P7 col3 1934.89,
  P8-keys 2471); all 8 SVG hashes changed (x-positions of runs after
  trailing spaces shifted, as intended).
- Gates on build 4: freeze baseline 8/8; freeze diff adjudicated PASS
  (`adjudicate_freeze.py`: s2t identity 0 Simplified leaks — 10 chars
  are the Taiwan-allowlist forms 布/托/里, see Pass 5; Latin-word diff
  exactly the 7 expected furniture/proper-name renderings; 25 added +
  23 removed strings are all P8 re-wrap fragments, verified present in
  the edition/core full text when stripped); p8 extract 150/150,
  compare CLEAN, keydiff=[137, 138]; occlusion 0 flags; boxtitle
  0 DEFECT, 2 OBSERVE (both inherited, identical to core); spill
  0 SPILL.

## Pass 4 — export + three-way check (build 4, no build change)
- `export_text_fanout.py` (stub-bslib4 recording run) →
  `2026-w51-es-zh-tw.text.md`, 50,980 bytes, 1,383 lines, 150 exercises.
  Registry keydiff vs core: [137, 138, 150] (expected — see KIT §3).
- `three_way_check.py` (separator parser adapted for the TC separator
  «— 第 {pg} 頁 —»: drop separator lines AFTER grouping `<text>` by
  baseline, as es-ko did for Korean — the TC separator is split into
  several runs, so a per-element skip never matches): (a) registry vs
  core 147/150 — diffs only 137, 138 (TC 翻譯 keys) + 150 (explanation
  label); (b) printed keys from P8 SVG 150/150, registry vs printed
  150/150; Q150 prints as `✓ 範文見本頁 H 區（99詞）`; (c)
  key-in-article 150 checked, 0 missing.

## Pass 5 — Simplified-leakage adjudication (`adjudicate_freeze.py`)
- s2t identity over all 40,940 edition SVG text chars: 0 changed chars
  outside the Taiwan allowlist. The 10 s2t-changed chars are all
  legitimate Taiwan-standard forms, NOT Simplified leakage: 布 ×8
  (公布), 托 ×1 (聖托馬斯), 里 ×1 (里亞索) — OpenCC s2t maps them to
  佈/託/裏, but Taiwan standard usage keeps 布/托/里 (precedent: W51
  en-zh-tw KIT «裡 not 裏»). t2s-0-diffs was NOT used as a test: genuine
  Traditional text differs from Simplified under t2s by design.
- Latin-word multiset diff core vs edition: exactly 7 words differ, all
  expected — PÁGINA 8→0, SPANISH 8→0, WEEKLY 8→0, LUCERNA 8→0
  (furniture: separator + footer line); Oxford 5→3, Cambridge 3→2,
  Forqué 17→14 (proper names rendered in TC inside mapped gloss
  literals: 牛津, 劍橋, 福爾奎獎 — the Spanish target text keeps all
  occurrences).

## Pass 6 — render, slim, KIT (build 5)
- Render driver `render_driver5.sh` (long-lived shell pid 33076, 5 s
  foreground poll): attempt 1 expired after 180 attempts (15 min) under
  heavy lock contention without claiming; restarted immediately as pid
  44691, claimed the lock 2026-12-08T10:54:04Z (memory 1,926 MB
  available), `render.py` rc=0 at 10:56:44Z, lock released cleanly.
  Fat PDFs: print 3,046,489 B, web 896,736 B; 8 cards rendered.
  (Cosmetic driver-log bug: the driver's `ls` lines name
  `La-Lucerna-VOL8-es-ko.pdf` — the sed repointing missed those two
  filenames; the actual edition PDFs were written with the correct
  es-zh-tw names. No effect on the artifacts.)
- Post-render: SVG hashes unchanged vs build 4 (post-render sha256 =
  build 4); fat print/web pdftotext byte-identical (111,127 B each).
- D2 junction scan (`measure_junctions.py`, on rendered cards): 141
  junctions, **0 at ≤1 px** (min gap 4 px) — D2+D2b+D2c holds.
- Edge scan on fat print PDF: 8 pages, 0 TOUCH, 0 NEAR. Style check
  rc=0: P8 min font 10.12 pt (floor 9.75 pt); badges 138, no mismatches;
  CJK 496 chars in visible text.
- Slimming: print via `jpeg_passthrough.py` (3,046,489 → 1,787,663 B)
  then `font_dedup.py` (→ 678,013 B, < 1 MB); web via `flate_to_jpeg.py`
  q80 (896,736 → 760,062 B; NO font_dedup on the web PDF). Text layer
  byte-identical to the fat build at each step (pdftotext cmp).
- Shipped PDFs replaced with the slimmed versions; re-gates on the
  SHIPPED files: style_check rc=0 (P8 min font 10.12 pt), edge scan
  0 TOUCH / 0 NEAR, print-vs-web text byte-identical (111,127 B) and
  identical to the fat build. Fat builds kept in scratch
  (`fat-print-b4.pdf`, `fat-web-b4.pdf`).
- P8 last baseline MEASURED from PDF span origins
  (`measure_p8_baseline.py`, shipped print PDF): separator
  «— 第 8 頁 —» origin 1900.17 pt = SVG y 2533.56, 62.4 px clear of the
  footer hline (SVG y 2596); last answer baseline Q74 note «大結局»
  SVG y 2538.04, 58.0 px clear; footer text SVG y 2624. (The flow
  cursor 2471 is NOT the last baseline — measured values govern.)
- Card viewing: all 8 cards viewed (§4 of proofread-round1.md) — NO
  DEFECTS. Self-proofread round 1 verdict: NO OPEN FINDINGS.
- WEEKLY-KIT.md written (§7 build log, §9 SHAs/sizes/SVG hashes).

## Pass 7 — Stranger Things anniversary reframe (build 6, 2026-12-08)

Independent proofread round 2 verdict NOT FINAL — 1 issue: the P5 item
presented season 5 as arriving in December 2026; it aired in 2025 (Vol 1
Nov 26, 2025 Wed; Vol 2 Dec 25, 2025 Thu; finale Dec 31, 2025 Wed).
Fix in THIS EDITION ONLY (core-es content56.py untouched — the issue is
core-inherited). Coordinator-set Spanish pattern, identical to es-pt
build 10 / es-ja build 7; Spanish strings applied verbatim, Traditional
Chinese glosses written fresh in this edition's style (s2t-checked, never
t2s). Changes in `content56.py` only:
- Article para: "el viernes 25 de diciembre llega" → "hace un año, el
  jueves 25 de diciembre de 2025, llegó"; "se estrenó" → "se había
  estrenado"; "el jueves 31" → "el miércoles 31"; "¿qué pasará" →
  "¿qué pasó".
- Fact box: "25 — de diciembre, viernes" → "25 — de diciembre, jueves:
  «Stranger Things», volumen 2, hace un año（12月25日週四：《怪奇物語》
  第二卷，一年前）".
- shb line 1: "el viernes 25 llega" → "el viernes 25 vuelve
  «Stranger Things», un año después" (Dec 25, 2026 IS a Friday — the
  present-day rewatch line).
- etvous: "¿Ves … el 25" → "¿Vuelves a ver … el 25"; gloss "你是25號
  就看" → "你25號重看".
- Q68 stem: "llega el..." → "se estrenó el..."; key stays B; gloss
  "第二卷12月25日上線" → "第二卷2025年12月25日首播".
- Weekday sweep (all TC notes/glosses, `tr -d '\n'` greps): the only
  other Stranger Things weekday was Q69 "大結局12月31日週四" →
  "大結局2025年12月31日週三". All Dec 17 Benidorm lines (週四) verified
  correct and untouched — Dec 17, 2026 IS a Thursday.
- UNCHANGED by design (all keys preserved): Q69 options/key C; Q76
  gerund "viendo"; D V/F "El volumen 1 se estrenó el 26 de noviembre."
  Verdadero; P8 Q120 "vuelve" key B; "El ___ final es el 31 de
  diciembre." key "capítulo"; title/byline; shb line 2; gloss line.
- Dates re-verified with `date -d` (Europe/Madrid): 2025-12-25 Thursday,
  2025-12-31 Wednesday, 2025-11-26 Wednesday; 2026-12-25 Friday,
  2026-12-31 Thursday, 2026-12-17 Thursday.
- Build 6 gates (scratch
  `hidden_files/w51/scratch-fix-es-zh-tw-stranger-dec08/`): run.py exit 0,
  TOTAL 150, 0 overflow; registry diff vs build 5 = Q68 + Q69 notes only;
  text.md diff vs build 5 = exactly 8 lines (article, fact box, shb,
  etvous ×2, Q68 stem, Q68 note, Q69 note); three_way_check (a) 147/150
  (same expected [137, 138, 150]), (b) 150/150 printed, (c) 150 checked
  0 missing; freeze diff vs build 5 = exactly the reframe strings on p5
  (article/fact-box/shb/etvous/Q68 re-wrap fragments) + p8 Q68/Q69 note
  fragments; adjudicate_freeze PASS — s2t identity 41,031 chars, 0 leaks
  (+10 Taiwan-allowlist 布/托/里, same as build 5); Latin-word diff =
  the 7 expected + exactly 20 reframe words, each hand-verified against
  the six edits (EXPECTED_DIFF updated in `adjudicate_freeze6.py` with
  the per-edit accounting); p8 extract 150/150, compare CLEAN,
  keydiff=[137, 138]; occlusion selftest OK + 0 flags; boxtitle 0 DEFECT,
  2 OBSERVE (inherited P2 +112.0 / P5 +17.7, identical to core);
  spill 0 SPILL (101 OBSERVE).
- P5 render check (PNG from build-6 SVG, viewed): article reflows cleanly
  across cols 1–2, ends "¿qué pasó con Once y con Vecna?" in bounds;
  fact-box line fits (2 lines, inside box); shb/etvous/Q68 all print the
  reframe; P5 col3 ends 1433.28; P5-ex ends col 2/3 y=2406/2580. P8 viewed:
  Q68/Q69 answer lines print the new glosses, no overflow.
- Render build 6 (`render_driver6.sh`, sleeper pid 63901): lock claimed
  2026-12-08T11:26:40Z after 6×5 s polls behind cascade-zh-tw-it-dec08
  (memory 2,179 MB available, ≥500 MB gate passed); render.py rc=0 at
  11:27:36Z; lock released cleanly (cascade-zh-tw-pt-b6-dec08 claimed it
  the same second). Fat print 3,047,507 B, fat web 897,592 B; 8 cards.
  Post-render SVG hashes unchanged vs build 6; fat print/web pdftotext
  (-layout) byte-identical (111,439 B); D2 junction scan 141 junctions,
  0 at ≤1 px (min gap 4 px, distribution identical to build 5); edge
  scan 8 pages, 0 TOUCH, 0 NEAR; style_check rc=0 (P8 min font 10.12 pt,
  badges 138, no mismatches, CJK 496).
- Slimming: print jpeg_passthrough 3,047,507 → 1,788,681 B, font_dedup
  → 679,069 B (< 1 MB); web flate_to_jpeg q80 897,592 → 760,918 B
  (NO font_dedup on web PDF). Text layer byte-identical to the fat build
  at every step (pdftotext -layout cmp, 111,439 B). Shipped PDFs replaced
  with the slimmed versions; re-gates on the SHIPPED files: style_check
  rc=0 (P8 min font 10.12 pt), edge scan 0 TOUCH / 0 NEAR, print-vs-web
  text byte-identical and identical to the fat build. Fat builds kept in
  scratch (`fat-print-b6.pdf`, `fat-web-b6.pdf`).
- P8 last baseline MEASURED from PDF span origins
  (`measure_p8_baseline.py`, shipped print PDF): separator
  «— 第 8 頁 —» origin 1900.17 pt = SVG y 2533.56, 62.4 px clear of the
  footer hline (SVG y 2596); last answer baseline Q74 note «大結局»
  SVG y 2538.04, 58.0 px clear; footer text SVG y 2624 — IDENTICAL to
  build 5 (the Q68/Q69 note lengthening did not move the last baseline).
- Only p5 + p8 SVGs changed vs build 5 (p1–p4, p6, p7 byte-identical).
  p8 changed because the RESPUESTAS block is generated from the registry,
  which carries the Q68/Q69 notes — the Q68/Q69 answer lines are the only
  p8 change (freeze diff p8 = those two note fragments only).
- WEEKLY-KIT.md §7 + §9 updated to build 6. No other edition/week/core
  touched; no git operations; no commits/pushes; no Discord.

## Pass 8 — Q78 stem past progressive (build 7, 2026-12-08)

SCOPE ADDITION (coordinator — found by the es-pt round-5 proofreader on
the pattern build): Q78 stem "Todos están ___ el capítulo final.
(esperar)" (content56.py:101, text.md:679) is present-tense waiting for
a finale that aired a year ago — temporally incoherent with the reframed
article. Fix in THIS EDITION ONLY: stem verb present → past progressive,
"Todos estaban ___ el capítulo final. (esperar)". Key "esperando" is
CORRECT and unchanged; Q78 Traditional Chinese gloss "esperar →
esperando" states no upcoming finale and needs no change. The section-C
grammar point still works (estar + gerund, now in the imperfect — same
construction, past tense).
- Verification: "Todos están ___ el capítulo final" 0× (text.md, p5 SVG,
  p8 SVG); "Todos estaban ___ el capítulo final" 1× (text.md, p5 SVG).
- Build 7 gates (same scratch): run.py exit 0, TOTAL 150, 0 overflow;
  registry identical to build 6 (stems are not in the registry);
  text.md diff vs build 6 = exactly 1 line (Q78 stem), 51,085 bytes;
  three_way_check (a) 147/150 (same expected [137, 138, 150]),
  (b) 150/150 printed, (c) 150 checked 0 missing; freeze diff vs
  build 6 = exactly the Q78 stem (1 added + 1 removed string, p5 only);
  adjudicate_freeze PASS — s2t identity 41,033 chars, 0 leaks (+10
  Taiwan-allowlist 布/托/里); Latin-word diff = the 7 expected + 20
  reframe words + están (2, 1) / estaban (0, 1) (EXPECTED_DIFF updated
  in adjudicate_freeze6.py); unexplained added 29 / removed 23
  (unchanged); p8 extract 150/150, compare CLEAN, keydiff=[137, 138],
  extract JSON identical to build 6 (Q78 printed key "esperando"
  unchanged); occlusion selftest OK + 0 flags; boxtitle 0 DEFECT,
  2 OBSERVE (inherited P2 +112.0 / P5 +17.7, identical to core);
  spill 0 SPILL (101 OBSERVE).
- P5 render check (PNG from build-7 SVG, viewed): Q78 prints
  "Todos estaban ___ el capítulo final. (esperar)" in section C;
  everything else identical to build 6, no overflow.
- Render build 7 (`render_driver7.sh`, sleeper pid 71833): lock claimed
  2026-12-08T11:35:09Z after polls behind cascade-zh-tw-nl-dec08
  (memory 1,514 MB available, ≥500 MB gate passed); render.py rc=0 at
  11:36:37Z; lock released cleanly. Fat print 3,047,509 B, fat web
  897,585 B; 8 cards. Post-render SVG hashes unchanged vs build 7;
  fat print/web pdftotext (-layout) byte-identical (111,465 B);
  D2 junction scan 141 junctions, 0 at ≤1 px (min gap 4 px, distribution
  identical to builds 5–6); edge scan 8 pages, 0 TOUCH, 0 NEAR;
  style_check rc=0 (P8 min font 10.12 pt, badges 138, no mismatches,
  CJK 496).
- Slimming: print jpeg_passthrough 3,047,509 → 1,788,683 B, font_dedup
  → 679,072 B (< 1 MB); web flate_to_jpeg q80 897,585 → 760,911 B
  (NO font_dedup on web PDF). Text layer byte-identical to the fat build
  at every step (pdftotext -layout cmp, 111,465 B). Shipped PDFs replaced
  with the slimmed versions; re-gates on the SHIPPED files: style_check
  rc=0 (P8 min font 10.12 pt), edge scan 0 TOUCH / 0 NEAR, print-vs-web
  text byte-identical and identical to the fat build. Fat builds kept in
  scratch (`fat-print-b7.pdf`, `fat-web-b7.pdf`).
- P8 last baseline MEASURED from PDF span origins
  (`measure_p8_baseline.py`, shipped print PDF): separator
  «— 第 8 頁 —» origin 1900.17 pt = SVG y 2533.56, 62.4 px clear of the
  footer hline (SVG y 2596); last answer baseline Q74 note «大結局»
  SVG y 2538.04, 58.0 px clear; footer text SVG y 2624 — IDENTICAL to
  builds 5 and 6.
- Only p5 SVG changed vs build 6 (p1–p4, p6, p7, p8 byte-identical —
  p8 is byte-identical because the Q78 key/gloss are unchanged and the
  stem lives only on p5).
- WEEKLY-KIT.md §7 + §9 updated to build 7 (build 6 SHAs now superseded;
  build-6 record kept in FIX-LOG Pass 7 + scratch). No other
  edition/week/core touched; no git operations; no commits/pushes;
  no Discord.

## No other changes
- No git operations; no commits/pushes; no other edition/week/core
  touched. Only `content56.py` was edited in the edition dir; the
  generated artifacts (svg/p5, svg/p8, .text.md, both PDFs, KIT, FIX-LOG)
  follow from that one edit. core-es was never written to (freeze diff
  reads the core SVGs read-only).
- No Discord.
