# Independent Proofread — Round 4 — 2026-w51-es-ko (build 7)

**Edition:** 2026-w51-es-ko — Spanish target, Korean reader-native
**Build:** 7 (Fix 7: round-3 note 14 — La Navideña at the wrong square)
**Proofreader:** independent (did not build or fix this edition)
**Date:** 2026-12-08
**Scope:** full independent proofread round from scratch, SOP §8, on build 7 as rendered.
Read first: `proofread-round3-independent.md` (build 6, NOT FINAL — 1 issue, P8 note 14),
`FIX-LOG.md` (Fix 7), `WEEKLY-KIT.md`. All gates were re-run by this round from
scratch copies / on the shipped outputs; no claim below is taken on trust from
the builder's Fix 7 record (every number was re-measured).

## Method

- Verified all four SHAs/sizes plus all 8 SVG hashes with `sha256sum` against
  WEEKLY-KIT.md §9; confirmed only the p8 SVG changed vs build 6 (builder's
  `edition-svg-build6.sha256` in `scratch-fix-es-ko-note14-dec08`).
- Re-ran every gate myself: `run.py` (scratch copy; SVGs re-hashed after),
  freeze baseline (core sources in scratch), freeze diff + full JSON diff vs
  the build-6 freeze-diff JSON, p8 extract / compare, occlusion audit
  (`--core`, selftest), boxtitle, spill sweep, style check, `pdf_edge_scan.py`,
  `three_way_check.py` (copy of the round-3 script, repointed to my scratch,
  with a registry I regenerated myself via `dump_reg.py` on my scratch copy),
  `measure_junctions.py` (D2 junction scan, round-3 script repointed to my
  scratch), four-PDF text-layer comparison (slim print, slim web, fat print b7,
  fat web b7 — plus the build-6 fat print for the before/after text diff),
  P8 last-baseline measurement from PDF span origins.
- Read `2026-w51-es-ko.text.md` end to end (1,383 lines); verified all 150 keys
  against my regenerated registry with an independent parser; re-checked
  arithmetic; re-checked every weekday pair with `date -d` (Europe/Madrid)
  and by calendar computation; fresh-checked article facts against
  2026-12-08 web sources (not the builder's or core's citations).
- Viewed all 8 rendered cards in full (`cards/`, downscaled views
  `r4-view-*.png` in scratch) plus a full-resolution crop for P8 note 14
  (`r4-crop-p8-note14.png`).
- Scratch / logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-ko-r4-dec08/`
  (prefix `r4-`).

## SHA / size verification — all match KIT §9

| Artifact | Size | SHA-256 | KIT §9 |
|---|---|---|---|
| `La-Lucerna-VOL8-es-ko.pdf` (print, slim) | 358,450 B | `472c598f00aff78f524011ac18c7a0d2c5a0ffcb4c51e657e1dc86ebc294cf24` | ✓ |
| `La-Lucerna-VOL8-es-ko-web.pdf` (web, slim) | 573,960 B | `e8287ff0a4f925c30e5b36787c9936005404a55a09c3fea5eea7bb95ab6b26ef` | ✓ |
| `2026-w51-es-ko.text.md` | 53,809 B, 1,383 lines | `491553a297ca84321650c3b95651d9a1a3228046f5377a894fe0028f16073a36` | ✓ |
| `ABSTRACT.txt` | 286 B, single line, 0 ASCII `"` | `64bf12e4b82966bc8f8ea874209e27b84f0d06d7d6a3ae5ec72fdbf190f290ae` | ✓ (unchanged) |

All 8 shipped SVG hashes match KIT §9 exactly (p1 `88a25ecf…`, p2 `3db3efbc…`,
p3 `f23c1b13…`, p4 `1f3cb875…`, p5 `205febe3…`, p6 `cf74dd2c…`, p7 `84e7efcc…`,
p8 `1ebfa864…`). Only the p8 SVG changed vs build 6: p1–p7 are byte-identical
to the builder's `edition-svg-build6.sha256`; p8 moved `1dc6741e…` →
`1ebfa864…`. The build-6 artifact SHAs in `build6-artifacts.sha256` match the
round-3 table (print `007b0dc4…`, web `b945e39a…`, text `9bc6bde2…`).

## Gate results — all green

| Gate | Result |
|---|---|
| `run.py` (scratch copy) | rc=0, TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE; by level A2 48 / B1 74 / B2 28; by page 10/18/18/18/18/18/12/38; by type 문장 완성 47, 객관식 52, 단어 짝짓기 16, 문장 만들기 7, 문장 바꾸기 6, 옳고 그름 판단 4, 빈칸 채우기 13, 번역 4, 쓰기 1; MODELO 99 words (recounted independently from text.md: 99). Flow ends identical to build 6 (P7 col3 1934.89, P8-keys 2486/2560). Regenerated SVGs byte-identical to shipped. Log `r4-run.log`, hashes `r4-run.sha256`. |
| Freeze baseline (core sources in scratch) | 8/8 byte-identical; shipped core SVGs unchanged by the run. Log `r4-freeze-baseline.log`. |
| Freeze diff | Added CJK 3,417 (unchanged vs build 6), 0 Han ideographs; added Latin 144 (unchanged). Full JSON diff vs the build-6 freeze-diff JSON is exactly the one note, on page 8 only: `마요르` 2→1, `스페인` 3→4 (마/요/르 −1, 스/페/인 +1 at p8 and total level); no other added/removed string anywhere. Logs `r4-freeze-diff.log`, `r4-freeze-b6-vs-b7.txt`, JSON `r4-freeze-diff.json`. |
| p8 extract | 150/150 noted. |
| p8 compare | CLEAN, missing=[], extra_count=0, keydiff=[137, 138] (the two A2 번역 items with legitimately Korean keys). rc=0 both. |
| Occlusion audit (`--core`, selftest) | 0 flags; selftest OK; core 0 flags, NEW vs core 0. rc=0. |
| Boxtitle | 0 DEFECT, 2 OBSERVE (P2 +80.0 px vs core +112.0; P5 +34.7 px vs core +17.7 — inherited, overhang into empty space). 48 titles, 612 body lines. Identical to build 6. |
| Spill sweep | 0 SPILL, 138 OBSERVE, 30 boxes. rc=0. Identical to build 6. |
| style_check.py (shipped slimmed print PDF) | rc=0; P8 min font 10.12 pt (floor 9.75); badges 138 (A2 42 / B1 71 / B2 25), no mismatches; CJK chars in visible text 337 (Hangul). Identical to build 6. |
| pdf_edge_scan.py (edition dir) | 8 pages, 0 TOUCH, 0 NEAR; min distances top 54–57.6 pt, bottom 55.8, left 65.9, right 64.1–66.2. Identical to build 6. |
| three_way_check.py (my regenerated registry) | (a) registry vs core 147/150, diffs only 137, 138, 150; (b) printed keys from P8 SVG 150/150, registry vs printed 150/150; Q150 prints `✓ 모범 답안은 이 면 H 부분에 있어요(99단어)`; (c) key-in-article 150 checked, 0 missing. rc=0. Identical to build 6. |
| D2 junction scan (`measure_junctions.py`, shipped cards) | 129 junctions, 0 at ≤1 px, none unmeasured; min gap 4 px (distribution 4–19 px, identical to build 6). No sub-1.0 pt junction exists, so no true-ink-gap adjudication was needed. Q71 junction gap 5 px. |
| Text layers | PyMuPDF extraction of all four build-7 PDFs (slim print, slim web, fat print b7, fat web b7) byte-identical, 49,856 bytes each. Print vs web identical; fat vs slim identical. Diff vs build-6 fat print is exactly one line: `-14. 7 — 마요르광장라나비데냐는1월7일까지` / `+14. 7 — 스페인광장라나비데냐는1월7일까지`. Log `r4-textcompare.log`; texts `r4-slim-print-b7.txt`, `r4-slim-web-b7.txt`, `r4-fat-print-b7.txt`, `r4-fat-web-b7.txt`. |

**checks.py: there is NO edition-local checks.py for es-ko and none in
`tools/`.** Verified by find (the only `checks.py` in the repo is
`production/2026-w46/checks.py`, a different edition). The KIT does not cite
one. No checks.py PASS is claimed. Equivalent coverage is the gate table
above: run.py + freeze + p8 + occlusion + boxtitle + spill + style +
edge scan + three-way + D2 junctions + four-PDF text comparison.

## Build-7 fix verified (round-3 Issue 1: FIXED)

- **Note 14** (`2026-w51-es-ko.text.md:1111`):
  `14. [A2] 문장 완성 — 7 (스페인 광장 라 나비데냐는 1월 7일까지)`
  Correct: La Navideña is at Plaza de España (스페인 광장), Nov 21–Jan 7,
  with the ice rink — agreeing with the article (`text.md:211`), the
  exercise's own stem (`text.md:291`), and note 24 (`text.md:1131`,
  "스케이트장은 스페인 광장에 있어요"). Also in the registry
  (`content12.py:264` via my regenerated registry), in the P8 SVG at the
  same baseline y=1791.6 as build 6 (single line
  `14. 7 — 스페인 광장 라 나비데냐는 1월 7일까지`, no reflow — the fix is
  the same character length, 22), and visible on the rendered P8 card
  (`r4-crop-p8-note14.png`), fitting its column, no overflow.
- **"마요르 광장" sweep — exactly the 3 legitimate market facts, nowhere else:**
  `text.md:215` (P2 fact box: Plaza Mayor market Nov 27–Dec 31, 104 stalls),
  `text.md:937` (P7 golden sentence: same market dates),
  `text.md:1125` (note 21: "마요르 광장 노점 104개"). The same three in the
  rendered SVGs, baseline-grouped: P2 y=300.6, P7 y=2301.6, P8 y=1999.2.
  `content12.py:188` (fact box) and `content12.py:282` (note 21) are the
  sources; `content7.py:121` is the P7 sentence. No other occurrence in
  `text.md`, any `content*.py`, or any shipped SVG. "마요르 광장 라 나비데냐"
  occurs nowhere in the edition.
- **Notes 45/135 (copular fixes from build 6) still correct:**
  note 45 (`text.md:1173`, "주어 + 동사 + 보어 + 시간") and note 135
  (`text.md:1353`, "시간 부사어 + 동사 + 주어") — wording unchanged from
  build 6, verified in text.md, registry, and P8 SVG.
- **"목적어" 0×** in `text.md`, all `content*.py` / `render.py` / `run.py` /
  `svglib.py` / `bslib4.py`, and all 8 shipped SVGs. All 7 문장 만들기 notes
  (43, 44, 45, 133, 134, 135, 136) re-checked and correct.
- Text diff vs build 6 (build-6 text SHA `9bc6bde2…`) is exactly line 1111;
  the PDF text-layer diff vs build 6 is exactly the note-14 line.

## P8 last baseline — measured from PDF span origins (never a flow cursor)

Shipped slim print PDF page 8 (1462.5×2025 pt, 0.75 pt per SVG px). Last
content span origin (below the footer band, footer text origin 1968.00 pt):
**1911.91 pt = SVG y 2549.22** (the `— 제 8 면 —` separator). Footer hline at
SVG y 2596 → **46.78 px (35.09 pt) clear**. Last answer baseline (Q150 note)
SVG y 2470.24 → 125.76 px clear. Identical to build 6 and to the KIT claim.
Log `r4-p8baseline.log`.

## Full read — verified, except Issue 1 below

- All 150 keys verified against my regenerated registry with an independent
  parser: entries 1–150 continuous, no gaps/duplicates; levels and types
  match; every key is the start of its answer line. Log `r4-keys-verify.log`.
  Model text 99 words (recounted independently).
- Arithmetic re-checked: 350−176=174; Nov 29→Dec 23 = 24 days; Nov 29→Jan
  15/20 = 47–52 days; 8.6% > 2×4.1% ("más del doble" ✓); El Gordo 2,870M =
  +98M vs 2025 (2,772M); 205 series; 100,000 numbers; 1,807 prizes;
  400,000/125,000/50,000; 20 €.
- Weekdays re-checked with `date -d` (Europe/Madrid) and calendar computation:
  2026-12-03 Thu, 12-04 Fri, 12-06 Sun, 12-07 Mon, 12-10 Thu, 12-14 Mon,
  15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 21 Mon, 22 Tue, 23 Wed,
  25 Fri, 31 Thu; 2027-01-15 Fri, 01-20 Wed, 01-26 Tue, 01-28 Thu, 01-30 Sat,
  02-06 Sat; 2026-11-26 Thu, 11-29 Sun — all Korean/Spanish notes match.
  (The three apparent mismatches in my first automated pass — "sábado 30 de
  enero", "1월 30일 토요일", "2월 6일 토요일" — are 2027 dates: the Benidorm
  final follows "28 de enero de 2027" in the same sentence, and the Goya gala
  is dated "2027년 2월 6일" in note 33's family; 2027-01-30 and 2027-02-06
  are both Saturdays. Not defects.)
- TO-FILL: 19 markers exactly (9 labelled `[TO-FILL — …]` + 10 bare
  `[TO-FILL]`), verbatim and unfilled; set matches KIT §6 and build 6.
- Korean grammar/explanations read throughout; no other Korean errors found
  beyond Issue 1 below. Notes 11, 12, 13, 15, 21, 24 (the P2 market-date
  family) all correct.
- Round-1 observations O1–O8 reviewed and accepted as before — no new issue
  there. Round-2 Issues 1–2 remain fixed (verified above); round-2 Issue 3
  (text.md header block) re-confirmed as the shared exporter template, not a
  defect of this edition — not changed.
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

- El Gordo Tue Dec 22, 9:00, Teatro Real, 2,870M (+98M vs 2025), 205 series,
  400,000/125,000/50,000 per décimo, 20 €, 100,000 numbers, 1,807 prizes
  (cbjournal.eu, legalworldspain.com, malaga-online.com, ultragambler.com).
- Goya nominations Tue Dec 15 11:00, Irene Escolar + Ricardo Gómez, YouTube,
  232 films, gala Sat Feb 6 2027 Navarra Arena Pamplona, 41st edition
  (en.wikipedia.org/wiki/41st_Goya_Awards, ppc.land).
- Granada Capital 2031 announced Thu Dec 3 by Tanja Mlaker at Museo
  Arqueológico Nacional, beat Cáceres/Las Palmas/Oviedo, 9 cities started,
  shares with Victoria (Gozo), motto «Una llave para Europa»
  (eusa.eu, granadaurban.com, brusselssignal.eu).
- Benidorm Fest 2027: 18 acts, announced Oct 14, songs unveiled Dec 17,
  semis Tue Jan 26 / Thu Jan 28 2027, final Sat Jan 30 2027, Palau d'Esports
  L'Illa (benidorm.org, en.wikipedia.org/wiki/Benidorm_Fest_2027,
  eurovoix.com). "896 canciones recibidas" is consistent with the reported
  "almost 900" submissions.
- Avengers: Doomsday Spain Thu Dec 17, 2026 (Disney Spain listing; US Dec 18);
  Dune: Part Three Fri Dec 18, 2026 (9to5marvel.com, eloutput.com).
- Oxford Word of the Year 2026 "slopaganda" announced Dec 1, usage +1,300%
  (round-3 fresh check, not contradicted by this round's re-read).
- La Navideña at Plaza de España, Nov 21–Jan 7, 600 m² ice rink;
  Plaza Mayor market, 104 casetas, Nov 27–Dec 31 (round-3 fresh check,
  re-confirmed by the edition's own consistent statements).
- Not individually re-verified (minor, scenario-internal): «Puedes verlo todo»
  Dec 25 cinema release; RAE director second vote Thu Dec 10; DANA Sun Dec 6
  / Valencia marathon; tourist/spending figures (90M / 127,524M); Champions
  matchday-6 fixtures and the post-matchday-5 table (Real Madrid 15 pts,
  Barcelona 4th on 12); Senate president's investidura Jan 15–20 forecast and
  Cortes constitution Dec 23 (scenario-internal). None of these is asserted
  as verified.

## Issues

### Issue 1 — P5 «Stranger Things» item: the season-5 release is presented as arriving in December 2026, but it aired in 2025 — and "volumen" is mistranslated as "시즌" in three places

The P5 item presents the final season's release as upcoming in this issue's
week (Dec 14–20, 2026) and the following days. It aired a year earlier:

- Real dates (fresh-checked 2026-12-08, en.wikipedia.org/wiki/Stranger_Things_season_5,
  screenrant.com): Volume 1 (4 episodes) premiered **Wednesday, November 26,
  2025**; Volume 2 (3 episodes: «Shock Jock», «Escape from Camazotz», «The
  Bridge») **Thursday, December 25, 2025**; the finale («The Rightside Up»)
  **Wednesday, December 31, 2025**, also in US/Canadian cinemas that evening.
- The edition's weekdays match **2026**, not the real 2025 dates
  (`date -d`, Europe/Madrid: 2025-12-25 Thursday, 2025-12-31 Wednesday;
  2026-12-25 Friday, 2026-12-31 Thursday).

Manifestations in this edition:

(a) **Article** (`2026-w51-es-ko.text.md:603`, `content56.py:24`):
> "Y en casa, en el sofá: el viernes 25 de diciembre llega a Netflix el
> volumen 2 de la temporada final de «Stranger Things»… El volumen 1 se
> estrenó el 26 de noviembre, con cuatro episodios, y llegó a colapsar
> temporalmente la plataforma. El capítulo final, el jueves 31 de diciembre,
> también en cines en Estados Unidos."
"llega" (present/future) + "el viernes 25" + "el jueves 31" present the
release as arriving in December 2026. The volume-1 sentence ("se estrenó el
26 de noviembre") is also framed as just-past within this same December
week, a year after the real premiere. Rendered on the P5 card (article
paragraph, col 2).

(b) **Fact box** (`text.md:613`, `content56.py:29`, P5 SVG y=961.4):
> "25 — de diciembre, viernes: «Stranger Things», volumen 2(12월 25일 금요일:
> «기묘한 이야기» 시즌 2)"
The Spanish correctly says "volumen 2", but the Korean gloss says **"시즌 2"**
(season 2). Season 2 aired in 2017; this is Volume 2 of season 5. The
correct gloss is "볼륨 2".

(c) **shb** (`text.md:623`, `content56.py:39`): "Festival para unos, series
para otros: el jueves suenan las canciones y el viernes 25 llega
«Stranger Things»." — same wrong-year framing.

(d) **etvous** (`text.md:631`, `content56.py:51`): "¿Ves «Stranger Things» el
25 o esperas al final?" — asks readers whether they will watch on the 25th,
as if it had not aired.

(e) **Exercises and keys** (stems in `text.md:649/651/667/675/987`;
keys in the answers block and P8 SVG):
- Q68 (`text.md:649` stem, `text.md:1219` key, P8 SVG y=2360.1):
  key "B («기묘한 이야기» 시즌 2는 12월 25일에 공개)" — **"시즌 2"** again
  mistranslates "volumen 2" (source `content56.py:75`).
- Q69 (`text.md:651` stem, `text.md:1221` key): "C (마지막 회는 12월 31일
  목요일, 미국 극장에서도 상영)" — "목요일" (Thursday) is the 2026 weekday;
  the real finale day was Wednesday, Dec 31, 2025.
- Q76 (`text.md:675` stem): "El 25 estaremos ___ «Stranger Things». (ver)"
  — key "viendo"; the stem presupposes watching on Dec 25 as a future event.
- Q78 (`text.md`, "Todos están ___ el capítulo final. (esperar)") — key
  "esperando"; grammatically correct, but its stem belongs to the same
  wrong-year item.
- Q81 (`text.md:1245` key, P8 SVG y=1519.5, source `content56.py:107`):
  "Verdadero (시즌 1은 11월 26일에 공개됐고, 플랫폼이 잠시 마비됐어요)" —
  **"시즌 1"** (season 1) mistranslates "volumen 1"; season 1 premiered in
  2016. The correct note is "볼륨 1".
- Q120 (`text.md:987` stem, `text.md:1323` key): "«Stranger Things» ___ el
  25 de diciembre. (A. duerme · B. vuelve)" — key B ("돌아와요", returns);
  the stem presupposes the Dec 25 return as upcoming.

So the item is wrong in two linked ways: the dates are a year out (2026
weekdays for a 2025 release), and "volumen" is rendered as "시즌" in the
fact box and in notes 68 and 81, mislabelling the volumes as seasons 1 and 2.
The "시즌" errors are not a separate item — they sit inside this same P5 item
and its keys, and the announced anniversary-reframe fix covers the whole item.
No fix was made by this round (proofreader does not fix).

Note: the episode titles («Shock Jock», «Escape from Camazotz», «The Bridge»),
the 4+3 episode split, the platform-collapse detail, and the US cinema
screening of the finale are all factually right — only the year (and the
volume/season wording) is wrong.

### Observation (not a blocking issue — coordinator-adjudicated, do not re-open)

Round-2 Issue 3, the `.text.md` export header block (lines 1–7: week slug,
"production source manuscript", build source file names, "## Page P1"
headings), is the shared `export_text_fanout.py` template, byte-identical
in every sibling and already in all 53 published W51 editions. Verified
byte-identical to build 6 (the full text diff vs build 6 is exactly line
1111). The builder correctly did not touch it. Noted as an observation only,
per coordinator adjudication; it does not block this verdict. Korean dates in
the `.text.md` export read as plain "12월 25일" forms (export quirk) — the PDF
text layer is authoritative for Korean dates.

## Round-2 observations carried over

O1–O8 accepted as before (rounds 2–3); nothing in this build touches them.
Round-2 Issues 1–2 are fixed and verified above. Round-2 Issue 3 is
adjudicated non-blocking (see observation above). Round-3 Issue 1 (note 14)
is fixed and verified above.

**Verdict: NOT FINAL — 1 issues.**
