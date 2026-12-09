# Independent proofread round 3 — 2026-w51-nl-it (R3)

Date: 2026-12-09 (UTC). Proofreader: independent (round 3). Scope: full read of
`2026-w51-nl-it.text.md` (1355 lines) + all 8 rendered cards viewed at full
resolution + all 150 registry keys checked against stems + all mechanical gates
re-run from scratch on the shipped artifacts. R2's verdict and FIX2-LOG's claims
were NOT taken on trust; every item below was re-verified independently.

## 1. SHA verification — all four match FIX2-LOG exactly

| File | Size | SHA-256 | Match |
|---|---|---|---|
| `2026-w51-nl-it.text.md` | 56,548 B | `d5fe15d5b8dd2a7d1436b74eb521b66b16f2e052f04d9915aeec5c719fa75af4` | ✓ |
| `De-Lucerna-VOL8-nl-it.pdf` (print) | 20,270,818 B | `bc66fa5f73086d648c4bdbbfaab61655a72c5f624418ea7753c34507ad80edf1` | ✓ |
| `De-Lucerna-VOL8-nl-it-web.pdf` (slimmed q80) | 430,791 B | `b3e196c409252c9de4d5a75af80ebef97afe07e96ebf768023e48cf1eedaee44` | ✓ |
| `ABSTRACT.txt` | 530 B | `8b1990b4acc2d9019f653d0ee8dd08f381b2900717bca6e77a633ecdfc0875ae` | ✓ |

Web PDF: all 8 images DCTDecode (verified via PyMuPDF xref Filter, 8/8).
pdftotext print vs web: byte-identical, 54,134 bytes each.

## 2. FIX2 verified from scratch — Q48/Q124 key A→B, note 0–1→1–0

- `content34.py:161` reads `e.ex("B1", "Scelta unica", "B", "Il Feyenoord perde
  1–0 in casa del Willem II", "Feyenoord verloor bij Willem II met... A. 0–1 ·
  B. 1–0 · C. 1–1", ...)` ✓
- `content8.py:39` reads the same key B + note 1–0 ✓
- text.md lines 1151 (Q48) and 1303 (Q124): `— B (Il Feyenoord perde 1–0 in
  casa del Willem II)` ✓
- P8 SVG (`svg/p8-toets.svg`): `48. B — Il Feyenoord perde 1–0 in casa del
  Willem II` and `124. B — Il Feyenoord perde 1–0 in casa del Willem II` ✓
- Both PDF text layers: same two lines at identical positions ✓
- Article support: text.md line 469 (P4) reads "Feyenoord verloor verrassend
  met 1–0 bij hekkensluiter Willem II" — Feyenoord lost AT Willem II, home-first
  score (Willem II 1, Feyenoord 0). The same sentence is present in P4 SVG
  (line-wrapped across two text elements) and on the P4 card. Key B is correct;
  key A contradicted the article. ✓
- Untouched, as required: Q47 stays B (`Il PSV vince 2–1 in casa dell'AZ`,
  text.md:1149, content34.py:159); Q62 untouched — text.md:1179 still reads
  `Niet waar (Falso: il Feyenoord ha perso 0–1, non ha vinto)`, which is the
  subject-first true/false reading ("Feyenoord lost 0–1, did not win") and is
  correct against its stem ("Feyenoord won met 1–0 van Willem II. Waar of niet
  waar?"). By design, not a defect.
- Marquês: 0× in text.md, content34.py, svg/p4-sport.svg, both PDF text layers;
  `José Marques` exactly 1× in each. ✓
- Core-nl untouched: print `d6ae187025557be021eef2a042a2498ac1f2160ca4b8a0f3033dcb733823cf43`,
  web `85b62728126e8d6a0b2bbd7ed3cc46d578187153656b28d1af96403859f331fc`, text
  `aca27485d4ba2f5f6c7c9a3f719fb9c117944285b504d6d316c996e901de1bec`, ABSTRACT
  `ecbe357b6c47e5b7ee698996ee55c1c76cc3201b7153a24b1d756a67a791c296` — all match
  FIX-LOG/FIX2-LOG. Core still carries `Marquês` 1× (correct for an in-map fix).

## 3. Gates re-run from scratch (all on shipped artifacts)

- `run.py` (`run-r3.log`): rc 0, TOTAL 150, 0 `!!` warnings. By level A2 47 /
  B1 71 / B2 32; by page 1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38.
  P8-keys ends 2531 (bottom 2560), P8-ex ends 940 (bottom 1252). SVGs
  hash-compared before/after the run: byte-identical (run reproduces them).
- `freeze.py baseline`: 8/8 byte-identical, rc 0; shipped core SVGs unchanged by
  the run (re-hashed before/after).
- `freeze.py diff --strict-cjk`: rc 0, TOTAL added CJK characters 0. Total added
  Latin strings 458 (same as FIX2; +1 vs pre-FIX-5 is the P4 `Marques` paragraph
  string, which matched core before the fix and differs after).
- `p8.py extract`: 150/150 noted. `p8.py compare`: CLEAN, missing=[],
  extra_count=0, keydiff=[48, 124, 137, 138] — 48/124 are this fix (deliberate),
  137/138 inherited Italian-translation keys.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean controls
  silent); real run 0 flags; core 0 flags; NEW vs core 0.
- `boxtitle_check.py`: 23 titles, 239 body lines, 0 DEFECT, 1 OBSERVE — P4
  `SPEELRONDE 16: NOG ONBEKEND` +40.5 px (right), inherited from core (+40.5 px).
- `spill_sweep.py`: 26 boxes, 77 candidates, 1 SPILL, 76 OBSERVE — the SPILL is
  P2 `lijnnummers IC, ICD en S.` +7.77 px past its rail-box bottom, byte-identical
  in the core, sitting in the gap before the next box (seen on the P2 card, no
  collision).
- `pdf_edge_scan.py`: 8 pages clean, 0 TOUCH, 0 NEAR.
- `style_check.py` on print PDF: rc 0. P1–P7 min font 11.62 pt, P8 10.12 pt;
  paper `#fbfaf6` present; VOL.4/VOL.5 count 0; CJK chars in visible text 0;
  badges 144 total (A2 44 / B1 71 / B2 29), no mismatches; "fills outside
  palette" list is chart/photo colours only.
- D2: rendered Han 0 on all 8 pages; 0 mixed CJK↔Latin elements; P8 keys-region
  max baseline 2555.16 (footer hline 2596, gap 40.84 px); P8 min font 13.5 SVG
  units = 10.125 pt; Marques 1 / Marquês 0 in p4 svg.
- pdftotext print vs web: identical (54,134 B each). `Marquês` 0 / `José
  Marques` 1 in each text layer.
- Render diff (mean abs pixel diff / 255, 100 dpi, print vs slimmed web):
  P1 0.000914, P2 0.000385, P3 0.000438, P4 0.000339, P5 0.000338, P6 0.000594,
  P7 0.001142, P8 0.000180 — exactly the FIX2-LOG numbers. Decomposed against
  the unslimmed web backup: pure JPEG (slim) effect worst 0.000337 (P7), under
  0.0005 on every page; the total-vs-print excess on P7 is the webpdf downscale
  alone, as adjudicated in FIX2-LOG. Text is byte-identical and the cards show
  no visible difference.
- TO-FILL: none in text.md or any SVG. Fullwidth colon count 0 in text.md.
  Model text 98 words (within the asked 80–100).

## 4. Full 150-key check (own, fresh scripts)

- Registry dumped fresh in-process (`reg-r3.json`, 150 entries) vs text.md
  Answers section: 150/150 key+note exact, 0 mismatches; answer numbers 1–150
  all present, none missing or extra.
- Stem pairing (fresh `stemcheck_r3b.py`): all 45 Scelta unica entries paired
  with their 3-option stems in order — every key letter exists in its stem
  options and every note matches the key option (Q48/Q124: opt `1–0`, note
  `Il Feyenoord perde 1–0 in casa del Willem II`). All 13 Testo a buchi
  two-option stems paired — all keys valid, notes match. 0 bad.
  (Note: my first stemcheck draft mis-paired P8 items by zipping Scelta unica
  against all option stems including P8 fill-ins; the corrected v2 pairs by
  stem shape and confirms all 58 option stems. The v1 log is superseded.)
- Remaining types verified in the full read: matching letters (Q25–28 b/d/c/a
  against definitions; Q141–144 c/a/d/b), grammar productions (Q39–42 perfect
  forms, Q57–60 past forms, Q76–79 infinitives, Q105–111 zullen/present forms),
  arithmetic (Q43 28, Q45 34, Q46 2000−19=1981, Q85 41+29=70, Q87 41+29+18+12=100),
  true/false (Q61–64, Q80–82 all read correctly against the articles).
- Three-way vs core registry (fresh `reg-core-r3.json`): key diffs exactly
  [(48,'B','A'), (124,'B','A'), 137, 138, 150] — the deliberate fix + inherited
  Italian-translation keys + the open writing exercise. All other keys identical;
  note diffs are the Italian-vs-Chinese translation layer only. Q85's note
  (`41 + 29 = 70`) is language-neutral and matches core exactly.
- Weekdays verified with `date -d` (Europe/Amsterdam): 1 Dec Tue, 2 Dec Wed,
  4 Dec Fri, 6 Dec Sun, 7 Dec Mon, 8 Dec Tue, 11 Dec Fri, 12 Dec Sat, 13 Dec Sun,
  14 Dec Mon, 15 Dec Tue, 16 Dec Wed, 17 Dec Thu, 18 Dec Fri, 19 Dec Sat,
  20 Dec Sun, 24 Dec Thu, 3 Jan 2027 Sun, 4 Jan 2027 Mon, 30 Nov Mon, 29 Nov Sun
  — all match the text, including "donderdag 17 december", "dinsdag 15 december",
  "zondag 13 december", "zondag 3 januari", "maandag 4 januari 2027", and
  20 December as the fourth Sunday of Advent.
- P7 golden sentences: 8/8 present, each verbatim from this issue's articles with
  correct page references (P1, P1, P2, P2 / P3, P4, P5, P6).

## 5. Cards viewed — 8/8 (1950×2700 each)

- P1: clean. Binnenhof 1934 photo + caption correct. HET WOORD gloss sits tight
  against the rule above IN HET KORT but does not touch it (occlusion 0 flags)
  — observe, not a defect.
- P2: clean. Inherited spill line sits at the WIST JE DAT? box edge, in the gap
  before the next box — no collision. Header `QUATTRO PAROLE CHIAVE` → `Wat
  hoort bij…` gap is tight but present, no touch.
- P3: clean. Canal-boat photo + caption correct; word box wraps cleanly.
- P4: clean. Article reads "Feyenoord verloor verrassend met 1–0 bij
  hekkensluiter Willem II"; "José Marques" reads correctly in the darts
  paragraph; Q48 stem options unchanged; `SPEELRONDE 16: NOG ONBEKEND` overhangs
  its beige box to the right (+40.5 px) — inherited from the core, 0 DEFECT.
- P5: clean. Island photo (blue bay, palms) correct. "Qual è la tua numero 1
  del 2026" is the standard elliptical Italian form — left as is, not a defect.
- P6: clean. Chart bars 41/29/18/12 correct, OEFENDATA label present; cyclists
  photo correct. "september 2027." sits at the bottom edge of the fatbike-traits
  box — fully visible, nothing below it in the column, no collision — observe,
  not a defect.
- P7: clean. Three levels, PAS OP box, HET WOORD, letters with disclosure,
  bookshop photo, 8 golden sentences, VOLGENDE WEEK band — all present.
- P8: clean. All 150 keys in the Answers appendix, ordered per page; "48. B —
  Il Feyenoord perde 1–0 in casa del Willem II" and "124. B — Il Feyenoord
  perde 1–0 in casa del Willem II" both read correctly; Q47 B, Q62 note
  unchanged; photo placed; Q150 ✓ (98 parole); keys end well above the footer.

## 6. Inherited adjudications — confirmed, not overturned

- P2 SPILL (+7.77 px): byte-identical in core, visually benign (gap, no
  collision). Kept.
- P4 boxtitle OBSERVE (+40.5 px): byte-identical in core. Kept.
- keydiff=[137, 138] (+150 in the three-way): Italian translation keys; core
  notes are Chinese — expected fan-out difference. Kept.
- Q62 note's "0–1" is the subject-first (Feyenoord-perspective) reading and is
  correct for its true/false stem. Kept.
- 5 TO-FILL (WEEKLY-KIT): all carried to VOL.9 unfilled, with no invented
  numbers; P4 box states results are not yet known; P7 letter is explicitly
  the editor's example + disclosure. Kept.

## 7. Issues

None. 0 issues found in this round.

**Verdict: FINAL — 0 issues.**

Scratch: `hidden_files/w51/scratch-proof-nl-it-r3-dec08/` (gates-r3.sh, run-r3.log,
freeze-baseline-r3.log, freeze-diff-r3.log/json, p8-extract-r3.log/json,
p8-compare-r3.log/json, occlusion-r3.log/json, occlusion-selftest-r3.log,
boxtitle-r3.log, spill-r3.log, edge-r3.log, style-r3.log, d2-r3.log,
keycheck-r3.log, reg-r3.json, reg-core-r3.json, stemcheck-r3b.log, print.txt,
web.txt, svg-before/after.txt).
