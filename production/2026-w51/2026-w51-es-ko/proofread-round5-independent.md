# Independent Proofread — Round 5 — 2026-w51-es-ko (build 8)

**Edition:** 2026-w51-es-ko — Spanish target, Korean reader-native
**Build:** 8 (Fix 8: round-4 Stranger Things anniversary reframe + 시즌→볼륨 fix)
**Proofreader:** independent (did not build or fix this edition)
**Date:** 2026-12-08
**Scope:** full independent proofread round from scratch, SOP §8, on build 8 as rendered.
Read first: `proofread-round4-independent.md` (build 7, NOT FINAL — 1 issue, the P5
«Stranger Things» item), `FIX-LOG.md` (Fix 8), `WEEKLY-KIT.md`. All gates were
re-run by this round from scratch copies / on the shipped outputs; no claim
below is taken on trust from the builder's Fix 8 record (every number was
re-measured).

## Method

- Verified all four SHAs/sizes plus all 8 SVG hashes with `sha256sum` against
  WEEKLY-KIT.md §9 and the task statement; confirmed only the p5 + p8 SVGs
  changed vs build 7 (builder's `edition-svg-build7.sha256` in
  `scratch-fix-es-ko-note14-dec08`).
- Re-ran every gate myself: `run.py` (scratch copy; regenerated SVGs re-hashed
  after), freeze baseline (core sources in scratch), freeze diff + full JSON
  walk vs the build-7 freeze-diff JSON, p8 extract / compare, occlusion audit
  (`--core`, selftest), boxtitle, spill sweep, style check, `pdf_edge_scan.py`,
  `three_way_check.py` (round-4 script repointed to my scratch, with a registry
  I regenerated myself via `dump_reg.py` on my scratch copy),
  `measure_junctions.py` (D2 junction scan, round-4 script repointed to my
  scratch), keys verification (round-4 `keys-verify2.py`, repointed; the
  first-version script has a `[A-Z]2` pattern bug that drops B1 — not used),
  four-PDF text-layer comparison (slim print, slim web, fat print b8, fat web
  b8 — plus the build-7 fat print for the before/after text diff),
  P8 last-baseline measurement from PDF span origins.
- Read `2026-w51-es-ko.text.md` end to end (1,383 lines); verified all 150 keys
  against my regenerated registry with an independent parser; re-checked
  arithmetic; re-checked every weekday pair with `date -d` (Europe/Madrid);
  fresh-checked the Stranger Things facts against 2026-12-08 web sources (not
  the builder's or core's citations).
- Viewed all 8 rendered cards in full (p5 + p8 at full resolution;
  p1/p2/p3/p4/p6/p7 as downscaled views `r5-view-*.png` in scratch).
- Scratch / logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-ko-r5-dec08/`
  (prefix `r5-`).

## SHA / size verification — all match KIT §9

| Artifact | Size | SHA-256 | KIT §9 |
|---|---|---|---|
| `La-Lucerna-VOL8-es-ko.pdf` (print, slim) | 359,180 B | `e3a6d3d8d09ac64480c9d8b83d9161ac486f992ff855a0b80c69a8aa925c70b6` | ✓ |
| `La-Lucerna-VOL8-es-ko-web.pdf` (web, slim) | 575,462 B | `6170e99042e730e1bd4b82310fe97da601f46b0d80b7d029bc57e630184b137b` | ✓ |
| `2026-w51-es-ko.text.md` | 53,917 B, 1,383 lines | `1167e721591b354a097c04c87284984162236f77593f0e2b740f3675e6183ff3` | ✓ |
| `ABSTRACT.txt` | 286 B, single line, 0 ASCII `"` | `64bf12e4b82966bc8f8ea874209e27b84f0d06d7d6a3ae5ec72fdbf190f290ae` | ✓ (unchanged) |

All 8 shipped SVG hashes match KIT §9 exactly (p1 `88a25ecf…`, p2 `3db3efbc…`,
p3 `f23c1b13…`, p4 `1f3cb875…`, p5 `69d588a8…`, p6 `cf74dd2c…`, p7 `84e7efcc…`,
p8 `89d32f38…`). Only p5 + p8 changed vs build 7: p5 `205febe3…` →
`69d588a8…`, p8 `1ebfa864…` → `89d32f38…`; p1–p4, p6, p7 are byte-identical
to the build-7 hashes. The build-7 text SHA in `text-build7.md`
(`491553a2…`) matches the round-4 table.

## Gate results — all green

| Gate | Result |
|---|---|
| `run.py` (scratch copy) | rc=0, TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE; by level A2 48 / B1 74 / B2 28; by page 10/18/18/18/18/18/12/38; by type 문장 완성 47, 객관식 52, 단어 짝짓기 16, 문장 만들기 7, 문장 바꾸기 6, 옳고 그름 판단 4, 빈칸 채우기 13, 번역 4, 쓰기 1; MODELO 99 words (recounted independently from text.md: 99). Flow ends: P2 col3 1101.83, P3 col3 1528.25, P4 col3 1105.0, P5 col3 **1462.28** (build 7: 1431.75 — the longer shb + etvous lines; still clear of the exercises rule at 1620), P5-ex col 2/3 y=2406, P6 col3 1416.45, P7 col3 1934.89, P8-keys 2486/2560. Regenerated SVGs byte-identical to shipped. Log `r5-run.log`, hashes `r5-run.sha256`. |
| Freeze baseline (core sources in scratch) | 8/8 byte-identical; shipped core SVGs unchanged by the run. Log `r5-freeze-baseline.log`. |
| Freeze diff | Added CJK **3,421** (build 7: 3,417; +4 — 년 +3, 전 +1, 수 +1, 볼 +3, 름 +3, 다 +1, 시 −2, 즌 −3, 금 −1, 바 −1, 로 −1; per-character accounted), **0 Han ideographs** (all added CJK is Hangul + U+3000, verified programmatically); added Latin **162** (build 7: 144; +18, all on p5). Full JSON walk vs the build-7 freeze-diff JSON is exactly the reframe: p5 article/fact-box/shb/etvous/Q68/Q78 fragments + p8 '2025'/'볼륨'/'수요일' added, '시즌' removed; every other page identical. The two long removed pure-Latin fragments are re-wrap splits, verified still present in the edition SVGs (`Feria del Belén, Sevilla — hasta el 22` on P2; `Sin la mayoría absoluta, hay que pactar. — hay que = ~` on P8). Logs `r5-freeze-diff.log`, `r5-freeze-b7-vs-b8.txt`, JSON `r5-freeze-diff.json`. |
| p8 extract | 150/150 noted. |
| p8 compare | CLEAN, missing=[], extra_count=0, keydiff=[137, 138] (the two A2 번역 items with legitimately Korean keys). rc=0 both. |
| Occlusion audit (`--core`, selftest) | 0 flags; selftest OK; core 0 flags, NEW vs core 0. rc=0. |
| Boxtitle | 0 DEFECT, 2 OBSERVE (P2 +80.0 px vs core +112.0; P5 +34.7 px vs core +17.7 — inherited, overhang into empty space). 48 titles, 616 body lines (build 7: 612 — the reflow). Identical observations to build 7. |
| Spill sweep | 0 SPILL, 135 OBSERVE, 30 boxes. rc=0. (Build 7: 138 — the 3 fewer candidates are all on P5, the reflowed fact-box/gloss lines.) |
| style_check.py (shipped slimmed print PDF) | rc=0; P8 min font 10.12 pt (floor 9.75); badges 138 (A2 42 / B1 71 / B2 25), no mismatches; CJK chars in visible text 339 (Hangul). |
| pdf_edge_scan.py (edition dir) | 8 pages, 0 TOUCH, 0 NEAR; min distances top 54–57.6 pt, bottom 55.8, left 65.9, right 64.1–66.2. Identical to build 7. |
| three_way_check.py (my regenerated registry) | (a) registry vs core 147/150, diffs only 137, 138, 150; (b) printed keys from P8 SVG 150/150, registry vs printed 150/150; Q150 prints `✓ 모범 답안은 이 면 H 부분에 있어요(99단어)`; (c) key-in-article 150 checked, 0 missing. rc=0. Identical to build 7. |
| D2 junction scan (`measure_junctions.py`, shipped cards) | 129 junctions, 0 at ≤1 px, none unmeasured; min gap 4 px (distribution 4–19 px, identical to build 7 modulo one 6-px bucket). No sub-1.0 pt junction exists, so no true-ink-gap adjudication was needed. |
| Text layers | PyMuPDF extraction of all four build-8 PDFs (slim print, slim web, fat print b8, fat web b8) byte-identical, 49,955 bytes each. Print vs web identical; fat vs slim identical. Diff vs build-7 fat print is exactly the reframe lines (article, fact box, shb, etvous + gloss, Q68 stem, Q78 stem, notes 68/69/81) — no other word changed. Log `r5-textcompare.py` outputs `r5-*-b8.txt`, `r5-fat-print-b7.txt`. |

**checks.py: there is NO edition-local checks.py for es-ko and none in
`tools/`.** Verified by find. The KIT does not cite one. No checks.py PASS is
claimed. Equivalent coverage is the gate table above: run.py + freeze + p8 +
occlusion + boxtitle + spill + style + edge scan + three-way + D2 junctions +
four-PDF text comparison + keys verification.

## Build-8 fix verified (round-4 Issue 1: FIXED)

The seven-item anniversary reframe + the 시즌→볼륨 fix, verified in source
(`content56.py`), text.md, registry, rendered cards, and BOTH PDF text layers
(Spanish strings verified in the P5 SVG by joined-text search; Korean
fact-box gloss verified run-by-run at P5 SVG y=997.9 and on the rendered card;
P8 notes verified baseline-grouped in the P8 SVG at y=1430.5 / y=1519.5 and in
the PDF text layer):

1. **Article** (`text.md:603`, `content56.py:24`): "hace un año, el jueves 25
   de diciembre de 2025, llegó a Netflix el volumen 2…" / "se había estrenado"
   / "el miércoles 31 de diciembre" / "¿qué pasó con Once y con Vecna?" —
   all present, and rendered on the P5 card (article paragraph, col 2).
2. **Fact box** (`text.md:613`, `content56.py:29`, P5 SVG y=940.8–997.9):
   "25 — de diciembre, jueves: «Stranger Things», volumen 2, hace un año
   (12월 25일 목요일: «기묘한 이야기» 볼륨 2, 1년 전)" — wraps to 4 lines
   inside its box on the rendered card.
3. **shb** (`text.md:623`, `content56.py:39`): "el viernes 25 vuelve
   «Stranger Things», un año después" — Dec 25, 2026 IS a Friday
   (`date -d`, Europe/Madrid); rewatch framing, correct.
4. **etvous** (`text.md:631/633`, `content56.py:51`): "¿Vuelves a ver
   «Stranger Things» el 25…?" + Korean gloss "25일에 다시 봐요"
   (occurs 2× in `content56.py`: the gloss + its height-measure line).
5. **Q68** (`text.md:649` stem, `text.md:1219` key, `content56.py:75-76`):
   stem "se estrenó el…", key B UNCHANGED; note 68 "«기묘한 이야기» 볼륨 2는
   2025년 12월 25일에 공개" — on one line in the P8 SVG and on the card.
6. **Q69** (`text.md:651` stem, `text.md:1221` key, `content56.py:77`):
   options/key C UNCHANGED; note 69 "마지막 회는 2025년 12월 31일 수요일,
   미국 극장에서도 상영" — Wednesday is the real finale weekday
   (`date -d` 2025-12-31 Wed). Korean weekday sweep: the only other Dec 25/31
   weekday strings are the fact box (fixed, item 2) and note 120 ("12월 25일에
   돌아와요", no weekday); Dec 17 Benidorm lines (`text.md:607/953/1147`,
   "12월 17일 목요일") are untouched and correct — Dec 17, 2026 IS a Thursday.
7. **Q78** (`text.md:679` stem, `text.md:1239` key, `content56.py:100-101`):
   stem "Todos estaban ___ el capítulo final. (esperar)" — past progressive;
   key "esperando" UNCHANGED. See the adjudication below.
8. **시즌→볼륨**: "시즌" now occurs exactly once in the whole edition —
   note 94 (`text.md:1273`, `content56.py:225`, "크리스마스 시즌에 일자리
   588,365개가 생겨요"), the legitimate "Christmas season", correctly
   unchanged. "볼륨" occurs exactly at the three fixed places
   (`text.md:613/1219/1245`).
9. **Old strings 0×**: "Todos están ___ el capítulo final",
   "el viernes 25 de diciembre llega", "el jueves 31 de diciembre, también"
   occur nowhere in `text.md`, `content56.py`, or either shipped SVG.
10. **UNCHANGED, verified**: Q69 options/key C; Q76 gerund "viendo"
    (`text.md:675` stem "El 25 estaremos ___ «Stranger Things». (ver)" — a
    Dec 25, 2026 rewatch, consistent with the shb); D V/F Vol 1 Verdadero
    (`text.md:1245`, note 81); P8 Q120 key B "vuelve" (`text.md:987/1323`,
    note "12월 25일에 돌아와요"); note 14 "스페인 광장" intact
    (`text.md:1111`, P8 SVG y=… "14. 7 — 스페인 광장 라 나비데냐는 1월 7일까지");
    notes 45/135 intact (`text.md:1173/1353`); "목적어" 0× in `text.md` and
    all `content*.py`.

**Text diff vs build 7 is exactly 10 lines** (603, 613, 623, 631, 633, 649, 679,
1219, 1221, 1245) — verified by direct diff against the builder's
`text-build7.md` (SHA `491553a2…`, matching round 4). **Registry diff vs
build 7 is exactly the three note changes** (68, 69, 81); all 150 keys
preserved (`r5-registry.json` vs `r4-registry.json`).

### Adjudication: Q78's Korean note — ACCEPTABLE AS-IS (not an issue)

Q78's only Korean text is the grammar note "esperar → esperando"
(`text.md:1239`, `content56.py:100`, P8 SVG y=1430.5). It states no tense and
no upcoming finale, so it cannot mislead a reader about the finale's date.
It follows the identical pattern of its three sibling gerund notes in the
same exercise block — Q75 "escuchar → escuchando", Q76 "ver → viendo",
Q77 "cantar → cantando" (`text.md:1235/1237`) — which are pure morphology
glosses ("verb → gerund"), while the tense lives in the Spanish stem itself
("estaban" for Q78, "estaremos" for Q76). Adding a Korean past-tense marker
to Q78 alone would break that parallel note pattern and is not needed for
correctness: the stem already carries the past progressive, and the note's
job (gerund formation) is done. The builder's decision to leave it unchanged,
following the es-zh-tw build-7 precedent, is correct. No fix required.

## P8 last baseline — measured from PDF span origins (never a flow cursor)

Shipped slim print PDF page 8 (1462.5×2025 pt, 0.75 pt per SVG px). Last
content span origin (below the footer band, footer text origin 1968.00 pt):
**1911.91 pt = SVG y 2549.22** (the `— 제 8 면 —` separator). Footer hline at
SVG y 2596 → **46.78 px (35.09 pt) clear**. Last answer baseline (Q150 note)
SVG y 2470.24 → 125.76 px clear. Identical to build 7 and to the KIT claim.
Log `r5-p8baseline.log`.

## Full read — verified

- All 150 keys verified against my regenerated registry with an independent
  parser: entries 1–150 continuous, no gaps/duplicates; levels and types
  match; every key is the start of its answer line. Log `r5-keys-verify.log`.
  Model text 99 words (recounted independently).
- Arithmetic re-checked: 350−176=174; Nov 29→Dec 23 = 24 days; Nov 29→Jan
  15/20 = 47–52 days; 8.6% > 2×4.1% ("más del doble" ✓); El Gordo 2,870M =
  +98M vs 2025 (2,772M); 205 series; 100,000 numbers; 1,807 prizes;
  400,000/125,000/50,000; 20 €; Dec 14→Dec 22 = 8 days ("추첨까지 8일" ✓).
- Weekdays re-checked with `date -d` (Europe/Madrid): 2026-12-03 Thu, 12-14
  Mon, 12-15 Tue, 12-16 Wed, 12-17 Thu, 12-20 Sun, 12-21 Mon, 12-22 Tue,
  12-23 Wed, 12-25 Fri, 12-31 Thu; 2025-11-26 Wed, 2025-12-25 Thu,
  2025-12-31 Wed; 2027-01-28 Thu, 01-30 Sat, 02-06 Sat — all Spanish and
  Korean notes match. (The three apparent mismatches from round 4 — "sábado
  30 de enero", "1월 30일 토요일", "2월 6일 토요일" — are 2027 dates, as
  before. Not defects.)
- TO-FILL: 19 markers exactly (9 labelled `[TO-FILL — …]` + 10 bare
  `[TO-FILL]`), verbatim and unfilled; set matches KIT §6 and build 7.
- Korean grammar/explanations read throughout; no Korean errors found. Notes
  11, 12, 13, 15, 21, 24 (the P2 market-date family) all correct.
- Round-1 observations O1–O8 reviewed and accepted as before — no new issue
  there. Round-2 Issues 1–2 remain fixed; round-3 Issue 1 (note 14) remains
  fixed and verified above; round-4 Issue 1 is fixed and verified above.
- All 8 cards viewed in full: no overflow, overlap, truncation, or footer
  intrusion. P8 answers end above the footer. P7 golden sentences 8/8 with
  single (Página N). P3 exercise 45 shows only the scrambled stem (the note
  lives only in the P8 answers, by design).
- ABSTRACT matches the edition (El Gordo Dec 22, Christmas markets, Goya/Forqué,
  LaLiga/Copa, Benidorm Fest, investidura, 150 problems A2–B2) and matches
  KIT §10 verbatim.
- The print PDF text is clean of internal labels in the body (same grep as
  round 4, lines 8+ returned nothing).

## Facts fresh-checked against 2026-12-08 sources — Stranger Things confirmed

- Stranger Things season 5 (en.wikipedia.org/wiki/Stranger_Things_season_5,
  screenrant.com, radiotimes.com): Volume 1 (4 episodes) premiered **Wednesday,
  November 26, 2025**; Volume 2 (3 episodes: «Shock Jock», «Escape from
  Camazotz», «The Bridge») **Thursday, December 25, 2025**; the finale
  («The Rightside Up») **Wednesday, December 31, 2025**, also in US/Canadian
  cinemas that evening. The edition's reframe matches all of these exactly,
  including the episode titles, the 4+3 split, the platform-collapse detail,
  and the US cinema screening. (Note: Netflix released at 5 p.m. PT / 8 p.m.
  ET, so UK viewers saw the drops a day later — the edition correctly uses
  the US dates, as the Spanish text is written for the US/Netflix schedule.)
- All other facts are unchanged from build 7 and were fresh-checked in round 4
  (El Gordo, Goya/Forqué, Granada Capital 2031, Benidorm Fest 2027, Avengers/
  Dune dates, Oxford "slopaganda"); nothing in this build touches them, and
  this round's full read found no contradiction with them. Not individually
  re-verified (minor, scenario-internal): «Puedes verlo todo» Dec 25 cinema
  release; RAE director second vote Thu Dec 10; DANA Sun Dec 6 / Valencia
  marathon; tourist/spending figures (90M / 127,524M); Champions matchday-6
  fixtures and the post-matchday-5 table; Senate president's investidura
  Jan 15–20 forecast and Cortes constitution Dec 23. None of these is asserted
  as verified.

## Issues

None.

### Observation (not a blocking issue — coordinator-adjudicated, do not re-open)

The `.text.md` export header block (lines 1–7: week slug, "production source
manuscript", build source file names, "## Page P1" headings) is the shared
`export_text_fanout.py` template. Verified this round that the es-ko header
matches the other W51 es-* siblings (es-en/fr/it/ja/nl/pt/ru/zh-cn all open
"# The Lucerna · VOL.8 — 14–20 December 2026"; es-de alone opens "# La
Lucerna", its own exporter variant). The builder correctly did not touch it.
Noted as an observation only, per coordinator adjudication; it does not block
this verdict. Korean dates in the `.text.md` export read as plain "12월 25일"
forms (export quirk) — the PDF text layer is authoritative for Korean dates.

## Round-2 observations carried over

O1–O8 accepted as before (rounds 2–4); nothing in this build touches them.
Round-2 Issues 1–2 are fixed and verified above; round-2 Issue 3 is
adjudicated non-blocking (see observation above). Round-3 Issue 1 (note 14)
is fixed and verified above. Round-4 Issue 1 (Stranger Things) is fixed and
verified above.

**Verdict: FINAL — 0 issues.**
