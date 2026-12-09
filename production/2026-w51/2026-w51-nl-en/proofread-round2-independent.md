# Proofread round 2 (independent) — 2026-w51-nl-en

- Agent: independent proofreader (round 2), dispatched 2026-12-09
- Material: edition dir `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-nl-en`
  (build 2, after F1/F2 gate fixes); core-nl read-only, untouched.
- Method: full read of the exported `2026-w51-nl-en.text.md` (1,355 lines);
  all gates re-run from scratch (not trusted from builder logs); own
  full 150-key token-aware key-in-article check (script in my scratch
  dir); all 8 pages viewed as 144 dpi cards rendered by me from the
  final WEB PDF; 2× crops of the P2 WIST JE DAT box and the P4
  SPEELRONDE 16 title; PDF span-overlap scan of both PDFs.
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-en-r2-dec08/`
  (`keycheck_r2.py`, `keycheck_r2.log`, `keycheck_r2_p8.log`,
  `freeze.log`, `p8-compare.log`, `p8-extract.log`, `occlusion.log`,
  `boxtitle.log`, `spill.log`, `style.log`, `edge.log`, `print.txt`,
  `web.txt`, `card-web-*.png`, `crop-p1-topstrip.png`,
  `crop-p2-wistjedat.png`, `crop-p4-speelronde16.png`).

## 1. SHA verification (recomputed with sha256sum — all match)

| file | bytes | sha256 | expected |
|---|---|---|---|
| `2026-w51-nl-en.text.md` | 55,681 (1,355 lines) | `62fb3a0f71a227a56eb724affd543feb3affa82b58d4ee5fd5604d1fa7bfc7bd` | match |
| `Lucerna-VOL8.pdf` (print, slimmed) | 406,561 | `ff3d702cb28085d663c8de06f7fab2006ac7a2a13e91a1bea9dedfc4ad79c718` | match |
| `Lucerna-VOL8.web.pdf` (web, slimmed) | 431,981 | `c05e5eb3b644ee481f60d21f5636bcc6be3034aa99900b3703ef5814d3f4d0fb` | match |
| `ABSTRACT.txt` | 485 | `acc823761c375c5d9f7d88a43778cca71102632374908fc050b4594d495cbf24` | match |

## 2. Gates re-run (all from scratch)

| gate | result |
|---|---|
| freeze.py diff core vs edition, `--strict-cjk` | rc=1 (tool fails on ANY added CJK). Detail: added CJK = 9, **all U+3000** (2 on p1, 1 on each other page); added Latin = 446, all English explanation layer. This is exactly the adjudicated U+3000-only pattern (see §4 item 6 / coordinator note). No added CJK letters/ideographs. |
| p8.py compare vs core | CLEAN, missing=[], extra_count=0, **keydiff=[137, 138]** exactly as sanctioned |
| p8.py extract (edition P8) | noted set 150/150 |
| occlusion_audit.py | selftest OK (all 6 planted classes fired), **0 flags**; core 0; NEW vs core 0 |
| boxtitle_check.py | 25 titles, 233 body lines, **0 DEFECT, 1 OBSERVE** (P4 `SPEELRONDE 16: NOG ONBEKEND` +40.5px, inherited from core, core=40.5) |
| spill_sweep.py | 26 boxes, **0 SPILL, 73 OBSERVE** |
| pdftotext print vs web | **byte-identical, 52,865 B**, plain AND `-layout` |
| pdfinfo | both PDFs 8 pages, 1462.5 × 2025 pt |
| style_check.py (print PDF + svg/) | rc=0; min font p1–p7 11.62pt, p8 10.12pt (above 9.75 floor); badges 144 (A2 44 / B1 71 / B2 29), 0 mismatches; CJK in visible text 0; `covers` ×1, bare `cover` 0; `Page N of 8` ×8 |
| pdf_edge_scan.py (web PDF) | 8 pages, **0 TOUCH, 0 NEAR** |
| P8 last baseline (measured, not flow cursor) | SVG max non-footer text y = **2551.30** (`38. stembus — stembus = ballot bus`); PDF span origins 1913.47 pt = 2551.30 × 0.75. Same as core. Footer clearance 2596 − 2551.30 = 44.70px |
| Printed keys in print PDF (pdftotext) | answer numbers 1–150 all present, missing=[] |
| Model text word count | **98 words** (recounted) |
| Weekday check (`date -d`, Europe/Amsterdam) | all weekday labels verified: 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 13 Sun, 12 Sat, 7 Mon, 4 Fri, 24 Thu, 2 Wed, 1 Tue, 30 Nov Mon, 6 Sun, 11 Fri, 8 Tue, 20 Nov Fri, 23 Nov Mon, 10 Nov Tue, 12 Nov Thu, 17 Nov Tue, 3 Jan 2027 Sun, 4 Jan 2027 Mon, 28 Feb 2027 Sun, 1 Sep 2027 Wed, 1 Jan 2027 Fri, 19 Dec 1843 Tue |
| Exercise counts | EXERCISE lines 142 + MATCH pairs 8 = 150; answers list 1–150 continuous; by page 10/18/18/18/18/18/12/38; levels A2 47 / B1 71 / B2 32 (registry) |
| ABSTRACT.txt | English, single line, no ASCII double quotes; all facts true per content (Buma 17 Dec, Top 2000 Mon 14 Dec, round 17, Serious Request Arnhem, fatbike 14, Senate Tue 15 Dec, 150 exercises A2–B2) |

## 3. My own full 150-key token-aware key-in-article check

Builder's three-way (c) covered only 64 sentence-completion keys. I ran
my own check over **all 150 keys** (`keycheck_r2.py`): keys parsed from
the Answers appendix; stems walked in order to resolve letter keys to
option/statement/term text; token-aware (whole-token, lowercased,
diacritics kept); page-aware (Q1–112 against their own page; Q113–150
against the whole issue, since P8 tests P1–P7 content). Two corpora:
strict (excludes exercise stems, gloss lines, word-box lines) and loose
(everything before the Answers appendix).

- Q1–112 (own page): 91 fully grounded on the strict corpus; 3 more
  grounded in the loose corpus (Q19 `staking`, Q28 term `de staking`,
  Q74 `doneren` — all visible in the printed gloss lines on their page);
  18 remaining are adjudicated classes, each verified individually:
  compound (`kunstwerken` inside `lichtkunstwerken`, Q31/Q122),
  cross-page fact (Q32 Deventer — fact on P2, exercise on P3; Q45 `34`
  — `34e editie` on P2, exercise on P3), numeral-for-word (Q33 `20` for
  `ruim twintig jaar`), ordinal token (`28` as `28e`, Q43), grammar
  production from a stem-given infinitive (Q39–42 present perfect,
  Q59 `scoorde` ← `scoren`, Q76/77/79 `winnen/kijken/delen`),
  computed (Q46 `1981` = 2000−19; Q85 `70` = 41+29, chart sums 41+29+18+12=100),
  function word inside a true/false statement (Q61 `heeft`, Q80 `dit`),
  stem-given word (Q97 `besloot`).
- Q113–149 (whole issue): 35 fully grounded on the strict corpus;
  2 adjudicated (Q122 compound as above; Q138 English `points` for
  Dutch `punten`, PSV/35 grounded on P4).
- Q150: DESIGN — frozen Chinese note by precedent; model text on P8.
- **Total: 150/150 accounted for, 0 ungrounded keys.**
- Note: my script's answer-line regex mis-parsed Q144's key (nested
  parentheses in its note); the key letter is `b`, verified manually
  against the stem and the printed P8 key (`144. b — pepernoten-pensioen
  = pepernoten pension (a joke) b`).

## 4. Coordinator adjudication (round 1) — verified independently

1. **P4 boxtitle OBSERVE +40.5px** — CONFIRMED non-defect. 2× crop
   (`crop-p4-speelronde16.png`) and P4 card: the title runs past the
   shaded box's right edge onto blank paper; it overlaps nothing (the
   area right of the box is empty; body text below starts at the left
   margin). Geometry byte-identical to the core (core=40.5).
2. **keydiff=[137, 138]** — CONFIRMED. p8 compare CLEAN, keydiff
   exactly [137, 138]; no other keydiff.
3. **Q59 / Q46 / Q85 / Q45** — all CONFIRMED independently: Q59
   `scoorde` is the regular past tense of `scoren` (stem gives the
   infinitive on P4); Q46 `1981` = 2000 − 19 (arithmetic correct);
   Q85 `70` = 41 + 29 (chart 41/29/18/12 sums to 100); Q45 `34` = the
   `34e editie` stated on P2, exercise on P3 (cross-page, same class
   as Q32 Deventer).
4. **5 TO-FILL inherited from core, verbatim, unfilled** — CONFIRMED:
   round-16 results (P4 box, Dutch + English notice), Top 2000 top 10
   (P3), full Top 2000 list Mon 14 Dec (P1/P3/P7 preview), Belastingplan
   Senate vote Tue 15 Dec (P1/P6/P7 preview), reader letters + best P8
   texts (P2 EN JIJ? / P7 BRIEVEN VAN LEZERS, Joris example + disclosure).
5. **Slimmed PDFs** — CONFIRMED non-defect, WEB PDF thoroughly
   verified: pdftotext byte-identical to print (52,865 B, plain +
   `-layout`); all 8 cards rendered by me from the WEB PDF and viewed
   clean; photos render properly at 144 dpi with no visible compression
   degradation (Binnenhof, Westertoren, canal boat, Oranje 1912, bay,
   cyclists, books, pen); answer numbers 1–150 all present in print
   pdftotext. The slimming did not damage the published artifact.
6. **spill 0 SPILL (vs 1 SPILL in nl-ja/nl-fr/nl-es)** — CONFIRMED,
   and the edition is *cleaner* than its siblings: the `lijnnummers IC,
   ICD en S.` line sits **inside** the WIST JE DAT? box. SVG geometry:
   box rect y=644.75 h=471.0 → bottom 1115.75; line baseline y=1107.52
   (fs 21.5), identical y in core and edition; clearance ≈ 8.2px below
   the baseline, ink inside the box. 2× crop (`crop-p2-wistjedat.png`)
   confirms: the line is inside the shaded box with clear space below
   it, then blank paper, then the EN JIJ? box (top 1141.75, 26px gap).
   In the core the same line sits 7.77px *below* its box bottom (box
   bottom 1099.75) — the F2 +16px fix removed the overflow here. 0 SPILL
   is correct, not a miscount. spill_sweep on the final build: 0 SPILL.

## 5. Issues found

### Issue 1 — P1 top strip: two WEEKs printed on top of each other (DEFECT)

- **Location:** P1, top strip, baseline y=69.0 pt (SVG y=92), masthead line
  above `De Lucerna`. Present in BOTH PDFs (print and web, identical).
- **Evidence (three independent measurements agree):**
  - Visual: 2× crop `crop-p1-topstrip.png` (and the full P1 card) shows
    `REAL DUTCH, EVERY WEE[K]` colliding with `[W]EEK VAN 14 DECEMBER
    TOT EN MET 20 DECEMBER 2026` — the K of the first WEEK and the W of
    the second WEEK are overstruck; the strip reads as garbled text in
    the overlap zone.
  - PDF spans (PyMuPDF, both PDFs): `WEEK` bbox x 928.8–973.0 and `WEEK`
    bbox x 950.6–994.8 on the same baseline — **22.3 pt horizontal
    overlap**.
  - SVG arithmetic: `REAL DUTCH, EVERY WEEK` starts x=1017.8 with
    `letter-spacing="1.7"`; PIL advance width 240.6px + 1.7×23 ≈ 280px
    → ends ≈ x=1297, past the start of `WEEK VAN …` at x=1267.3.
  - Whole-document span-overlap scan of both PDFs finds exactly **one**
    overlapping pair in the entire edition: this one.
- **Root cause:** the top strip uses fixed x positions inherited from the
  core (`ELKE WEEK IN HET NEDERLANDS` x=655.9, `WEEK VAN …` x=1267.3),
  but the English reader gloss `REAL DUTCH, EVERY WEEK` (x=1017.8) is
  far wider than the core's Chinese gloss `每周一期` it replaced. In the
  core the middle gloss ends ≈54px before `WEEK VAN`; in this edition
  it runs ≈30 SVG px *past* its start. This is an en-reader fan-out
  defect, not inherited: the core is clean here, and nl-fr / nl-es have
  zero overlaps (their glosses are short); nl-en's 22.3 pt collision is
  an order of magnitude larger than the 1–2 pt CJK-adjacency artifacts
  present in the core/nl-ja/nl-de (a separate, previously adjudicated
  class — nl-en has none of those).
- **Why the gates missed it (tool gap, for the coordinator):**
  `occlusion_audit.py` TEXTX measures glyph advance widths *without*
  `letter-spacing` — without it the string ends at x≈1258.4, a false
  8.9px gap, so no flag. `checks.py`'s kicker-width assertion
  (1096.1/1774) does not catch it either. Any other edition whose
  replaced gloss + letter-spacing exceeds its fixed slot will be missed
  the same way. Suggest: teach the audit (and/or checks.py) to add
  `letter-spacing × (len−1)` to measured widths, and/or add a PDF
  span-overlap scan as a gate.
- **Fix suggestion (for the fix agent, not me):** shorten the English
  middle gloss (e.g. `REAL DUTCH WEEKLY`, or drop it and re-center the
  strip), or move the `WEEK VAN …` element right and re-center; then
  re-render, re-run all gates, and re-proofread (new round — a render
  change invalidates this round).

## 6. Card-by-card visual conclusions (144 dpi, from the WEB PDF)

- P1: **defect** — top-strip WEEK/WEEK overlap (Issue 1). Remainder of
  the page clean: masthead, headline band, lead, figures box, quiz,
  photo + caption, IN HET KORT, footer all fit, no other overlap.
- P2: clean. WIST JE DAT? box contains its last line (Issue-6 check);
  EN JIJ? box, four key words, exercises 11–28 all fit; photo + caption
  correct; footer clean.
- P3: clean. Articles, Dickens box, TOP 2000 IN CIJFERS box, photo,
  exercises 29–46 fit. Word-box wraps `stembus` to a second line —
  normal wrap, not a defect.
- P4: clean apart from the inherited, adjudicated P4 title overflow
  (past the box edge onto blank paper, no overlap). Round-16 TO-FILL box
  with English notice present; photo + caption correct; exercises 47–64 fit.
- P5: clean. Serious Request / Wrapped / Robinson article, ZO DOE JE
  MEE, EN JIJ?, bay photo + caption, exercises 65–82 fit.
- P6: clean. Chart bars match 41/29/18/12 with the practice-data
  disclaimer in both languages; fatbike box, photo, exercises 83–100 fit.
- P7: clean. Three level columns, PAS OP!, HET WOORD, BRIEVEN VAN
  LEZERS (Joris example + disclosure in both languages), photo, 8 golden
  sentences (all verbatim from this issue, translations + page labels
  correct), VOL.9 band all fit. `na 21 jaar` (A2) is consistent with
  `ruim twintig jaar` (P3).
- P8: clean. Sections A–H, Lisa passage, model text (98 words), photo,
  all 150 answers present in four columns ending 44.70px above the
  footer rule; Q150 shows only its note by design.

## 7. Content notes (checked, no defect)

- Full text read: Dutch spelling/punctuation, English glosses read as
  natural English; no Chinese in visible text (style_check: 0); no
  internal labels, week codes or language codes in the printed pages
  (the single `2026-w51` hit in text.md is the standard export header
  line, same as nl-ja's export); no invented polls/quotes/accounts —
  every fact is the core's.
- All 150 keys re-verified against stem + article fact (§3); MC options
  match article numbers/dates; past-tense / present-perfect /
  zullen / als-clause keys are grammatically correct; matching pairs
  (Q25–28, Q141–144) map correctly; translation keys Q137–140 match
  their Dutch/English source sentences.
- Golden sentences: all 8 quoted verbatim in P7 and present in their
  articles (P1 ×2, P2 ×2, P3, P4, P5, P6).
- P7 A2 `na 21 jaar` vs P3 `ruim twintig jaar`: consistent, not a defect.

**Verdict: NOT FINAL — 1 issue.**
