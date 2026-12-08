# WEEKLY-KIT — 2026-w51-ja-nl (VOL.8, Dec 14–20, 2026)

Japanese-target edition for DUTCH readers. Fan-out of `core-ja`
(round-7 independent proofread FINAL, 0 issues — cascade re-fan-out
2026-12-07 from the FIXED core; see `FIX-LOG.md` §8–10). Target-language content
(Japanese articles, headlines, exercises) byte-identical to the core;
explanation layer (glosses, exercise instructions, P8 answer notes,
F-MAIL) fully in Dutch.

## Deliverables (SHA-256 + size)

| File | Bytes | SHA-256 |
| --- | --- | --- |
| `Lucerna-VOL8-ja-nl.pdf` (print) | 799,276 | `f3a317c22aa6a0c83ad9228f51d06f597533af6a4dec8cf7386159350239e953` |
| `Lucerna-VOL8-ja-nl.web.pdf` (web) | 2,364,453 | `60f867035e817bcdc8875bde04a350074e5fd0214fdaa44f297cc9a6ea581b48` |
| `2026-w51-ja-nl.text.md` | 54,214 (3,848 lines) | `b5abe78eda70bcb8e1db41b8cb81af7a138c6020c6b6dc23bbabe1e95a5c1ea8` |
| `ABSTRACT.txt` | 238 | `3033dd21281c5a8a1a057a0934ac231c4e05641262f3dc6f2029f3f131086fcc` |

Print PDF: 8 pages, 1462.5 × 2025 pts, <1 MB target ✓ (JPEG passthrough +
A4×150 q80 via wired `tools/run_build.py`). Web PDF: 52,044 text bytes,
real text layer ✓ (<7 MB). `pdftotext` print vs web byte-identical in
both plain (52,044 bytes) and layout (107,245 bytes) modes.

ABSTRACT.txt (Dutch, single line, practice framing):
"Lucerna Japanese Weekly VOL.8: leer Japans op A2–B2 met 150 oefeningen —
het boxoffice-record van VIVANT, de Geminiden-meteorenregen, de kanji van
het jaar, de M-1-finale, de ekiden in Kyoto en de renteverhoging van de
Bank of Japan."

## Registry

TOTAL 150 exercises — A2 48 / B1 75 / B2 27; by page {1:10, 2:18, 3:18,
4:18, 5:18, 6:18, 7:12, 8:38}; model text 166 chars. 8 pages.

## Gates (all green unless noted)

| Gate | Result |
| --- | --- |
| `run.py` TOTAL / warnings | 150; 0 FLOW OVERFLOW / 0 HEAD TOO WIDE / 0 OPTION TOO WIDE / 0 MATCH RIGHT |
| `ja-core-checks.py` | PASS (8 golden phrases, KINSOKU [], P6 chart rects verified) |
| `ja-core-bandscan.py` | PASS (collisions ok ok; chart labels clear of bars) |
| Freeze baseline | 8/8 SVGs byte-identical |
| Freeze diff | adjudicated (see below) |
| `p8.py extract` | 150/150 |
| `p8.py compare` vs core | CLEAN; keydiff [137, 138, 139, 140] — E-section translation items, expected (keys are the Dutch model translations; same as W50 precedent) |
| Occlusion audit | 0 flags (selftest OK) |
| Spill sweep | 0 SPILL (35 boxes, 111 OBSERVE) |
| Boxtitle check | 0 DEFECT, 0 OBSERVE (41 titles, 494 lines) |
| `verify_fanout.py` | OK: 0 problems (frozen literals 685 distinct / 1325 total; edition literals 906 distinct; no old string survives; no marker chars remain) |
| P8 last baseline y (key 150) | **2472.3** (guide 2560, margin +87.7; flow-bottom headroom +67.7; no pile-up; core 2381.3; pre-fix 2553.3 with 6-key pile-up) |
| D2 spaced junctions (min ink gap) | **−1.00px**, 22 sub-zero of 243 — better than the FINAL core (−1.40px, 40 of 220); sub-zero readings are frozen-Japanese junctions inside the ~1.4px PIL-vs-renderer noise floor proven by the core. P4 band `高校駅伝と|J1` gap 0.00px, identical construction in the core, zoom-verified clean. |
| `pdftotext` print vs web | byte-identical (plain + layout) |
| Visual inspection | all 8 cards inspected full-page + P4 band / P8 bottom zoomed |
| Proofread round 1 | **NOT FINAL — 1 issue** (see `proofread-round1.md`): P1 photo caption mismatch, core-inherited, frozen |
| Proofread round 2 (cascade) | **FINAL — 0 issues** (see `proofread-round2.md`): both core fixes verified in the rendered product; all gates re-run green |

## Freeze-diff adjudication (core SVG vs edition SVG)

TOTAL added CJK 12; added Latin strings 424. Per page added CJK:
p1 {U+3000:1, 興:1, 収:1}; p2 {U+3000:1}; p3 {}; p4 {U+3000:1};
p5 {U+3000:1}; p6 {U+3000:2}; p7 {U+3000:2, 週:1}; p8 {U+3000:1}.

- U+3000 ×9: full-width spaces in Dutch furniture (footer, band
  subtitles, P7 box titles, P8 header) — same class as W50's U+3000 ×10.
- 興 +1, 収 +1 (p1): the core's P8 match note itself wrote the headword
  in simplified Chinese (`兴行收入＝ 电影票房收入。`); the fan-out
  corrects it to Japanese traditional `興行収入` (兴→興, 收→収).
  Verified: ED `興行収入` ×4 vs CORE ×3; ED 兴 ×0 vs CORE ×1.
- 週 +1 (p7): the P7 error-clinic Dutch note quotes `«来週»`
  (`Met «来週» gebruik je de toekomende tijd.`); Chinese removals
  account for 来 netting −2. No Chinese explanation residue added.
- Latin 424 vs W50's 418: the Dutch explanation layer; +6 is the
  expected direction (longer W51 P8 notes, extra P7 quotes).

## TO-FILL slots (5 — boxed, unfilled, nothing invented)

1. P3 — 今年の漢字 winning kanji (announced Mon Dec 14, Kiyomizu-dera;
   bridge in P3 feature + sentence in P7 kanji box).
2. P3 — 紅白曲目 (song list).
3. P4 — 高校駅伝 winners, men + women (races Sun Dec 20).
4. P5 — M-1 winner (final Sun Dec 20, 18:30).
5. P6 — 日銀 decision result (meeting Thu Dec 17–Fri Dec 18).

## Build notes

- Built with `tools/venv/bin/python` only (`run_build.py` wired path:
  scratch copy → run.py + render.py → JPEG passthrough A4×150 q80 +
  font dedup). Web PDF via `tools/webpdf.py`. `.text.md` via
  `export_textmd.py` from page SVGs.
- First build found a P8 overflow (6 FLOW OVERFLOW, col 3, y up to 2569;
  keys 145–150 piled at y=2553.3). Fixed by shortening 14 Dutch P8 notes
  (notes affect only the P8 answers list, never exercise layout); rebuild
  clean, 0 overflow, flow ended y=2488 (bottom 2540). See `FIX-LOG.md`.
- Render-lock incident during build 1: another agent's cleanup removed
  the lock mid-build; the orphaned `run_build.py` still finished
  (slim PDF 801,109 bytes, superseded by the fixed build). Build 2 used
  a guarded release (remove lock only if `owner.txt` still names own tag).
- Scratch: `goals/lucernaread-social-media-operations/hidden_files/w51/
  scratch-fanout-ja-nl-dec07/` (translations, verify/fix scripts, logs,
  QC crops, run/build logs).
- **Cascade re-fan-out 2026-12-07** (core-ja round-7 FINAL): re-applied
  the translation table in two passes (pass 1 first-order pairs, pass 2
  scoped P8 shortenings) to a stage copy of the FIXED core; staged diff
  vs the shipped edition was exactly the two fixes (content12.py:122
  caption, CREDITS.md phrase, cropped kiyomizu asset) — no other core
  drift. Only `p1-hyoushi.svg` + `p3-bunka.svg` changed on rebuild;
  print 799,276 B / web 2,364,453 B; all gates re-run green; self-proofread
  round 2 FINAL, 0 issues. Scratch:
  `goals/lucernaread-social-media-operations/hidden_files/w51/
  scratch-cascade-ja-nl-dec07/`. See `FIX-LOG.md` §8–10.

## Files in this edition dir

`*.py` sources (content12/34/56/7/8, run, render, bslib4, svglib,
translations applied), `svg/` (8), `cards/` (8), `assets/` (5, from
core), `Lucerna-VOL8-ja-nl.pdf`, `Lucerna-VOL8-ja-nl.web.pdf`,
`2026-w51-ja-nl.text.md`, `ABSTRACT.txt`, `WEEKLY-KIT.md` (this file),
`proofread-round1.md`, `proofread-round2.md`, `FIX-LOG.md`.
