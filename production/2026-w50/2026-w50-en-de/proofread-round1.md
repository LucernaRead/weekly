# Proofread Round 1 — 2026-w50-en-de (target EN, reader DE)

- Proofreader: independent, round 1 (full proofread, SOP §8)
- Date: 2026-12-01
- Artifacts checked (SHA verified against KIT):
  - print `The-Lucerna-VOL7-en-de.pdf` — 16,978,481 B, SHA256 `2c0f72f3e13888bc2d6ef7f2531b07cbd90b578c565fff5cdd6d5328c0486897`, 8 pages
  - web `The-Lucerna-VOL7-en-de.web.pdf` — 1,747,569 B, SHA256 `06ea30d166287b3f67e69255bd7edfbafcc80b2a75dd597563f0e1102cf458c8`
  - `2026-w50-en-de.text.md` — 54,054 B, 1,333 lines, SHA256 `edf5c0963a3b82f94e26d5283d4346d68698c6b30787b3d4a1c5f9c0be4e807a`
- Core reference: `production/2026-w50/core-en/` (print SHA `d7ae494e…`, 16,972,595 B)
- Method: 150 exercises re-derived stem-by-stem; all dates re-checked with `date -d` (Europe/London); facts freshly verified against public sources; all 8 cards viewed; `.text.md` vs PDF text layer compared per page (token multiset + per-answer key/note check); mechanical gates re-run independently with the repo venv. No edition files modified; no render lock taken; `content*.py` never imported.

## Verdict: 未定稿 (NOT READY)

One blocking defect (P1 SEARCHES overflow, boxtitle_check DEFECT, regression vs core).
Per repo `AGENTS.md`, an edition needs a full independent proofread round with **zero findings**
before it can be added — this round has one finding, so the edition is not ready.

## Findings

### F1 — BLOCKING: P1 SEARCHES gloss line overflows its cream box onto white paper

- Location: P1, SEARCHES OF THE WEEK box, last line (y = 1244.0, fs 19).
- Text: `Relative Beliebtheit, keine genauen Suchzahlen.`
- Geometry (measured by `tools/boxtitle_check.py`, independently re-run):
  box x = 1439.5, w = 422.5 → right edge 1862.0; ink right = 1878.5 → **over +16.5 px**,
  past the page content edge onto the white margin. Core-en same line
  (`Relative interest, not exact search counts.`) ends at −22.0 px — a **regression vs core**.
- Visually confirmed on the P1 card and on a crop of the box bottom: the tail
  `Suchzahlen.` sits on white paper outside the beige panel.
- Same defect class as core R5-F1 (subtitle past the panel edge).
- Fix suggestion (German strings only, core English untouched): shorten the line, e.g.
  `Relative Beliebtheit, keine genauen Zahlen.` (verify ink ≤ 1862.0), or wrap it to two lines.
- Gate: `boxtitle_check` 1 DEFECT / 0 OBSERVE / 0 marginal (20 titles, 203 body lines).

### F2 — KNOWN, NON-BLOCKING (fill-in round): P1 IN BRIEF spill, core-inherited

- `Palace. (p. 5)` sits below the IN BRIEF box bottom: box bottom y = 2290.0, line y = 2300.4,
  **+10.40 px**. `spill_sweep.py` re-run on this edition: 1 SPILL, 152 OBSERVE.
- Verified identical in core-en (spill_sweep re-run on core-en: same box, same line, same
  +10.40 px at y = 2300.4). Core-origin, listed for the fill-in round, does not block sign-off.
- Visually confirmed on the P1 card crop: the line sits on white paper below the box,
  above the German instruction line.

### O1 — Observation (non-blocking, wording nit): Q86 answer note

- `(benachteiligte Schüler: 63 % im Standard)` — `im Standard` is terse/odd German;
  understandable, but `63 % erreichen den Standard` would read better. Fix only if the
  P8 notes are touched anyway; not a defect on its own.

## Gates (independently re-run)

| Gate | Result |
|---|---|
| freeze repro (edition determinism, `run.py` in scratch copy) | **8/8 MATCH** |
| freeze diff core → edition | CJK +20 (all U+3000), Latin +292 — matches KIT |
| p8 extract | noted set **74/150** |
| p8 compare vs core | **CLEAN**, missing=[] extra=0 keydiff=[150] (Q150 key translated, expected) |
| occlusion audit | **0 flags** (selftest OK: all planted classes fired) |
| boxtitle_check | **1 DEFECT** (F1) — FAIL |
| spill_sweep | 1 SPILL (F2, core-identical), 152 OBSERVE |
| print vs web text layer | default-mode `pdftotext` byte-identical, 48,604 B each; layout mode also identical (103,385 B) |
| P8 min font (PyMuPDF, p. 8) | **11.25 pt** overall and answer-zone (target 11.25, floor 9.75) |
| P8 model text | **97 words** (target 80–100) |
| Answers registry | 1–150 continuous; levels A2 59 / B1 67 / B2 24 (matches KIT) |
| `.text.md` vs PDF text | per-page token comparison clean after furniture/labels; all 150 keys present in PDF; masthead date line present in text layer as letter-spaced glyphs (`W E E K O F …`, extraction artefact, same in core) |
| Dates (`date -d`, Europe/London) | all weekdays match: 2026-12-07 Mon, 12-13 Sun, 12-12 Sat, 12-06 Sun, 12-18 Fri, 12-21 Mon, 12-23 Wed, 12-25 Fri, 12-24 Thu, 11-24 Tue, 11-25 Wed, 11-27 Fri, 11-28 Sat, 11-29 Sun, 11-30 Mon, 11-23 Mon, 11-21 Sat, 2027-01-04 Mon, 01-05 Tue, 01-06 Wed, 01-03 Sun, 12-11 Fri, 12-14 Mon, 11-06 Fri |
| Visual check (8 cards) | P1: F1 + F2 visible; P2–P8 clean, no overflow/overlap |
| TO-FILL T1–T4 | 4/4 present verbatim in `.text.md` and on the pages |

## Content verification (summary)

- **150 exercises re-derived stem-by-stem**: all keys consistent, including matching-letter
  sets (P2 24–27, P3 38–41, P4 56–59, P5 74–77, P8 141–144), arithmetic (700,000/7 = 100,000/day;
  practice bill 80+63 = 143/mo → £1,716/yr; +26% ≈ £37/mo → £180/mo).
- **Facts freshly verified 2026-12-01 against public sources** (no discrepancies): SPOTY
  (Sun Dec 13, 17:45 GMT, Salford; shortlist Mon Dec 7; 5 of 9 awards public vote; new Men's
  Footballer of the Year; Kane Ballon d'Or); contenders (Hunt 4 Europeans golds; Kerr mile WR
  3:42.66; Weston double Winter Olympic gold; McIlroy 2026 Masters, second straight green jacket);
  Strictly (semi-final Sat Dec 12; Musicals Week Dec 5; Blackpool Nov 21, 39/40 Jive; Lacey Turner
  favourite); I'm a Celebrity s26 (started Mon Nov 16; final listed Mon Dec 7, ITV unconfirmed;
  first eviction Mon Nov 30); Nations Championship final (France 40–34 South Africa, Sun Nov 29,
  Twickenham; all six finals-weekend results); WWC 2035 (confirmed Mon Nov 23, sole bid, 48 teams,
  104 matches, 19 venues, FIFA 4.3/5); Matchweek 15 (all 10 fixtures + kickoffs); darts
  (Dec 11–Jan 3, Great Hall, 128 players, £5m/£1m); Christmas No. 1 (75th; chart week Dec 18–24;
  revealed Christmas Day; Rodrigo No. 8 debut; Wham! favourite); Bake Off s17 (Moyin Odeniran won
  Tue Nov 24); cinema (Wicked: For Good £7.7m second weekend; Zootropolis 2 £6m, +67% on first
  film); Ofgem (+26% cap from 1 Jan 2027, £1,723 → £2,166; £100 payment, ~20m households, bands
  A–D); curriculum (unveiled Mon Nov 30; daily reading-for-pleasure; Year 8 check; 80% target;
  75% in 2026, 81% vs 63% gap); Poundland (administration Wed Nov 25, AlixPartners, ~600 shops);
  trains (new timetable Sun Dec 13, 700,000+ extra seats/week); Royal Mail last posting dates
  (2nd Class Dec 18; Tracked 48 Dec 19; 1st Class/Tracked 24 Dec 21; Special Delivery Dec 23);
  school holidays (most England/Wales break up Fri Dec 18, back Mon Jan 4 2027); John Lewis
  advert "Gloria and Pickles" (launched Nov 3).
- **Golden sentences**: all 8 verified verbatim against the articles (P1, P2, P3×2, P4, P5, P6×2).
- **Cross-references**: IN THIS ISSUE page refs, IN BRIEF (p. 4)/(p. 5), "Page 5 has the
  dancers/darts", P3 COMING SOON dates, P4 MATCHWEEK 15 box vs article, P6 chart vs article,
  P7 NEXT WEEK / Readers' Corner — no pointer errors.
- **German explanation layer**: no English residue. Footers `Seite N von 8` on all 8 pages;
  section instructions German; all 150 P8 answer notes German; glosses German; Readers' Corner
  + example-letter disclosure German; `Optionen:`; no `Note:` / `Page N of 8` / `English Weekly`
  residue. Remaining English is quoted terms being glossed, the English answer text itself, or
  frozen core content (SAY IT strips, P7 word-example sentences) — as designed.
- **P8 answers**: registry dump holds a note for all 150 answers; the rendered page shows notes
  for the same 74 as core-en (identical noted set) — established convention, identical in core,
  not a defect. All 150 keys present in the PDF text layer.
- **VOL.6 promise**: verified against W49 core-en text — VOL.5 promised real letters from VOL.6;
  none arrived by press time; W49 kept the promise open and printed the editor example letter
  with disclosure; W50 rolls the promise to VOL.8. Consistent.

## Known adjudicated items (not findings)

- TO-FILL T1–T4 kept verbatim (fill-in round is separate; en core was finalized before fill-in).
- Q149 `See you tomorrow!` — `tomorrow`/`soon` both fit (soft ambiguity, recorded in core KIT).
- P8 Q82 £1,716 distractor is by design (practice-bill arithmetic).
- F2 P1 IN BRIEF spill (see above): core-inherited, fill-in round.
- KIT count note (not an edition defect): KIT says `85th x6`; actual count is **5** in both
  `.text.md` and the PDF text layer (article ×2, Q47, Q52, P7 golden sentence). `86th` 0.
  The KIT count is off by one; the edition is internally consistent.
- No `TODO`/`FIXME`, no `Note: Note` in `.text.md`. `VOL.7` ×3 in `.text.md`.

## Scratch / evidence

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-de-round1/`
— `p8-extract.log`, `p8-compare.log`, `freeze-diff.log`, `freeze-diff-de.json`,
`occlusion.log`, `occlusion-de.json`, `boxtitle.log`, `2026-w50-en-de.json` (boxtitle),
`spill.log`, `spill-core.log`, `freeze-repro.log`, `print.txt`, `web.txt`,
`print-default.txt`, `web-default.txt`, `core-fanout.diff`, `added.txt`, `removed.txt`,
`qc-p1-searches-overflow.png`, `qc-p1-inbrief-spill.png`, `repro-de/` (freeze repro copy).
