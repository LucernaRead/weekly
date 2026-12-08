# Independent Proofread — Round 3 — 2026-w51-es-ko (build 6)

**Edition:** 2026-w51-es-ko — Spanish target, Korean reader-native
**Build:** 6 (Fix 6: round-2 grammar notes 45 and 135 corrected)
**Proofreader:** independent (did not build this edition)
**Date:** 2026-12-08
**Scope:** full independent proofread round from scratch, SOP §8, on build 6 as rendered.
Read first: `proofread-round2-independent.md` (build 5, NOT FINAL — 3 issues),
`proofread-round3-self.md` (builder self-proofread of build 6 — NOT taken on trust;
every claim below was re-measured by this round), `FIX-LOG.md` (Fix 6),
`WEEKLY-KIT.md`. All gates were re-run by this round from scratch copies /
on the shipped outputs.

## Method

- Verified all four SHAs/sizes plus all 8 SVG hashes with `sha256sum` against
  WEEKLY-KIT.md §9; confirmed only the p8 SVG changed vs build 5 (builder's
  `edition-svg-build5.sha256`).
- Re-ran every gate myself: `run.py` (scratch copy; SVGs re-hashed after),
  freeze baseline (core sources in scratch), freeze diff + word-level
  adjudication (vs build-5 final JSON), p8 extract / compare, occlusion audit
  (`--core`, selftest), boxtitle, spill sweep, style check, `pdf_edge_scan.py`,
  `three_way_check.py` (with a registry I regenerated myself via `dump_reg.py`
  on my scratch copy — it differs from the builder's stale `registry.json` in
  exactly the two corrected notes), `measure_junctions.py` (D2 junction scan,
  copy with output repointed to my scratch), four-PDF text-layer comparison
  (slim print, slim web, fat print b6, fat web b6).
- Read `2026-w51-es-ko.text.md` end to end (1,383 lines); verified all 150 keys
  against my regenerated registry; re-checked arithmetic; re-checked every
  weekday pair with `date -d` (Europe/Madrid); fresh-checked article facts
  against 2026-12-08 web sources (not the builder's or core's citations).
- Viewed all 8 rendered cards in full (`cards/`, downscaled views
  `r3-view-*.png` in scratch) plus full-resolution crops for P8 notes 14, 45
  and 135 (`r3-crop-p8-note14.png`, `r3-crop-p8-note45.png`,
  `r3-crop-p8-note135.png`).
- Scratch / logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-ko-r3-dec08/`
  (prefix `r3-`).

## SHA / size verification — all match KIT §9

| Artifact | Size | SHA-256 | KIT §9 |
|---|---|---|---|
| `La-Lucerna-VOL8-es-ko.pdf` (print, slim) | 358,454 B | `007b0dc4b21ea4bc1a6088212d5124fa206f24f13b0f51767f0db312d30c0ada` | ✓ |
| `La-Lucerna-VOL8-es-ko-web.pdf` (web, slim) | 573,966 B | `b945e39a5c64fb0344393014c0c06e941450a7d0d42fc0acf0c12aa9d6379b65` | ✓ |
| `2026-w51-es-ko.text.md` | 53,809 B, 1,383 lines | `9bc6bde29e62cd66127ae1dbfd800a86170e5c4f3e7df595f3baf520a99e558c` | ✓ |
| `ABSTRACT.txt` | 286 B, single line, 0 ASCII `"` | `64bf12e4b82966bc8f8ea874209e27b84f0d06d7d6a3ae5ec72fdbf190f290ae` | ✓ (unchanged) |

All 8 shipped SVG hashes match KIT §9 exactly (p1 `88a25ecf…`, p2 `3db3efbc…`,
p3 `f23c1b13…`, p4 `1f3cb875…`, p5 `205febe3…`, p6 `cf74dd2c…`, p7 `84e7efcc…`,
p8 `1dc6741e…`). Only the p8 SVG changed vs build 5: p1–p7 are byte-identical
to the builder's `edition-svg-build5.sha256`; p8 moved `ddb12535…` →
`1dc6741e…`. (Note: the builder's `edition-svg-final.sha256` file still lists
the build-5 p8 hash — a stale scratch file, not a shipped artifact. The
shipped p8 SVG hash matches KIT §9.) No SVG was rewritten by this round
(run.py ran only on a scratch copy; regenerated SVGs byte-identical to
shipped, diff empty).

## Gate results — all green

| Gate | Result |
|---|---|
| `run.py` (scratch copy) | rc=0, TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE; by level A2 48 / B1 74 / B2 28; by page 10/18/18/18/18/18/12/38; by type 문장 완성 47, 객관식 52, 단어 짝짓기 16, 문장 만들기 7, 문장 바꾸기 6, 옳고 그름 판단 4, 빈칸 채우기 13, 번역 4, 쓰기 1; MODELO 99 words (recounted independently from text.md: 99). Flow ends identical to build 5 (P7 col3 1934.89, P8-keys 2486/2560). Regenerated SVGs byte-identical. Log `r3-run.log`, hashes `r3-run.sha256`. |
| Freeze baseline (core sources in scratch) | 8/8 byte-identical; shipped core SVGs unchanged by the run. Log `r3-freeze-baseline.log`. |
| Freeze diff | Added CJK 3,417 (was 3,416 in build 5), 0 Han ideographs (338 distinct added CJK chars, all Hangul + U+3000); added Latin 144 (unchanged). Diff vs the build-5 final JSON is exactly the two corrected notes on P8: `목적어` ×2 removed; `보어` ×1, `부사어` ×1, `시간` +1 added. No Spanish target content added or lost. Logs `r3-freeze-diff.log`, `r3-freeze-adjudication2.txt`, JSON `r3-freeze-diff.json`. Word-level: added Latin words are the same re-wrap splits / transliteration boundaries / furniture as round 2 adjudicated (masthead `CADA SEMANA EN ESPAÑOL`, `TV`, `PÁGINA` separators, proper-noun transliteration fragments); the only added Spanish-content words remain CADA and TV, and the only lost ones LUCERNA/SPANISH/WEEKLY (kicker) and PÁGINA (separators) — unchanged from build 5. |
| p8 extract | 150/150 noted. |
| p8 compare | CLEAN, missing=[], extra_count=0, keydiff=[137, 138] (the two A2 번역 items with legitimately Korean keys). rc=0 both. |
| Occlusion audit (`--core`, selftest) | 0 flags; selftest OK; core 0 flags, NEW vs core 0. rc=0. |
| Boxtitle | 0 DEFECT, 2 OBSERVE (P2 +80.0 px vs core +112.0; P5 +34.7 px vs core +17.7 — inherited, overhang into empty space). 48 titles, 612 body lines. |
| Spill sweep | 0 SPILL, 138 OBSERVE, 30 boxes. rc=0. |
| style_check.py (shipped slimmed print PDF) | rc=0; P8 min font 10.12 pt (floor 9.75); badges 138 (A2 42 / B1 71 / B2 25), no mismatches; CJK chars in visible text 337 (Hangul). |
| pdf_edge_scan.py (edition dir) | 8 pages, 0 TOUCH, 0 NEAR; min distances top 54–57.6 pt, bottom 55.8, left 65.9, right 64.1–66.2. |
| three_way_check.py (my regenerated registry) | (a) registry vs core 147/150, diffs only 137, 138, 150; (b) printed keys from P8 SVG 150/150, registry vs printed 150/150; Q150 prints `✓ 모범 답안은 이 면 H 부분에 있어요(99단어)`; (c) key-in-article 150 checked, 0 missing. rc=0. My registry differs from the builder's `registry.json` in exactly notes 45 and 135 (the builder's file is the stale build-5 registry). |
| D2 junction scan (`measure_junctions.py`, shipped cards) | 129 junctions, 0 at ≤1 px, none unmeasured; min gap 4 px (distribution 4–19 px). Q71 junction gap 5 px. |
| Text layers | PyMuPDF extraction of all four PDFs (slim print, slim web, fat print b6, fat web b6) byte-identical, 49,856 bytes each (per-page `\n` joins; build 5 was 49,853 — the +3 bytes are exactly the two corrected notes). Print vs web identical; fat vs slim identical at each step. Log `r3-textcompare2.log`; texts `r3-slim-print.txt`, `r3-slim-web.txt`, `r3-fat-print-b6.txt`, `r3-fat-web-b6.txt`. |

**checks.py: there is NO edition-local checks.py for es-ko and none in
`tools/`.** Verified by find/grep (the only `checks.py` in the repo is
`production/2026-w46/checks.py`, a different edition). The KIT does not cite
one. No checks.py PASS is claimed. Equivalent coverage is the gate table
above: run.py + freeze + p8 + occlusion + boxtitle + spill + style +
edge scan + three-way + D2 junctions + four-PDF text comparison.

## Build-6 fixes verified (round-2 Issues 1–2: FIXED)

- **Note 45** (`2026-w51-es-ko.text.md:1173`):
  `45. [B1] 문장 만들기 — Granada será Capital Europea de la Cultura en 2031. (주어 + 동사 + 보어 + 시간)`
  Correct: `será` is copular; "Capital Europea de la Cultura" is the
  predicative complement (보어), not a direct object; "en 2031" is time.
  Also in the registry (`content34.py:106` via my regenerated registry),
  in the P8 SVG (y=1519.5), and visible on the rendered P8 card
  (`r3-crop-p8-note45.png`), fitting its column, no overflow.
- **Note 135** (`2026-w51-es-ko.text.md:1353`):
  `135. [B1] 문장 만들기 — El sábado es la gala de los Forqué. (시간 부사어 + 동사 + 주어)`
  Correct: `es` is copular, no direct object; "El sábado" is a time adverbial
  placed first, "la gala de los Forqué" the subject. Wording follows the same
  formula as the correct notes 43/44. Also in the registry
  (`content8.py:65`), in the P8 SVG (y=1994.0), and visible on the rendered
  P8 card (`r3-crop-p8-note135.png`), fitting its column, no overflow.
- Text diff vs build 5 (`text-b5.md`, SHA `e8dcd11c…` matching round 2) is
  exactly the two lines, 1173 and 1353. Header block lines 1–7 byte-identical.
- **목적어 sweep: 0 occurrences** in `2026-w51-es-ko.text.md`, all
  `content*.py` / `render.py` / `run.py` / `svglib.py` / `bslib4.py`, all 8
  shipped SVGs, and all four PDF text layers. All 7 문장 만들기 notes
  (43, 44, 45, 133, 134, 135, 136) re-checked: 43, 44, 133, 134, 136 correct
  as before; 45 and 135 now correct. Exactly 3 notes contain `주어 + 동사`
  (43, 44, 45); `보어` occurs once (note 45).

## P8 last baseline — measured from PDF span origins (never a flow cursor)

Shipped slim print PDF page 8 (1462.5×2025 pt, 0.75 pt per SVG px). Last
content span origin (below the footer band, footer text origin 1968.00 pt):
**1911.91 pt = SVG y 2549.22** (the `— 제 8 면 —` separator; spans `—` /
` 제` / `8` / ` 면` / `—` all at y=1911.91). Footer hline at SVG y 2596 →
**46.78 px (35.09 pt) clear**. Last answer baseline (Q150 note) SVG y 2470.24
→ 125.76 px clear. Identical to build 5 and to the KIT claim. Log
`r3-p8baseline2.log`.

## Full read — verified, except Issue 1 below

- All 150 keys verified against my regenerated registry: entries 1–150
  continuous, no gaps/duplicates; levels and types match; every key found in
  its entry/text. Log `r3-keys-verify.log`. Model text 99 words (recounted).
- Arithmetic re-checked: 350−176=174; Nov 29→Dec 23 = 24 days; Nov 29→Jan
  15/20 = 47–52 days; 8.6% > 2×4.1% ("más del doble" ✓); El Gordo 2,870M =
  +98M vs 2025 (2,772M); 205 series; 100,000 numbers; 1,807 prizes;
  400,000/125,000/50,000; 20 €.
- Weekdays re-checked with `date -d` (Europe/Madrid): 2026-12-03 Thu,
  12-04 Fri, 12-06 Sun, 12-07 Mon, 12-10 Thu, 12-14 Mon, 15 Tue, 16 Wed,
  17 Thu, 18 Fri, 19 Sat, 20 Sun, 21 Mon, 22 Tue, 23 Wed, 25 Fri, 31 Thu;
  2027-01-15 Fri, 01-20 Wed, 01-26 Tue, 01-28 Thu, 01-30 Sat, 02-06 Sat;
  2026-11-26 Thu, 11-29 Sun — all Korean/Spanish notes match.
- TO-FILL: 19 markers exactly (9 labelled `[TO-FILL — …]` + 10 bare
  `[TO-FILL]`), verbatim and unfilled; set matches KIT §6.
- Korean grammar/explanations read throughout; no other Korean errors found
  beyond Issue 1 below. Notes 11, 12, 13, 15, 21, 24 (the P2 market-date
  family) all correct.
- Round-1 observations O1–O8 reviewed and accepted as before — no new issue
  there.
- All 8 cards viewed in full: no overflow, overlap, truncation, or footer
  intrusion. P8 answers end above the footer. P7 golden sentences 8/8 with
  single (Página N). P3 exercise 45 shows only the scrambled stem (the note
  lives only in the P8 answers, by design).
- ABSTRACT matches the edition (El Gordo Dec 22, Christmas markets, Goya/Forqué,
  LaLiga/Copa, Benidorm Fest, investidura, 150 problems A2–B2) and matches
  KIT §10 verbatim.
- The print PDF text is clean of internal labels in the body (grep for
  `2026-w51|es-ko|content12|manuscript|production source|SOP|proofread|cover`
  in lines 8+ returned nothing).

## Facts fresh-checked against 2026-12-08 sources — all confirmed except Issue 1

- El Gordo Tue Dec 22, 9:00, Teatro Real, 2,870M (+98M), 205 series,
  400,000/125,000/50,000 per décimo, 20 €, 100,000 numbers, new balls,
  niños de San Ildefonso (navidad.es, ultragambler.com, 101tvsevilla.es,
  casinodinero.es).
- Goya nominations Tue Dec 15 11:00, Irene Escolar + Ricardo Gómez,
  YouTube, 232 films, gala Sat Feb 6 2027 Navarra Arena Pamplona, 41st
  edition, favorites incl. La bola negra / El ser querido / Amarga Navidad /
  Tres adioses / Yo no moriré de amor (dodmagazine.es, box-office.es,
  mundocine.com).
- Granada Capital 2031 announced Thu Dec 3 by Tanja Mlaker at Museo
  Arqueológico Nacional, beat Cáceres/Las Palmas/Oviedo, 9 cities started,
  shares with Victoria (Gozo), motto «Una llave para Europa»
  (granadasocial.org, cronicadeandalucia.com, tiempodehistoria.com).
- Oxford Word of the Year 2026 "slopaganda" announced Dec 1, usage +1,300%
  (fastcompany.com, gizmodo.com, theregister.com, theoxfordpost.co.uk).
- La Navideña at Plaza de España, Nov 21–Jan 7, 600 m² ice rink;
  Plaza Mayor market 104 casetas, Nov 27–Dec 31 (planinfantil.es,
  diario.madrid.es, eldiariodemadrid.es, lamaletainquieta.com,
  viajeroscuriosones.es) — see Issue 1.
- Round 2's remaining fresh checks (Benidorm Fest dates, Forqué Dec 19,
  Champions/Copa fixtures, Stranger Things dates, 29-N, RAE vote, DANA,
  OCU +8.6%, inflation 4.1%, paro, tourists, Randstad, pensions) were not
  re-verified item by item in this round; nothing in the full re-read
  contradicted them, and the four headline clusters above plus the
  La Navideña/Plaza Mayor pair were fresh-checked independently here.
  Not individually re-verified (minor, scenario-internal): Christmas-market
  dates other than the two squares above; Real Academia Galega vote closing
  Wed Dec 16 (Dec 16 is a Wednesday per `date -d`); Senate president's
  investidura Jan 15–20 forecast and Cortes constitution Dec 23
  (scenario-internal). None of these is asserted as verified.

## Issues

### Issue 1 — P8 note 14: La Navideña placed at the wrong square (Plaza Mayor instead of Plaza de España)

`2026-w51-es-ko.text.md:1111`:
> 14. [A2] 문장 완성 — 7 (마요르 광장 라 나비데냐는 1월 7일까지)

`content12.py:264` (registry note, my regenerated registry):
> e.ex("A2", "문장 완성", "7", "마요르 광장 라 나비데냐는 1월 7일까지", …)

Wrong. "마요르 광장 라 나비데냐" says La Navideña is at Plaza Mayor
(마요르 광장). La Navideña is at **Plaza de España** — and the edition
itself says so twice: the article (`text.md:211`, `content12.py:186`),
"Y para patinar, La Navideña de la Plaza de España, en Madrid, abre hasta
el 7 de enero, con pista de hielo", and the exercise's own stem
(`text.md:291`, `content12.py:265`), "La Navideña de la Plaza de España
abre hasta el ___ de enero." The Plaza Mayor market runs Nov 27–Dec 31
(`text.md:205`); it does **not** run until Jan 7. The note also
contradicts note 24 in the same answers block ("스케이트장은 스페인 광장에
있어요" — the ice rink is at Plaza de España, `text.md` line for Q24),
which is correct.

Fresh external confirmation (2026-12-08): La Navideña, Plaza de España,
Nov 21–Jan 7, 600 m² ice rink (planinfantil.es, diario.madrid.es,
eldiariodemadrid.es); Plaza Mayor market, 104 casetas, Nov 27–Dec 31
(lamaletainquieta.com, viajeroscuriosones.es, eldecano.es).

Also printed in the P8 SVG (y=1791.6, parsed from the shipped SVG:
`14. 7 — 마요르 광장 라 나비데냐는 1월 7일까지`) and visible on the rendered
P8 card (`r3-crop-p8-note14.png` in scratch). Core-inherited: core-es
`text.md` line 1775 has the same error (`14. 7 — 马约尔广场 Navideña 开到
1 月 7 日`).

Note on the task's premise: the brief said "Note 14: es-ko names no square
— confirm it is still clean." That does not hold on the evidence: the note
does name a square (마요르 광장 = Plaza Mayor), and it is the wrong one.
The correct note is "스페인 광장 라 나비데냐는 1월 7일까지".

No fix was made by this round (proofreader does not fix). The fix belongs to
the builder/coordinator: change the note in `content12.py:264` (and the
registry/text/P8 SVG by re-render), from 마요르 광장 to 스페인 광장.

### Observation (not a blocking issue — coordinator-adjudicated, do not re-open)

Round-2 Issue 3, the `.text.md` export header block (lines 1–7: week slug,
"production source manuscript", build source file names, "## Page P1"
headings), is the shared `export_text_fanout.py` template, byte-identical
in every sibling and already in all 53 published W51 editions. Verified
byte-identical to build 5 (`diff` of lines 1–7 empty; the full text diff vs
build 5 is exactly lines 1173 and 1353). The builder correctly did not
touch it. Noted as an observation only, per coordinator adjudication; it
does not block this verdict.

## Round-2 observations carried over

O1–O8 accepted as before (round 2); nothing in this build touches them.
Round-2 Issues 1–2 are fixed and verified above. Round-2 Issue 3 is
adjudicated non-blocking (see observation above).

**Verdict: NOT FINAL — 1 issues.**
