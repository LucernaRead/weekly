# Independent Proofread — Round 2 — 2026-w51-es-ko (build 5)

**Edition:** 2026-w51-es-ko — Spanish target, Korean reader-native
**Build:** 5 (re-render for the D2c junction fix)
**Proofreader:** independent (did not build this edition)
**Date:** 2026-12-08
**Scope:** full independent proofread round from scratch, SOP §8, on build 5 as rendered.
Read first: `proofread-round1.md` (builder self-proofread, build 4, "No open findings"),
`FIX-LOG.md`, `WEEKLY-KIT.md`. All claims below were re-measured by this round, not
taken from the builder or from core-es.

## Method

- Verified all four SHAs/sizes with `sha256sum` against WEEKLY-KIT.md §9.
- Re-ran every gate myself from scratch copies / on the shipped outputs:
  `run.py` (scratch copy, OUT repointed; SVGs re-hashed after), freeze baseline
  (core sources in scratch), freeze diff + word-level adjudication, p8 extract /
  compare, occlusion audit (`--core`, selftest), boxtitle, spill sweep, style check,
  `pdf_edge_scan.py`, `three_way_check.py`, `measure_junctions.py` (D2 eaten-space scan).
- Read `2026-w51-es-ko.text.md` end to end (1,383 lines); verified all 150 keys
  against stems/articles; re-checked arithmetic; re-checked every weekday pair
  with `date -d` (Europe/Madrid); fresh-checked article facts against 2026-12-08
  web sources (not the builder's or core's citations).
- Viewed all 8 rendered cards in full (`cards/`, downscaled views
  `r2-view-*.png` in scratch) plus targeted crops for the D2c fix, the P1 BREVES
  fix, the P1 boxtitle, and P8 notes 45 and 135.
- Scratch / logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-ko-r2-dec08/`
  (prefix `r2-`).

## SHA / size verification — all match KIT §9

| Artifact | Size | SHA-256 | KIT §9 |
|---|---|---|---|
| `La-Lucerna-VOL8-es-ko.pdf` (print, slim) | 358,596 B | `16bf6d7cf9011ceb157337ea69c232484b7ecb76f5e6ef1cab65e6804a1cec02` | ✓ |
| `La-Lucerna-VOL8-es-ko-web.pdf` (web, slim) | 574,099 B | `b4d3097ac373d612b73325dd9e40c40428b39de6faf23785aca884c41c7bc8d4` | ✓ |
| `2026-w51-es-ko.text.md` | 53,805 B, 1,383 lines | `e8dcd11c25dea244ad536a04fd37089700b74dc05b3cd6f743eaeaa26d893b74` | ✓ |
| `ABSTRACT.txt` | 286 B, single line, 0 ASCII `"` | `64bf12e4b82966bc8f8ea874209e27b84f0d06d7d6a3ae5ec72fdbf190f290ae` | ✓ |

All 8 shipped SVG hashes match KIT §9 exactly (p1 `88a25ecf…`, p2 `3db3efbc…`,
p3 `f23c1b13…`, p4 `1f3cb875…`, p5 `205febe3…`, p6 `cf74dd2c…`, p7 `84e7efcc…`,
p8 `ddb12535…`). No SVG was rewritten by this round (run.py ran only on a scratch
copy; regenerated SVGs byte-identical to shipped, diff empty).

## Gate results — all green

| Gate | Result |
|---|---|
| `run.py` (scratch copy) | rc=0, TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE; by level A2 48 / B1 74 / B2 28; by page 10/18/18/18/18/18/12/38; MODELO 99 words. Regenerated SVGs byte-identical. Log `r2run.log`, hashes `r2run.sha256`. |
| Freeze baseline (core sources in scratch) | 8/8 byte-identical. Log `r2-freeze-baseline.log`. (First attempt passed the edition dir as `--build` and got 0/8 — my invocation error, corrected.) |
| Freeze diff | Added CJK 3,416 (all Hangul + U+3000, 0 Han ideographs — verified programmatically); added Latin 144. My `r2-freeze-diff.json` is byte-identical to the builder's `freeze-diff-final.json` (`cmp` passed). Adjudication `r2-freeze-adjudication.txt`, `r2-freeze-adjudication2.txt`: word-level check shows the edition adds only words CADA and TV; loses only LUCERNA/SPANISH/WEEKLY (kicker, 8×, replaced by the Korean kicker) and PÁGINA (8×, P8 separators → Korean). Count drops (Forqué 17→14, Gordo 31→28, Abascal/Cambridge/Oxford/Feijóo etc. on P8) are all proper nouns transliterated into Hangul inside Korean notes (verified 아바스칼, 케임브리지, 페이호, 디에고, 티오, 포르케/고르도 present). `CADA SEMANA EN ESPAÑOL` is the masthead top strip (core strip is Chinese '每周一期　读西班牙人正在读的西班牙语'; Korean translation matches). TV additions are Korean notes using Latin `TV` where core had 电视. The 37 long removed pure-Latin fragments are all explained (kicker replacement + re-wrap splits + transliteration boundary shifts + `investidura=` vs `investidura = ` spacing). No Spanish target content added or lost. |
| p8 extract | 150/150 noted. |
| p8 compare | CLEAN, missing=[], extra_count=0, keydiff=[137, 138] (the two A2 번역 items with legitimately Korean keys). rc=0 both. |
| Occlusion audit (`--core`, selftest) | 0 flags; selftest OK; core 0 flags, NEW vs core 0. rc=0. |
| Boxtitle | 0 DEFECT, 2 OBSERVE (P2 +80.0 px vs core +112.0; P5 +34.7 px vs core +17.7 — inherited, overhang into empty space). 48 titles, 612 body lines. |
| Spill sweep | 0 SPILL, 138 OBSERVE, 30 boxes. rc=0. |
| style_check.py (slimmed print PDF) | rc=0; P8 min font 10.12 pt (floor 9.75); badges 138 (A2 42 / B1 71 / B2 25), no mismatches; CJK chars in visible text 337 (Hangul). |
| pdf_edge_scan.py (edition dir) | 8 pages, 0 TOUCH, 0 NEAR; min distances top 54–57.6 pt, bottom 55.8, left 65.9, right 64.1–66.2. |
| three_way_check.py (builder scratch copy) | (a) registry vs core 147/150, diffs only 137, 138, 150; (b) printed keys from P8 SVG 150/150, registry vs printed 150/150; Q150 prints `✓ 모범 답안은 이 면 H 부분에 있어요(99단어)`; (c) key-in-article 150 checked, 0 missing. rc=0. |
| D2 junction scan (`measure_junctions.py`) | 129 junctions, 0 at ≤1 px, none unmeasured; min gap 4 px (distribution 4–19 px). Q71 junction gap 5 px. |
| Text layers | PyMuPDF extraction of all four PDFs (slim print, slim web, fat print, fat web) byte-identical, 49,853 bytes each (KIT's 49,846 figure differs only by my per-page `\n` joins, +7). Print vs web identical; fat vs slim identical at each step. Log `r2-textcompare.log`; texts `r2-slim-print.txt`, `r2-slim-web.txt`, `r2-fat-print.txt`, `r2-fat-web.txt`. |

**checks.py: there is NO edition-local checks.py for es-ko and none in
`tools/`.** Verified by find/grep. The KIT does not cite one, so there is no
record defect on that point. Builder scratch contains no checks script either
(only `three_way_check.py` and `measure_junctions.py`, both real and
edition-appropriate, both re-run above). No checks.py PASS is claimed.

## Build-5 fixes verified on the rendered cards

- **D2c (Q70/Q71 junctions):** `r2-q70q71-crop.png` shows "70. canción — canción = 노래"
  and "71. escuchas — escucha = 미리 듣기(복수)" with clear spaces after `=`. ✓
- **P1 BREVES spill:** `r2-p1-breves-crop.png` shows "bajo la lluvia." inside the box,
  box edge below it. ✓
- **P1 boxtitle:** `r2-p1-sorteo-title.png` shows "EL SORTEO EN CIFRAS　숫자" fitting
  the box. ✓

## P8 last baseline — measured from PDF span origins (never a flow cursor)

PDF page size 1462.5×2025 pt (scale 0.75 pt per SVG px). Last non-footer span
origin: **1911.91 pt = SVG y 2549.22** (the `— 제 8 면 —` separator). Footer hline
at SVG y 2596 → **46.78 px clear**. Last answer baseline SVG y 2470.24 (Q150 note).
Matches the KIT claim (1911.9 pt, 2549.2, 46.8 px). Log `r2-p8baseline.log`.

## Full read — verified, no issue

- All 150 keys verified against stems/articles; three-way (c) 150/150 corroborates.
  Answers 1–150 continuous, no gaps/duplicates. Model text 99 words (run.py).
- Arithmetic re-checked: 350−176=174; Nov 29→Dec 23 = 24 days; Nov 29→Jan 15/20 =
  47–52 days; 8.6% > 2×4.1% ("más del doble" ✓); El Gordo 2,870M = +98M vs 2025
  (2,772M); 205 series; 100,000 numbers; 1,807 prizes; 400,000/125,000/50,000;
  20 €.
- Weekdays re-checked with `date -d` (Europe/Madrid): 2026-12-14 Mon, 15 Tue,
  16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 21 Mon, 22 Tue, 23 Wed, 25 Fri,
  31 Thu; 2027-01-15 Fri, 01-20 Wed, 01-26 Tue, 01-28 Thu, 01-30 Sat, 02-06 Sat
  — all Korean/Spanish notes match.
- TO-FILL: 19 markers exactly (9 labelled + 10 bare `[TO-FILL]`), verbatim and
  unfilled; set matches KIT §6 (P1 RAE director; P3 Goya nominations + Forqué
  winners; P4 J16 + Champions J6; P6 result box + pensions figure).
- Korean grammar/explanations read throughout; no other Korean errors found
  beyond Issues 1–2 below. All 7 문장 만들기 notes checked (43, 44, 45, 133, 134,
  135, 136): 43, 44, 133, 134, 136 correct; 45 and 135 wrong (Issues 1–2). A
  sweep of all `주어 + 동사` notes finds exactly 4 (43, 44, 45, 135); `목적어`
  occurs nowhere else in the text.
- Round-1 observations O1–O8 reviewed and accepted as before (Cinco claves
  condensation; 2 boxtitle OBSERVEs; BENIDORM O SERIES / UNA SEMANA, CINCO CITAS
  boxes have no gloss, same as core; keydiff [137,138,150]; full-width parens;
  Q23 «똥» rendering; P2 ¿Y TÚ? dropped page-7 clause; quote-6 one-line
  condensation) — no new issue there.
- All 8 cards viewed in full: no overflow, overlap, truncation, or footer
  intrusion. P8 answers end above the footer. P7 golden sentences 8/8 with single
  (Página N); P7 letter's full-width parens `（ejemplo, escrito por la redacción）`
  are core content, kept.
- ABSTRACT matches the edition (El Gordo Dec 22, Christmas markets, Goya/Forqué,
  LaLiga/Copa, Benidorm Fest, investidura, 150 problems A2–B2).
- The print PDF text is clean of internal labels (grep for
  `2026-w51|es-ko|content12|manuscript|production source|SOP|proofread|cover`
  returned nothing; VOL.9 appears 5× as legitimate reader content).

## Facts fresh-checked against 2026-12-08 sources — all confirmed

El Gordo Tue Dec 22, 9:00, Teatro Real, 2,870M (+98M), 205 series,
400,000/125,000/50,000 per décimo, 20 €, 100,000 numbers, new balls, niños de
San Ildefonso; Goya nominations Tue Dec 15 11:00, Irene Escolar + Ricardo Gómez,
YouTube, 232 films, gala Sat Feb 6 2027 Navarra Arena Pamplona, 41st edition,
favorites incl. La bola negra / El ser querido / Amarga Navidad / Tres adioses /
Yo no moriré de amor; La bola negra 10 Feroz + 5 Forqué nominations, Spanish Oscar
candidate, Cannes Best Director; Granada Capital 2031 announced Thu Dec 3 by
Tanja Mlaker at Museo Arqueológico Nacional, beat Cáceres/Las Palmas/Oviedo,
9 cities started, shares with Victoria (Gozo), motto «Una llave para Europa»,
Plaza del Carmen celebration; Benidorm Fest 18 artists presented Oct 14,
896 songs, songs Dec 17, semis Tue Jan 26 / Thu Jan 28 2027, final Sat Jan 30,
Palau d'Esports L'Illa, Eurovision participation uncertain (RTVE president proposed
maintaining withdrawal); Forqué 32nd edition Sat Dec 19 IFEMA, Gorka Otxoa +
Rocío Muñoz, film nominees El ser querido/La bola negra/Tres adioses/Yo no moriré
de amor, series Celeste T2/El castillo/Ravalear/Se tiene que morir mucha gente,
César Benítez Medalla de Oro; Oxford Word of the Year 2026 "slopaganda" announced
Dec 1, usage +1,300%; Dictionary.com maxxing Oct 25, Collins mogging Nov 3,
Cambridge human Nov 18, FundéuRAE 2025 arancel Dec 17, 2025; LaLiga J16 Dec 11–14
closing Espanyol–Celta Mon Dec 14 21:00; J17 Dec 19–20 fixtures/times as printed;
Champions J6 Dec 8–9 (Villarreal–Sabah Tue 18:45; Barça–Man City Tue 21:00;
Betis–Como Wed 18:45; Arsenal–Real Madrid Wed 21:00; PSV–Atlético Wed 21:00;
Real Madrid 15 pts leader after J5, Barça 12 pts); Copa dieciseisavos Dec 15–17
all fixtures/times as printed (incl. Zaragoza–Barça Tue 21:00, Reus–Real Sociedad
Wed 19:00, Arosa–Atlético Wed 21:00, Real Ávila–Real Madrid Thu 21:00,
Granada–Athletic Thu 21:00); Stranger Things Vol 1 Nov 26 (4 eps), Vol 2 Fri
Dec 25 (3 eps: "Shock Jock", "Escape from Camazotz", "The Bridge"), final Thu
Dec 31, US cinemas; 29-N election is real (PP 132, PSOE 115/116, Vox 52/53,
PP+Vox+UPN 187 — sources differ slightly, which is why the paper leaves results
TO-FILL); RAE second vote Thu Dec 10 (first vote Dec 3, Fernández-Ordóñez 15 vs
Cebrián 10, no absolute majority); DANA Valencia Sun Dec 6 (>100 l/m² at province
points Gandía 110/Benimaclet 107/Tavernes 101; city 81.2; Maratón in rain);
OCU basket +8.6% (17 fresh foods, highest since 2018, published Dec 3); Nov
inflation 4.1%; paro registrado 2,418,399 Nov 2026 ("2.4 millones" ✓); tourists
Jan–Oct ~90M (89.97M) +4.9%, spend 127,524M +7.5% (INE Frontur/Egatur, published
Dec 2); Randstad Christmas campaign 588,365 contracts +9.1%; pensions +3.5%
provisional for 2027, retirement age 67 from Jan 1, 2027.

Not individually re-verified (minor, scenario-internal): Christmas-market dates
(Plaza Mayor Nov 27–Dec 31, 104 casetas; Santa Llúcia since 1786, Nov 27–Dec 23;
Feria del Belén until Dec 22; Madrid lights Nov 21–Jan 6; Vigo from Nov 14;
La Navideña until Jan 7; Santo Tomás Dec 21); Real Academia Galega vote closing
Wed Dec 16 (Dec 16 is a Wednesday per `date -d`); Senate president's investidura
Jan 15–20 forecast and Cortes constitution Dec 23 (scenario-internal). None of
these is asserted as verified.

## Issues

### Issue 1 — P8 note 135: wrong sentence analysis (copular verb given a direct object)

`2026-w51-es-ko.text.md:1353`:
> 135. [B1] 문장 만들기 — El sábado es la gala de los Forqué. (주어 + 동사 + 목적어)

Wrong. `es` is copular: there is no direct object (목적어) in this sentence.
"El sábado" is a time adverbial and "la gala de los Forqué" is the subject (or
predicative complement). Also printed in the P8 SVG (y=1994.02) and visible on
the rendered P8 card (`r2-q135-crop.png` in scratch). Core-inherited: core-es
`text.md` line 1817 has the same error (`— 主语 + 动词 + 宾语`).

### Issue 2 — P8 note 45: wrong sentence analysis (copular verb given a direct object)

`2026-w51-es-ko.text.md:1173`:
> 45. [B1] 문장 만들기 — Granada será Capital Europea de la Cultura en 2031. (주어 + 동사 + 목적어 + 시간)

Wrong. `será` is copular; "Capital Europea de la Cultura" is the predicative
complement (보어/서술어), NOT a direct object; "en 2031" is time. Also printed
in the P8 SVG (y=1519.46) and visible on the rendered P8 card
(`r2-q45-crop.png` in scratch). Core-inherited: core-es `text.md` lines 1740/1744
have the same error (`— 主语 + 动词 + 宾语 + 时间`).

### Issue 3 — `.text.md` header block carries internal/producer language

`2026-w51-es-ko.text.md:1-7`:
- L1: `# The Lucerna · VOL.8 — 14–20 December 2026` (masthead name in the main heading)
- L3: "Edition `2026-w51-es-ko` — Spanish text with Korean explanations. Exported from the production source manuscript (build-dir sources), in reading order: headlines, article paragraphs, boxes, exercises, answers."
- L5: "Target: Spanish. Reader language: Korean (ko). Levels A2–B2. 150 exercises."
- L7: "Source manuscript export: headings, paragraphs and exercises in original order, exported from the build source files (content12.py, content34.py, content56.py, content7.py, content8.py). Answers appended from the exercise registry."

This file is reader-facing: `tools/insert.py` copies the `.text.md` verbatim into
`issues/` (lines 309, 398, 431, `shutil.copy`, no stripping) and the repo AGENTS.md
says the site renders this file as the edition page's body. Shipped precedent
files (`issues/2026-w43/2026-w43-es-ko/2026-w43-es-ko.text.md`,
`issues/2026-w46/2026-w46-es-ko/2026-w46-es-ko.text.md`) start `# <slug>` then
`## Portada` with no such prose; core-es `text.md` likewise has none. The same
header block exists in sibling fan-outs (es-it, es-de — same exporter), so it is
systemic to the fan-out exporter, but it is present in this edition's pinned
artifact. Standing rules: reader-facing pages must not carry week/language codes,
internal column names, or producer language (production procedure, proofread,
layout audit); the `reader_facing_content_sweep` skill says strip week codes,
language codes, edition/level/page counts, internal column names, repository
links, placeholder labels, and producer language from every reader-visible
surface, keep the masthead name out of the title/main heading, and block delivery
on failure.

No fix was made by this round (proofreader does not fix). The fix belongs to the
builder/coordinator (strip the header block in the exporter and in this edition's
text; the two grammar notes need correction in text + P8 SVG + re-render).

**Verdict: NOT FINAL — 3 issues.**
