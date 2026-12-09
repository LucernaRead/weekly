# Proofread round 5 (independent) — 2026-w51-nl-en

**Verdict: FINAL — 0 issues.**

- Agent: independent proofreader (round 5), dispatched 2026-12-09
- Material: edition dir `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-nl-en`
  (FIX4 build: the Q48/Q124 Feyenoord key fix + re-render + slim); core-nl read-only, untouched.
- Method: full read of the exported `2026-w51-nl-en.text.md` (1,355 lines);
  all gates re-run from scratch (not trusted from FIX4-LOG); own direct
  PyMuPDF span measurement of the P1 top strip on both final PDFs; own
  whole-document span-overlap scan (R4's script, re-run); own full
  150-key token-aware key-in-article check (R4's script, re-run, counts
  reproduced exactly); all 8 pages viewed as 144 dpi cards rendered by me
  from the final WEB PDF; weekday pairs calendar-verified with `date -d`
  (Europe/Amsterdam).
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-en-r5-dec08/`
  (`run.log`, `checks.log`, `freeze-base.log`, `freeze-diff.log`,
  `freeze-diff.json`, `p8-extract.log`, `p8-compare.log`,
  `occlusion.log`, `occlusion-real.log`, `occlusion.json`,
  `occlusion-core.log`, `occlusion-core-real.log`, `occlusion-core.json`,
  `boxtitle.log`, `spill.log`, `style.log`, `edge.log`, `d2.log`,
  `d2-scan-r5.py`, `keycheck_r5.py`, `keycheck.log`,
  `span_overlap_scan_r5.py`, `span-overlap.log`, `span-measure.log`,
  `svg-hashes-before.txt`, `svg-hashes-after.txt`, `p8baseline.log`,
  `print.txt`, `web.txt`, `print-layout.txt`, `web-layout.txt`,
  `card-web-*.png`).
- Render lock: I ran no render step (no render.py / webpdf.py), so I never
  claimed the lock. At start the lock dir `tools/render.lock.d/` existed
  EMPTY (no `owner.txt`); I verified with `ps` that no render.py/webpdf.py
  process was live anywhere, and left the empty dir untouched. My `run.py`
  re-run (SVG rebuild only) ran while the lock was empty and regenerated
  byte-identical SVGs.

## 1. SHA verification (recomputed with sha256sum — all match FIX4-LOG)

| file | bytes | sha256 | expected |
|---|---|---|---|
| `2026-w51-nl-en.text.md` | 55,675 (1,355 lines) | `b0537bb0712cb5e496f424766ce793b3f2e7950836e1fe1b8607f1288d10a671` | match |
| `Lucerna-VOL8.pdf` (print, slimmed) | 406,509 | `b633ef0ef86c72934c5485e7bd3d9890505de9dba4e340beabf7309c5770995f` | match |
| `Lucerna-VOL8.web.pdf` (web, slimmed) | 431,946 | `944d70876dea2551168ed09f8f32fd5103afc4b1b8b40fbc965f1f8053db6dfa` | match |
| `ABSTRACT.txt` | 485 | `acc823761c375c5d9f7d88a43778cca71102632374908fc050b4594d495cbf24` | match (unchanged) |

## 2. THE FIX4 FIX (Q48/Q124 Feyenoord key A→B, 0–1→1–0): VERIFIED FIXED

- Source: `content34.py:161` (Q48) now key `"B"`, note `"Feyenoord lost
  1–0 away at Willem II"`; `content8.py:39` (Q124) identical. Both
  compile-checked by the fix agent; I re-read both lines directly.
- Dutch article supports B: `content34.py:121` reads `"Feyenoord verloor
  verrassend met 1–0 bij hekkensluiter Willem II"` — home-first score
  (Willem II 1, Feyenoord 0), lost away. The old key A / note 0–1
  contradicted the article; B / 1–0 is the only correct reading.
- `text.md` diff vs the pre-fix copy (`text-before-fix4.md` in the FIX4
  scratch) is exactly two lines: 1151 (Q48) and 1303 (Q124), both
  `A (Feyenoord lost 0–1 …)` → `B (Feyenoord lost 1–0 …)`. Nothing else
  changed in the export; size unchanged at 55,675 B (byte-length-preserving).
- Only p8 differs vs the FIX3 build: SVG sha256 hashes verified by me —
  p8 `57a7750f…` (changed, was `a6180366…`); all others byte-identical
  to FIX3: p1 `e4972416…`, p2 `91e762d5…`, p3 `4753fdc6…`, p4 `c31675b7…`,
  p5 `e33a24be…`, p6 `273c5ad6…`, p7 `64155462…`.
- P8 answers (SVG + both PDF text layers + P8 card viewed): `48. B —
  Feyenoord lost 1–0 away at Willem II`; `124. B — Feyenoord lost 1–0
  away at Willem II`. Text-layer counts (both PDFs): `"Feyenoord lost
  1–0"` 2× (Q48 + Q124), `"Feyenoord lost 0–1"` 1× (Q62 only).
- Q47 stays B: `content34.py:159` key `"B"`, `"PSV won 2–1 away at AZ"`;
  text.md line and P8 answer `47. B – PSV won 2–1 away at AZ` confirmed.
- Q62 untouched: `content34.py:195` still `"False: Feyenoord lost 0–1,
  they did not win"`; stem `"Feyenoord won met 1–0 van Willem II. Waar
  of niet waar?"` — the note states the score Feyenoord-first
  (Feyenoord 0, Willem II 1), which is consistent with the article's
  home-first 1–0 loss; not wrong, per the FIX4 adjudication. P8 answer
  `62. Niet waar – False: Feyenoord lost 0–1, they did not win` confirmed.
- `Marquês` 0× in: `2026-w51-nl-en.text.md`, `content34.py`, all 8 SVGs,
  print PDF text layer, web PDF text layer. `Marques` exactly 1× in each:
  text.md line 479, p4 SVG, print text layer, web text layer. FIX3 fix intact.
- Core-nl untouched: core `content34.py:126` still carries `Marquês` 1×
  (left as-is — core is read-only); core Q48/Q124 keys still A (Chinese
  notes `"费耶诺德客场 0–1 负于威廉二世"`); core SVG hashes byte-identical
  to the FIX4 pre-fix record (p1 `27735b43…`, p2 `26584c5c…`, p3
  `02d6929e…`, p4 `4366f750…`, p5 `c52310e9…`, p6 `7c73db94…`, p7
  `5e38be21…`, p8 `bf19aa8e…`); freeze baseline 8/8 identical (see §4).
- P4 card viewed (144 dpi, from the WEB PDF): article still reads
  "Feyenoord verloor verrassend met 1–0 bij hekkensluiter Willem II";
  Q48 stem "A. 0–1 · B. 1–0 · C. 1–1" unchanged; darts paragraph still
  "Michael van Gerwen tegen José Marques (vrijdag 18 december, avondsessie)".

## 3. THE FIX3 FIX SURVIVES (Marquês → Marques) AND FIX2 FIX SURVIVES (P1 top strip)

- FIX3: see §2 — `Marquês` 0× / `Marques` 1× everywhere, P4 unchanged
  except the one word (`c31675b7…`, same as FIX3).
- FIX2: PDF span measurement (my own PyMuPDF read, both PDFs, identical):
  top strip baseline y=69.0 pt — `WEEKLY` x 870.0–934.1, `WEEK` (of
  `WEEK VAN …`) x 950.6–994.8 → **16.5 pt clear gap**, exactly the FIX3/FIX4
  numbers, reproduced independently. The full strip reads `VOL.8 …
  ELKE WEEK IN HET NEDERLANDS REAL DUTCH WEEKLY WEEK VAN 14 DECEMBER
  TOT EN MET 20 DECEMBER 2026`; the Dutch line and the full date line
  are untouched; no masthead information lost.
- Visual: P1 card viewed — clear daylight between the two WEEKs; nothing touches.
- `checks.py` PASS, incl. `TOPSTRIP gap to WEEK VAN 25.1 min 20`
  (see §4).
- Whole-document span-overlap scan (R4's script, re-run):
  **0 overlapping pairs in the entire document, print and web**. The
  scan's `WEEKLY … WEEK` print line picks the `WEEK` inside the middle
  gloss at x=538.2 (gap −395.9 pt) — the same quirk as R3/R4's logs; the
  direct measurement above gives the true 16.5 pt gap.

## 4. Gates re-run (all from scratch)

| gate | result |
|---|---|
| run.py (lock empty, per brief) | TOTAL 150, 0 `OVERFLOW`/`TOO WIDE`; by level A2 47 / B1 71 / B2 32; by page 10/18/18/18/18/18/12/38; model words 98; SVG hashes byte-identical before/after the re-run |
| checks.py | PASS — incl. `TOPSTRIP width 584.5 limit 1774` and `TOPSTRIP gap to WEEK VAN 25.1 min 20` |
| freeze.py baseline (core self-reproduction) | 8/8 SVGs byte-identical; core integrity intact (shipped core SVGs re-hashed unchanged) |
| freeze.py diff core vs edition, `--strict-cjk` | rc=1 (tool fails on ANY added CJK). Detail: added CJK = 9, **all U+3000** (2 on p1, 1 on each other page); added Latin = 447 — unchanged from FIX4 |
| p8.py extract (edition P8) | noted set 150/150 |
| p8.py compare vs core | CLEAN, missing=[], extra_count=0, **keydiff=[48, 124, 137, 138]** — deliberate [48, 124] + inherited [137, 138] |
| occlusion_audit.py | selftest OK (all 6 planted classes fired); real run (no `--selftest` — that flag runs ONLY the selftest): **0 flags**; core 0; NEW vs core 0 |
| boxtitle_check.py | 25 titles, 233 body lines, **0 DEFECT, 1 OBSERVE** (P4 `SPEELRONDE 16: NOG ONBEKEND` +40.5 px, inherited from core, core=40.5) |
| spill_sweep.py | 26 boxes, **0 SPILL, 73 OBSERVE** |
| pdftotext print vs web | **byte-identical, 52,860 B**, plain AND `-layout` |
| pdfinfo | both PDFs 8 pages, 1462.5 × 2025 pt |
| style_check.py (print PDF + svg/) | rc=0; min font p1–p7 11.62 pt, p8 10.12 pt; badges 144 (A2 44 / B1 71 / B2 29), 0 mismatches; CJK in visible text 0 |
| pdf_edge_scan.py | 8 pages, **0 TOUCH, 0 NEAR** |
| D2 scan (d2-scan v2, R4's script, re-run) | print **0**, web **0** adjacencies, 0 SPACE verdicts; core-print 69 (reference only, the core's Chinese layer) |
| P8 last baseline (measured, SVG max non-footer text y) | **2551.30** (`38. stembus — stembus = ballot bus`); footer clearance 44.70 px — identical to R3/R4 |
| Printed keys in print PDF (pdftotext) | answer numbers 1–150 all present, missing=[] |
| Web PDF slimming check | text layer present (pdftotext 52,860 B, byte-identical to print); 8 JPEG images (pdfimages -list: 8 image XObjects, all jpeg/DCTDecode, 1 per page); print PDF likewise 8/8 jpeg; all 8 cards rendered from the WEB PDF viewed clean; photos render properly with no visible compression degradation |
| Model text word count | **98 words** (recounted by me; task asks 80–100) |
| Weekday check (`date -d`, Europe/Amsterdam) | all weekday labels re-verified by me: 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 13 Sun, 12 Sat, 7 Mon, 4 Fri, 24 Thu, 2 Wed, 1 Tue, 30 Nov Mon, 23 Nov Mon, 20 Nov Fri, 17 Nov Tue, 12 Nov Thu, 10 Nov Tue, 1 Nov Sun, 3 Jan 2027 Sun, 4 Jan 2027 Mon, 28 Feb 2027 Sun, 1 Jan 2027 Fri, 1 Sep 2027 Wed, 19 Dec 1843 Tue |
| Exercise counts | EXERCISE lines 142 + MATCH lines 16 (8 pairs) = 150; answers list 1–150 continuous; by page 10/18/18/18/18/18/12/38; levels A2 47 / B1 71 / B2 32 (registry) |
| ABSTRACT.txt | English, single line, no ASCII double quotes; all facts true per content (Buma 17 Dec, Top 2000 Mon 14 Dec, round 17, Serious Request Arnhem, fatbike 14, Senate Tue 15 Dec, 150 exercises A2–B2) |

## 5. My own full 150-key token-aware key-in-article check

R4's script (`keycheck_r5.py`, my copy in my scratch, re-run on the
FIX4 text.md):

- **135 STRICT** — fully grounded in the own-page article text.
- **7 cross-page / stem-given** (each verified individually by hand):
  Q32 `Deventer` (fact on P2 line 209, exercise on P3); Q45 `34`
  (`34e editie` on P2 line 209, exercise on P3); Q76 `winnen`, Q79
  `delen` (stem-given infinitives, gaan + infinitive production);
  Q77 `kijken` (infinitive appears in a P3 article sentence, line 361
  "Elk jaar kijken en luisteren er…"); Q97 `besloot` (stem-given word
  in the sentence-building prompt, line 795); Q85 `70` — computed,
  41 + 29 = 70, chart 41/29/18/12 sums to 100 (verified by hand from
  the P6 chart; the `70` in the P3 article is Jeroen Kramer's age, a
  homonym, NOT the basis — I do not rely on it).
- **1 DESIGN** — Q150 writing task (frozen Chinese note by precedent;
  model text on P8, 98 words).
- **7 token-ungrounded, all adjudicated classes verified by hand:**
  Q39 `heeft geschreven`, Q40 `heeft gewerkt`, Q41 `heeft gestaan`,
  Q42 `hebben meegezongen` — correct present-perfect forms produced
  from the stem-given infinitives (schrijven/werken/staan/zingen,
  exercises lines 435–441); Q46 `1981` = 2000 − 19 (arithmetic
  correct, exercise line 453, answer "2000 minus 19 is 1981");
  Q59 `scoorde` = regular past tense of stem-given `scoren`
  (exercise line 543); Q138 English `points` for Dutch `punten`
  (translation key, PSV/35 grounded on P4 line 473 — the sanctioned
  keydiff class).
- Matching pairs verified by eye: Q25–28 (b/a/d/c) and Q141–144
  (c/a/d/b) map term→definition correctly.
- **Total: 150/150 accounted for, 0 ungrounded keys.**

## 6. Coordinator adjudication (round 1) — verified independently

1. **P4 boxtitle OBSERVE +40.5 px** — CONFIRMED non-defect. P4 card:
   the title `SPEELRONDE 16: NOG ONBEKEND` runs past the shaded box's
   right edge onto blank paper; it overlaps nothing (area right of the
   box is empty; edge scan P4 right min distance 35.3 pt in R3, 0
   TOUCH/0 NEAR re-run here). Geometry byte-identical to the core
   (core=40.5).
2. **keydiff=[137, 138] inherited, now [48, 124, 137, 138]** — CONFIRMED.
   p8 compare CLEAN, keydiff exactly [48, 124, 137, 138]; [48, 124] is
   the deliberate FIX4 correction (verified in §2); no other keydiff.
3. **Q59 / Q46 / Q85 / Q45** — all CONFIRMED independently (§5 above).
4. **5 TO-FILL inherited from core, verbatim, unfilled** — CONFIRMED:
   Top 2000 top 10 (P3, "je leest hem in VOL.9"), round-16 results
   (P4 box + English notice), full Top 2000 list Mon 14 Dec (P1/P3/P7
   preview), Belastingplan Senate vote Tue 15 Dec (P1/P6/P7 preview),
   reader letters + best P8 texts (P2 EN JIJ? / P7 BRIEVEN VAN LEZERS,
   Joris example + disclosure). None filled, none invented.
5. **Slimmed PDFs** — CONFIRMED non-defect. Web PDF thoroughly verified
   (§4 web-PDF row): text layer byte-identical to print, 8 JPEG images,
   all 8 cards viewed clean, photos clean, answers 1–150 present.
6. **spill 0 SPILL** — CONFIRMED. The `lijnnummers IC, ICD en S.` line
   sits **inside** the WIST JE DAT? box. P2 card viewed: the line is
   inside the shaded box with clear space below it, then blank paper,
   then the EN JIJ? box. 0 SPILL is correct, not a miscount.

## 7. Card-by-card visual conclusions (144 dpi, from the WEB PDF)

- P1: **clean — the FIX2 defect stays fixed.** Top strip reads cleanly
  with a clear gap between the two WEEKs; remainder of the page clean:
  masthead, headline band, lead, figures box, quiz, photo + caption,
  IN HET KORT, footer all fit, no other overlap.
- P2: clean. WIST JE DAT? box contains its last line (§6 item 6);
  EN JIJ? box, four key words, exercises 11–28 all fit; photo +
  caption correct; footer clean.
- P3: clean. Articles, Dickens box, TOP 2000 IN CIJFERS box, photo,
  exercises 29–46 fit. Word-box wraps `stembus` to a second line —
  normal wrap, not a defect. (`Leesniveau: A2 → B1` byline wraps over
  two lines — normal wrap.)
- P4: clean apart from the inherited, adjudicated P4 title overflow
  (past the box edge onto blank paper, no overlap). The FIX4 fix reads
  correctly in the article ("verloor verrassend met 1–0 bij
  hekkensluiter Willem II") with no reflow damage; the darts paragraph
  reads "José Marques". Round-16 TO-FILL box with English notice
  present; photo + caption correct; exercises 47–64 fit.
- P5: clean. Serious Request / Wrapped / Robinson article, ZO DOE JE
  MEE, EN JIJ?, bay photo + caption, exercises 65–82 fit.
- P6: clean. Chart bars match 41/29/18/12 with the practice-data
  disclaimer in both languages; fatbike box, photo, exercises 83–100
  fit.
- P7: clean. Three level columns, PAS OP!, HET WOORD, BRIEVEN VAN
  LEZERS (Joris example + disclosure in both languages), photo, 8
  golden sentences (all verbatim from this issue, translations + page
  labels correct), VOL.9 band all fit. `na 21 jaar` (A2) is consistent
  with `ruim twintig jaar` (P3).
- P8: clean. Sections A–H, Lisa passage, model text (98 words), photo,
  all 150 answers present in four columns ending well above the footer
  rule; answers 48 and 124 both read `B – Feyenoord lost 1–0 away at
  Willem II`; Q150 shows only its note by design.

## 8. Content notes (checked, no defect)

- Full text read: Dutch spelling/punctuation, English glosses read as
  natural English; no Chinese in visible text (style_check: 0 — the
  CJK characters in text.md are the frozen Q150 key
  `（开放题，范文如下）` plus U+3000 spacing, never printed); no internal
  labels, week codes or language codes in the printed pages (the single
  `2026-w51` hit in text.md is the standard export header line); no invented
  polls/quotes/accounts — every fact is the core's (freeze diff: only
  the English explanation layer added, plus the one-word FIX3 fix and
  the two-key FIX4 fix).
- All 150 keys re-verified against stem + article fact (§5); MC options
  match article numbers/dates; past-tense / present-perfect / zullen /
  als-clause keys are grammatically correct; matching pairs (Q25–28,
  Q141–144) map correctly; translation keys Q137–140 match their
  Dutch/English source sentences.
- Golden sentences: all 8 quoted verbatim in P7 and present in their
  articles (P1 ×2, P2 ×2, P3, P4, P5, P6).
- P7 A2 `na 21 jaar` vs P3 `ruim twintig jaar`: consistent, not a defect.
- Stand check: PSV 35 − Feyenoord 26 = 9 points, "Zes clubs, negen
  punten verschil" correct; Tweede Kamer 76 + 74 = 150 correct; chart
  41 + 29 + 18 + 12 = 100 correct.
- Advent check (my own): 20 December 2026 is the fourth Sunday of
  Advent (Nov 29, Dec 6, 13, 20) — the Lisa passage and model text are
  correct.
- Kinsoku sweep: not applicable (en-reader edition, no Japanese text).

## 9. Issues found

None.

**Verdict: FINAL — 0 issues.**
