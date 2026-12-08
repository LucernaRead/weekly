# FIX-LOG — 2026-w51-es-ko (fan-out build, 2026-12-08)

## Pass 0 — translation map application (build 1)
- Extracted CJK inventory from the unmodified core copy: 255 distinct
  literals, 468 occurrences (`cjk-literals.json` / `.txt` in scratch).
- `translations.py` (253 bare-literal entries + EXTRA context entries)
  → `build_map.py` → `map.json`: 259 entries, applied by `apply_map.py`
  (count-verified before writing, U+FFFD-checked, compile-checked).
  Two inventory literals are covered by EXTRA, not T: the bare `判断`
  (instr position, 4×) and the kicker literal (spacing entry). The
  extractor's `[\u4e00-\u9fff]` misses the one literal whose only CJK
  char is 。 (U+3002) — `"entre el 15 y el 20。"` (content7.py:74 clinic
  note), added as EXTRA with count 1.
- `造句` (14×: 7 type + 7 instr) maps to one Korean word `문장 만들기`,
  so it is a plain T entry, unlike es-it (type/instr differed there).
- Build 1: run.py exit 0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE,
  MODELO 99 words. P7 col3 ends 1934.89 (core 1963.89 — the corazonada
  note and the letters-box note were written short from the start, so no
  P7 geometry fix pass was needed, unlike es-it/es-de). P8-keys flow
  cursor 2486/2560. 0 remaining CJK in code lines.
- Gates on build 1: freeze baseline 8/8 (core integrity confirmed);
  freeze diff added CJK 3403 chars, 0 Han ideographs (3394 Hangul +
  9 U+3000); p8 extract 150/150, compare CLEAN, keydiff=[137, 138];
  occlusion 0 flags; boxtitle 1 DEFECT (P1 `EL SORTEO EN CIFRAS` subtitle
  +7.9 px vs core −18.0); spill 1 SPILL (the inherited P1 BREVES
  `bajo la lluvia.`).

## Pass 1 — fix2.py (boxtitle DEFECT + spill, build 1 → build 2)
- P1 box title: `EL SORTEO EN CIFRAS　숫자로 보기` overflowed its box by
  +7.9 px (a regression vs the core's −18.0). Shortened the Korean
  subtitle to `숫자` (same as es-it's `In cifre`).
- P1 BREVES box: `bajo la lluvia.` 10.40 px below the drawn box (bottom
  2290). Verified the SAME spill exists in the core (core spill sweep
  also 1 SPILL, identical box/line) — inherited, not a fan-out
  regression. Fixed in this edition only (core untouched), as es-it did:
  content12.py:144 box height 416 → 432 (bottom 2306; next text at
  y=2348, 42 px clear).
- `translations.py` + `map.json` updated to match. Build 2: TOTAL 150,
  0 overflow; boxtitle 0 DEFECT, 2 OBSERVE (both inherited, better than
  core); spill 0 SPILL; only p1 SVG changed vs build 1.

## Pass 2 — D2 + D2b port (render path, build 2 → build 3)
- Core-es's svglib.py has only the D1 fix; the shared template carries
  the D2 defect (Latin/CJK space eaten at render — CairoSVG strips the
  trailing whitespace of a `<text>` element and draws without the raqm
  kerning PIL measured with). Ported D2 + D2b verbatim from W51 en-ko's
  svglib.py (which ported it from W51 core-ko) into the edition's
  svglib.py copy only (`apply_d2.py`; core untouched). Source strings
  never edited; only trailing-space runs are affected.
- Build 3: TOTAL 150, 0 overflow; flow ends unchanged (P7 col3 1934.89,
  P8-keys 2486); all 8 SVG hashes changed (x-positions of runs after
  trailing spaces shifted, as intended).
- Gates on build 3: freeze diff, p8 extract 150/150, compare CLEAN
  keydiff=[137, 138], occlusion 0 flags, boxtitle 0 DEFECT 2 OBSERVE,
  spill 0 SPILL.

## Pass 3 — fix3.py (P8 page separator language, build 3 → build 4)
- Finding (from the three-way check): the P8 answers-block page
  separator is a Latin-only literal (`f"— PÁGINA {pg} —"`,
  content8.py:132), so the CJK extractor never listed it and the map
  never covered it. The W51 es-it/es-de siblings kept the Spanish form,
  but the W51 Korean-reader pattern (en-ko, it-ko) and the W50 same-pair
  precedent (es-ko) all use the Korean form — the separator is
  explanation-layer furniture telling the reader which page an answer
  belongs to. Changed to `f"— 제 {pg} 면 —"` (1×, count-verified).
  `translations.py` EXTRA + `map.json` updated to match (260 entries).
- The same finding explained the 7 three-way (b) mismatches on build 3:
  the un-skipped Spanish separator line was appended to the preceding
  entry by the parser, so the note-strip removed the separator instead
  of the note. Parser fix (in `three_way_check.py` only): drop
  separator lines AFTER grouping `<text>` elements by baseline — the
  Korean separator is split into several runs (dash → news font,
  Hangul → sans CJK), so a per-element skip never matches. (In es-it
  the Latin-only separator was a single element and a pre-grouping skip
  worked.)
- Build 4: TOTAL 150, 0 overflow; only p8 SVG changed vs build 3.
  Three-way check now fully green: (a) 147/150 (diffs only 137, 138,
  150 — expected), (b) printed 150/150, registry vs printed 150/150,
  (c) key-in-article 150 checked, 0 missing.

## Pass 4 — export header fix (no build change)
- `export_text_fanout.py` header said `Reader language: Korean (it)`
  (sed leftover from the es-it original). Fixed to `(ko)` and
  re-exported the text.md; three-way check re-run, still green.
  No source or SVG change; text.md hash updated in the KIT.

## Pass 5 — D2c junction fix (build 5, 2026-12-08 post-render)

- Post-render D2 junction scan (`measure_junctions.py`, 129 junctions
  on the rendered cards) found 2 junctions at gap 0 px, both in the P8
  answers: Q70 `canción =노래` and Q71 `escucha =미리 듣기` — the
  space after `=` visibly collapsed (crop-verified on the card).
  All other junctions were 2–18 px.
- Measured at 13.5 pt Newsreader: Q70 kerned 149.45 / rounded-sum 144 /
  drawn visible+space 145.8; Q71 kerned 156.19 / rounded 152 / drawn
  153.8; Q98 kerned 143.06 / rounded 140 / drawn 140.3 (gap 3 px);
  Q72 kerned 178.83 / rounded 177 / drawn 175.8 (gap 4 px). The D2b
  rounded sum still under-measures some short mixed runs by ~2 px —
  enough to eat the 3.28 px space. For the long run en-ko verified,
  rounded (324) exceeds kerned (317.91) and matches the drawn advance.
- Fix in the edition's `svglib.py` copy ONLY (core untouched): D2c —
  trailing-space runs advance by `max(rounded-sum, kerned width)`.
  Source strings never edited; only trailing-space runs affected.
  Script: `scratch-fanout-es-ko-dec08/apply_d2c.py`.
- Build 5: run.py rc=0, TOTAL 150, 0 overflow, MODELO 99 words; flow
  ends identical to build 4 (P7 col3 1934.89, P8-keys 2486/2560).
  All 8 SVG hashes changed (x positions after trailing-space runs).
  Gates re-run on build 5, all green and identical to build 4:
  freeze baseline 8/8; freeze diff byte-identical to the build-4
  final JSON (added CJK 3,416, added Latin 144); p8 extract 150/150,
  compare CLEAN, keydiff [137, 138]; occlusion 0 flags; boxtitle
  0 DEFECT, 2 OBSERVE (same two); spill 0 SPILL, 138 OBSERVE;
  three-way (a) 147/150 (diffs only 137, 138, 150), (b) printed
  150/150, registry vs printed 150/150, (c) 150 checked, 0 missing.
  (Note: the first build-5 occlusion run passed `--selftest`, which
  makes the tool exit after the selftest without auditing; re-ran
  without it — 0 flags.)

## Pass 6 — re-render build 5, slim, KIT (2026-12-08)
- Re-rendered build 5 under the lock (driver started 09:59:22Z,
  claimed 10:06:54Z, 1783 MB available, render.py rc=0 10:09:26Z,
  lock released 10:09:26Z). Fat PDFs: print 3,845,388 B, web
  710,773 B. SVG hashes verified UNCHANGED post-render.
- Post-render gates on build 5, all green: junctions 129, 0 at ≤1 px
  (min gap 4 px — D2c fixed); edge scan 8 pages, 0 TOUCH, 0 NEAR;
  style_check rc=0 (P8 min font 10.12 pt, badges 138, no mismatches);
  print/web text byte-identical (49,846 bytes each). Note: fat build-5
  text (49,846) differs from fat build-4 text (51,668) only in
  PyMuPDF span-ordering/whitespace — whitespace-stripped texts have
  the identical character multiset, and the freeze diff is
  byte-identical to build 4's, so no content changed.
- P8 last baseline MEASURED: PDF span origin 1911.9 pt = SVG y 2549.2
  (the `— 제 8 면 —` separator), footer hline 2596 → 46.8 px clear;
  last answer baseline SVG y 2470.24.
- Slimming: print via `jpeg_passthrough.py` (3,845,388 → 2,586,562 B)
  then `font_dedup.py` (→ 358,596 B, under 1 MB); web via
  `flate_to_jpeg.py` q80 (710,773 → 574,099 B). Text layer verified
  byte-identical to the fat builds at each step. Fat builds kept in
  scratch (`fat-print-b5.pdf`, `fat-web-b5.pdf`). Edition PDFs replaced
  with the slimmed versions; style_check + edge scan + text compare
  re-run on the SHIPPED slimmed files, all green.
- `WEEKLY-KIT.md` written (§9 SHAs verified against the shipped
  files; §10 ABSTRACT copied verbatim from ABSTRACT.txt).

## Fix 6 — round-2 grammar notes 45/135 (build 6, 2026-12-08)

- Round 2 (independent) returned NOT FINAL with 3 issues; the
  coordinator assigned exactly two to this fix. Issue 3 (the .text.md
  header block, lines 1–7) is NOT fixed here: per coordinator
  adjudication it is the SHARED `export_text_fanout.py` template,
  byte-identical in every sibling fan-out and already in all 53
  published W51 editions — a systemic template observation, not a
  defect of this single edition. The exporter was not touched and the
  header is byte-identical to build 5. Note 14 (La Navideña square)
  is not an issue for es-ko (this edition names no square).
- Note 45 (content34.py:106; P8 answers y=1519.46): `Granada será
  Capital Europea de la Cultura en 2031.` — `será` is copular, so
  `Capital Europea de la Cultura` is the predicative complement
  (보어), not a direct object; `en 2031` is time. Hint changed
  `주어 + 동사 + 목적어 + 시간` → `주어 + 동사 + 보어 + 시간`.
- Note 135 (content8.py:65; P8 answers y=1994.02): `El sábado es la
  gala de los Forqué.` — `es` is copular, so there is no direct
  object. `El sábado` is a time adverbial placed first (시간 부사어);
  `la gala de los Forqué` is the subject (주어). Hint changed
  `주어 + 동사 + 목적어` → `시간 부사어 + 동사 + 주어`. Wording
  follows the same `A + B + C` formula style as the correct notes
  43/44 (`주어 + 동사 + 시간`) and matches the exercise's given word
  order (`el sábado / es / la gala de los Forqué`).
- Only the p8 SVG changed (the note is registered for the P8 answers
  only; `ex()` renders just the scrambled stem on the exercise page,
  so p3 is byte-identical). `목적어` now occurs nowhere in the edition
  text, the sources, or the shipped PDF text. All 7 문장 만들기 notes
  (43, 44, 45, 133, 134, 135, 136) re-checked correct.
- Build 6: run.py rc=0, TOTAL 150, 0 overflow, MODELO 99 words; flow
  ends identical to build 5 (P7 col3 1934.89, P8-keys 2486/2560).
  Gates re-run from scratch, all green and identical to build 5
  except the two notes: freeze baseline 8/8; freeze diff added CJK
  3,417 (0 Han ideographs), added Latin 144 — the diff vs build 5 is
  exactly the two notes; p8 extract 150/150, compare CLEAN, keydiff
  [137, 138]; occlusion 0 flags; boxtitle 0 DEFECT, 2 OBSERVE (same
  two); spill 0 SPILL, 138 OBSERVE; three-way fully green.
- Render build 6 under the lock (driver started 10:43:19Z, waited
  through the es-ru-fix-r2 holder, claimed 10:45:16Z, 1456 MB
  available, render.py rc=0 10:47:29Z, lock released 10:47:29Z).
  Fat PDFs: print 3,845,310 B, web 710,640 B. SVG hashes verified
  UNCHANGED post-render.
- Post-render gates on build 6, all green: junctions 129, 0 at ≤1 px
  (min gap 4 px); edge scan 8 pages, 0 TOUCH, 0 NEAR; style_check rc=0
  (P8 min font 10.12 pt, badges 138, no mismatches); print/web text
  byte-identical (49,856 bytes each with per-page joins; build 5 was
  49,853 — the +3 bytes are exactly the two corrected notes).
- P8 last baseline MEASURED: PDF span origin 1911.91 pt = SVG y
  2549.22 (the `— 제 8 면 —` separator), footer hline 2596 → 46.78 px
  clear; last answer baseline SVG y 2470.24. Identical to build 5.
- Slimming: print via `jpeg_passthrough.py` (3,845,310 → 2,586,484 B)
  then `font_dedup.py` (→ 358,454 B, under 1 MB); web via
  `flate_to_jpeg.py` q80 (710,640 → 573,966 B). Text layer verified
  byte-identical to the fat builds at each step. Fat builds kept in
  scratch (`fat-print-b6.pdf`, `fat-web-b6.pdf`). Edition PDFs replaced
  with the slimmed versions; style_check + edge scan + text compare
  re-run on the SHIPPED slimmed files, all green.
- `WEEKLY-KIT.md` updated (§9 SHAs verified against the shipped
  files; §2/§3/§5/§8 build-6 numbers; §5 item 7 records this fix).
- Self-proofread round 3 (`proofread-round3-self.md`): 0 open findings.
  All 8 rendered cards viewed in full + full-res crops of P8 notes
  45/135. No checks.py exists for es-ko (none in tools/ either) — no
  checks.py PASS claimed; the checks run are the tools listed in the
  KIT §3 table.

## Fix 7 — round-3 note 14 wrong square (build 7, 2026-12-08)

- Round 3 (independent) returned NOT FINAL with 1 issue: P8 note 14
  names the WRONG square. (Correction to the Fix 6 record: its claim
  "Note 14 is not an issue for es-ko (this edition names no square)"
  was wrong — the note does name a square, 마요르 광장 = Plaza Mayor,
  and it is the wrong one.)
- Note 14 (content12.py:264; P8 answers y=1791.56; text.md:1111):
  `La Navideña de la Plaza de España abre hasta el ___ de enero.`
  The note said `마요르 광장 라 나비데냐는 1월 7일까지` — La Navideña
  at Plaza Mayor. Wrong: La Navideña is at Plaza de España (Nov 21–
  Jan 7, with the ice rink); the Plaza Mayor market ends Dec 31. The
  edition itself says so twice: the article (text.md:211, "La
  Navideña de la Plaza de España, en Madrid, abre hasta el 7 de
  enero, con pista de hielo") and the exercise's own stem (text.md:
  291), and note 24 agrees ("스케이트장은 스페인 광장에 있어요").
  Hint changed `마요르 광장 라 나비데냐는 1월 7일까지` → `스페인 광장
  라 나비데냐는 1월 7일까지`. Same character length (22), so no
  reflow. Core-inherited (core-es text.md:1775 has the same error in
  Chinese) — fixed IN THIS EDITION ONLY, core untouched.
- Only the p8 SVG changed (1dc6741e → 1ebfa864); p1–p7 byte-identical.
  The .text.md diff vs build 6 is exactly line 1111. `마요르 광장 라
  나비데냐` now occurs nowhere in the edition text, sources, or
  shipped PDF text.
- Build 7: run.py rc=0, TOTAL 150, 0 overflow, MODELO 99 words; flow
  ends identical to build 6 (P7 col3 1934.89, P8-keys 2486/2560).
  Gates re-run from scratch, all green and identical to build 6
  except the one note: freeze baseline 8/8; freeze diff added CJK
  3,417 (0 Han ideographs), added Latin 144 — the diff vs the build-6
  freeze-diff JSON is exactly the corrected note (`마요르` 2→1,
  `스페인` 3→4; 마/요/르 −1, 스/페/인 +1 at p8 and total level);
  p8 extract 150/150, compare CLEAN, keydiff [137, 138]; occlusion
  0 flags; boxtitle 0 DEFECT, 2 OBSERVE (same two); spill 0 SPILL,
  138 OBSERVE; three-way fully green.
- Render build 7 under the lock (driver started 11:13:27Z, waited
  through the fix-es-pt-stranger-dec08 holder (41 polls), claimed
  11:16:52Z, 1137 MB available, render.py rc=0 11:20:43Z, lock
  released 11:20:43Z; re-claimed 1 s later by cascade-zh-tw-it-dec08).
  Fat PDFs: print 3,845,307 B, web 710,634 B. SVG hashes verified
  UNCHANGED post-render.
- Post-render gates on build 7, all green: junctions 129, 0 at ≤1 px
  (min gap 4 px, distribution identical to build 6); edge scan
  8 pages, 0 TOUCH, 0 NEAR (min distances identical to build 6);
  style_check rc=0 (P8 min font 10.12 pt, badges 138, no mismatches);
  text layers of all four PDFs byte-identical (49,849 bytes raw,
  49,856 with per-page joins); the b6→b7 text diff is exactly one
  line (line 1569, the corrected note).
- P8 last baseline MEASURED: PDF span origin 1911.91 pt = SVG y
  2549.22 (the `— 제 8 면 —` separator), footer hline 2596 → 46.78 px
  clear (= 35.09 pt, ≥35 pt); last answer baseline SVG y 2470.24.
  Identical to build 6. Rendered P8 card viewed (crop-p8-note14.png):
  the corrected note prints on one line, no reflow.
- Slimming: print via `jpeg_passthrough.py` (3,845,307 → 2,586,481 B)
  then `font_dedup.py` (→ 358,450 B, under 1 MB); web via
  `flate_to_jpeg.py` q80 (710,634 → 573,960 B). Text layer verified
  byte-identical to the fat builds at each step. Fat builds kept in
  scratch (`fat-print-b7.pdf`, `fat-web-b7.pdf`). Edition PDFs replaced
  with the slimmed versions; style_check + edge scan + text compare
  re-run on the SHIPPED slimmed files, all green.
- `WEEKLY-KIT.md` updated (§9 SHAs verified against the shipped
  files; §2/§3/§5/§8 build-7 numbers; §5 item 8 records this fix).
- No checks.py exists for es-ko (none in tools/ either) — no
  checks.py PASS claimed; the checks run are the tools listed in the
  KIT §3 table.

## Fix 8 — Stranger Things anniversary reframe (build 8, 2026-12-08)

- Round 4 (independent, `proofread-round4-independent.md`) returned
  NOT FINAL with 1 issue: the P5 «Stranger Things» item presented the
  season-5 release as arriving in December 2026; it aired in 2025
  (Vol 1 Wed Nov 26, 2025; Vol 2 Thu Dec 25, 2025; finale Wed Dec 31,
  2025 — `date -d` verified: 2025-12-25 Thu, 2025-12-31 Wed,
  2026-12-25 Fri, 2026-12-31 Thu). The same round found "volumen"
  mistranslated as "시즌" (season) in three places. Coordinator-set
  seven-item anniversary reframe, Spanish wording VERBATIM from the
  es-pt build-10 pattern; Korean glosses written fresh in this
  edition's style. Core-inherited (core-es content56.py) — fixed IN
  THIS EDITION ONLY, core untouched. Changes in `content56.py` only:
  1. Article para (:24): "el viernes 25 de diciembre llega" →
     "hace un año, el jueves 25 de diciembre de 2025, llegó";
     "se estrenó" → "se había estrenado"; "el jueves 31 de
     diciembre" → "el miércoles 31 de diciembre"; "¿qué pasará" →
     "¿qué pasó".
  2. Fact box (:29): "25 — de diciembre, viernes: «Stranger Things»,
     volumen 2" → "25 — de diciembre, jueves: «Stranger Things»,
     volumen 2, hace un año"; Korean gloss "12월 25일 금요일:
     «기묘한 이야기» 시즌 2" → "12월 25일 목요일: «기묘한 이야기»
     볼륨 2, 1년 전" (weekday + 볼륨 + 1년 전).
  3. shb line 1 (:39): "el viernes 25 llega «Stranger Things»." →
     "el viernes 25 vuelve «Stranger Things», un año después."
     ("viernes 25" stays — Dec 25, 2026 IS a Friday; this line is
     about the present-day rewatch.)
  4. etvous (:51): "¿Ves «Stranger Things» el 25 o esperas al
     final?" → "¿Vuelves a ver «Stranger Things» el 25 o esperas al
     final?"; Korean gloss "25일에 바로 봐요" → "25일에 다시 봐요"
     (watch again). The `eh` height-measure line carries the same
     gloss string and was updated identically (same length, no
     reflow change from it).
  5. Q68 stem (:76): "El volumen 2 de «Stranger Things» llega
     el..." → "…se estrenó el..."; key stays B; note 68 "«기묘한
     이야기» 시즌 2는 12월 25일에 공개" → "«기묘한 이야기» 볼륨 2는
     2025년 12월 25일에 공개" (볼륨 + 2025 year).
  6. Q69 note (:77): "마지막 회는 12월 31일 목요일, 미국 극장에서도
     상영" → "마지막 회는 2025년 12월 31일 수요일, 미국 극장에서도
     상영" (Thursday → Wednesday, the real finale weekday, + 2025
     year). Weekday sweep of ALL Korean notes: the only other
     Dec 25/31 weekday was the fact box (item 2, fixed); Dec 17
     Benidorm lines (목요일) verified correct and untouched — Dec 17,
     2026 IS a Thursday; Q120 note "12월 25일에 돌아와요" carries no
     weekday. P7 "17일 목요일에" is Dec 17, correct, untouched.
  7. Q78 stem (:101): "Todos están ___ el capítulo final.
     (esperar)" → "Todos estaban ___ el capítulo final. (esperar)"
     (past progressive — present-tense waiting for a finale that
     aired a year ago is incoherent). Key "esperando" UNCHANGED.
     No Korean change for Q78: its only Korean text is the grammar
     note "esperar → esperando", which states no tense and no
     upcoming finale — same as the es-zh-tw build-7 precedent, which
     left its "esperar → esperando" gloss unchanged.
  8. "시즌" → "볼륨" in the two remaining places (item 2 covers the
     fact box): note 68 (item 5) and note 81 (:107) "시즌 1은 11월
     26일에 공개됐고" → "볼륨 1은 11월 26일에 공개됐고" (season 1
     premiered in 2016; Vol 1 is correct). "크리스마스 시즌"
     (content56.py:225, note 94) is the legitimate "Christmas
     season" and was NOT changed — it still occurs once in the
     edition text and the P8 SVG.
- Deliberately NOT changed: Q69 options/key C; Q76 gerund "El 25
  estaremos ___ «Stranger Things». (ver)" key "viendo" (a Dec 25,
  2026 rewatch); D V/F "El volumen 1 se estrenó el 26 de
  noviembre." key Verdadero; P8 Q120 "«Stranger Things» ___ el 25
  de diciembre. (A. duerme · B. vuelve)" key B; "El ___ final es el
  31 de diciembre." key "capítulo"; title/byline; shb line 2; gloss
  line; note 14 (verified correct in round 4); notes 45/135. All
  150 keys verified preserved (registry-build7 vs registry-build8
  diff = exactly the Q68/Q69/Q81 notes; keys equal 150/150).
- Old strings occur 0× in content56.py after the fix; the new
  strings occur exactly as specified ("25일에 다시 봐요" 2×: the
  gloss + its height-measure line). The P3 "«Vengadores: Doomsday»
  llega el..." is a different item (Avengers), untouched.
- Build 8: run.py rc=0, TOTAL 150, 0 overflow, MODELO 99 words;
  flow ends: P5 col3 1462.28 (build 7: 1431.75 — the longer shb +
  etvous lines; still clear of the exercises rule at
  1620), P5-ex col 2/3 y=2406 (unchanged), P6 col3 1416.45,
  P7 col3 1934.89, P8-keys 2486/2560 (all unchanged).
- Gates re-run from scratch, all green: freeze baseline 8/8; freeze
  diff added CJK 3,421 (build 7: 3,417; +4 — 년 +3, 전 +1, 수 +1,
  볼 +3, 름 +3, 다 +1, 시 −2, 즌 −3, 금 −1, 바 −1, 로 −1; 0 Han
  ideographs), added Latin 162 (build 7: 144; +18, all on p5 — the
  19 new reframe reflow fragments minus the 1 removed fact-box
  fragment; p8 Latin unchanged). The b7→b8 freeze-diff JSON diff is
  exactly the reframe: p5 article/fact-box/shb/etvous/Q68/Q78
  fragments + p8 '2025'/'볼륨'/'수요일' added, '시즌' removed;
  every other page identical. p8 extract 150/150, compare CLEAN,
  keydiff [137, 138]; occlusion 0 flags; boxtitle 0 DEFECT,
  2 OBSERVE (same two inherited: P2 +80.0, P5 +34.7; 616 body
  lines vs 612); spill 0 SPILL, 135 OBSERVE (build 7: 138 — the
  3 fewer candidates are the reflowed P5 fact-box/gloss lines);
  three-way fully green ((a) 147/150 diff [137, 138, 150], (b)
  150/150, (c) 150 checked 0 missing).
- Text export re-run: `2026-w51-es-ko.text.md` 53,917 bytes
  (+108 vs build 7), 1,383 lines; diff vs build 7 is exactly 10
  lines (603 article, 613 fact box, 623 shb, 631 etvous ES, 633
  etvous KO, 649 Q68 stem, 679 Q78 stem, 1219 note 68, 1221 note
  69, 1245 note 81). ABSTRACT.txt unchanged (286 bytes, sha256
  `64bf12e4b82966bc8f8ea874209e27b84f0d06d7d6a3ae5ec72fdbf190f290ae`).
- Render build 8 under the lock (driver `render_driver8.sh`,
  scratch `hidden_files/w51/scratch-fix-es-ko-stranger-dec08/`):
  claimed 11:47:48Z at once (the cascade-zh-tw-fr holder had just
  released), 1559 MB available, render.py rc=0 11:49:43Z, lock
  released 11:49:43Z. Fat PDFs: print 3,846,258 B, web 712,136 B.
  SVG hashes verified UNCHANGED post-render. Only p5 + p8 SVGs
  changed vs build 7: p5 `205febe3…` → `69d588a8…`, p8 `1ebfa864…`
  → `89d32f38…`; p1–p4, p6, p7 byte-identical.
- Post-render gates on build 8, all green: junctions 129, 0 at ≤1 px
  (min gap 4 px, distribution as build 7 modulo one reflow bucket);
  edge scan 8 pages, 0 TOUCH, 0 NEAR (min distances identical to
  build 7); style_check rc=0 (P8 min font 10.12 pt, badges 138, no
  mismatches, CJK 339); fat print vs web text byte-identical (raw
  51,872 B; the b7→b8 raw diff is exactly the reframe — word-level
  multiset diff confirms no other word changed); fat-vs-fat -layout
  diff is reflow shifts inside the P5 item only.
- P8 last baseline MEASURED: PDF span origin 1911.91 pt = SVG y
  2549.22 (the `— 제 8 면 —` separator), footer hline 2596 → 46.78 px
  clear; last answer baseline SVG y 2470.24. Identical to build 7.
- Slimming: print via `jpeg_passthrough.py` (3,846,258 → 2,587,432 B)
  then `font_dedup.py` (→ 359,180 B, under 1 MB); web via
  `flate_to_jpeg.py` q80 (712,136 → 575,462 B). Text layer verified
  byte-identical to the fat builds at each step. Fat builds kept in
  scratch (`fat-print-b8.pdf`, `fat-web-b8.pdf`). Edition PDFs
  replaced with the slimmed versions; style_check + edge scan +
  P8-baseline + text compare re-run on the SHIPPED slimmed files,
  all green (shipped print text == fat text; shipped print vs web
  raw identical).
- Card viewing (rendered P5/P8 PNGs, crops in scratch): article
  reflows cleanly and ends "¿qué pasó con Once y con Vecna?";
  fact-box Stranger entry wraps to 4 lines inside its box; shb,
  etvous + Korean gloss ("다시 봐요") all as printed; Q78 stem
  "Todos estaban ___" prints in P5-ex; P8 notes 68 ("볼륨 2는
  2025년 12월 25일에 공개"), 69 ("2025년 12월 31일 수요일"),
  81 ("볼륨 1은 …") all on one line each; note 78 "esperar →
  esperando" and note 120 unchanged.
- Print PDF `La-Lucerna-VOL8-es-ko.pdf` 359,180 bytes, sha256
  `e3a6d3d8d09ac64480c9d8b83d9161ac486f992ff855a0b80c69a8aa925c70b6`.
  Web PDF `La-Lucerna-VOL8-es-ko-web.pdf` 575,462 bytes, sha256
  `6170e99042e730e1bd4b82310fe97da601f46b0d80b7d029bc57e630184b137b`.
  Text `2026-w51-es-ko.text.md` 53,917 bytes, sha256
  `1167e721591b354a097c04c87284984162236f77593f0e2b740f3675e6183ff3`.
- `WEEKLY-KIT.md` updated (§9 SHAs verified against the shipped
  files; §2/§3/§5/§8 build-8 numbers; §5 item 9 records this fix).
  No independent proofread of build 8 (a fresh round follows, per
  the coordinator). No checks.py exists for es-ko — no checks.py
  PASS claimed; the checks run are the tools listed in the KIT §3
  table. NOTE: a service restart interrupted the slimming exec after
  `jpeg_passthrough.py` finished (slim-print-b8.pdf complete and
  text-verified); `font_dedup.py` + `flate_to_jpeg.py` were re-run
  cleanly afterwards — no partial files shipped.
- No git operations; no commits/pushes; no lint; no Discord; no
  other edition/week/core touched.

## No other changes
- No git operations; no commits/pushes; no other edition/week/core
  touched (core-es/svg untouched by this builder — freeze baseline
  re-hashed the shipped core SVGs before and after, unchanged).
- No Discord.
