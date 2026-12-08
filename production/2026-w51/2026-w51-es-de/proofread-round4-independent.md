# Independent Proofread — Round 4 — 2026-w51-es-de (build 5)

- Edition: 2026-w51-es-de (Spanish target text, German explanations)
- Build: 5 (Fix 5 copular notes 45 + 135 + PDF slimming; build 4 was FINAL by
  independent round 3 but its publish was HELD until Fix 5 landed)
- Proofreader: independent round 4, 2026-12-08 (SOP §8, from scratch; builder's
  claims not taken on trust)
- SOP: `hidden_files/w51/SOP-2026-w51.md` §8 read in full (as in round 3)
- Scratch (all logs, crops, adapted check scripts):
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-de-r4-dec08`
- Builder scratch (build 5): `hidden_files/w51/scratch-fix-es-de-r3-dec08`;
  core: `production/2026-w51/core-es`
- Prior proofread: `proofread-round3-independent.md` (build 4, FINAL — 0 issues,
  publish HELD); `proofread-round4-self-build5.md` (builder self-check, 0 issues —
  NOT taken on trust, everything re-verified below)

## 1. Claimed SHAs verified against disk — all match exactly

| File | SHA-256 (verified 2026-12-08) | Size |
|---|---|---|
| `La-Lucerna-VOL8-es-de.pdf` (print, slimmed) | `8a55f46bfc69968f51f719ef2602b432554738ecc7c2b41f7d88123d07189159` | 259,186 B |
| `La-Lucerna-VOL8-es-de-web.pdf` (web, slimmed) | `32ff8a58edfec8c031f16e340137fd1125729dfce356056d962b37cf965b763e` | 278,377 B |
| `2026-w51-es-de.text.md` (text) | `e14ab61197d1ad95759885606368a7dac511a3fdab5c51f489de118f89018093` | 53,245 B |
| `ABSTRACT.txt` | `2665923b858ab828cc0b3636330ec77865a4cbdcb1e668e61161cd7ebb3c4cbe` | 378 B |

All four match the builder's claims exactly. All 8 SVG hashes match WEEKLY-KIT.md
§9 exactly (`sha256sum -c`: all 8 OK), and were re-verified unchanged AFTER every
gate run in this round (`svg-hashes-final-r4.txt` identical to
`svg-hashes-r4.txt`). Only the p8 SVG differs from build 4 (`aeaafdab…`); p1–p7
are byte-identical to the build-4 hashes recorded in round 3.

## 2. The build-5 fix — verified in source, in the text export, and on the rendered card

- `content8.py:65`: note 135 now reads "Zeitangabe voran, Verb, dann Subjekt"
  (was "Subjekt + Verb + Objekt"). Correct: "El sábado es la gala de los
  Forqué." is copular — "el sábado" is a fronted time adverbial, "la gala" is
  the subject; there is no direct object. The core (`core-es/content8.py:65`)
  was NOT touched.
- `content34.py:106`: note 45 now reads "Subjekt + Verb + Prädikativ + Zeit"
  (was "Subjekt + Verb + Objekt + Zeit"). Correct: "Granada será Capital
  Europea de la Cultura en 2031." — "será" is copular, "Capital Europea de la
  Cultura" is the predicative complement, "en 2031" the time adverbial.
- The earlier family sweep's claim that es-de note 45 was already correct
  ("Prädikativ") was WRONG: the build-4 text (fix scratch `text-build4.md`,
  line 1175) reads "(Subjekt + Verb + Objekt + Zeit)". The builder's sweep
  found the real error; this round confirms it from the build-4 file itself.
- text.md diff build 4 → build 5 is exactly 2 lines (1175, 1355) — verified by
  direct `diff` against the fix scratch's `text-build4.md`.
- Rendered P8 card, 2× detail crops made by this round:
  - note 45 reads "45. Granada será Capital Europea de la Cultura en 2031. —
    Subjekt + Verb + Prädikativ + Zeit" (wraps after "Subjekt") —
    `crop-r4-p8-note45.png`, legible, no overlap with 44/46.
  - note 135 reads "135. El sábado es la gala de los Forqué. — Zeitangabe
    voran, Verb, dann Subjekt" (wraps after "Verb,") —
    `crop-r4-p8-note135.png`, legible, no overlap with 134/136.
- Full P8 card viewed: no overflow, overlap, or footer intrusion anywhere.
- Exact strings in text.md (verified by line read):
  - line 1175: `45. [B1] Sätze bilden — Granada será Capital Europea de la Cultura en 2031. (Subjekt + Verb + Prädikativ + Zeit)`
  - line 1355: `135. [B1] Sätze bilden — El sábado es la gala de los Forqué. (Zeitangabe voran, Verb, dann Subjekt)`

## 3. Sweep for the same error class — whole edition (my own run)

- `grep "Objekt" *.py 2026-w51-es-de.text.md svg/*.svg`: **0 hits** — no
  "Objekt" remains in any edition source, export, or rendered SVG.
- All seven "Sätze bilden" analyses checked (text.md:1171–1175, 1351–1357):
  - 43. "Las nominaciones se anuncian el martes 15." — "Subjekt + Verb +
    Zeit": correct (passive "se anuncian", time adverbial, no object).
  - 44. "«Dune: Parte tres» llega el viernes 18." — "Subjekt + Verb + Zeit":
    correct (intransitive "llega", time adverbial, no object).
  - 45. fixed (see §2).
  - 133. "El martes se sortea El Gordo." — "Zeit zuerst, Verb an zweiter
    Stelle": correct (time first, verb second, subject last).
  - 134. "El jueves suenan las canciones." — "Zeit zuerst": correct.
  - 135. fixed (see §2).
  - 136. "¿A qué hora empieza el sorteo?" — "Fragewort am Satzanfang": correct.
- Note 14 checked: "14. 7 — La Navideña bis 7. Januar" names no square —
  correct as written, untouched.

## 4. Gates re-run independently — results

| Gate | Tool / method | Result |
|---|---|---|
| run.py (scratch copy) | `tools/run.py` on a scratch copy of the edition | **TOTAL 150**, zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE. By level: A2 48 / B1 74 / B2 28. By page: 10/18/18/18/18/18/12/38. MODELO 99 words. P8-keys flow 2518/2560 (build 4: 2502; +16 = one wrapped line). Scratch SVGs byte-identical to edition SVGs after the run. |
| freeze baseline | `tools/freeze.py` | **8/8 SVGs byte-identical**, core integrity intact. (Note: the KIT's relative `--build ../production/...` path fails from the repo root; run with absolute paths — same result.) |
| freeze diff (my run) | `tools/freeze.py` diff vs core-es | **446 added Latin strings, 14 added CJK chars (all U+3000)** — matches KIT. p1–p7 page data byte-identical to both the round-3 build-4 diff and the builder's build-5 diff; only p8 changed (167→168 added entries, net +1 string). Adjudicated in §5. |
| p8 extract | `tools/p8.py` extract | **150/150** noted. |
| p8 compare vs core | `tools/p8.py` compare | **CLEAN** — missing=[], extra_count=0, keydiff=[137, 138] (see §6). |
| occlusion audit | `tools/occlusion_audit.py` | Selftest OK (all 6 planted classes fired); **0 flags**. |
| boxtitle | `tools/boxtitle_check.py` | **34 titles, 291 body lines, 0 DEFECT, 1 OBSERVE, 1 marginal** (see §7a). |
| spill sweep | `tools/spill_sweep.py` | **30 boxes, 77 candidates, 0 SPILL, 77 OBSERVE** (see §7b). |
| style check | `tools/style_check.py` (slimmed print PDF) | **PASS on the measured criteria** — min fonts p1 11.62, p2 12.75, p3 11.62, p4 12.75, p5 11.62, p6 12.75, p7 11.62, p8 10.12 pt (floor 9.75 pt); paper #fbfaf6 present; VOL.4/5 counts 0; CJK in visible text 0; badges 138 (A2 42 / B1 71 / B2 25), no mismatches; fills outside palette are raster-image colours. (The tool prints no verdict word and exits rc=0; "PASS" is my reading of its measured criteria, identical to round 3's.) |
| print vs web PDF text | `pdftotext` both PDFs, byte compare | **Byte-identical, 50,027 bytes** (build 4: 50,005; +22 = the two notes). |
| checks | my own adaptation `checks_esde_r4.py` (see §8) | **CHECKS PASS, rc=0**. |
| keycheck | my own adaptation `keycheck_esde_r4.py` (scratch copy) | **REG 150; printed answers 150, pages 1–8; KEY DIFFS 0; REG vs CORE keys 147/150, diff=[137, 138, 150]; quotes census 0 defective** (all 8 golden sentences body=1, p7=1). |

## 5. Freeze-diff adjudication (my own analysis of `freeze-diff-r4.json`)

- **Added: 446 Latin strings (tool total), 14 CJK chars, all U+3000.**
  Entry-level count of my JSON is 406 added entries; the tool's 446 is its own
  per-page `latin_added` total, reproduced exactly by my independent run.
  The 15 strings my Spanish-marker heuristic flagged as suspects are all
  German teaching/answer notes quoting the Spanish stem, gloss fragments, or
  furniture ("CADA SEMANA EN ESPAÑOL" masthead strip) — e.g. `134. El jueves
  suenan las canciones. — Zeit zuerst`, `14. 7 — La Navideña bis 7. Januar`,
  `Datum: „el 22 de diciembre“.`. **0 added Latin strings read as Spanish
  sentences.**
- **Removed non-CJK strings — KIT O1 counts REPRODUCE EXACTLY from my JSON:**
  **389 per-page entries / 730 counting multiplicity / 321 union-distinct**
  (method: entries are `{"text", "count"}` dicts; entries = dict count,
  multiplicity = Σ count, union-distinct = distinct texts, all excluding CJK).
  The KIT's corrected 389/730/321 is right; round 3's observation O1 is now
  closed. Every removed string is a tspan-split fragment, number, whitespace,
  or furniture artefact. The 8 longest (>40 chars) are all Spanish stems
  followed by "— " whose German-gloss portion was replaced — the stem itself
  survives in the edition's corresponding German-note string, verified
  one by one (e.g. `45. Granada será Capital Europea de la Cultura en 2031.
  — ` survives in `45. Granada será Capital Europea de la Cultura en 2031.
  — Subjekt`; `135. El sábado es la gala de los Forqué. — ` survives in the
  corrected note). **No Spanish sentence was removed** (corroborated by p8
  compare CLEAN + keycheck 147/150 with only reader-language keydiffs
  [137, 138, 150]).
- **Corrected notes in the added set:** `135. El sábado es la gala de los
  Forqué. — Zeitangabe voran, Verb,` + `dann Subjekt` (two strings, the wrap),
  and `+ Verb + Prädikativ + Zeit` (note 45's second line).

## 6. Keys 137/138 — verified correct (unchanged from round 3)

Both are E-section (TRADUCE) items whose keys are the reader-language source
sentences (Spanish→German, as in W50 es-de):

- **137** — stem "El martes es El Gordo." → key "Dienstag ist der Tag der El-Gordo-Ziehung."
  Correct idiomatic German.
- **138** — stem "El jueves suenan las canciones." → key "Am Donnerstag erklingen die Lieder."
  Correct.
- 139/140 are German→Spanish, unchanged from core. 150 is the writing-item registry key, never printed.
- All 150 answer keys were cross-checked against stems/articles in the full text.md read
  (§11): matching sets 25–28, 34–37, 52–55, 141–144 all resolve to the correct letters;
  comparatives (56–59), pretérito perfecto (60–64), gerunds (75–78), future forms (101–104),
  cloze items (113–120, 145–149), and all MCQ keys match their stems. Answer numbering
  1–150 continuous (verified programmatically). No key error found.

## 7. The two open gate items — adjudicated independently

### (a) Boxtitle P2 +58.0 px — PASS as observation, not a blocking issue

- My own run: `P2 [TITLE] observe over=+58.0px (right) … 'Märkte'`; tool verdict
  **0 DEFECT, 1 OBSERVE, 1 marginal** (marginal: P1 "KURZNACHRICHTEN" +0.7 px, negligible).
- Visually confirmed on the full P2 card: "Märkte" overhangs the beige box's
  right edge by 58 px into empty gutter space — no overlap, no clipping, fully
  legible.
- The core is worse on the same title (+112.0 px, per the tool's `core=112.0`
  field in my run). The edition improved on the core. **Adjudication:
  PASS as an observation.**

### (b) Spill P1 BREVES — FIXED, holds in build 5

- My own run: **0 SPILL**. BREVES box `(1439.5, 1874.0, 422.5, 432.0)`, bottom
  **2306.0**. The line "bajo la lluvia." sits at **y=2300.4** — **5.6 px inside
  the box**, above its bottom edge (measured directly from the SVG text
  elements, not from the spill log, which lists only the +42 px BELOW observe
  for the quiz header). The next text, the quiz header at **y=2348.0**, is
  **42 px clear** of the box bottom.
- Visually confirmed (`crop-r4-p1-breves.png`): "bajo la lluvia." is clearly
  inside the beige box, with the box's bottom edge visible below it. The round-2
  blocking issue is FIXED and holds.

## 8. Check tools actually run (no unsupported "checks.py PASS")

- **No edition-local `checks.py` exists** in `2026-w51-es-de/` (verified by
  `ls`; the file does not exist). `2026-w51-es-en/checks.py` exists in the same
  es target family, as the KIT says.
- I wrote my own adaptation from the es-en script (`checks_esde_r4.py` in
  scratch — badge/footer/page-line strings are the German ones, SVGDIR points
  at this edition) and ran it myself: **CHECKS PASS, rc=0** — 8 quotes ×2 each,
  badge 1, footer "SPANISCHE WOCHENZEITUNG VOL.8" ×8, TO-FILL 19, forbidden
  "2026-w51"/"W51"/"TODO"/"cover" all 0, CJK-in-SVG 0, page lines
  "Seite N von 8" once each for N=1–8 (`checks-r4.log`).
- The KIT's checks claim is therefore supported: the fix scratch holds
  `checks_esde_fix5.py` (same adaptation, same PASS), and my independent
  adaptation passes too.

## 9. P8 last baseline — MEASURED (not flow cursor)

- SVG text y=**2501.56** for "150. ✓ Siehe den Mustertext in Abschnitt H
  (99 Wörter)" (`svg/p8-ejercicios.svg`, verified in the SVG itself).
- PDF span origin **(1111.58, 1876.17)** at 10.125 pt for the note text; "150."
  span at (1079.625, 1876.17) — same baseline, consistent
  (2501.56 × 2025/2700 = 1876.17).
- Footer rule SVG y=2596 / PDF y=1947 (wide thin rect confirmed in the PDF
  drawings); footer text baseline PDF y=1968.0.
- Item 150 sits **94.4 SVG units above the footer rule**. The lowest keys text
  overall is item 74 ("74. capítulo — …") at SVG y=2553.7 / PDF 1915.27 pt,
  still **42.3 SVG units (31.7 pt) above the footer rule**.
- Visually confirmed (`crop-r4-p8-keys-bottom.png`): all keys end clear of the
  footer rule.
- Model text independently counted: **99 words** (programmatic count), matching run.py and the
  "(99 Wörter)" label.

## 10. D2 junction scan — same-baseline Latin–CJK junctions, eaten spaces

- Method: parsed all 1,998 `<text>` elements across the 8 SVGs; 132 same-baseline
  U+3000 lines; 199 leading/trailing-space or whitespace-only elements (the
  bulk are standalone U+3000 separator elements; the rest are trailing-space
  fragments followed by another absolutely-positioned element on the same
  baseline, e.g. P8 word-list fragments "el martes / se sortea / El Gordo " +
  " ").
- Key point: every fragment is absolutely positioned (`x`/`y` per element), so stripping a
  trailing space can only widen a gap by one space width — it cannot collapse two words
  together. No junction depends on a trailing space for separation.
- Adjudicated visually against the full cards: masthead top strip + badge line
  (P1 view), P1 footer, P3 level indicator "A2 → B1" (P3 view), P8 items 60–64
  with "→" / "—" separators (P8 view), P8 item 150 "✓ Siehe den Mustertext…"
  (`crop-r4-p8-keys-bottom.png`).
  **Every checked junction renders with its gap intact; no eaten space anywhere.**
- **D2 result: 0 issues.** No source-text change needed (and none made).

## 11. Text / facts — full read + fresh checks (2026-12-08)

- Read `2026-w51-es-de.text.md` end to end (1,385 lines) + all 8 cards viewed in full
  (`view-p1.png` … `view-p8.png` in scratch). Spanish target text and German explanation
  layer both read as correct throughout; no overflow, overlap, footer intrusion, or truncated
  text on any page.
- **Dates/weekdays:** all verified with `date -d` against the Europe/Madrid calendar:
  Mon 14, Tue 15, Wed 16, Thu 17, Fri 18, Sat 19, Sun 20, Mon 21, Tue 22, Wed 23, Fri 25,
  Thu 31 Dec 2026; Thu 10 Dec; Tue 8 / Wed 9 / Fri 11 Dec; Sun 29 Nov; Fri 27 Nov;
  Sat 21 Nov; Sat 14 Nov; Fri 6 Nov (DANA "domingo 6" — 6 Dec 2026 is a Sunday);
  Wed 6 Jan, Tue 26 / Thu 28 / Sat 30 Jan, Sat 6 Feb 2027;
  Fri 1 Jan, Fri 15 / Wed 20 Jan 2027; Thu 3 Dec; Fri 4 / Mon 7 Dec; Thu 26 Nov;
  Tue 1 Dec; Wed 18 Nov; Tue 3 Nov; Sun 25 Oct; Wed 17 Dec 2025. All match the paper.
- **Arithmetic (recomputed):** 176+174=350; 29 Nov→23 Dec = 24 days; 29 Nov→15 Jan = 47 days,
  →20 Jan = 52 days; escrutinio 4–7 Dec = 4 days; 232 = 139+85+8; model text 99 words. All correct.
- **Facts fresh-checked against 2026-12-08 web sources (new searches this round,
  not the builder's or core's citations):** El Gordo (Tue 22 Dec 9:00 Teatro Real;
  2.870 Mrd. €, +98M; 400.000/125.000/50.000 € per décimo; 20 €; 205 series);
  Goya nominations Tue 15 Dec 11:00, Irene Escolar & Ricardo Gómez, YouTube, 232
  largometrajes (139/85/8), 41st edition, gala Sat 6 Feb 2027 Navarra Arena
  Pamplona, "La bola negra" 10 Feroz nominations, Spanish Oscar candidate;
  Forqué 32nd edition Sat 19 Dec IFEMA, Gorka Otxoa & Rocío Muñoz, "La bola
  negra" 5 nominations, fiction/series nominee lists as printed, César Benítez
  Medalla de Oro; Granada Capital Europea de la Cultura 2031, announced Thu 3 Dec
  by Tanja Mlaker at Museo Arqueológico Nacional, beat Cáceres/Las Palmas/Oviedo,
  shared with Victoria (Gozo), motto "Una llave para Europa", 9-city process;
  Benidorm Fest 18 songs Thu 17 Dec, 896 received, presented 14 Oct, semifinals
  Tue 26 + Thu 28 Jan 2027, final Sat 30 Jan, Palau d'Esports L'Illa; Stranger
  Things vol 2 Fri 25 Dec (3 episodes: "Shock Jock", "Escape from Camazotz",
  "The Bridge"), vol 1 Thu 26 Nov (4 episodes), final chapter Thu 31 Dec, also
  in US cinemas. The remaining article facts (OCU cesta, Randstad, Valencia DANA,
  words of the year) are unchanged from build 4, which round 3 fresh-checked
  the same day with 0 errors; the P6 election figures are the paper's
  scenario-internal figures, internally consistent.
- **Zero factual errors found.**
- **TO-FILL: 19 spots, verbatim and unfilled** — 19 occurrences in text.md and 19
  in the SVGs (P1 1, P3 2, P4 5, P6 11; P2/P5/P7/P8 0). Labels as in the KIT. All are
  legitimate pending items (post-publication results / official sources).
- **Internal labels:** no week codes, TODO, "cover", SOP/proofread/lint language in the SVG
  text layer (checks.py PASS) or in the article body. The text.md lines 1–7 export preamble
  ("Edition `2026-w51-es-de` …") is the standard fan-out preamble — see §12, observation O2
  (adjudicated systemic template, not a defect).
- **ABSTRACT matches the edition:** German abstract (378 B) names El Gordo 22 Dec, Christmas
  markets, Goya/Forqué, Liga/Copa, Benidorm Fest, investiture, 150 exercises A2–B2, answers
  p. 8 — all present in the edition.
- **F1/F2/F3/F4 (earlier build fixes) re-confirmed on the rendered cards:** F1 P7 col-3 ends 1934.89,
  next-week band rect y=2453.89–2549.89, 46 units clear of the footer rule (2596) —
  visually confirmed (P7 view); F2 all 8 P7 quotes carry a single "(Página N)" attribution, no duplicates, no wrapping collisions — visually confirmed
  (P7 view); F3 P1 décimo gloss is 1 line at y=1830.2, clear of the row-B rule (y=1844)
  (spill log ABOVE -43.80px); F4 BREVES fix holds (see §7b).

## 12. Observations (not issues)

- **O1 — CLOSED (KIT counts verified):** round-3 observation O1 asked for the KIT's
  freeze-diff removed-string counts to be corrected to 389/730/321. The KIT now
  carries 389/730/321 and my independent run reproduces them exactly from the
  build-5 freeze-diff JSON (§5). Nothing further to do.
- **O2 (systemic template, adjudicated — NOT a defect, does not block):** the
  .text.md export header (week slug, "production source manuscript", build source
  file names, "## Page P1" headings) is the shared export_text_fanout.py template,
  byte-identical in every sibling and already in all 53 published W51 editions.
  Noted as an observation only, per the coordinator's settled adjudication.
- Marta's letter says "estudio español en Pekín" — kept verbatim from core per W50 precedent
  (target content, not the explanation layer). Same as rounds 2 and 3.
- Forqué series nominee spelled "Ravalear" in the paper; confirmed by multiple
  2026-12-08 sources this round (EGEDA release, rubik-audiovisual, prensario,
  audiovisual451) — the paper matches. Same as rounds 2 and 3.

## 13. Check tools actually run — exact list

| # | Tool / command | Result (log in scratch) |
|---|---|---|
| 1 | `sha256sum` on both PDFs, text.md, ABSTRACT.txt, 8 SVGs | All 4 file SHAs match claims; all 8 SVG hashes match KIT §9; re-verified unchanged after all gates |
| 2 | `run.py` in scratch copy (`edition-copy`) | TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE (`run-r4.log`) |
| 3 | `sha256sum` scratch SVGs vs edition SVGs | Byte-identical (`svg-hashes-after-runpy.txt`) |
| 4 | `tools/freeze.py baseline` (core-es) | 8/8 byte-identical (`freeze-base-r4.log`) |
| 5 | `tools/freeze.py diff` core vs edition | 446 added Latin, 14 added CJK (all U+3000) (`freeze-diff-r4.log`, `freeze-diff-r4.json`); adjudicated (`freeze-adjudicate-r4.log`) |
| 6 | `tools/p8.py extract` | 150/150 noted (`p8-extract-r4.log`) |
| 7 | `tools/p8.py compare` vs core | CLEAN, keydiff=[137, 138] (`p8-compare-r4.log`) |
| 8 | `tools/occlusion_audit.py` | Selftest OK (6/6 classes), 0 flags (`occlusion-r4.log`) |
| 9 | `tools/spill_sweep.py` | 30 boxes, 77 candidates, 0 SPILL, 77 OBSERVE (`spill-r4.log`) |
| 10 | `tools/boxtitle_check.py` | 34 titles, 291 body lines, 0 DEFECT, 1 OBSERVE, 1 marginal (`boxtitle-r4.log`) |
| 11 | `tools/style_check.py` (slimmed print PDF) | PASS on measured criteria, min fonts as §4 (`style-r4.log`) |
| 12 | `pdftotext` print + web, `cmp` | Byte-identical, 50,027 bytes (`print-r4.txt`, `web-r4.txt`) |
| 13 | `checks_esde_r4.py` (my adaptation of es-en checks.py) | CHECKS PASS, rc=0 (`checks-r4.log`) |
| 14 | `keycheck_esde_r4.py` (my adaptation, scratch copy) | REG 150, printed 150, KEY DIFFS 0, REG vs CORE 147/150 diff=[137,138,150], quotes 0 defective (`keycheck-r4.log`) |
| 15 | D2 junction scan (own Python over all 8 SVGs) | 1,998 text elements, 132 U+3000 lines, 199 space elements; all adjudicated visually, 0 eaten spaces (`d2-junctions-r4.log`) |
| 16 | P8 baseline measurement (own Python: SVG text y + PyMuPDF span origins) | SVG y=2501.56; PDF (1111.58, 1876.17) @10.125pt; lowest keys text 42.3 units above footer rule (`p8-baseline-r4.log`) |
| 17 | `date -d` (TZ=Europe/Madrid) for 38 dates | All weekdays match the paper |
| 18 | Word/arithmetic check (own Python) | Model text 99 words; 176+174=350; 24 / 47–52 / 4 days; answer keys 1–150 continuous; TO-FILL 19 + 19 |
| 19 | `diff` build-4 vs build-5 text.md | Exactly 2 lines (1175, 1355) |
| 20 | `grep Objekt` over *.py + text.md + svg/*.svg | 0 hits |
| 21 | Web search fresh-checks (2026-12-08) | El Gordo, Goya, Granada, Benidorm Fest, Stranger Things, Forqué — all confirmed, 0 factual errors |
| 22 | Visual: all 8 cards viewed in full + 5 detail crops | No overflow, overlap, footer intrusion, or truncated text |

No git commands were run. No edition file was modified. No render was needed (shipped
artifacts verified without re-rendering; run.py/keycheck ran on scratch copies only).
All work was done in the scratch directory or in read-only inspection of the edition
directory.

**Verdict: FINAL — 0 issues.**
