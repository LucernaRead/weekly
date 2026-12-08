# FIX-LOG — 2026-w51-es-it (fan-out build, 2026-12-08)

## Pass 0 — translation map application (build 1)
- Extracted CJK inventory from the unmodified core copy: 255 distinct
  literals, 468 occurrences (`cjk-literals.json` / `.txt` in scratch).
- `translations.py` (252 bare-literal entries + EXTRA context entries)
  → `build_map.py` → `map.json`: 260 entries, 472 replacements.
  One subtlety: the extractor's `[\u4e00-\u9fff]` misses literals whose
  only CJK char is 。 (U+3002) — exactly one, `"entre el 15 y el 20。"`
  (content7.py:74 clinic note), added as EXTRA with count 1.
- `apply_map.py`: verified every count on a scratch copy before writing,
  checked for U+FFFD, compile-checked each file. 260 entries applied,
  0 remaining CJK in code lines (only svglib.py:341 docstring "for 重阳"
  remains, not rendered).
- Build 1: run.py exit 0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE,
  MODELO 99 words. But P7 col3 ended 2050.89 (core 1963.89): the LA
  PRÓXIMA SEMANA box sat at y=2569.89, bottom 2665.89, crossing the
  footer hline (2596) and footer text (2624). Root cause: Italian ldcn
  4 wrap lines (core Chinese 2) + corazonada note 4 lines (core 3).

## Pass 1 — fix2.py (P7 col3 geometry)
- corazonada note → "corazonada = presentimento, intuizione: la
  campagna si chiama «Corazonada»." (4 → 2 wrap lines, saves 58 px).
- ldcn → "Nota della redazione: nessuna lettera vera; pubblichiamo un
  esempio. La promessa passa al VOL.9!" (4 → 3 lines, saves 29 px).
- `translations.py` + `map.json` updated to match. Build 2: TOTAL 150,
  0 overflow; P7 col3 ends 1963.89, box y=2482.89 as in the core.
- P8-keys flow cursor 2564 vs bottom 2560 (4 px over): measured last
  printed baseline is SVG y=2551.3 (PDF span origin 1913.5 pt), 44.7 px
  above the footer hline — inside, no fix needed.

## Pass 2 — fix3.py (occlusion audit, build 2: 2 flags)
- [LINEX] P1: word-of-week Italian note wrapped to 2 lines; 2nd line
  (baseline y=1855.8) struck by the row-B hline at y=1844. Shortened
  to 1 line: "décimo = biglietto della lotteria: 20 euro." (the
  400.000 euro value is in the Spanish definition above it).
- [TEXTX] P7: quote 6 gloss wrapped to 2 lines, cell 132 px vs the
  fixed 108 px slot; "(Página 4)" overlapped quote 7. Shortened to
  1 line: "L'ultima giornata prima della pausa di Natale: 19–20
  dicembre."
- `translations.py` + `map.json` updated to match. Build 3: TOTAL 150,
  0 overflow; occlusion re-run: 0 flags; only p1/p7 SVGs changed.

## Pass 3 — fix4 (spill sweep, build 3: 1 SPILL)
- P1 BREVES box: "bajo la lluvia." 10.40 px below the drawn box
  (bottom 2290). Verified the SAME spill exists in the core (core spill
  sweep also 1 SPILL, identical box/line) — inherited, not a fan-out
  regression. Fixed in this edition only (core untouched):
  content12.py:144 box height 416 → 432 (bottom 2306; next text at
  y=2348, 42 px clear). Build 4: TOTAL 150, 0 overflow; spill re-run:
  0 SPILL; only p1 SVG changed.

## Pass 4 — export tooling fixes (no content change)
- `export_text_fanout.py` (adapted from en-it): es content files import
  only `from bslib4 import *`, and bslib4 re-exports svglib names — so
  the stub bslib4 (not the stub svglib) needed `text_w`, `GUT`,
  `CONTENT_BOTTOM`, `LV_COLOR`, `Flow.y`, and no-op `illus_cine` /
  `illus_micro`. Fixed iteratively; export now produces
  `2026-w51-es-it.text.md` (53,334 bytes, 150 exercises).
- `three_way_check.py`: es P8 keys are one entry per Flow line, not
  " · "-joined runs (unlike en-it) — rewrote the (b) parse to group
  <text> elements by baseline and split entries on the "N. " prefix.
  Result: (a) 147/150 (diffs 137, 138, 150 — all explanation-layer),
  (b) printed 150/150, registry vs printed 150/150, (c) key-in-article
  150 checked, 0 missing.

## Pass 5 — correction build 5 (2026-12-08; corrects published build 4)
- Trigger: fresh independent proofread of sibling es-nl found two
  errors; coordinator verified both by grep in THIS edition. A third
  (note 45) was added to scope by the coordinator after an
  all-"oggetto" sweep of es-pt round 3. Build 4 was already published
  (remote HEAD 941f1021); build 5 is a correction build, not a new
  fan-out. Core NOT touched (its content8.py:65 still says
  "主语 + 动词 + 宾语" — inherited from core does not excuse a defect).
- Fix 1 — note 14 (content12.py:264): "La Navideña di Plaza Mayor
  dura fino al 7 gennaio" → "La Navideña di Plaza de España dura fino
  al 7 gennaio" (+4 chars). Wrong square: the edition's own P2
  article (content12.py:186) and stem (content12.py:265) say Plaza de
  España; La Navideña 2026–27 is at Plaza de España, 21 Nov–7 Jan.
  Plaza Mayor is the OTHER market (27 Nov–31 Dec, 104 casetas):
  its article (content12.py:183), stems/keys and the P7 golden
  sentence are correct and untouched.
- Fix 2 — note 135 (content8.py:65): "Soggetto + verbo + oggetto" →
  "Tempo + verbo + soggetto" (−1 char). Copular sentence has no
  direct object; "el sábado" is a time adverbial, "la gala" the
  subject/predicative complement. Label follows the sentence's own
  word order, matching sibling notes.
- Fix 3 — note 45 (content34.py:106): "Soggetto + verbo + oggetto +
  tempo" → "Soggetto + verbo + predicativo + tempo" (+2 chars;
  wording per the coordinator's suggestion). "será" is copular;
  "Capital…" is the predicative complement, not a direct object.
  (First draft used "predicato nominale"; switched to the
  coordinator's shorter "predicativo" — same line count either way.)
- Wrap pre-measured (13.5 pt, col 422.5 px): note 14 stays 1 line
  (382.1 px), note 135 stays 1 line (409.4 px), note 45 stays 2 lines
  (first line 422.1 px). Zero flow growth: run.py TOTAL 150, 0 FLOW
  OVERFLOW, P8-keys cursor 2564/2560 and last baseline 2551.3 —
  identical to build 4.
- Whole-edition sweep after the fixes: no other "Plaza Mayor" in a
  La Navideña context; no "+ oggetto" label remains in any source,
  SVG, shipped text.md or PDF. The one remaining "Plaza Mayor dura"
  line (text.md:937, P7 golden sentence) is the correct market fact.
- Render (lock claimed 10:37:49Z, memory 1224 MB, released
  10:39:57Z): print 1,554,400 B + web 408,187 B pre-slim. Text
  re-export 53,341 B (+7 = +4/+4/−1).
- Slimming: print jpeg_passthrough 1,554,400 → 295,573 B (3 images)
  + font_dedup → 252,348 B (< 1 MB); web flate_to_jpeg 408,187 →
  271,513 B (3 images). Text layers byte-identical through slimming
  (default + -layout, print + web, slimmed print vs web 115,954 B).
- All gates re-run on the shipped build-5 artifacts: freeze baseline
  8/8; freeze diff CJK 13 / Latin 447 (only the 3 fixed strings differ
  from build 4); p8 extract 150/150, compare CLEAN keydiff [137, 138];
  occlusion 0; boxtitle 0 DEFECT 2 OBSERVE; spill 0 SPILL; style
  rc=0 badges 138; pdf_edge_scan 0 TOUCH 0 NEAR; three-way (a)
  147/150 (b) 150/150 (c) 0 missing; P8 last baseline MEASURED
  1913.5 pt = SVG 2551.3, footer hline 2596, gap 44.7 px. No
  `checks.py` exists in tools/ — not run, not claimed.
- Fixes verified on the rendered P8 card (crops p8-note14/45/135.png
  in correction scratch): all three read correctly, no overlap/clip.
- SHAs (build 5 shipped): print
  `63a94ae2dbab87797c88b5a3fdc2a4ae1c6e805a34c9eb4d66b1fba2a6fbd690`
  (252,348 B); web
  `5575802771b7af22d07677c91c16a7c41de3c253c638f88bb615911880c12246`
  (271,513 B); text
  `e08d096c333e762de99c234ce1f3a80d4ba7bb88e0e5bb398b14478bd042b05f`
  (53,341 B); ABSTRACT unchanged
  `7aba9695c1d1a38ec2a30b6e914ba79293ebddfe3b1d13a621a03d044687b77c`.
- Self-proofread: `proofread-round3-correction.md` (new file; the
  round-2 independent file was NOT overwritten). No publish by this
  builder — coordinator dispatches a fresh independent proofread,
  then a correction publish.

## Pass 6 — correction build 6 (2026-12-08; Stranger Things anniversary reframe)
- Trigger: the published build 4 (remote HEAD 941f1021) dates the
  «Stranger Things» season-5 release to December 2026; it aired in
  2025 (Vol. 1 Wed Nov 26, 2025; Vol. 2 Thu Dec 25, 2025; finale Wed
  Dec 31, 2025 — verified with `date -d`). Build 5's round-3 FINAL
  verdict does not stand in substance. Pattern proven by es-pt
  build 11 (round-6 independent proofread FINAL — 0 issues with
  exactly this reframe). Build 6 = build 5's three P8 notes + this
  reframe. Core NOT touched.
- Fix 1 — article para (content56.py:24): "el viernes 25 de
  diciembre llega a Netflix el volumen 2..." → "hace un año, el
  jueves 25 de diciembre de 2025, llegó a Netflix el volumen 2...";
  "El volumen 1 se estrenó el 26 de noviembre" → "se había
  estrenado"; "el jueves 31 de diciembre" → "el miércoles 31 de
  diciembre"; "¿qué pasará con Once y con Vecna?" → "¿qué pasó
  con Once y con Vecna?" (Spanish VERBATIM es-pt).
- Fix 2 — fact box (content56.py:29): "25 — de diciembre, viernes:
  «Stranger Things», volumen 2 (venerdì 25 dicembre: «Stranger
  Things», volume 2)" → "25 — de diciembre, jueves: «Stranger
  Things», volumen 2, hace un año (giovedì 25 dicembre:
  «Stranger Things», volume 2, un anno fa)". Italian gloss
  reworded in-edition style (weekday now Thursday, matching the
  2025 air date; "un anno fa" mirrors the Spanish "hace un año").
- Fix 3 — shb line 1 (content56.py:39): "el viernes 25 llega
  «Stranger Things»." → "el viernes 25 vuelve «Stranger
  Things», un año después." (Dec 25, 2026 IS a Friday — rewatch
  framing.)
- Fix 4 — etvous (content56.py:51, 52, 58): "¿Ves «Stranger
  Things» el 25 o esperas al final?" → "¿Vuelves a ver «Stranger
  Things» el 25 o esperas al final?"; Italian gloss (both
  occurrences — eh computation + p.para) "la guardi il 25" →
  "la riguardi il 25".
- Fix 5 — Q68 (content56.py:75–76): stem "llega el..." → "se
  estrenó el..." (key B UNCHANGED); key gloss "Il volume 2 di
  «Stranger Things» esce il 25 dicembre" → "è uscito il 25
  dicembre".
- Fix 6 — Q69 key gloss (content56.py:77): "L'ultimo episodio è
  giovedì 31 dicembre, anche nei cinema americani" → "è
  mercoledì 31 dicembre, anche nei cinema americani" (finale
  aired WEDNESDAY Dec 31, 2025; key C UNCHANGED). Whole-edition
  sweep of Italian notes tied to Dec 25/31 weekdays: only the
  fact-box gloss (fix 2) and Q120 "torna il 25 dicembre" (no
  weekday, unchanged by design) besides this one; no other wrong
  weekday found.
- Fix 7 — Q78 stem (content56.py:101): "Todos están ___ el
  capítulo final. (esperar)" → "Todos estaban ___ el capítulo
  final. (esperar)" (key "esperando" UNCHANGED).
- UNCHANGED BY DESIGN, verified still present: Q69 options/key C;
  Q76 gerund "viendo"; D V/F Vol 1 "Verdadero"; P8 Q120 key B
  "vuelve"; notes 14/45/135. (Guard-note: the fix script's note-45
  guard needle wrongly included parens — the source string is
  bare `"Soggetto + verbo + predicativo + tempo"` at
  content34.py:106, confirmed present by grep; notes 14/135
  guards passed as written.)
- All seven edits via `fix6.py` (count-asserted replacements,
  `content56.py` only; diff vs build-5 backup shows exactly the
  seven items, nothing else). Old strings 0× in source, text.md,
  registry, SVGs and both PDF text layers.
- run.py TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE; P5-main
  1209 → 1274, P5 col3 1431.75 → 1462.28 (= es-pt build 10),
  P5-ex 2406/2580 unchanged; P8-keys cursor 2564/2560 unchanged.
- Render (lock claimed 12:09:59Z after a 15-minute queue behind
  cascade-zh-tw-ja, corr-zh-tw-en, fanout-es-zh-cn, fix-es-nl and
  fix-es-fr; memory 1187 MB available; released 12:12:03Z):
  print 1,554,479 B + web 408,257 B pre-slim. Text re-export
  53,444 B (+103). Reconstruction control: re-exporting from the
  build-5 `content56.py` backup reproduces the build-5 text.md
  byte-for-byte (SHA `e08d096c…`); diff vs build 6 is exactly 9
  changed lines = the seven items.
- Slimming: print jpeg_passthrough 1,554,479 → 295,652 B (3
  images) + font_dedup → 252,427 B (< 1 MB); web flate_to_jpeg
  408,257 → 271,583 B (3 images). Text layers byte-identical
  through slimming (default + -layout, print + web).
- All gates re-run on the shipped build-6 artifacts: freeze
  baseline 8/8; freeze diff CJK 13 / Latin 466 (only p5/p8
  strings moved vs build 5, all Stranger fragments); p8 extract
  150/150, compare CLEAN keydiff [137, 138]; occlusion 0;
  boxtitle 0 DEFECT 2 OBSERVE (same two as build 5); spill
  0 SPILL; style rc=0 badges 138; pdf_edge_scan 0 TOUCH 0 NEAR;
  three-way (a) 147/150 (b) 150/150 (c) 0 missing; P8 last
  baseline MEASURED 1916.2 pt = SVG 2554.9, footer hline 2596,
  gap 41.1 px. SVG hashes: p1–p4/p6/p7 = build 5; only p5/p8
  changed. No `checks.py` exists in tools/ — not run, not claimed.
- Fixes verified on the rendered cards (5 crops in build-6
  scratch): para start + continuation, fact box, shb, etvous +
  Italian gloss, Q68/Q78 stems, P8 Q68/Q69 notes — all read
  correctly, no overlap/clip. Q68 stem wraps to 2 lines as in
  es-pt; P5-ex flow end unchanged.
- SHAs (build 6 shipped): print
  `bd8209eee6f96f18bfa5963d1c15f848d35a99389554a3ad6b6b27e34061c43e`
  (252,427 B); web
  `fd3191a8e5f1953b6c9ee9b07ac30ce114bfdcf558978236da45183661461a43`
  (271,583 B); text
  `1f11e2f29e8b0d649779f3c1c8908cf9c5a4114f9401834780e54d64b743642b`
  (53,444 B); ABSTRACT unchanged
  `7aba9695c1d1a38ec2a30b6e914ba79293ebddfe3b1d13a621a03d044687b77c`.
- Self-verification: this FIX-LOG entry + WEEKLY-KIT.md §12. No
  independent proofread in this build — coordinator dispatches a
  fresh round, then a correction publish. No publish by this
  builder.

## No other changes
- No git operations; no commits/pushes; no other edition/week/core
  touched (core-es/svg was re-rendered 08:03–08:05 UTC by a concurrent
  process — deterministic reproduction, Chinese content intact, freeze
  8/8 proves byte-identity; not by this builder).
- No Discord.
