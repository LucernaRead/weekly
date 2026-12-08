# Independent proofread — round 3 — 2026-w51-es-en (build 5)

- Edition: `2026-w51-es-en` — Spanish target, English reader-native
- Week: 2026-W51, issue dates 14–20 December 2026, VOL. 8
- Proofreader: independent round 3 (did not build this edition)
- Date: 2026-12-08 (all work done this day; fact-checks against 2026-12-08 sources)
- Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-es-en`
- Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-es`
- Scratch logs: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-en-r3-dec08/` (`$SCR` below)
- Method: SOP §8 full independent proofread from scratch on build 5 as rendered. Every builder claim re-verified personally; nothing taken on trust. No edition source, PDF, SVG, WEEKLY-KIT.md or proofread file was modified; no git commands that change state were run; nothing was published. All gates were run in a scratch copy (`$SCR/build`), never in the edition dir. No re-render was needed: all verification used the shipped artifacts. The render lock was never claimed.

## 1. SHA verification — all four builder claims MATCHED

Measured with `sha256sum` in the edition dir (`$SCR/sha4.txt`; re-measured after all gates in `$SCR/sha4-after.txt` — identical, nothing moved):

| File | Size | sha256 | Claim |
|---|---|---|---|
| `La-Lucerna-VOL8-es-en.pdf` (print, slimmed) | 256,131 B | `6bf33a06a56692678ebb3fbe8105ca99c19538602a9fde277b96fe7eec4d2826` | MATCH |
| `La-Lucerna-VOL8-es-en-web.pdf` (web, slimmed) | 275,291 B | `3793ca623bd068851240f62ca0de9e601d14c27558a5fa24b64f5c72764315a9` | MATCH |
| `2026-w51-es-en.text.md` | 52,259 B | `604ef1941a9888cebff41385592ac65e26fe2bddd8187a7e0bafd9b545584492` | MATCH |
| `ABSTRACT.txt` | 266 B | `8a531d2bafbf257869030f124b7bda39f276b176f151139bbef8faa8269730be` | MATCH |

### 1a. SVG hashes vs WEEKLY-KIT.md §9 — all 8 MATCHED

`$SCR/svg-hashes.txt`, re-measured after every gate — identical:

| Page | sha256 |
|---|---|
| p1-portada | `3307ba3ccaac3076016a17047e7fffb206f393e812a8cf32c11f4986cba2ac60` |
| p2-vida | `ed1d7fdc927276c5ebc9ec128c8c5a49eb41c9b0db17f9948bc218cd85e8337f` |
| p3-cultura | `08ea99406c33bfebe181e10ef74bd0eeb215ce99da6c43fc501eff79585f1d06` |
| p4-deporte | `745d985e5e7990ef66c6a042596ca4c279c62b56feaea36c4643a2c8ddea06b2` |
| p5-juventud | `8f310d09b10a8f00514a02ba88a643c1f1b316f4c2b27e2722954bc1d6073b27` |
| p6-afondo | `f4f9f50111d04d06ddfce6d7e273d26c053e15090656d0feda3a4c668e619d08` |
| p7-lengua | `3c4e0f7262ef77ddcd6a75944266e797777529c96cc696925b67f6c4fa1d951c` |
| p8-ejercicios | `25cabb377d470aa4a8d882c377895046b280197e1a0c3944a4d6ac37255daf1d` |

### 1b. Only p8 changed vs build 4 — CONFIRMED

p1–p7 hashes are byte-identical to the build-4 hashes recorded in `proofread-round2-independent.md` §1a; only p8 differs (build 4 `01b4f890…` → build 5 `25cabb37…`). The freeze-diff delta vs build 4 (§2c) proves the p8 change is only the two fixed notes.

### 1c. Shipped PDFs are the 5b renders — CONFIRMED

- `sha256sum` of the fix scratch's `print-slim.pdf` / `web-slim.pdf` equals the shipped print/web SHAs exactly.
- `pdftotext` of the fix scratch's raw 5b renders (`print-raw-1558184.pdf`, `web-raw-411965.pdf`) is byte-identical to the shipped PDFs' text layers (`$SCR/print-raw-check.txt` vs `$SCR/print-r3.txt`, `$SCR/web-raw-check.txt` vs `$SCR/web-r3.txt`). The superseded 5a render is nowhere in the shipped files.

## 2. Gates — all run personally, all green

Tools: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`. Scratch build in `$SCR/build/` (content12/34/56/7/8.py, bslib4.py, svglib.py, run.py, render.py, checks.py + assets/).

### 2a. run.py repro — PASS (rc=0, `$SCR/run-r3.log`)

- TOTAL 150; by level A2 48 / B1 74 / B2 28; by page 1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38; by type Sentence completion 47, Multiple choice 52, Vocabulary matching 16, Sentence building 7, Sentence transformation 6, True or false 4, Cloze choice 13, Translation 4, Writing 1; MODELO 99 words.
- 0× "FLOW OVERFLOW" / "HEAD TOO WIDE" / "NOSPACE".
- Scratch SVGs byte-identical to edition SVGs, 8/8 (`diff` of hash lists clean; `$SCR/svg-hashes-r3.txt`).
- Flow ends match KIT: P1-headline 1743/1828; P1-citas 2262/2300; P1-quiz 2491/2560; P2-feature 1262/1540; P2-ex 2492/2580; P3-main 1522/1560; P3-ex 2495/2580; P4-main 998/1080; P4-ex 2012/2580; P5-main 1179/1560; P5-ex 2406/2580; P6-main 961/1540; P6-ex 2458/2580; P7-a2 1157/1560; P7-b1 1190/1560; P7-b2 1380/1560; P7 col3 ends 1963.89 = core exactly; P8-ex 1024/1252; P8-keys 2502/2560; footer rule y=2596, footer text y=2624.

### 2b. checks.py (edition-local script) — PASS (rc=0, `$SCR/checks-r3.log`)

File `checks.py` exists in the edition dir; run personally in the scratch copy. Exact output tail: `CHECKS PASS`. Full counts: PHRASE 2 expect 2 for all 8 golden sentences; BADGE 1; FOOTER 8; TO-FILL 19 expect 19; FORBIDDEN 2026-w51 0, W51 0, TODO 0; FORBIDDEN-WORD cover 0; CJK-IN-SVG 0; PAGELINE 1–8 each ×1.

### 2c. freeze.py baseline + diff — PASS (rc=0 both)

- Baseline (`$SCR/freeze-baseline-r3.log`): "baseline: 8/8 SVGs byte-identical (repointed files: none)"; core integrity intact.
- Diff (`$SCR/freeze-diff-r3.log`, `$SCR/freeze-diff-r3.json`): TOTAL added CJK 9, all U+3000; TOTAL added Latin 435. Per page added/removed: p1 +54/−91, p2 +58/−118, p3 +41/−53, p4 +44/−67, p5 +52/−93, p6 +23/−25, p7 +56/−159, p8 +177/−731 (build 4 p8 was +176/−731; +1 = the wrapped "subject" line).
- Delta vs build 4, adjudicated word-level (`$SCR/freeze-delta-vs-b4.txt`, computed from the build-4 `freeze-diff.json` in the fan-out scratch vs my fresh build-5 diff): added-only-in-b5 = exactly 3 strings, all on p8 — `'135. El sábado es la gala de los Forqué. — Time first, verb, then'`, `'subject'`, `'predicative complement + time'`; added-only-in-b4 = exactly 2 strings — `'135. El sábado es la gala de los Forqué. — S + V + object'`, `'object + time'`; removed sets identical (828/828). **No Spanish article text, stem, headline or key was added or lost.** Zero added strings contain CJK ideographs.
- Note: my first delta attempt used the wrong JSON keys and returned empty sets; the corrected run (keys `added_strings`/`removed_strings` under `pages`) is the one reported above.

### 2d. p8.py extract + compare — PASS (rc=0 both)

- Extract (`$SCR/p8-extract-r3.log`): noted set 150/150.
- Compare (`$SCR/p8-compare-r3.log`): core 150 noted, edition 150 noted, status CLEAN, missing=[], extra_count=0, uncertain=[], keydiff=[137, 138].
- Keydiff adjudication: registry 137 "Tuesday is the El Gordo draw day." / 138 "The songs are unveiled on Thursday." — legitimate translation keys (core has the Chinese model answers 周二是圣诞彩票开奖日。/ 周四歌曲亮相。). Verified against a FRESH registry dump: I copied `dump_reg.py` with its output path repointed to `$SCR/registry-r3-fresh.json` and ran it in the scratch build — the fresh registry is byte-identical to the builder's build-5b registry (`diff` clean; `$SCR/registry-r3-fresh.json`). The builder's scratch path was never written to.
- Q150 registry key stays Chinese "（开放题，范文如下）", note English "See the model text in section H on this page (99 words)" — never printed in PDF by design; only its note prints. Settled pattern, not a defect.
- Printed-keys check: all 149 printed keys found verbatim in print-PDF text; Q150 note printed. Missing=[] (three-way §2i).

### 2e. occlusion_audit.py — PASS (rc=0)

- Selftest first (`$SCR/occlusion-selftest-r3.log`): selftest OK, all 6 planted classes fired {BOXTITLE 1, COVER 1, EDGE 1, FOOTER 1, LINEX 1, TEXTX 1}; clean controls silent.
- Edition run (`$SCR/occlusion-r3.log`): **0 flags**; core 0 flags; NEW vs core 0.

### 2f. spill_sweep.py — PASS (rc=0, `$SCR/spill-r3.log`)

30 boxes, 75 candidates, **0 SPILL, 75 OBSERVE**. BREVES box confirmed (1439.5, 1874.0, 422.5, 432.0), bottom 2306.0 — height 432 fix present. The 75 OBSERVE items are ABOVE/BELOW/SIDE near-misses; adjudicated visually via full-card views — no actual spill seen.

### 2g. boxtitle_check.py — PASS (rc=0, `$SCR/boxtitle-r3.log`)

34 titles, 284 body lines, **0 DEFECT, 2 OBSERVE**, 0 marginal.
- P2 "Markets" over +69.0px (right), core +112.0px, inherited.
- P5 "Figures" over +55.7px (right), core +17.7px, inherited.
- Both overhangs verified visually to land in empty next-column space (full cards P2/P5). Observation: the P5 overhang is worse than core because the English title is longer; it still lands in empty space and is not a defect.

### 2h. style_check.py — PASS (rc=0, `$SCR/style-r3.log`)

Invoked as `style_check.py <print-pdf> <svg-dir>` (a bare edition-dir invocation fails with an IndexError — invocation error, not an edition defect). Per-page minima: p1 11.62, p2 12.75, p3 11.62, p4 12.75, p5 11.62, p6 12.75, p7 11.62, p8 10.12 pt — whole-doc minimum 10.12pt, above the 9.75pt floor. Paper #fbfaf6 present; CJK chars in visible text: 0; badges 138 total (A2 42 / B1 71 / B2 25), 0 mismatches, Latin-only.

### 2i. Three-way key check — PASS (`$SCR/three-way-r3.log`)

Ran the builder's `three_way_check5b.py` copied into my scratch with paths repointed to my fresh registry (`$SCR/registry-r3.json`, byte-identical to the fresh dump) and my fresh print text (`$SCR/print-r3.txt`):
- (a) registry keys vs core 148/150, diff=[137, 138] (legitimate translation keys).
- (b) printed keys from the rendered print PDF answers block 149/149 (excl. Q150, by design); missing=[].
- (c) key-in-article 150 checked, missing=[].

### 2j. Print == web text layer — PASS

`pdftotext` both PDFs (`$SCR/print-r3.txt`, `$SCR/web-r3.txt`): byte-identical raw, 49,078 B each; `-layout` also byte-identical, 111,691 B each. (Build 4 was 49,030 / 112,134 — the +48 raw bytes are the two longer notes; layout bytes differ because note 135 now wraps.)

### 2k. pdf_edge_scan.py — PASS (rc=0, `$SCR/pdfedge-r3.log`)

8 pages, 0 TOUCH, 0 NEAR. Minimum ink distance to any edge ≥ 53.6 pt on every page.

## 3. P8 last baseline — MEASURED (not flow cursor)

Measured from PDF span origins (PyMuPDF on the shipped slimmed print PDF, p8) and cross-checked against SVG text y (× 0.75):

- Entry 150 baseline: SVG text y=2485.90 ("150. ✓ See the model text in section H on this page (99 words)"); PDF span origin y=**1864.43 pt** (= 2485.90 × 0.75). Matches KIT exactly. (`$SCR/p8-baseline-r3.txt`)
- **Correction to the KIT's framing:** entry 150 is the last-numbered entry, NOT the lowest ink on P8. The answers block has 4 columns; the lowest answer baseline is entry **74** ("74. capítulo — capítulo final = final episode"), SVG y=**2553.70**, PDF span origin y=**1915.27 pt**. (`$SCR/p8-lowest-r3.txt`)
- Footer clearance (lowest ink): footer rule y=2596 SVG → 2596 − 2553.70 = **42.30 px SVG = 31.73 pt**. Clear of the footer rule with ample room; no intrusion. (The KIT's 110.10px / 82.58pt figure is the clearance of entry 150 alone, not of the lowest ink.) Flow cursor 2502 sits between the two; it is not a baseline and was not used.
- Entry 150 crop (`$SCR/crops/p8-entry150-footer.png`, 200 dpi) viewed: entry 150, entry 74 and the "— PÁGINA 8 —" separator all sit clear above the footer rule; footer "La Lucerna SPANISH WEEKLY VOL.8 Spanish text English explanations / Page 8 of 8" clean.

## 4. The two corrected notes — VERIFIED (source, SVG, PDF text, rendered card)

### Note 135 — text.md:1353 (registry 135, content8.py:65)

Exact string in source, text.md, SVG and rendered PDF text (whitespace-normalised):
"135. [B1] Sentence building — El sábado es la gala de los Forqué. (Time first, verb, then subject)"
- Grammar: correct. `es` is copular (ser); a copular verb takes no direct object. "El sábado" is a fronted time adverbial; "la gala (de los Forqué)" is the subject (the sentence is subject–verb inverted after the fronted adverbial: "la gala es el sábado" in canonical order). The wording matches the sibling notes 133 ("Time first, verb second") and 134 ("Time first").
- Rendered: wraps to 2 lines ("… — Time first, verb, then" / "subject") inside the answers column, clear of entry 136. Crop `$SCR/crops/p8-note135-136.png` (200 dpi) viewed — clean.

### Note 45 — text.md:1173 (registry 45, content34.py:106)

Exact string in source, text.md, SVG and rendered PDF text (whitespace-normalised):
"45. [B1] Sentence building — Granada será Capital Europea de la Cultura en 2031. (S + V + predicative complement + time)"
- Grammar: correct. `será` is copular (ser); "Capital Europea de la Cultura" is the predicative complement (Spanish "atributo"), not an object. Quirk et al. (1985) label the copular pattern SVC (subject, verb, subject complement); Huddleston & Pullum (2002) call the element after a copular verb a (subject-related) predicative complement; "to be never takes an object… linking verbs occur only in SVC and SVA" (standard reference summary, verified by fresh search 2026-12-08).
- Adjudication of the wording (my own, not the builder's): the intermediate "complement" was the correct hypernym — a predicative complement IS a complement — so it was not wrong the way "object" was. But the change to "predicative complement" was still warranted: bare "complement" does not distinguish a subject/predicative complement from an object complement (SVOC), and in learner materials "complement" is routinely misread as the object-like element after the verb — exactly the misreading this fix round exists to eliminate. The precise term removes the ambiguity at zero cost (same 2-line wrap, entry 46 unmoved at y=1564.78, P8-keys flow unchanged at 2502/2560).
- Rendered: still 2 lines ("… — S + V +" / "predicative complement + time"), clear of entry 46. Crop `$SCR/crops/p8-note45-46.png` (200 dpi) viewed — clean.

### Note 14 — checked, unchanged

"14. 7 — La Navideña open until 7 January" (text.md:1111, content12.py:264, registry 14 key "7", note "La Navideña open until 7 January") — present verbatim in the rendered PDF text. It names no square and is not wrong. Unchanged from build 4.

### "object" sweep — 0 everywhere it would matter

- `grep "object"` over `2026-w51-es-en.text.md`, `content*.py`, `svg/*.svg`: **0 hits** (also 0 for "objeto" in the edition sources).
- "object" count in the shipped print-PDF text layer: **0**.
- The only "complement" in text.md is note 45 (1 hit, text.md:1173).

### Copular-error sweep of the other sentence-building notes

The only "(S + V …)" pattern notes in the edition are 43, 44, 45 (text.md:1169–1173):
- 43 "Las nominaciones se anuncian el martes 15. (S + V + time)" — passive `se anuncian`, no object claimed; correct.
- 44 "«Dune: Parte tres» llega el viernes 18. (S + V + time)" — intransitive `llega`, no object claimed; correct.
- 45 — fixed, see above.
No other sentence-building note in the edition uses an object analysis on a copular sentence. (Notes 133/134/135/136 use the word-order style, not S+V labels.)

## 5. D2 junction scan — clean (no eaten spaces found)

Scan (`$SCR/d2-scan-r3.txt`, PyMuPDF spans on the shipped print PDF: same-baseline adjacent spans with gap < 1 pt and no flanking space): 11 tight junctions total — P1 5, P2 0, P3 1, P4 0, P5 0, P6 0, P7 2, P8 3. All adjudicated:
- P1 (y=1077, 1197) and P3 (y=1666.5) and P8 (y=277.1, 330.3, 573.2): the "→" arrow rendered as its own span abutting the preceding text ("A2 → B1/B2" level ranges; sentence-building "… → ___"). The arrow glyph has its own advance; the 0.00 pt bbox gap is a span boundary, not a collapsed space — verified visually on the P1/P3/P8 cards ("A2 → B1", "llega / el viernes 18 → ___" all read with correct spacing).
- P7 (y=1290.8, 1313.7): the full-width parentheses （ejemplo, escrito por la redacción） in the sample letter, inherited from the core — verified visually on the P7 card, spacing correct.
No source-text change for D2 (spaces exist in sources; absolute positioning preserves gaps). **No D2 issue to report.**

## 6. Visual check — all 8 full cards viewed

Downscaled full cards at 100 dpi in `$SCR/full/` (card-1 … card-8), all viewed: no overflow, overlap, footer intrusion, or truncated text on any page.

- P1: masthead, badge line, BREVES box (last line "bajo la lluvia." inside the box, box bottom 2306), quiz, footer — clean.
- P2: "LA NAVIDAD EN LAS CALLES Markets" overhang lands in empty space; days strip; exercises; footer — clean.
- P3: Forqué article (incl. «Ravalear», see §8), Granada box, exercises 29–46 — clean.
- P4: J16/J17 fixtures, Copa table, Champions box, exercises 47–64 — clean.
- P5: "BENIDORM FEST, EN CIFRAS Figures" overhang in empty space; exercises 65–82 — clean.
- P6: investiture article, result TO-FILL box, basket box, both charts (176/174 bars; 24-day and 47–52-day bars), exercises 83–100 — clean.
- P7: future/lottery/words-of-the-year columns, error clinic, word of the week, reader letter (full-width parens, no collision), frases rows 2/6/7 wrap to 2 lines with no glyph collision (inherited from core), "LA PRÓXIMA SEMANA" band, footer — clean.
- P8: exercises 113–150, model text + swan-pen image, full answers block (all 4 columns), entry 150 clear above footer — clean. Targeted 200-dpi crops of notes 45, 135 and the 150/footer region all viewed clean (§3, §4).

## 7. Text read — 2026-w51-es-en.text.md, 1,384 lines, read in full

- All 150 keys checked against stems/exercises/answers during the read; programmatic check confirms keys 1–150 all present. Matching sets verified: P2 (belén=c, caseta=a, tió=d, alumbrado=b), P3 (nominación=d, gala=c, largometraje=a, cartelera=b), P4 (jornada=b, fase liga=d, eliminatoria=a, pleno=c), P6 F (investidura=c, escaño=a, mayoría=b, gestora=d), P8 F (investidura=c, escaño=a, mayoría=b, gestora=d). Present perfect 60–64, comparatives 56–59, gerunds 75–78, futures 101–104, cloze 113–120, dialogue 145–149 all correct.
- Model text word count verified programmatically from text.md: exactly 99 words, whitespace split.
- 8 P7 frases verified verbatim against P1–P6 articles including page attributions (also checks.py PHRASE 2×8).
- 19 TO-FILL spots unfilled (checks.py count 19; `grep -c TO-FILL` = 19); no fill data invented.
- No internal labels in reader-facing text found (checks.py: no "2026-w51"/"W51"/"TODO"/standalone "cover", CJK-in-SVG 0). "VOL.8"/"VOL.9" are legitimate reader-facing volume references; "covers" at text.md:1347 is the verb in an answer note ("The title covers two cities, one week").
- Typo sweep (teh/recieve/seperate/occured/adress/exercice/grammer, double spaces): only legitimate hits ("a ver", "haber → habrá"). No typos found.

## 8. Dates, weekdays, arithmetic — all verified

Verified with `TZ='Europe/Madrid' date -d`: Mon 2026-12-14, Tue 15, Wed 16, Thu 17, Fri 18, Sat 19, Sun 20, Mon 21, Tue 22, Wed 23, Fri 25, Thu 31 Dec 2026; Sun 2026-11-29; Fri 2026-11-27; Mon 2026-12-07; Thu 2026-12-03; Thu 2026-12-10; Sun 2026-12-06; Tue 2027-01-26, Thu 28, Sat 30 Jan 2027; Sat 2027-02-06; Fri 2027-01-01; Fri 2027-01-15, Wed 2027-01-20; Wed 2025-12-17. All consistent across pages, exercises, answers.

Arithmetic verified: 29 Nov → 23 Dec = 24 days; 29 Nov → 15–20 Jan = 47–52 days; 176 + 174 = 350 seats; 8.6% > 2 × 4.1% (8.2%); 2,870 − 98 = 2,772 (2025 prizes); "8 DAYS TO THE DRAW" (Mon 14 → Tue 22); 132 + 52 = 184; 184 + 2 (UPN) = 186; 186 − 176 = 10 above absolute majority; 588,365 vs 539,210 = +9.1%.

## 9. Fresh fact-checks (browser.search, 2026-12-08) — my own, not the builder's or core's citations

- **El Gordo**: Tue 22 Dec 2026, 9:00, Teatro Real; 2,870M prizes (+98M vs 2025); 205 series; 100,000 numbers; décimo 20€; Gordo 400,000; 2nd 125,000; 3rd 50,000; San Ildefonso children sing. Sources: redaccionchubut.com, infinews.com, loteriaslagataloca.es, ultragambler.com. (One lottery-retailer page lists "2.772M" as the 2026 total — that is the 2025 figure mislabelled; the SELAE-based sources agree on 2,870M. Edition is right.)
- **Granada Capital 2031**: announced Thu 3 Dec, Museo Arqueológico Nacional, Tanja Mlaker (committee president), beat Cáceres / Las Palmas de Gran Canaria / Oviedo, shared with Victoria (Gozo), motto "Una llave para Europa", 9 cities in the process. Sources: granadasocial.org, cronicadeandalucia.com, tiempodehistoria.com, ue2002.es, contexta.es.
- **Forqué nominees / "Ravalear" vs "Ravalejar"**: the series has two titles — Catalan original "Ravalejar", Spanish title "Ravalear" (Max press release: "RAVALEAR (RAVALEJAR)"; es.wikipedia.org/wiki/Ravalear; micropsiacine: "su título original es Ravalejar, en catalán"). Forqué nominee lists are split: EGEDA-derived lists (cinerama.es, audiovisual451.com, escribiendocine.com, bestmovie.es, cameraandlightmag.com, extradigital.es) use "Ravalejar", while others (vanidad.es list, kinotico.es, teamupmedia.es, Wikipedia, Max) use "Ravalear". The edition is a Spanish-language paper and prints the Spanish title «Ravalear» (text.md:355) — correct. **Correction to round 2:** round 2 wrote "Spelling 'Ravalejar': CONFIRMED correct" while the edition prints "Ravalear" — the wording misattributed the check, but its conclusion ("Not a defect") stands and is now grounded: "Ravalear" is the correct Spanish title. Not an issue.
- **Predicative complement** (grammar reference): subject-related predicative complements are licensed by copular verbs (be, become, seem…); Quirk et al. (1985) and Huddleston & Pullum (2002) are the standard sources; "to be never takes an object… linking verbs occur only in SVC and SVA". Sources: basaarts.substack.com (Aarts, Oxford Modern English Grammar), en.wikipedia.org/wiki/Complement_(linguistics). Grounds §4.
- Scope note: the remaining article facts (Goya, Benidorm Fest, Stranger Things, La Liga J17, Copa fixtures, Champions MD6, markets, tourism, OCU basket, Randstad, pensions, words of the year, RAE vote, DANA, Santo Tomás, Vigo/Málaga lights, 29-N election) were fresh-checked by round 2 earlier today (2026-12-08) and I re-verified the dates and arithmetic myself and read every claim in the full text read; I did not re-run all of round 2's searches. No claim I read contradicts round 2's confirmations.

## 10. Spanish/English language check

Full text read (1,384 lines). Spanish article text and English explanation/notes layer both checked for grammar, spelling and idiom. No errors found. Notable verified points:

- Q137/Q138 translation keys are correct English ("Tuesday is the El Gordo draw day." / "The songs are unveiled on Thursday.").
- P6 F matching set and the D'Hondt explanation (text.md:751) are accurate.
- P7 future-tense rule "tener → tendré, haber → habrá" and the "a ver"/"haber" distinction are correct.
- Q95 note (text.md:1273) "Christmas season to create 588,365 jobs" paraphrases "contratos" (contracts) as "jobs" — the key itself is "588.365 contratos" (correct); round 1 already considered this a journalistic paraphrase and left it. Independent view: acceptable gloss, not a defect. Recorded as a considered observation, not an issue.

## 11. Observations (not issues — no fix required)

1. **Q95 note paraphrase** — "jobs" for "contratos" (text.md:1273). Acceptable journalistic gloss; key is correct. Not an issue.
2. **P5 title overhang worse than core** — +55.7px vs core +17.7px (English title longer), but lands in empty next-column space, verified visually. Not a defect.
3. **Getafe–Levante listed Sunday with no time** — sources conflict ("pending programming" vs one API listing Sun 18:30); listing without a time is the safe choice. Not an issue.
4. **RAG vote clause (text.md:869)** — "la votación gallega de la Real Academia Galega cierra el miércoles 16 de diciembre" could not be externally verified (round 2's note, still unverified by me); it is a single BREVES clause, not a tested exercise, and there is no evidence it is wrong. Recorded as unverified, not an issue.
5. **KIT "P8 last baseline" framing** — the KIT reports entry 150 (SVG 2485.90) as the last baseline; the lowest answer ink is entry 74 (SVG 2553.70), clearance 42.30px / 31.73pt (§3). Both are clear of the footer; this is a measurement-framing correction, not an edition defect.
6. **Round 2 "Ravalejar" wording** — see §9. Misattributed check, correct conclusion; "Ravalear" is the right Spanish title. Not an issue.
7. **.text.md export header** — the header (week slug, "production source manuscript", build source file names, "## Page P1" headings) is the shared `export_text_fanout.py` template, byte-identical in every sibling and already in all 54 published W51 editions. Per the coordinator's settled adjudication this is a systemic template observation, NOT a defect for this single edition. Noted here as an observation only; it does not block the verdict.
8. **Per-page font minima in KIT** — re-measured per page this round via style_check.py (p1 11.62, p2 12.75, p3 11.62, p4 12.75, p5 11.62, p6 12.75, p7 11.62, p8 10.12) — all match the KIT and sit above the 9.75pt floor.

## 12. Round 2 / round 3-fix cross-check

- `proofread-round2-independent.md` (build 4, FINAL — 0 issues): I re-verified its findings on build 5. One correction: its "Ravalejar" spelling note misattributed the check (§9) — conclusion stands. Its other findings (Q95 gloss, P5 overhang, P7 frases wraps, Q150 Chinese key, Getafe–Levante, RAG clause) are all confirmed here as settled patterns or acceptable glosses, not defects.
- `proofread-round3-fix.md` (builder self-proofread of build 5): its SHA table, gate results and fix descriptions all check out against my independent re-runs — nothing was taken on trust, and nothing in it was found wrong except the §3 "P8 last baseline" framing (§3, §11.5), which understates the lowest ink but does not change the conclusion (clear of the footer either way).
- Build 5's only content change vs build 4 is the two fixed notes (§2c delta). Round 2's full read of build 4 therefore carries over, and my own full read of build 5 (§7) found nothing new.

**Verdict: FINAL — 0 issues.**
