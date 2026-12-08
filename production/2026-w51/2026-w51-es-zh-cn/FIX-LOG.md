# FIX-LOG — 2026-w51-es-zh-cn (fan-out build, 2026-12-08)

## Pass 0 — copy + inventory (build 1 base)

- Copied core-es build sources (content12/34/56/7/8.py, bslib4.py,
  svglib.py, render.py, run.py) + `assets/` into the edition dir,
  unchanged.
- CJK inventory of the unmodified core copy (`extract_cjk.py`, same
  extractor as es-ko): 255 distinct literals, 468 occurrences —
  identical counts to the es-ko extraction.
- Traditional-character probe over all 7 build sources: **0 hits**
  (probe set: 讓讀學會個們這邊還對關書寫過達運動點樂業單據數歷應廣廠兒幾
  龍龜麼頭髮國圖圓萬為烏鳥魚馬門問間開關時實寶貝貴買賣邊還長問). The
  core's explanation layer is already clean Simplified Chinese, so this
  edition is an identity fan-out plus the fixes below — no translation
  map was needed (unlike es-ko's 260-entry map). The one literal whose
  only CJK char is 。 (U+3002), `"entre el 15 y el 20。"` (content7.py
  clinic note), is core Spanish target content, kept verbatim.
- P1 boxtitle is already `EL SORTEO EN CIFRAS　数字` in the core — no
  boxtitle fix needed (unlike es-ko, whose subtitle had to be
  shortened).

## Pass 1 — fix1.py + D2/D2b/D2c port (build 1)

1. P1 BREVES spill (fix1.py, content12.py:144): `bajo la lluvia.` sat
   10.40 px below the drawn box (bottom 2290). Verified the SAME spill
   exists in the core (core spill sweep: 1 SPILL, identical box/line) —
   inherited, not a fan-out regression. Fixed in this edition only
   (core untouched), as es-it/es-de/es-ru/es-ko did: box height
   416 → 432 (bottom 2306; next text at y=2348, 42 px clear).
2. P8 answers-block page separator (fix1.py, content8.py:132): was
   Latin-only `f"— PÁGINA {pg} —"`. Changed to the reader's language
   `f"— 第 {pg} 版 —"` (W51 zh-cn pattern: en-zh-cn uses `— 第N版 —`;
   es-ko uses Korean `— 제 {n} 면 —`; es-it/es-de kept Spanish). The
   separator is explanation-layer furniture telling the reader which
   page an answer belongs to.
   - Note on the freeze-diff gate: the task brief's "added CJK must be
     0 Han ideographs" cannot hold literally together with the
     reader-language separator instruction — the separator adds exactly
     第×8 + 版×8. This build follows the explicit separator instruction
     and adjudicates the 16 added Han chars as separator-only
     explanation-layer furniture (freeze diff P1–P7 0 differences;
     added Latin 0; see KIT §7). No other added Han ideographs exist
     outside the two note fixes in Pass 2.
3. D2 + D2b + D2c port (apply_d2.py, apply_d2c.py): ported verbatim
   from W51 en-ko's svglib.py (ported from core-ko) into the edition's
   svglib.py copy ONLY (core untouched). Core-es svglib.py has only
   the D1 fix. Source strings never edited; only trailing-space runs
   are affected. D2c: trailing-space runs advance by
   `max(rounded-sum, kerned width)` (es-ko's P8 Q70/Q71 0 px junction
   finding).
- Build 1: run.py exit 0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO
  WIDE, MODELO 99 words. P7 col3 ends 1963.89 (core 1963.89).
  P8-keys flow cursor 2471/2560 (core 2486 — the shorter separator).
  Gates on build 1: freeze baseline 8/8; freeze diff P1–P7 0 diffs,
  P8 added CJK 16 (第/版 only); p8 extract 150/150, compare CLEAN,
  keydiff=[]; occlusion 0 flags; boxtitle 0 DEFECT, 2 OBSERVE (both
  identical to core values); spill 0 SPILL; three-way all green.
- Build 1 was rendered once under the lock (driver 10:26:26Z, claimed
  immediately, render.py rc=0 10:28:05Z, print 3,362,726 B) but became
  stale the same day when Pass 2 changed three P8 notes; its PDFs
  were superseded and not kept.

## Pass 2 — fix2.py (coordinator scope additions; build 1 → build 2)

Three P8-note corrections, each verified against the edition's own
sources before writing (never copied from the core's wrong notes):

1. Q14 note (content12.py:264, coordinator scope addition 1):
   `"马约尔广场 Navideña 开到 1 月 7 日"` →
   `"西班牙广场 Navideña 开到 1 月 7 日"`.
   Verification: the exercise body itself says "La Navideña de la
   Plaza de España abre hasta el ___ de enero."; the P2 article
   (content12.py:186) says "La Navideña de la Plaza de España, en
   Madrid, abre hasta el 7 de enero, con pista de hielo."; Plaza
   Mayor is a DIFFERENT market (content12.py:188: "Plaza Mayor,
   Madrid — 27 nov – 31 dic: 104 casetas"). Core KIT §10 confirms
   La Navideña / Plaza de España 21 Nov–7 Jan (Ayuntamiento de
   Madrid, diario.madrid.es). The Q16 note "马约尔广场 104 个摊位"
   correctly refers to Plaza Mayor and was NOT touched.
2. Q135 note (content8.py:65, coordinator scope addition 1):
   `"主语 + 动词 + 宾语"` → `"时间状语 + 系动词 + 主语"`.
   Verification: "El sábado es la gala de los Forqué." is copular —
   "es" (ser) takes a predicative complement, never a direct object,
   so there is no 宾语; "el sábado" is a time adverbial and "la gala
   de los Forqué" is the subject (the gala is on Saturday).
3. Q45 note (content34.py:106, coordinator scope addition 2; SAME
   defect class as (2), found during my own sweep of all 宾语 notes
   before scope addition 2 arrived — only two such notes existed):
   `"主语 + 动词 + 宾语 + 时间"` →
   `"主语 + 系动词 + 表语 + 时间"`.
   Verification: "Granada será Capital Europea de la Cultura en
   2031." — "será" is copular; "Capital Europea de la Cultura" is
   the predicative complement (表语), not a direct object; "en 2031"
   is the time adverbial.
- Notes print only on P8 (bslib4 ex() registers the note, does not
  draw it on the exercise page), so only the P8 SVG changed vs
  build 1 (P1–P7 hashes byte-identical; P8 `7838d5d8…` →
  `9d5da80a…`).
- Build 2: run.py rc=0, TOTAL 150, 0 overflow, MODELO 99 words; flow
  ends identical to build 1 (P7 col3 1963.89, P8-keys 2471/2560).
  Gates re-run on build 2, all green and identical to build 1 except
  the freeze diff now shows added CJK 25 (16 separator + 3 Q14
  西班牙 + 4 Q135 时间状系 + 2 Q45 系表), all explanation-layer.
  Text export 51,006 bytes (+12 vs build 1 = exactly the 4 added CJK
  chars in the two grammar notes; Q14 is length-neutral).

## Pass 3 — re-render build 2, slim, KIT (2026-12-08)

- Re-rendered build 2 under the lock (driver started 10:32:35Z,
  claimed 10:39:57Z after waiting through fix-es-nl-r3,
  fix-es-fr-spill and es-it-correction holders, 1,804 MB available,
  `render.py` rc=0 10:41:57Z, lock released 10:41:57Z). Fat PDFs:
  print 3,362,908 B, web 794,317 B (48,649 text bytes). SVG hashes
  verified UNCHANGED post-render (build2 == postrender).
- Post-render gates on build 2, all green: junctions 141, 0 at ≤1 px
  (min gap 4 px); edge scan 8 pages, 0 TOUCH, 0 NEAR; style_check
  rc=0 (P8 min font 10.12 pt, badges 138, no mismatches);
  print/web text byte-identical (48,649 bytes each).
- P8 last baseline MEASURED: PDF span origin 1903.53 pt = SVG y
  2538.04 (Q74 answer line, col 1); footer hline SVG y 2596 →
  58.0 px clear. Last separator `— 第 8 版 —` baseline SVG y
  2533.56 (62.4 px clear); Q150 baseline SVG y 2454.58.
  Flow cursor 2471 is reference only, never the measurement.
- Slimming: print via `jpeg_passthrough.py` (3,362,908 → 2,104,082 B)
  then `font_dedup.py` (→ 529,217 B, under 1 MB); web via
  `flate_to_jpeg.py` q80 (794,317 → 657,643 B; no font_dedup on web).
  Text layer verified byte-identical to the fat builds at each step.
  Fat builds kept in scratch (`fat-print-b2.pdf`, `fat-web-b2.pdf`).
  Edition PDFs replaced with the slimmed versions; style_check +
  edge scan + text compare re-run on the SHIPPED slimmed files, all
  green.
- `three_way_check.py` parser fix（in the checker only, recorded
  here): the separator regex changed from es-ko's Korean
  `— 제 \d+ 면 —` to Chinese `— 第 \d+ 版 —`, dropped AFTER grouping
  `<text>` elements by baseline (the Chinese separator splits into
  several runs, so a per-element skip never matches). Type name for
  part (c) changed to `完成句子`. The checker now parses 150/150
  printed keys with 0 mismatches.
- `measure_junctions.py` adaptation (in the checker only): the
  Hangul regex changed to Han `[\u4e00-\u9fff]` for the
  Latin↔Han junction scan.
- `WEEKLY-KIT.md` written (§9 SHAs verified against the shipped
  files; §10 ABSTRACT copied verbatim from ABSTRACT.txt);
  `proofread-round1.md` written (verdict: NO OPEN FINDINGS).

## Pass 4 — fix3.py (Stranger Things anniversary reframe; build 2 → build 3)

Build 2's round-2 FINAL verdict does not stand in substance: the
edition presented Stranger Things season 5 as arriving December
2026; it aired in 2025 (Vol 1 Wed Nov 26, 2025; Vol 2 Thu Dec 25,
2025; finale Wed Dec 31, 2025; `date -d` Europe/Madrid verified:
2025-12-25 Thu, 2025-12-31 Wed, 2026-12-25 Fri, 2026-12-31 Thu).
Pattern proven: es-pt build 11 (round-6 FINAL) and es-zh-tw build 7
(round-3 FINAL) pass with exactly this reframe. Applied the
seven-item reframe; Spanish strings VERBATIM es-pt, Simplified
Chinese glosses reworded in-edition style (twin wording, Simplified,
in-edition spacing). Only `content56.py` changed
(`scratch-fix-es-zh-cn-stranger-dec08/fix3.py`, 9 replacements,
all asserted 1×; build-2 `content56.py` saved as
`content56-build2.py` in that scratch dir):

1. Article para → "hace un año, el jueves 25 de diciembre de 2025,
   llegó a Netflix el volumen 2..." / "se había estrenado" /
   "el miércoles 31 de diciembre" / "¿qué pasó con Once y con
   Vecna?" (verbatim es-pt). The para carries no Chinese gloss line
   in this edition (Spanish-only, as in both pattern editions); the
   "one year ago / Thursday Dec 25, 2025" glosses live in the fact
   box (item 2) and the Q68 note (item 5).
2. Fact box → "25 — de diciembre, jueves: «Stranger Things»,
   volumen 2, hace un año（12 月 25 日周四：《怪奇物语》第二卷，
   一年前）".
3. shb[0] → "...el viernes 25 vuelve «Stranger Things», un año
   después." (Dec 25, 2026 IS a Friday — rewatch framing).
4. etvous → "¿Vuelves a ver «Stranger Things» el 25 o esperas al
   final?..." + gloss "贝尼多姆音乐节你最喜欢哪首歌？《怪奇物语》你
   25 号重看，还是等大结局？写两句寄来。" (both occurrences).
5. Q68 stem "llega el..." → "se estrenó el..." (key B UNCHANGED);
   note → "《怪奇物语》第二卷 2025 年 12 月 25 日首播".
6. Q69 note weekday Thursday → Wednesday: "大结局 2025 年 12 月
   31 日周三，也在美国影院上映". Sweep of ALL Chinese notes tied
   to Dec 25/31 weekdays: only Q68/Q69 carried one (Q68 had none,
   Q69 wrong); Q120 note "《怪奇物语》12 月 25 日回归" has no
   weekday; Q74 note "capítulo final = 大结局" has none; market
   Dec 31 notes (P2) have none. No other fix needed.
7. Q78 stem "Todos están ___" → "Todos estaban ___ el capítulo
   final. (esperar)" (key "esperando" + note "esperar → esperando"
   UNCHANGED — same in both pattern editions; the note is a
   verb-form mapping with no tense to convert).

UNCHANGED BY DESIGN (verified in source): Q69 options/key C; Q76
gerund "viendo" ("El 25 estaremos ___ «Stranger Things». (ver)");
D V/F Vol 1 Verdadero; P8 Q120 key B "vuelve"; notes 14/45/135
("西班牙广场", "主语 + 系动词 + 表语 + 时间",
"时间状语 + 系动词 + 主语"). Old strings 0× in source, text.md,
registry and both PDF text layers: "el viernes 25 de diciembre
llega", "el jueves 31 de diciembre, también",
"Todos están ___ el capítulo final", "12 月 31 日周四",
"12 月 25 日周五". Simplified-only check (s2t probe over all build
sources): 0 Traditional hits.

Build 3 gates (scratch
`hidden_files/w51/scratch-fix-es-zh-cn-stranger-dec08/`):
- `run.py`: rc=0, TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE;
  levels/pages/types identical to build 2; MODELO 99 words; P5 col3
  ends 1433.28 (build 2: 1402.75 — one extra wrapped line from the
  longer etvous box); P7 col3 1963.89, P8-keys 2471/2560 (both
  identical to build 2).
- SVG diff vs build 2: ONLY p5 (`0c96f87d…` → `577cf6b0…`) and p8
  (`9d5da80a…` → `72ac7e6f…`) changed; P1–P4/P6/P7 byte-identical.
  (Build-2 SVGs reconstructed from saved `content56-build2.py` in
  `build2-svg/`; all 8 hashes match the shipped build-2 hashes.)
- Registry (`dump_reg_b3.py`, own scratch path — `dump_reg.py`
  hardcodes the older scratch path): 150; keys 150/150 identical
  to build 2; only notes 68/69 changed.
- Text export: 51,118 bytes (+112 vs build 2), 1,383 lines, 150
  exercises; registry keydiff vs core [].
- `freeze.py baseline` (core re-run): 8/8, core SVGs unchanged.
- `freeze.py diff` build 2 → build 3: rc=0; P1–P4/P6/P7 0 diffs;
  P5 +24/−22 strings, P8 +8/−2 — every moved string is a Stranger
  Things reframe fragment (listed in `freeze-diff-b3.json`); added
  CJK 12 (P5 年/四/一/前/重/，, P8 年×2/首/播/三), all reframe
  glosses; added Latin 19 on P5 = the reframe Spanish strings
  (expected: content fix, not identity fan-out). Freeze diff
  core → build 3 for the record: same P5 numbers (core P5 ==
  build-2 P5), P8 +69/−15 (build-2 P8 changes + the two note
  changes). **P5 now differs from core by design** — the core
  still carries the old Stranger Things error; this edition must
  NOT be re-fanned from core until the core is reframed.
- `p8.py extract`: 150/150; `compare` vs core: CLEAN, keydiff=[].
- Three-way: (a) registry vs core 150/150; (b) printed keys
  150/150, registry vs printed 150/150; (c) key-in-article 150
  checked, 0 missing.
- `occlusion_audit.py`: 0 flags. `boxtitle_check.py`: 0 DEFECT,
  2 OBSERVE (same as build 2/core). `spill_sweep.py`: 0 SPILL.
- D2 junctions: 141 junctions, **0 at ≤1 px**, 0 none-measured
  (min gap 4 px; distribution identical to build 2). NOTE: the
  first junctions run on build-3 SVGs read a false 0 px at the P5
  gloss line ('la escucha / 试听', y=1095.0) because `cards/` still
  held build-2 renders — the script measures from rendered cards,
  not SVGs. Re-ran after re-render; the 0 px vanished (gap 9 px
  on fresh cards, as in build 2). Junctions must always run on
  freshly rendered cards.
- Render (driver `render_driver_b3.sh`, lock
  `tools/render.lock.d`): started 12:02:40Z, waited through
  fix-es-en-stranger-dec08 holder, claimed 12:03:41Z (1,251 MB
  available, ≥500 MB gate), `render.py` rc=0 12:05:52Z, lock
  released 12:05:52Z (owner.txt matched). Fat print 3,363,873 B,
  fat web 795,105 B (48,756 text bytes, +107 vs build 2). SVG
  hashes verified UNCHANGED post-render. Fat builds kept in
  scratch (`fat-print-b3.pdf`, `fat-web-b3.pdf`).
- Slimming: print via `jpeg_passthrough.py` 3,363,873 →
  2,105,047 B, then `font_dedup.py` → **530,173 B** (< 1 MB);
  web via `flate_to_jpeg.py` q80 795,105 → **658,431 B** (no
  font_dedup on web). Text layer verified byte-identical to the
  fat builds at each step.
- Post-render gates on SHIPPED slimmed files, all green:
  `style_check.py` rc=0 (P8 min font 10.12 pt, badges 138, no
  mismatches); `pdf_edge_scan.py` 8 pages, 0 TOUCH, 0 NEAR;
  print/web text byte-identical (48,756 bytes each).
- P8 last baseline MEASURED (PyMuPDF, shipped print PDF): PDF
  span origin 1903.53 pt = SVG y 2538.04 (Q74 answer line),
  footer hline SVG y 2596 → **58.0 px clear** (identical to
  build 2). Q150 baseline SVG y 2454.58 (identical to build 2).
- Seven items verified in source + text.md + registry + rendered
  cards (P5/P8 cards visually inspected: para, fact box, shb,
  etvous, Q68/Q69/Q78 stems, Q68/Q69 notes all render correctly,
  no overflow/overlap) + BOTH PDF text layers (page-5 extraction,
  1× each; whole-document pdftotext interleaves columns, so
  multi-line strings were verified per-page, not by whole-file
  grep).
- `WEEKLY-KIT.md` updated (§1/§7/§9 to build 3; this FIX-LOG
  Pass 4). ABSTRACT.txt unchanged (SHA `0746c214…`).
- Build-3 SHAs (also in KIT §9): print
  `8b84e193c357967efeddab7e60f9a1fa99e6a5622684e110cfc4e0b5d235b70e`
  (530,173 B); web
  `96122cd379751482a960f18c3a96d35b3865973f532251f542a2ef96a643525e`
  (658,431 B); text.md
  `2c57eedc5df5db1e5f04b5ac40824c85d10ecd64e379f184443d866ff32a6443`
  (51,118 B); ABSTRACT
  `0746c2143f1ed03aee2b8237b83a2a24afe16b477f3857be9e0e8bc8fba166ae`;
  SVGs p1 `655b4f29…`, p2 `248b8ee5…`, p3 `f0ccf7c6…`,
  p4 `206c0831…`, p5 `577cf6b0…`, p6 `eb77b149…`, p7 `a5cd0863…`,
  p8 `72ac7e6f…` (full SHAs in KIT §9).
- NOT done (per task): no independent proofread — a fresh round
  follows; no commit/push/lint/Discord; core untouched.

## No other changes

- No git operations; no commits/pushes; no other edition/week/core
  touched (core-es/svg untouched by this builder — freeze baseline
  re-hashed the shipped core SVGs before and after, unchanged).
- No Discord.
- `render.py` output names edited in the edition copy only
  (`La-Lucerna-VOL8-es-zh-cn.pdf` / `-web.pdf`, as the es-ko/es-nl
  siblings do).
- `dump_reg.py` copied from the es-ko edition (path adapted) for the
  registry dump only; it re-runs the content files (same deterministic
  SVGs, verified by hash).
