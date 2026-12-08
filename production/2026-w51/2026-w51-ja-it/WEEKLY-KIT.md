# WEEKLY-KIT — 2026-w51-ja-it

Japanese-target edition for ITALIAN readers. VOL.8, issue Dec 14–20,
2026. Fan-out build, 2026-12-07.

## §1 Source and final status

- Source: `production/2026-w51/core-ja/` — Japanese core, round-7
  independent proofread FINAL, 0 issues. Target-language content
  (Japanese articles, headlines, exercises) is byte-identical to
  the core; the explanation layer (glosses, exercise instructions,
  P8 answer notes, F-MAIL) is fully in Italian.
- **Cascade (2026-12-07):** re-fan-out from the FIXED core-ja
  (round-7 FINAL) — the P1 cinema caption fix (`映画館の客席` →
  `映画館の外観。`) and the Kiyomizu watermark crop (960×720 →
  960×668). Full record in `FIX-LOG.md`. The edition was rebuilt
  cleanly via `tools/run_build.py` (run+render+slim+dedup) under the
  render lock; no manual card/PDF copy.
- Core render r3 (2026-12-07): print `Lucerna-VOL8.pdf`
  15,070,745 bytes, SHA-256
  `c7eda4528136cef8c44cbf584c156e4c72b331a4ad4090b3801d299a19b3f89a`;
  web `Lucerna-VOL8-ja-web.pdf` 2,639,169 bytes, SHA-256
  `0c9ccfb5e8d2a28f5bba251205304a17e0ce6fec9e4c389df485d7d4e39a3582`,
  49,792 text bytes. Fixed core (round-7 FINAL): print 930,374 B,
  SHA-256
  `1c5d6e60350f0652275f269232ced38d27e68f2ab8e9252f9fb3c641b76c1b2c`;
  web 2,626,490 B, SHA-256
  `989f5da1ba4330770be22adf1bda16bec5cf2b3ec9f6bb585fd98ff5c38bab99`.
- This edition: self-proofread round 1 (see `proofread-round1.md`),
  **FINAL — 0 issues**; independent round 2 FINAL — 0 issues; cascade
  self-proofread round 3 (see `proofread-round3.md`),
  **FINAL — 0 issues**.

### Deliverables (all in this directory)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-JA-IT.pdf` (print) | 796,152 | `e00354c2a1b644fee8e3761e48df5dcc4839c6656643f7d34d5dfdaceb7071cb` |
| `Lucerna-VOL8-JA-IT-web.pdf` (web) | 2,361,859 | `6e655941f48cc43b1a7c42336704ba8986dafd7f256297202586ba56892461e3` |
| `2026-w51-ja-it.text.md` | 54,646 | `1a76caacc4d6717f404c6d45889837e7b8e3328cb2a252707fa1caa4d5995eec` |
| `ABSTRACT.txt` | 491 | `25dabf62f50e72ba75c791ad35b296c7d1c6c4708d351acebaec6789a65379e7` |

- Print PDF: 8 pages, 1462.5 × 2025 pts, real text layer
  (pdftotext 52,557 bytes). JPEG passthrough + A4×150 q80 via
  `tools/run_build.py`; 796,152 bytes < 1 MB target. (Raw render.py
  output was 14,896,081 bytes.)
- Web PDF: 8 pages, real text layer (pdftotext 52,557 bytes,
  byte-identical to the print PDF's text). Built with
  `tools/webpdf.py` from the final SVGs.
- `.text.md`: 3,838 lines, exported from the production source
  (never from the PDF).
- ABSTRACT.txt: Italian, single line, practice framing.
- Registry: TOTAL 150 (A2 48 / B1 75 / B2 27; per page
  10/18/18/18/18/18/12/38). Types (Italian labels): completamento
  50, scelta multipla 51, abbinamento 12, formare una frase 8,
  vero o falso 11, cloze 13, traduzione 4, scrittura 1. Model text
  166 characters. MCQ balance: 51 three-option (A 17 / B 17 /
  C 17); 13 two-option (A 7 / B 6).
- TO-FILL: 5, all boxed and unfilled (P3 kanji, P3 Kōhaku songs,
  P4 ekiden winner, P5 M-1 winner, P6 BOJ decision).
- P8 last printed key baseline y = 2514.9 (guide 2560; SVG `<text y>`
  and PDF span origins agree to 0.00 px; the gate script's
  bbox-bottom figure is 2518.4).
- D2 cross-script junctions: minimum spaced ink gap 2.4 px
  (the "___ " blanks); 0 zero-width gaps; 0 COLLAPSED-risk.

## §2 Mechanism

- Fan-out from core-ja via the W51 ja-en sibling's infrastructure,
  adapted for Italian (scratch:
  `goals/lucernaread-social-media-operations/hidden_files/w51/
  scratch-fanout-ja-it-dec07/`).
- Translation table: 250 TR entries; W50 Italian reuse from
  `scratch-ja-fanout-b/translations.json` (the only W50 table with
  `it` values) + 161 W51 NEW Italian entries. 253 unmapped
  literals are frozen Japanese target content (identical to the
  en residual set).
- Frozen-role check: 351 frozen literals, 0 changed.
- Italian furniture (from W50 ja-it): footer `Lucerna
  SETTIMANALE GIAPPONESE VOL.8 TESTI IN GIAPPONESE SPIEGAZIONI
  IN ITALIANO`; `Pagina {n} di {total}`; note prefix `Nota — `;
  P1 strip centre `毎週、日本語で　Settimanale
  日本人が読んでいる日本語を読む`; dates `14 dicembre` /
  `lunedì 14 dicembre` (lowercase weekdays); decimals with comma,
  thousands with dot; `Vedi pag. N`; typographic ' and «».
- Render: `tools/run_build.py --build <edition> --steps
  run,render` under the render lock (claimed 20:47Z, released
  after font-dedup); cards + slimmed print PDF copied from the
  build-copy into the edition dir (all 8 build-copy SVGs
  byte-identical to the edition SVGs); web PDF + .text.md built
  under a second lock claim (21:00–21:11Z), released cleanly.
  Note: the first run_build run aborted at its post-run integrity
  check because FIX-LOG.md was written into the edition dir
  during the run (my timing error — the file was added between
  run_build's before/after snapshots). The render itself had
  succeeded (cards + 797,850-byte slimmed PDF); the artifacts
  were copied out manually and verified by SVG hash match and
  by the full gate suite below. Do not write files into the
  edition dir while run_build is running.
- **Cascade rebuild (2026-12-07, 22:31–22:34Z):** re-fan-out from
  the fixed core (caption + Kiyomizu crop) via the same
  `run_build.py` path in
  `goals/lucernaread-social-media-operations/hidden_files/w51/
  scratch-cascade-ja-it-dec07/` (lock `cascade-ja-it-dec07`,
  memory available 1405 MB). This time the run completed cleanly:
  run.py exit 0, render.py exit 0, integrity "production
  unchanged (41 files re-hashed)", 8/8 build-copy SVGs matched the
  edition SVGs, cards + slimmed print PDF promoted with SHA-256
  verification (9/9 PROMOTE-OK); web PDF + `.text.md` under the
  same lock claim. New print PDF 796,152 B (raw 14,896,081 B →
  JPEG passthrough 9,585,501 B → font dedup 796,152 B). No files
  were written into the edition dir during the run — the FIX-LOG /
  KIT / proofread writes all happened after it finished.
- Tools: `tools/venv/bin/python` only.

## §3 Gates (final build — all PASS)

| Gate | Result |
|---|---|
| run.py TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE | PASS |
| checks.py (ja-core-checks) | PASS, KINSOKU [] |
| Freeze repro (rebuild SVG hashes) | 8/8 |
| Freeze diff | adjudicated: added CJK 23 (all Japanese kana/kanji/U+3000), added Latin 420 (Italian layer) — byte-identical to the original build's freeze diff |
| p8.py extract | 150/150 |
| p8.py compare vs core | CLEAN, keydiff=[137,138,139,140] (E-section stems) |
| p8 key distribution | single-letter 64, A24/B23/C17 |
| p8 answer-zone font | min 9.98 pt (floor 9.75) |
| p8 last baseline | y=2514.9 (guide 2560; SVG `<text y>` / PDF span origins; gate bbox-bottom figure 2518.4) |
| p8 level chips | A2 9 / B1 24 / B2 2 = core |
| §1.1 SVG audit | off-palette {}, VOL.8=10, paper_fills=8 |
| Spill sweep | 0 SPILL |
| Occlusion audit | 0 flags (core 0, NEW vs core 0) |
| Boxtitle | 41 titles, 478 lines, 0 DEFECT |
| Bandscan | collisions ok ok; chart labels clear of bars |
| Print/web text identity | 8/8 pages, posdiff 0, msdiff 0; pdftotext 52,557 B both, identical |
| D2 junctions | 0 COLLAPSED-risk; min spaced gap 2.4 px; 0 zero-width |

## §4 Fix records

Full record in `FIX-LOG.md`. Summary:

1. **P8 answer notes overflow (build 1):** `flow[P8-keys]` ended
   y=2569 vs bottom 2540. Shortened 15 Italian P8 notes to one
   line each (verified with `svglib.wrap()`). Build 2:
   `flow[P8-keys]` ends y=2444, zero overflow. Deliberately not
   shortened: #133/#135/#136 (long frozen Japanese keys) and
   #137/#139/#140 (E-section keys kept identical to P7 quotes).
2. **P7 error-clinic note (build 1):** the い-adjective note
   wrapped to 2 lines, pushing P7 col3 to 1820.46 and the teaser
   to 2580.46. Shortened to "Unisci gli aggettivi in い con て."
   Build 2: P7 col3 1793.94, teaser 2553.94 — exactly the core
   values.
3. **P8 cross-reference form (build 2 review):** unified
   "Vedi pagina 3" → "Vedi pag. 3"; all four P8 cross-references
   now "Vedi pag. N". Build 3 clean.
4. **Not a defect:** P1-geminids ends 8 px past its nominal
   bottom in the core too (identical Japanese content).
5. **Not a defect:** D2 junction-scan negatives adjudicated
   (see `FIX-LOG.md` and `proofread-round1.md` §6).

## §5 Proofread record

- Round 1 (self, 2026-12-07): `proofread-round1.md` —
  facts re-checked against fresh sources (VIVANT, M-1, BOJ,
  Chiikawa — all confirmed); 20 weekdays verified with
  `date -d` (Asia/Tokyo); all 150 keys re-derived/compared;
  all 8 cards visually inspected; TO-FILL counted (5);
  D2 junctions adjudicated; Italian layer swept.
  **Verdict: FINAL — 0 issues.**
- Round 2 (independent, 2026-12-07):
  `proofread-round2-independent.md` — **FINAL — 0 issues**
  (but it still carried the P1 caption defect, which is why the
  cascade + this round 3 exist).
- Round 3 (self, cascade re-check, 2026-12-07):
  `proofread-round3.md` — both cascade fixes verified in the
  cards, SVGs, and both PDF text layers (caption `映画館の外観`,
  `客席` 0×; Kiyomizu photo viewed at 2×, watermark gone); all 8
  cards re-inspected; exercises spot-checked against the P8 keys;
  weekdays re-verified with `date -d`; TO-FILL counted (5);
  freeze diff byte-identical to the original build's.
  **Verdict: FINAL — 0 issues.**

## §6 Reproduce

```sh
S=/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-cascade-ja-it-dec07
ED=/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-ja-it
PY=/home/hatch/workspace/weekly-git/tools/venv/bin/python
# rebuild SVGs from the edition sources (scratch copy only)
$PY $ED/run.py   # TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE
$PY $ED/checks.py
$PY $S/gates_w51_it.py   # full gate suite; OVERALL: ALL PASS
```
(The original fan-out scratch is
`…/hidden_files/w51/scratch-fanout-ja-it-dec07/`; the cascade scratch
above holds the current run-build log, gates, and QC crops.)
