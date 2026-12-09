# Independent proofread — 2026-w51-de-ja, round 1 (R1)

- Edition: `2026-w51-de-ja` (German target, Japanese reader; fan-out of core-de)
- Date: 2026-12-09. Independent round, done from scratch; the builder's
  self-proofread (`proofread-round1-self.md`) was read only after the SHAs
  were verified, and none of its conclusions were taken on trust.
- Scratch (all logs/scripts/crops):
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-de-ja-r1-dec08/`
- Method: full text.md read (lines 1–1501) + all 8 cards viewed at half
  scale + 2–3× crops (P2 RECHNEN rule, P8 keys tail, P1 gloss boundary,
  P8 keys 85/140 overlap sites, K1 gloss, K2 etvous) + full rebuild in a
  scratch copy under the render lock + every gate re-run with the shared
  tools on the shipped files + own kinsoku sweep, span-overlap scan and
  eaten-space checks (own scripts).

## 1. SHAs — all match exactly

| File | SHA-256 | Bytes |
|---|---|---|
| `Die-Lucerna-VOL8-de-ja.pdf` (print) | `18c1a515772ad627342e8221d4669b5d7be619aa239cc3ce88fe3b2afe6d83fa` | 9,343,023 |
| `Die-Lucerna-VOL8-de-ja.web.pdf` (web, slimmed) | `9235da27242311a433645d5b2cb57108aa1f456843e47aa76c7e92083dd13909` | 665,888 |
| `2026-w51-de-ja.text.md` | `1315ec1dae695b7e1fd9809771f100d07e43552eae96e5450eadbffb44cc93a1` | 49,802 |
| `ABSTRACT.txt` (Japanese) | `5eadf284a41b0c3adc29d8d4bd846207dd479733c3f0088d38fa4c59a107c0b9` | 374 |

Core-de re-verified before and after (unchanged): print
`cc4747e5988dfa8b6ecc26e4349ecdf1dba219245d0360e4e3276b90b2839b5d`
(7,428,649 B); web
`1a85075675f315d10bbee968f27be59456519e09f94b08020b844c8856b88bd0`
(1,193,560 B); ABSTRACT
`3becb811480a21d25c63363243f0f7c7afdd5735b3fdd75f4a124548549a7306`
(269 B, German). Core has no `.text.md`.

## 2. Full rebuild reproduction (scratch copy, render lock held)

- Copied the edition sources to the scratch dir and ran `run.py` +
  `render.py` + `verify.py` there (never in the edition dir). Lock
  claimed by O_EXCL `owner.txt` create into the pre-existing ownerless
  `tools/render.lock.d/`; released by deleting ONLY `owner.txt`
  (directory left in place).
- `run.py`: rc=0, TOTAL 150, 0 FLOW OVERFLOW / TOO WIDE; P8-keys ends
  2312 (core 2327); P4-main 1062; P2-ex 2270.
- Rebuilt SVGs byte-identical to shipped (all 8 SHA-256 match).
- Rebuilt print PDF byte-identical to shipped: SHA-256
  `18c1a515…` (9,343,023 B); `pdftotext` default and layout outputs
  byte-identical to the shipped print PDF.
- `verify.py` in the copy: rc=0 — TOTAL 150, numbering continuous 1..N,
  SVGs byte-identical after verify run, §1.1 style audit True,
  old-style hexes [], P7 verbatim 2× each OK, forbidden terms all empty
  (incl. VOL.7/6/5, Nikolaus, TO-FILL, TODO, HINWEIS,
  ERKLÄRUNGEN AUF DEUTSCH, Antworten auf Seite 8), CJK on all 8 pages,
  footer True + pageline True on all 8, MUSTER 100 words (whitespace
  and strict counts), P8 min SVG font 13.0 → 9.75pt, P5 bars
  706.8/489.6/582, P6 bars 288.2/864.6, chart math
  (2×25=50, 2×33=66, 2×17=34, 2×22=44, 393−131=262, 131×3=393,
  58.9→40.8=−30.7%) and date checks all True, registry freeze
  page/level/key OK 150/150, notes translated 80.

## 3. Gates re-run from scratch (shipped files, shared tools)

| Gate | My result |
|---|---|
| `freeze.py baseline` (core rebuild) | rc=0, 8/8 SVGs byte-identical; core integrity confirmed |
| `freeze.py diff` (core vs edition SVG) | rc=0; added CJK 2289, added Latin 199 — adjudicated below |
| `p8.py compare` (total 150) | CLEAN, 150/150 noted both, missing=[] extra=0 uncertain=[] keydiff=[] |
| `occlusion_audit.py` (real run, selftest first) | selftest OK (all 6 planted classes fired, clean controls silent); 0 flags; core 0 flags; NEW vs core 0 |
| `boxtitle_check.py` | 31 titles, 338 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal |
| `spill_sweep.py` | 32 boxes, 87 candidates, 1 SPILL, 86 OBSERVE |
| `pdf_edge_scan.py` | 8 pages, 0 TOUCH, 0 NEAR |
| `pdftotext` print vs web | byte-identical: 47,723 B default; 103,597 B layout; 8 pages, 1462.5×2025 pts |
| `style_check.py` | rc=0; P8 min font 9.75pt (P1–P7 11.62–12.75pt); paper #fbfaf6 present; badges 141 (A2 66 / B1 62 / B2 13), no mismatches; CJK in visible text |
| Web slim | 5 DCTDecode images in web PDF (raw count), 0 in print; web 665,888 B |
| Fullwidth U+FF00–U+FFEF | 0 in text.md + all 8 SVGs (U+FF1A 0) |
| U+3000 | 153 total (text.md 65 + SVGs); all furniture separators — every text.md occurrence checked in context (band labels, exercise section letters, masthead/tagline/byline separators); none inside article sentences |
| All-caps Latin heading runs | 99 in SVGs, 88 present in text.md; 11 absent are P8 key-wrap fragments (`21. B (5` etc.) and `— SEITE n —` separators (text.md uses `## Page Pn` / `## Answers` instead) — no real heading missing |
| `Marquês` | 0 anywhere (text.md, SVGs, both PDFs) |
| Q150 | Printed P8 key `150. offene Aufgabe (自由に評価)` (key line y=2273.8, note wraps as `(` + `自由に評価` + `)` at y=2289.7); text.md Answers line 150 agrees; no `✓` in P8 SVG (0 occurrences) — de-family print path correct |
| P8 true last keys baseline | 2551.96 SVG units (1913.97pt), row `) · 130. B (18. Dezember) · 131. B`; footer rule 2596 — 44 SVG units clear; verified on the 2× tail crop, no truncation |
| Own 150-key token-aware check | 150/150 (via `p8.py compare` keydiff=[] + registry freeze 150/150 + printed-key read) |

Freeze-diff adjudication (my own, from `freeze-diff-r1.json`): removed
278 strings, none longer than 60 chars, all German furniture /
explanation-layer fragments or translated notes — no article sentence,
key, or kept note removed. Added 597 strings; the only ones over 60
chars are the P7 Japanese intro sentence (explanation layer) and P8
answer-key reflow fragments (German keys + Japanese notes). No new
German article text added. P8 churn is the expected keys-flow reflow
from note-length changes. (The builder's 899-line adjudication was not
relied on; this is my own decomposition.)

## 4. Builder's fixes — each verified from scratch

- **F2 (blocking)** — `content12.py:227` carries
  `dy = max(sy3 + sh + 26, 1545)`. Verified on the 2× crop
  (`crop-r1-p2-rechnen-rule.png`): the RECHNEN rule sits clearly below
  `Jahr.` with clean white space; P2-ex ends 2270/2560, fits.
- **D2** — `svglib.py` diff vs core-de is exactly the trailing-space
  advance block (16 lines, `trail = len(t) - len(t.rstrip(" "))` …);
  edition `svglib.py` is byte-identical to de-it's. Eaten-space verified
  at char level (see §6): 0 visual eaten spaces.
- **F1 (not applicable)** — P4 gloss wraps to 6 lines, box ends cleanly
  above the results table on the P4 card; P4-main ends 1062 = core.
- **K1** — P2 gloss wraps `メー` / `トルあたり` (SVG dump + 3× crop
  `crop-r1-k1-gloss.png`): second line starts with ト, not ー. Fixed.
- **K2** — P5 etvous wraps `…あなたが一番聴い` /
  `たアーティストは誰ですか? …` (SVG dump + 3× crop
  `crop-r1-k2-etvous.png`): second line starts with た, not ー. Fixed.
  The rewording `2026年、あなたが一番聴いたアーティストは誰ですか?`
  is present in the P5 SVG.
- **S1** — P8 key note #4 prints `4. 42 (42票)` (Latin run
  `2027 (1. Januar 2027) · 4. 42 (42` + CJK run `票`, same baseline
  y=2156). My scan of all 150 printed notes finds 0 remaining
  count+German-unit notes (`Stimmen`/`Punkte`/`Tage`/`Folgen` etc.);
  remaining German in notes is only bare data (dates, scores, prices
  such as `4,60 Euro`, `131 Euro`), fixtures, verb forms and compound
  splits, per the KIT §5 note rule. Notes translated: 80 (verify.py).

## 5. Kinsoku sweep — own script, corrected set

- `kinsoku-r1.py` (own script; groups `<text>` by rounded baseline y,
  splits columns on x gaps; CANNOT_START incl. ー U+30FC, small kana,
  》 U+300B / 〉 U+3009, closing punctuation 。、 etc.; CANNOT_END incl.
  （ 「 『 【 《 〈): **1485 visual lines, 0 violations.**
- Line count differs from the builder's 1529 by grouping method (my
  column-gap split merges a few multi-run lines differently); the
  violation count agrees (0). A per-element cross-check lists 68 runs
  starting/ending with a set character — all are mid-line run fragments
  (e.g. P8 keys-flow runs split at Latin↔CJK boundaries), not visual
  line starts/ends; the line-grouped sweep is the correct measure and
  it is 0. K1/K2 fix sites confirmed visually (§4).

## 6. Span-overlap + eaten-space — own scans

- **Span overlap** (own scan, PyMuPDF span bboxes, same rounded
  baseline, overlap > 0): **101 pairs on print AND web (identical
  sets)**; max 3.1pt (P8 key 140 `Pflegereform. (` / `時間が先`);
  39 pairs 1–2.5pt, 61 pairs ≤1pt. Count differs from the builder's 62
  because my scan counts ≤0.5pt micro-overshoots and groups baselines
  by rounded origin; the builder's scan used overlap >0.5pt. All are
  the same class: PyMuPDF span-bbox overshoot at Latin↔CJK run
  boundaries. Visually verified clean at 3 sites (3× crops):
  P8 key 140 (3.1pt max), P8 key 85 `85. B (262` / `ユーロ多い`
  (2.46pt), P1 gloss `der Adventskranz: 4` / `本…` (2.16pt) — clear
  gaps in every crop, no glyph contact. The occlusion audit (the real
  gate) is 0 flags. **No real overlap found; not a defect.**
- **Eaten space** (own char-level checks): my first bbox-gap metric
  false-alarmed (PyMuPDF span bboxes exclude trailing-space width),
  so I re-checked at char level. At the D2 boundary sites the space
  character exists in the PDF with its full advance (e.g. P2 etvous:
  space char bbox 1168.72–1172.64, 電 starts at 1172.64 =
  1563.5 × 0.75 exactly the SVG x); at the gloss `·` site the `·`
  glyph sits exactly at its SVG x with a 3.0pt gap after the CJK run.
  Global counts: 5,255 spaces in SVG visible text vs 5,197 space
  chars in the PDF — the 58 difference is exactly the standalone
  single-space `<text>` runs (68 exist) that CairoSVG drops as text
  elements while preserving their advance in the next run's absolute x
  (verified at the `·` site). **0 visual eaten spaces on print and
  web.** (The builder's "5,350 intended" counts spaces from source
  strings rather than rendered SVG text; the visual conclusion agrees.)

## 7. Content read — text.md (1501 lines) + all 8 cards viewed

- All 150 exercises read with their answers; numbering continuous;
  badges match levels; all arithmetic re-checked (27 goals MD12
  1+4+4+2+2+3+3+1+7; 2×25=50, 2×33=66, 2×17=34, 2×22=44;
  393−131=262, 131×3=393; Bitcoin −30.7% ≈ 31%; Advent 26 days).
- Dates/weekdays verified with `date -d` (Europe/Berlin): 20 Dec Sun,
  18 Dec Fri, 8 Dec Tue, 15 Dec Tue, 13 Dec Sun, 21 Dec Mon, 24 Dec
  Thu, 2 Dec Wed, 5 Dec Sat, 7 Dec Mon, 11 Dec Fri, 19 Dec Sat,
  16 Dec Wed, 17 Dec Thu, 4 Dec Fri, 6 Dec Sun, 1 Dec Tue, 29 Nov Sun
  — all as printed. Winter solstice 21 Dec 21:50 CET verified against
  external sources (20:50 UTC; timeanddate / Royal Observatory
  Greenwich) — my initial suspicion was wrong; the printed time is
  correct in German local time.
- Facts spot-checked: MD12 nine results + table (Dortmund 27, Bayern
  26, Leverkusen 25, Freiburg 24, Leipzig 22); DFB-Pokal R16 all eight;
  Handball 29:23 Sweden, 33:13 Serbia; Darts names (Schindler,
  Vandenbogaerde, Pietreczko vs Klose, Littler); Wrapped Wed 2 Dec;
  Dschungelcamp 18 Folgen, Jan 2027, no confirmed candidates.
- P7: Sätze der Woche 8 quotes verbatim from this issue's articles with
  correct page/level tags; Fehlerklinik 4 items; Leserbriefe carries
  the editorial-example disclosure + defer sentence to VOL.9, quote
  in-column and tight to its box; Library of Congress image credited.
  P7 intro, Werkzeugkasten, NOCH EIN WORT all present.
- P8: sections A–H complete, MUSTER 100 words, ANTWORTEN 1–150,
  Fußball 1905 image credited; G dialog 145–149 with options;
  H writing prompt + VOL.9 pointer.
- P1: masthead/subtitle/tagline, gloss box, UND SIE… boxes, charts,
  results table all present; `IN DIESER AUSGABE` page refs S.2–S.8
  match the actual pages; `3ページと7ページ参照` correct
  (Adventskranz on P3 and P7).
- TO-FILL (verbatim from core §8/§9): all 6 carried unfilled — 1.
  Handball-EM final result (Sun 20 Dec); 2. Bundesliga MD14 results;
  3. Darts-WM first-round results; 4. Bundesrat Pflege decision result
  (Fri 18 Dec); 5. Sachsen-Anhalt vote result (Tue 8 Dec); 6. Real
  reader letters / best P8 writing. No invented fill found anywhere.
- W50 de-promises (§4 of KIT): all 10 spot-checked covered — 1. Fourth
  Advent P1; 2. Handball final P1+P4 (scheduled, result TO-FILL);
  3. MD12 P4; 4. DFB-Pokal R16 all eight P4; 5. Bundesrat
  Haushaltsbegleitgesetz P1 teaser + P6 vote 18 Dec (result TO-FILL);
  6. Handball main round + knockouts P4; 7. Wrapped P5; 8. Darts-WM
  first round P5; 9. Christmas holidays Mon 21 Dec; 10. Reader letters
  P7 example + disclosure, carried to VOL.9.
- ABSTRACT.txt: Japanese, single line, real topics (Advent, Handball
  final, Pflegereform/Bundesrat, Sachsen-Anhalt, Bitcoin, Wrapped,
  Darts), VOL.8, A2–B2, 150 exercises. No template filler.
- Inherited cosmetics (verified independently, not defects): N1 — P3
  word-bank split across two lines in its box (contained, no
  overflow); N2 — P1 KURZ & GUT last line
  `Mittwoch, 2. Dezember. (Seite 5)` +10.40px below its box (spill
  scan's only SPILL, identical coordinates to core's own scan);
  N3 — P2/P4/P6 section headers orphaned at column bottoms (same class
  as de-fr; no text cut). The P1 FRAGEN olive bars under each question
  are identical in core-de (checked side by side) — core design, and
  the only difference is the furniture translation
  `Mehr dazu auf Seite 3` → `3ページ参照`.

## 8. Observation (inherited from core, NOT counted as an issue)

- **O1 — P4 Q57/Q58 comparatives need kickoff times not printed in the
  paper.** Q57 `Leipzig gegen Dortmund beginnt ___ (spät) als Dortmund
  gegen Augsburg` (key: `später (18.30 > 15.30)`) and Q58
  `Hamburg gegen Schalke beginnt ___ (früh) als Hoffenheim gegen
  Bayern` (key: `früher …`) require the kickoff times of
  Dortmund–Augsburg and Hamburg–Schalke, which appear nowhere in the
  paper (full-text search of print text + SVGs). The answers are
  factually correct against the real Bundesliga MD13 schedule, verified
  by web search: Dortmund–Augsburg Sat 12 Dec 15:30, Hamburg–Schalke
  Fri 11 Dec 20:30, Hoffenheim–Bayern Sun 13 Dec 17:30 (in the paper's
  table), Leipzig–Dortmund Sat 19 Dec 18:30 (in P1). Core R1 and R5
  both explicitly adjudicated these two as correct against the real
  schedule, and the core layer is frozen and unchanged in this fan-out
  (freeze diff). This is therefore an inherited, core-adjudicated
  design choice, not a fan-out defect, and I do not overturn the core
  FINAL on it. Noted here so the coordinator can route it to the core
  team for VOL.9 if desired. (Side note: core R1's report writes
  `57 später (17.30 > 15.30)`; the printed key's `18.30` is the
  correct figure — a typo in the R1 report, not in the paper.)

## 9. Discrepancies vs builder's claims (all resolved, none defects)

- `pdftotext` layout size: I measure 103,597 B; the builder/KIT say
  103,600 B. Both my print and web layout extracts are 103,597 B and
  byte-identical to each other, so the gate (print == web) passes; the
  3-byte difference is a counting difference, not a content difference.
- Span-overlap count: mine 101 pairs (max 3.1pt) vs builder's 62
  (max 2.46pt) — threshold/grouping difference; the max site was
  crop-verified clean, and no real overlap exists.
- Kinsoku line count: mine 1485 vs builder's 1529 — grouping-method
  difference; violations 0 in both.
- Eaten-space intended count: mine 5,255 (rendered SVG text) vs
  builder's 5,350 (source strings); visual conclusion identical (0).
- `__pycache__/` regenerated in the edition dir by my `boxtitle_check`
  run (it imports the edition's `svglib.py`); removed again afterwards.
  Edition SHAs re-verified unchanged at the end.

## 10. Cards viewed

P1 front, P2 Leben, P3 Kultur, P4 Sport, P5 Jugend, P6 Vertiefung,
P7 Sprache, P8 Übungen — all viewed at half scale, plus the 2–3×
crops listed above. No overflow, no truncation, no missing block, no
overlap, no cut text found beyond the inherited N1–N3 cosmetics.

**Verdict: FINAL — 0 issues.**
