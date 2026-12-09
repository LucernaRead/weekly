# Proofread round 4 (independent) — 2026-w51-nl-en

- Agent: independent proofreader (round 4), dispatched 2026-12-09
- Material: edition dir `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-nl-en`
  (FIX3 build: the Marquês → Marques fix + web slim); core-nl read-only, untouched.
- Method: full read of the exported `2026-w51-nl-en.text.md` (1,355 lines);
  all gates re-run from scratch (not trusted from FIX3-LOG); own direct
  PyMuPDF span measurement of the P1 top strip on both final PDFs; own
  whole-document span-overlap scan (R3's script, re-run); own full
  150-key token-aware key-in-article check (R3's script, re-run, counts
  reproduced); all 8 pages viewed as 144 dpi cards rendered by me from
  the final WEB PDF; 2× crops of the P1 top strip, the P4 darts paragraph
  and the P2 WIST JE DAT? box (PIL — `convert`/`magick` is missing on
  this VM, nothing installed).
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-en-r4-dec08/`
  (`run.log`, `checks.log`, `freeze-base.log`, `freeze-diff.log`,
  `freeze-diff.json`, `p8-extract.log`, `p8-compare.log`,
  `occlusion.log`, `occlusion-real.log`, `occlusion.json`,
  `occlusion-core.log`, `occlusion-core-real.log`, `occlusion-core.json`,
  `boxtitle.log`, `spill.log`, `style.log`, `edge.log`, `d2.log`,
  `d2-scan-r4.py`, `d2-scan-fix3.py`, `d2v2-*.json`,
  `print.txt`, `web.txt`, `print-layout.txt`, `web-layout.txt`,
  `raw-print.txt`, `raw-web.txt`, `raw-print-layout.txt`,
  `raw-web-layout.txt`, `span_overlap_scan_r4.py`,
  `span-overlap.log`, `span-measure.log`, `keycheck_r4.py`,
  `keycheck.log`, `svg-hashes-before.txt`, `svg-hashes-after.txt`,
  `p8baseline.log`, `card-web-*.png`, `crop-p1-topstrip.png`,
  `crop-p4-darts.png`, `crop-p2-wistjedat.png`).
- Render lock: I ran no render step (no render.py / webpdf.py), so I never
  claimed the lock. At start the lock dir `tools/render.lock.d/` existed
  EMPTY (no `owner.txt`); I verified with `ps` that no render.py/webpdf.py
  process was live anywhere, and left the empty dir untouched. My `run.py`
  re-run (SVG rebuild only) ran while the lock was empty and regenerated
  byte-identical SVGs.

## 1. SHA verification (recomputed with sha256sum — all match; re-verified after all my re-runs, unchanged)

| file | bytes | sha256 | expected |
|---|---|---|---|
| `2026-w51-nl-en.text.md` | 55,675 (1,355 lines) | `0d90817af41e68d6c5c84ac904dddd02fb73ab63d0ce8733e0e0d374ed15c231` | match |
| `Lucerna-VOL8.pdf` (print, slimmed) | 406,494 | `ada1352c3d2bc2478fbbb41861ccae9b865d74ab65072a6443c668c8d7550874` | match |
| `Lucerna-VOL8.web.pdf` (web, slimmed) | 431,918 | `ea80861e8ef63befe7b9c7674fad1b2db085a70ad42c4cdb89ad12370e62dbdc` | match |
| `ABSTRACT.txt` | 485 | `acc823761c375c5d9f7d88a43778cca71102632374908fc050b4594d495cbf24` | match |

## 2. THE FIX3 FIX (Marquês → Marques): VERIFIED FIXED

- Source: `content34.py:126` now reads `… Michael van Gerwen tegen
  José Marques (vrijdag 18 december, avondsessie).` — one word, in-map,
  edition only.
- `Marquês` 0× in: `2026-w51-nl-en.text.md`, `svg/p4-sport.svg`, print
  PDF text layer, web PDF text layer.
- `Marques` exactly 1× in each: text.md line 479, p4 SVG, print text
  layer (line 1038), web text layer (line 1038).
- `text.md` diff vs the pre-fix copy (`text-before-fix3.md` in the FIX3
  scratch) is exactly one line: line 479, the darts paragraph. Nothing
  else changed in the export.
- Core-nl untouched: `core-nl/content34.py:126` still carries `Marquês`
  1× (left as-is — core is read-only); freeze baseline 8/8 identical
  (see §4).
- Only p4 differs vs the R3 build: SVG sha256 hashes verified by me —
  p4 `c31675b7…` (changed, was `99dc1664…`); all others byte-identical
  to R3: p1 `e4972416…`, p2 `91e762d5…`, p3 `4753fdc6…`, p5 `e33a24be…`,
  p6 `273c5ad6…`, p7 `64155462…`, p8 `a6180366…`.
- P4 card viewed (144 dpi, from the WEB PDF) and 2× crop
  `crop-p4-darts.png`: the darts paragraph reads "Michael van Gerwen
  tegen José Marques (vrijdag 18 december, avondsessie)" with no reflow
  damage; the inherited adjudicated P4 boxtitle overflow is unchanged;
  exercises 47–64 fit; photo + caption correct.

## 3. THE FIX2 FIX SURVIVES (P1 top-strip WEEK/WEEK collision): VERIFIED FIXED

- Source: `content12.py:15` still reads `p.text(950, 92, "ELKE WEEK IN
  HET NEDERLANDS　REAL DUTCH WEEKLY", … anchor="middle" …)`.
- PDF span measurement (my own PyMuPDF read, both PDFs, identical):
  top strip baseline y=69.0 pt — `WEEKLY` x 870.0–934.1, `WEEK` (of
  `WEEK VAN …`) x 950.6–994.8 → **16.5 pt clear gap**, exactly the FIX3
  numbers, reproduced independently. The full strip reads `VOL.8 …
  ELKE WEEK IN HET NEDERLANDS REAL DUTCH WEEKLY WEEK VAN 14 DECEMBER
  TOT EN MET 20 DECEMBER 2026`; the Dutch line and the full date line
  are untouched; no masthead information lost.
- Visual: 2× crop `crop-p1-topstrip.png` (rendered from the new web PDF)
  shows clear daylight between the two WEEKs; nothing touches.
- `checks.py` PASS, incl. `TOPSTRIP gap to WEEK VAN 25.1 min 20`
  (see §4).
- Whole-document span-overlap scan (R3's script, re-run):
  **0 overlapping pairs in the entire document, print and web**. The
  scan's `WEEKLY … WEEK` print line picks the `WEEK` inside the middle
  gloss at x=538.2 (gap −395.9 pt) — the same quirk as R3's log; the
  direct measurement above gives the true 16.5 pt gap.

## 4. Gates re-run (all from scratch)

| gate | result |
|---|---|
| run.py (lock empty, per brief) | TOTAL 150, 0 `OVERFLOW`/`TOO WIDE`; by level A2 47 / B1 71 / B2 32; by page 10/18/18/18/18/18/12/38; model words 98; SVG hashes byte-identical before/after the re-run |
| checks.py | PASS — incl. `TOPSTRIP width 584.5 limit 1774` and `TOPSTRIP gap to WEEK VAN 25.1 min 20` |
| freeze.py baseline (core self-reproduction) | 8/8 SVGs byte-identical; core integrity intact (shipped core SVGs re-hashed unchanged) |
| freeze.py diff core vs edition, `--strict-cjk` | rc=1 (tool fails on ANY added CJK). Detail: added CJK = 9, **all U+3000** (2 on p1, 1 on each other page); added Latin = 447 — was 446 in R3; the +1 is exactly the fix: p4 added string `tegen José Marques (vrijdag 18` (verified in my `freeze-diff.json`) |
| p8.py extract (edition P8) | noted set 150/150 |
| p8.py compare vs core | CLEAN, missing=[], extra_count=0, **keydiff=[137, 138]** exactly as sanctioned |
| occlusion_audit.py | selftest OK (all 6 planted classes fired); real run (no `--selftest` — that flag runs ONLY the selftest): **0 flags**; core 0; NEW vs core 0 |
| boxtitle_check.py | 25 titles, 233 body lines, **0 DEFECT, 1 OBSERVE** (P4 `SPEELRONDE 16: NOG ONBEKEND` +40.5 px, inherited from core, core=40.5) |
| spill_sweep.py | 26 boxes, **0 SPILL, 73 OBSERVE** |
| pdftotext print vs web | **byte-identical, 52,860 B**, plain AND `-layout` (FIX2 was 52,861 B — 1 B fewer from ê→e, as expected) |
| pdfinfo | both PDFs 8 pages, 1462.5 × 2025 pt |
| style_check.py (print PDF + svg/) | rc=0; min font p1–p7 11.62 pt, p8 10.12 pt; badges 144 (A2 44 / B1 71 / B2 29), 0 mismatches; CJK in visible text 0 |
| pdf_edge_scan.py | 8 pages, **0 TOUCH, 0 NEAR** |
| D2 scan (d2-scan v2, FIX3's script, re-run) | print **0**, web **0** adjacencies, 0 SPACE verdicts; core-print 69 (reference only, the core's Chinese layer) |
| P8 last baseline (measured, SVG max non-footer text y) | **2551.30** (`38. stembus — stembus = ballot bus`); PDF span origin 1913.48 pt = 2551.30 × 0.75; footer clearance 44.70 px — identical to R3 |
| Printed keys in print PDF (pdftotext) | answer numbers 1–150 all present, missing=[] |
| Web PDF slimming check | text layer present (pdftotext 52,860 B, byte-identical to print); 8 JPEG images (pdfimages -list: 8 image XObjects, all jpeg/DCTDecode, 1 per page); all 8 cards rendered from the WEB PDF viewed clean; photos render properly with no visible compression degradation |
| Raw vs slimmed pdftotext | raw-print vs slimmed-print byte-identical, plain AND `-layout`; raw-web vs slimmed-web byte-identical, plain AND `-layout` (raw PDFs from the FIX3 scratch dir) |
| Model text word count | **98 words** (recounted by me; task asks 80–100) |
| Weekday check (`date -d`, Europe/Amsterdam) | all weekday labels re-verified by me: 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 13 Sun, 12 Sat, 7 Mon, 4 Fri, 24 Thu, 2 Wed, 1 Tue, 30 Nov Mon, 23 Nov Mon, 20 Nov Fri, 17 Nov Tue, 12 Nov Thu, 10 Nov Tue, 1 Nov Sun, 3 Jan 2027 Sun, 4 Jan 2027 Mon, 28 Feb 2027 Sun, 1 Jan 2027 Fri, 1 Sep 2027 Wed, 19 Dec 1843 Tue |
| Exercise counts | EXERCISE lines 142 + MATCH pairs 8 = 150; answers list 1–150 continuous; by page 10/18/18/18/18/18/12/38; levels A2 47 / B1 71 / B2 32 (registry) |
| ABSTRACT.txt | English, single line, no ASCII double quotes; all facts true per content (Buma 17 Dec, Top 2000 Mon 14 Dec, round 17, Serious Request Arnhem, fatbike 14, Senate Tue 15 Dec, 150 exercises A2–B2) |

## 5. My own full 150-key token-aware key-in-article check

R3's script (`keycheck_r4.py`, my copy in my scratch, re-run on the
FIX3 text.md — not R2's, not the builder's):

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
2. **keydiff=[137, 138]** — CONFIRMED. p8 compare CLEAN, keydiff
   exactly [137, 138]; no other keydiff.
3. **Q59 / Q46 / Q85 / Q45** — all CONFIRMED independently (§5 above).
4. **5 TO-FILL inherited from core, verbatim, unfilled** — CONFIRMED:
   Top 2000 top 10 (P3, "je leest hem in VOL.9"), round-16 results
   (P4 box + English notice), full Top 2000 list Mon 14 Dec (P1/P3/P7
   preview), Belastingplan Senate vote Tue 15 Dec (P1/P6/P7 preview),
   reader letters + best P8 texts (P2 EN JIJ? / P7 BRIEVEN VAN LEZERS,
   Joris example + disclosure). None filled, none invented.
5. **Slimmed PDFs** — CONFIRMED non-defect. Web PDF thoroughly verified
   (§4 web-PDF + raw-vs-slimmed rows): text layer byte-identical to
   print, 8 JPEG images, all 8 cards viewed clean, photos clean,
   answers 1–150 present.
6. **spill 0 SPILL** — CONFIRMED. The `lijnnummers IC, ICD en S.` line
   sits **inside** the WIST JE DAT? box. 2× crop
   (`crop-p2-wistjedat.png`) confirms: the line is inside the shaded
   box with clear space below it, then blank paper, then the EN JIJ?
   box. 0 SPILL is correct, not a miscount.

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
  (past the box edge onto blank paper, no overlap). The FIX3 fix reads
  correctly in the darts paragraph with no reflow damage. Round-16
  TO-FILL box with English notice present; photo + caption correct;
  exercises 47–64 fit.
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
  rule; Q150 shows only its note by design.

## 8. Content notes (checked, no defect)

- Full text read: Dutch spelling/punctuation, English glosses read as
  natural English; no Chinese in visible text (style_check: 0 — the 7
  CJK characters in text.md are the frozen Q150 key
  `（开放题，范文如下）`, never printed); no internal labels, week codes
  or language codes in the printed pages (the single `2026-w51` hit in
  text.md is the standard export header line); no invented
  polls/quotes/accounts — every fact is the core's (freeze diff: only
  the English explanation layer added, plus the one-word fix).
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
- Kinsoku sweep: not applicable (en-reader edition, no Japanese text).

## 9. Issues found

None.

**Verdict: FINAL — 0 issues.**
