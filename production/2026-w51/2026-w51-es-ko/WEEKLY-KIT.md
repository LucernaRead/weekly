# WEEKLY-KIT — 2026-w51-es-ko (Spanish target, Korean explanations)

VOL.8 · week 14–20 December 2026 · 150 exercises · built 2026-12-08.
Fan-out of the W51 Spanish core (`production/2026-w51/core-es`, FINAL).
Korean explanation layer only; Spanish target content byte-identical
to the core except the layout fixes in §5.

## §1 Source
- Core: `production/2026-w51/core-es` (VOL.8, 150 exercises; core gates
  2026-12-07: run.py 0 warnings TOTAL 150, freeze 8/8, p8 extract
  150/150 compare CLEAN, occlusion 0, keycheck 150/150, golden 8/8).
- Style precedent: W50 es-ko (`production/2026-w50/2026-w50-es-ko`)
  and W51 en-ko / it-ko scratch builds for the Korean explanation
  style; sibling es fan-outs (es-it, es-de) for the apply-script /
  export / three-way-check approach.
- Build scratch (translation table, logs, gate JSONs):
  `hidden_files/w51/scratch-fanout-es-ko-dec08/`
  (`translations.py`, `build_map.py`, `map.json`, `apply_map.py`,
  `fix2.py`, `fix3.py`, `apply_d2.py`, `apply_d2c.py`,
  `export_text_fanout.py`, `three_way_check.py`, `measure_junctions.py`,
  `render_driver.sh`, `render_driver5.sh`, `build1–5.log`,
  `render.log`, `render5.log`, `freeze1/`, `freeze5/`,
  `freeze-diff-final.json`, `p8-extract-final.json`,
  `p8-compare-final.json`, `occlusion-final.json`,
  `boxtitle-final.log`, `spill-final.log`, `registry.json`,
  `edition-svg-build1/2/3/4/5/final.sha256`,
  `fat-print-b5.pdf`, `fat-web-b5.pdf`, `slim-print-dedup.pdf`,
  `slim-web.pdf`, `print.txt`, `web.txt`, `print-b5.txt`).
- Tools: `tools/venv/bin/python` only. No git operations in this build;
  no commits/pushes; no Discord.

## §2 Build
1. Copied core-es build sources (content12/34/56/7/8.py, bslib4.py,
   svglib.py, render.py, run.py) + `assets/` into the edition dir.
2. CJK inventory of the unmodified core copy: 255 distinct literals,
   468 occurrences. Translation map: 260 entries, applied with count
   verification, U+FFFD check, compile check. (The extractor's
   `[\u4e00-\u9fff]` misses the one literal whose only CJK char is 。
   (U+3002), `"entre el 15 y el 20。"`, added as EXTRA → `«entre el 15
   y el 20»라고 말해요.`.) Result: 0 CJK left in code lines.
   `造句` (14×) maps to one Korean word `문장 만들기`, so a plain
   entry (unlike es-it). Kicker spacing measured: Korean text_w
   1206.92 px at 36 pt serif, 46 chars → spacing 10.0 to match the
   core total ~1665.5 px.
3. Fix pass 2 (P1 boxtitle + BREVES spill, §5), D2 + D2b port (§5),
   fix pass 3 (P8 separator, §5), fix pass 5 — D2c (§5),
   Fix 6 (round-2 grammar notes 45/135, §5 item 7). Final build
   = build 8.
4. `run.py` build 6: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE.
   By page P1 10 / P2 18 / P3 18 / P4 18 / P5 18 / P6 18 / P7 12 /
   P8 38; by level A2 48 / B1 74 / B2 28; by type 문장 완성 47,
   객관식 52, 단어 짝짓기 16, 문장 만들기 7, 문장 바꾸기 6,
   옳고 그름 판단 4, 빈칸 채우기 13, 번역 4, 쓰기 1. MODELO words: 99.
   Flow ends (build 6, same as build 5): P2 col3 1101.83,
   P3 col3 1528.25, P4 col3 1105.0, P5 col3 1431.75,
   P6 col3 1416.45, P7 col3 1934.89 (core 1963.89),
   P8-keys cursor 2486/2560.
   Build 7 (Fix 7, round-3 note 14): run.py rc=0, TOTAL 150, 0
   overflow; flow ends identical to build 6.
   Build 8 (Fix 8, round-4 Stranger Things reframe): run.py rc=0,
   TOTAL 150, 0 overflow; flow ends: P5 col3 1462.28 (build 7:
   1431.75), P5-ex col 2/3 y=2406, P8-keys 2486/2560, all else
   identical to build 6.
5. Render build 4 (lock `render.lock.d`): first driver (pid 60246,
   started 09:33:40Z) waited through es-ja-w51, fix-zh-tw-nl and
   cascade-zh-tw-pt holders, then a service restart killed it at
   ~09:45. Restarted driver (pid 1632, 09:45:59Z) claimed the lock
   09:46:04Z, rendered, rc=0 at 09:47:57Z. At release, owner.txt named
   a different agent (`fanout-it-zh-tw-dec08`, pid 1451, started
   09:46:28Z) — that agent overwrote owner.txt mid-render; the driver
   correctly did NOT release the lock (OWNER MISMATCH).
   Render build 5: driver started 09:59:22Z, claimed the lock
   10:06:54Z (memory 1783 MB available), `render.py` rc=0 at
   10:09:26Z, lock released 10:09:26Z. `render.py` runs `webpdf.py`
   itself; SVG hashes verified UNCHANGED after each render.
   Render build 6: driver started 10:43:19Z, waited through the
   es-ru-fix-r2 holder (23 polls), claimed the lock 10:45:16Z
   (memory 1456 MB available), `render.py` rc=0 at 10:47:29Z, lock
   released 10:47:29Z (re-claimed 2 s later by fix-es-pt-r3-dec08).
   SVG hashes verified UNCHANGED after render (only p8 differs
   from build 5).
   Render build 7: driver started 11:13:27Z, waited through the
   fix-es-pt-stranger-dec08 holder (41 polls), claimed the lock
   11:16:52Z (memory 1137 MB available), `render.py` rc=0 at
   11:20:43Z, lock released 11:20:43Z (re-claimed 1 s later by
   cascade-zh-tw-it-dec08). SVG hashes verified UNCHANGED after
   render (only p8 differs from build 6).
   Render build 8: driver started 11:47:48Z, claimed the lock at
   once (the cascade-zh-tw-fr holder had just released), memory
   1559 MB available, `render.py` rc=0 at 11:49:43Z, lock released
   11:49:43Z. SVG hashes verified UNCHANGED after render (only p5
   + p8 differ from build 7).
6. Text export `export_text_fanout.py` (stub-bslib4 recording run;
   es content needs `text_w`/`GUT`/`Flow.y` in the stub — added) →
   `2026-w51-es-ko.text.md`, 53,809 bytes, 1,383 lines, 150 exercises.
   Export header fixed once: it said `Korean (it)`, corrected to
   `(ko)` and re-exported (no source or SVG change). Build 7:
   re-exported after the note-14 fix; same size, diff vs build 6 is
   exactly line 1111. Build 8: re-exported after the Stranger Things
   reframe; 53,917 bytes (+108 vs build 7), 1,383 lines, diff vs
   build 7 is exactly 10 lines (603, 613, 623, 631, 633, 649, 679,
   1219, 1221, 1245).

## §3 Gates (all pass, on the shipped build-8 artifacts)
- run.py: TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE.
- freeze baseline (core): 8/8 byte-identical; core integrity confirmed
  (shipped core SVGs unchanged by the run).
- freeze diff core vs edition: added CJK chars 3,421, **0 Han
  ideographs** (Hangul + U+3000 only); added Latin strings 162, all
  explanation-layer. The build-8 diff vs the build-7 JSON is
  exactly the Stranger Things reframe (p5 article/fact-box/shb/
  etvous/Q68/Q78 fragments + p8 '2025'/'볼륨'/'수요일'; '시즌'
  removed; every other page identical). Two long removed pure-Latin fragments are re-wrap
  splits, verified still present in the edition SVGs (`Feria del
  Belén, Sevilla — hasta el 22` + `dic(...` on P2; `Sin la mayoría
  absoluta, hay que pactar. — hay que = ~` on P8).
- p8 extract: 150/150 noted. p8 compare: CLEAN, missing=[], extra=0,
  keydiff=[137, 138] (the two A2 번역 items; keys legitimately Korean).
- occlusion_audit.py: 0 flags (selftest OK). NOTE: the first build-5
  run passed `--selftest`, which makes the tool exit after the
  selftest without auditing; re-ran without it — 0 flags.
- boxtitle_check.py: 0 DEFECT, 2 OBSERVE (both inherited, better than
  the core: P2 +80.0 px vs core +112.0; P5 +34.7 px vs core +17.7 —
  overhang into empty column space; 616 body lines vs 612 in build 7).
- spill_sweep.py: 0 SPILL (135 OBSERVE; build 7: 138 — the 3 fewer
  candidates are all on P5, the reflowed fact-box/gloss lines).
- style_check.py: rc=0 on the shipped slimmed print PDF; badges 138,
  no mismatches; CJK chars in visible text: 339 (Hangul); P8 min font
  10.12 pt (SOP §1.1 floor 9.75 pt).
- pdf_edge_scan.py (delivered-PDF edge scan): 8 pages, 0 TOUCH,
  0 NEAR.
- D2 junction scan (`measure_junctions.py`, rendered cards):
  129 junctions, 0 at ≤1 px (min gap 4 px, distribution 4–19 px).
  Build 4 had 2 junctions at 0 px (P8 Q70/Q71, `=노래` / `=미리 듣기`
  glued) — fixed by D2c, §5.
- pdftotext print vs web: byte-identical (51,872 bytes raw each,
  shipped slimmed PDFs; build 7 was 51,770 — the +102 bytes are
  exactly the reframe). All four PDFs (fat print, fat web, slim
  print, slim web) byte-identical in raw extraction too. The b7→b8
  raw diff is exactly the reframe lines; a word-level multiset diff
  confirms no other word changed.
  Print vs web identical; fat vs slim identical at each step.
- three_way_check.py: (a) registry vs core 147/150 — diffs only 137,
  138 (Korean 번역 keys) + 150 (쓰기 registry key is an
  explanation-layer label); (b) printed keys from P8 SVG 150/150,
  registry vs printed 150/150; Q150 prints as `✓ 모범 답안은 이 면 H
  부분에 있어요(99단어)`; (c) key-in-article 150 checked, 0 missing.
- P8 last baseline MEASURED (not flow cursor): PDF span origin
  1911.9 pt = SVG y 2549.2 (the `— 제 8 면 —` separator); footer
  hline at SVG y 2596 → 46.8 px clear (= 35.09 pt, ≥35 pt). Last answer baseline
  (Q150 note, SVG y 2470.24) is 125.8 px clear. Flow cursor 2486.
  Build 8 identical to build 7.
- SVG hashes: edition-svg-build8 is the shipped build; only p5 + p8
  changed build 7→8 (p5 `205febe3…` → `69d588a8…`, p8 `1ebfa864…` →
  `89d32f38…`); p1–p4, p6, p7 byte-identical.
- Slimming (§5): fat print 3,846,258 B → jpeg passthrough
  2,587,432 B → font dedup 359,180 B (< 1 MB); fat web 712,136 B →
  flate-to-JPEG 575,462 B. Text layer byte-identical to the fat builds
  at each step; shipped print/web text identical.

## §4 Translation decisions (Korean explanation layer)
Precedent: W50 es-ko + W51 en-ko / it-ko. Type names: 完成句子→
문장 완성; 单选→객관식; 完形单选→빈칸 채우기; 词汇配对→
단어 짝짓기; 造句→문장 만들기; 句型转换→문장 바꾸기;
判断对错→옳고 그름 판단; 翻译→번역; 写作→쓰기.
instr: 填空→빈칸 채우기; 造句→문장 만들기; 改写→바꿔 쓰기;
判断→판단; 把词和释义配对→단어와 뜻 짝짓기; 翻译→번역; 写作→쓰기.
- Footer: `La Lucerna　스페인어 주간지 VOL.8　텍스트는 스페인어
  해설은 한국어`; page line `제 {n} 면 / 총 {total} 면`;
  gloss prefix `해설 — `; P8 separator `— 제 {n} 면 —`; top strip
  `CADA SEMANA EN ESPAÑOL　매주 한 번　스페인 사람들이 읽는
  스페인어 읽기`; band titles keep the Spanish head + Korean
  subtitle (e.g. `EJERCICIOS　2면 연습`,
  `EJERCICIOS Y RESPUESTAS　연습과 정답`,
  `8면　La gran prueba de la semana + todas las respuestas`).
- P8 header: `RESPUESTAS　모든 정답 — 면별로 정리했어요. 번호로
  찾으세요` / right `매 문제마다 한 줄 설명이 있어요　✓ 표시는
  모범 답안 문제예요`; 쓰기 bridge `쓰기 문제예요(정답이 하나가
  아니에요). 모범 답안(99단어)은 아래에 있어요.`; note
  `모범 답안은 이 면 H 부분에 있어요(99단어)`.
- P7 col3 notes written short from the start (no geometry fix
  needed): corazonada note `corazonada = 예감, 직감: 올해 캠페인은
  «Corazonada».`; letters note `편집자 주: 실제 편지가 없어요. 예시
  편지를 실어요. 약속은 VOL.9로 이어져요!`; P1 word-of-week gloss
  `décimo = 복권 한 장: 20유로.` (1 line); P7 quote-6 gloss
  `크리스마스 휴식 전 마지막 라운드: 12월 19–20일.` (1 line).
  P7 quote glosses carry NO `(Página N)` in the text (code appends it
  once) — es-de's lesson.
- Translation exercises: A2 items' keys become Korean
  (`화요일은 엘 고르도 추첨일이에요.`,
  `목요일에는 노래를 들어요.`); B1/B2 items' keys stay Spanish.
- WebPDF font note: webpdf.py uses Noto Sans/Serif CJK **SC** for all
  editions (en-ko also SC) — not a defect.
- Render filenames: `La-Lucerna-VOL8-es-ko.pdf` /
  `La-Lucerna-VOL8-es-ko-web.pdf` (render.py runs webpdf.py itself;
  do NOT call webpdf.py separately).

## §5 Layout fixes made in this edition (not in the core)
1. P1 boxtitle DEFECT (fix2.py): `EL SORTEO EN CIFRAS　숫자로 보기`
   +7.9 px vs core −18.0 → subtitle shortened to `숫자`.
2. P1 BREVES box (fix2.py, content12.py:144): `bajo la lluvia.`
   sat 10.40 px below the drawn box (bottom 2290). The SAME spill
   exists in the core (verified) — inherited, not a fan-out
   regression. Fixed in this edition only (core untouched): box
   height 416 → 432 (bottom 2306; next text at y=2348).
   `translations.py` + `map.json` updated to match.
3. D2 + D2b (apply_d2.py): ported verbatim from W51 en-ko's svglib.py
   (ported from core-ko) into the edition's svglib.py copy ONLY (core
   untouched). Core-es svglib.py has only the D1 fix. Flow ends
   unchanged; all 8 SVG hashes changed (x-positions after trailing
   spaces).
4. P8 answers-block separator (fix3.py, content8.py:132): was
   Latin-only `f"— PÁGINA {pg} —"`, missed by the CJK extractor →
   changed to `f"— 제 {pg} 면 —"` (Korean-reader pattern: W50 es-ko,
   W51 en-ko/it-ko; es-it/es-de kept Spanish). `translations.py`
   EXTRA + `map.json` updated (260 entries). Also fixed
   `three_way_check.py`: drop separator lines AFTER grouping `<text>`
   by baseline (the Korean separator splits into several runs, so a
   per-element skip never matches).
5. D2c (apply_d2c.py, build 5): post-render junction scan found 2
   junctions at 0 px (P8 Q70 `canción =노래`, Q71 `escucha =미리 듣기`
   — space after `=` visibly collapsed on the card). Measured at
   13.5 pt: Q70 kerned 149.45 / rounded-sum 144 / drawn 145.8; Q71
   kerned 156.19 / rounded 152 / drawn 153.8 — the D2b rounded sum
   still under-measures some short mixed runs by ~2 px, enough to
   eat the 3.28 px space. For the long run en-ko verified, rounded
   (324) exceeds kerned (317.91). Fix: trailing-space runs advance
   by `max(rounded-sum, kerned width)`. Source strings never edited.
   Re-scan: 129 junctions, 0 at ≤1 px, min gap 4 px.
6. Slimming: print PDF via `tools/jpeg_passthrough.py` (A4×150 q80
   default) then `tools/font_dedup.py` (CJK font subsets are ~90% of
   the file); web PDF via `tools/flate_to_jpeg.py` (q80). Fat builds
   kept in scratch (`fat-print-b5.pdf`, `fat-web-b5.pdf`; build 6 in
   `fat-print-b6.pdf`, `fat-web-b6.pdf`) for comparison. Text layer
   verified byte-identical to the fat builds at each step.
7. Fix 6 (round-2 grammar notes, build 6): P8 notes 45 and 135 gave a
   direct object (목적어) after a copular verb — wrong. Note 45
   (content34.py:106): `será` is copular, `Capital Europea de la
   Cultura` is the predicative complement (보어), so the hint is now
   `주어 + 동사 + 보어 + 시간`. Note 135 (content8.py:65): `es` is
   copular, `El sábado` is a time adverbial placed first, `la gala de
   los Forqué` is the subject, so the hint is now
   `시간 부사어 + 동사 + 주어` (same `A + B + C` formula style as the
   correct notes 43/44, and matching the exercise's given word order
   `el sábado / es / la gala de los Forqué`). Only the p8 SVG changed
   (the note is printed only in the P8 answers; the P3 exercise shows
   just the scrambled stem). `목적어` now occurs nowhere in the
   edition text or sources; all 7 문장 만들기 notes re-checked correct.
8. Fix 7 (round-3 note 14 wrong square, build 7): P8 note 14
   (content12.py:264) said La Navideña is at Plaza Mayor (`마요르 광장
   라 나비데냐는 1월 7일까지`). Wrong: La Navideña is at Plaza de
   España (Nov 21–Jan 7, ice rink); the Plaza Mayor market ends Dec
   31. The article (text.md:211), the stem (text.md:291) and note 24
   all say Plaza de España. Hint changed to `스페인 광장 라 나비데냐는
   1월 7일까지` (same 22-char length, no reflow). Core-inherited
   (core-es text.md:1775, same error in Chinese) — fixed in this
   edition only. Only the p8 SVG changed; the rendered P8 card was
   viewed (crop-p8-note14.png) and the corrected note prints on one
   line.

9. Fix 8 (round-4 Stranger Things anniversary reframe, build 8): the
   P5 item dated the season-5 release to December 2026; it aired in
   2025. Spanish reframe verbatim from the es-pt build-10 pattern
   (article "hace un año, el jueves 25 de diciembre de 2025,
   llegó" / "se había estrenado" / "el miércoles 31 de diciembre" /
   "¿qué pasó"; fact box "jueves … hace un año"; shb "vuelve …
   un año después"; etvous "¿Vuelves a ver …?"; Q68 "se estrenó
   el..."; Q78 "Todos estaban ___"). Korean glosses in this
   edition's style: fact box "12월 25일 목요일: «기묘한 이야기» 볼륨
   2, 1년 전"; etvous "25일에 다시 봐요"; note 68 "«기묘한 이야기»
   볼륨 2는 2025년 12월 25일에 공개"; note 69 "마지막 회는 2025년
   12월 31일 수요일, 미국 극장에서도 상영"; note 81 "볼륨 1은 11월
   26일에 공개됐고 …". "시즌" → "볼륨" in all three places;
   "크리스마스 시즌" (note 94) is the legitimate Christmas season
   and stays. Q78's Korean note "esperar → esperando" states no
   tense and was left unchanged (es-zh-tw build-7 precedent). Only
   the p5 + p8 SVGs changed. Full record in FIX-LOG.md, Fix 8.

## §6 TO-FILL (19 places, verbatim, unfilled — never invent fill data)
P1 BREVES RAE director result (vote Thu 10 Dec); P3 Goya nominations
(Tue 15 Dec 11:00) + Forqué winners (Sat 19 Dec); P4 J16 results
(11–14 Dec) + Champions J6 results (8–9 Dec) + Copa-table footer;
P6 result box (10 places: official 29-N result, turnout, PP/PSOE/Vox
votes+seats, absolute majority?) + pensions definitive figure
(Tue 15 Dec). Winner consistency: PP/Feijóo (per core KIT §6).

## §7 Standing rules
- Spanish target content stays byte-identical to the core; only the
  explanation layer is translated (plus the §5 layout fixes).
- TO-FILL spots stay verbatim/boxed/unfilled.
- `index.json` only via `node lint.mjs --write` (insertion is the
  coordinator's job, not this build). Print PDF does NOT go into
  `issues/`.
- P7 letter's full-width parens "（ejemplo, escrito por la
  redacción）" are core Spanish target content, kept verbatim.

## §8 Proofread record
- Self-proofread round 1: `proofread-round1.md` (2026-12-08). Full-text
  read of the .text.md (1,383 lines) vs core + core KIT. Weekdays
  re-checked with `date -d` (Europe/Madrid): 12-14 Mon, 15 Tue,
  16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 21 Mon, 22 Tue, 23 Wed,
  25 Fri, 31 Thu; 2027-01-15 Fri, 01-20 Wed, 01-26 Tue, 01-28 Thu,
  01-30 Sat, 02-06 Sat — all match. Numbers cross-checked
  (400.000/125.000/50.000/20/2.870/+98/205/100.000/1.807/104/1786/232/
  896/18/350/176/174/8.6%/4.1%/588,365/+9.1%/−4,234/2.4M). TO-FILL 19
  markers verbatim, same set as core. Golden sentences 8/8 verbatim
  Spanish + single (Página N). Model text 99 words. Verdict: NO OPEN
  FINDINGS. Observations accepted without change (O1–O8 in the file:
  Cinco claves condensation; 2 boxtitle OBSERVEs; BENIDORM O SERIES /
  UNA SEMANA, CINCO CITAS boxes have no gloss in core either; keydiff
  [137,138,150]; full-width parens in P7 letter kept verbatim; Q23
  «똥» rendering faithful to Spanish «caga»; P2 ¿Y TÚ? drops the
  page-7 clause as es-it did; quote-6 one-line condensation).
- Independent proofread: to be dispatched by the coordinator (not done
  in this build).
- Self-proofread round 3: `proofread-round3-self.md` (2026-12-08,
  build 6). Re-ran every gate from scratch on the shipped build-6
  artifacts; read the .text.md diff (exactly the two note lines);
  viewed all 8 rendered cards + full-res crops of P8 notes 45/135.
  Verdict: NO OPEN FINDINGS. Round-2 Issue 3 (text.md header block)
  NOT fixed here per coordinator adjudication: it is the shared
  exporter template, byte-identical in all 53 published W51 editions
  — a systemic template observation, not a defect of this edition.
- Independent proofread round 3: `proofread-round3-independent.md`
  (2026-12-08, build 6). Verdict: NOT FINAL — 1 issue, P8 note 14
  (La Navideña at the wrong square). Fixed as build 7 (Fix 7, §5
  item 8); the Fix 6 record's claim that note 14 "is not an issue"
  was wrong and is corrected in FIX-LOG.md. Round-2 Issue 3
  (text.md header block) re-confirmed as the shared exporter
  template, not a defect of this edition — not changed.
- Independent proofread round 4: `proofread-round4-independent.md`
  (2026-12-08, build 7). Verdict: NOT FINAL — 1 issue, the P5
  «Stranger Things» item dated the season-5 release to December
  2026 (it aired in 2025), and "volumen" mistranslated as "시즌"
  in three places. Fixed as build 8 (Fix 8, §5 item 9); note 14
  verified correct and untouched. No independent proofread of
  build 8 yet — a fresh round follows.

## §9 Artifacts (SHA-256, sizes)
- Print PDF `La-Lucerna-VOL8-es-ko.pdf` (slimmed; fat build in
  scratch, 3,846,258 bytes):
  `e3a6d3d8d09ac64480c9d8b83d9161ac486f992ff855a0b80c69a8aa925c70b6`,
  359,180 bytes.
- Web PDF `La-Lucerna-VOL8-es-ko-web.pdf` (slimmed; fat build in
  scratch, 712,136 bytes):
  `6170e99042e730e1bd4b82310fe97da601f46b0d80b7d029bc57e630184b137b`,
  575,462 bytes.
- Text `2026-w51-es-ko.text.md`:
  `1167e721591b354a097c04c87284984162236f77593f0e2b740f3675e6183ff3`,
  53,917 bytes, 1,383 lines, 150 exercises.
- ABSTRACT.txt:
  `64bf12e4b82966bc8f8ea874209e27b84f0d06d7d6a3ae5ec72fdbf190f290ae`,
  286 bytes, single line, 0 ASCII double quotes.
- Edition SVGs (build 8 = final):
  p1 `88a25ecf3fa9c6c96e61657ed5cbfb7fd4781692a21963c702929efcd77d9d29`,
  p2 `3db3efbce95892b48be9877dc6cc4a78a094af3290940516a590de071f9d408a`,
  p3 `f23c1b137f99c669a254e380f84365ae767554a589a0107bde99d7f9e15e72a2`,
  p4 `1f3cb87528109401e618bc84cb0d8cbb96042f6d6c6534bfdc73c7c9f422b62d`,
  p5 `69d588a807cd76c0b18cc869c90763485ea6d8d3f7e630de0178f84adbe61e45`,
  p6 `cf74dd2c09027bbe8eb352f773e75195afb611058203991b4111f865224277e1`,
  p7 `84e7efccade392df023718e4a43a5fc0558c3c556a985bacbb4b3e7db64a0a97`,
  p8 `89d32f383af2339d74ea1872407da87b7d56e1cf27e640ebe1ab646d9a5bf5f7`.

## §10 ABSTRACT.txt (Korean, single line)
La Lucerna 스페인어 주간지: 12월 22일 엘 고르도 복권 추첨, 거리의 크리스마스 시장, 고야상과 포르케상, 라리가와 코파 델 레이, 베니도름 페스트와 총리 인준 투표 — 스페인어로 읽으며 배우는 150문제(A2–B2)와 정답.
