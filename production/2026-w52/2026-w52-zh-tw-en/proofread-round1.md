# Self-proofread round 1 — W52 zh-tw-en fan-out (builder, 2026-12-14)

Verdict: builder self-check complete, 0 findings in this rebuild.
**Not FINAL** — independent proofread still required; the builder does
not self-certify.

## Scope

- Edition `/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-tw-en/`
  rebuilt independently from the FINAL zh-tw core (round 4, 0 issues),
  which is already in zh-tw-en form; zero text changes applied.
- All 8 rendered cards viewed page by page; badge/footer pairing,
  captions vs images, charts, TO-FILL positions checked visually.
- Mechanical gates re-run in this directory (logs in
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-zh-tw-en/`).

## Checks and results

- Frozen body: 8/8 SVGs byte-identical to core; text.md byte-identical
  to core (`be28c8dc…`, 49,446 B); freeze diff +0/−0, added CJK 0,
  added Latin 0 (`--strict-cjk`).
- Exercises: registry TOTAL 150, pages 10/18/18/18/18/18/12/38,
  A2 44 / B1 74 / B2 32, MCQ A 27 / B 29 / C 23; p8 compare vs core
  CLEAN (missing [] extra 0 keydiff []), extract 150/150 — answer keys
  and P8 note-set identical to the core.
- TO-FILL: 19 markers, same positions as core (P2 ×2
  `[TO-FILL 2026-12-21]`, P3 ×1 `[TO-FILL 2026-12-27]`, P4 ×13
  8× `[TO-FILL 2026-12-20]` + 5× `[TO-FILL 2026-12-27]`, P5 ×3
  `[TO-FILL 2026-12-26]`); no 待補 wording.
- Dates/weekdays re-verified with `date -d` Asia/Taipei: Dec 20 Sun,
  21 Mon, 22 Tue (solstice), 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun,
  28 Mon, 31 Thu, Jan 1 Fri, Jan 3 Sun — all matching print.
- Text scans: simplified-only hits [] (`checks.py`), printed `·` 0,
  no internal labels (zh-tw / W52 / SOP / proofread / cover) in
  text.md; ABSTRACT English single line, no ASCII double quote.
- Geometry: occlusion audit 0 flags (positive control fired);
  boxtitle 46 titles 0 DEFECT/OBSERVE/marginal; spill 0 SPILL
  (152 OBSERVE, same class as core). Cards: no overflow, overlap or
  footer intrusion on any page; P8 last body baseline 1906.62 pt
  (2542.16 SVG, inside 2560), footer 1968.0 pt.
- PDFs: 8 pages, 1462.5 × 2025 pt; pdftotext print vs web
  byte-identical (107,335 B); slimming text-identical to raw;
  render diff raw-vs-slim worst print 0.000140 / web 0.000204
  (≤0.0005); pdffonts TC faces only for CJK, no SC/JP face;
  font minima [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt.
- Facts, English explanation layer and all 150 keys are the frozen
  FINAL core content, verified byte-for-byte above rather than
  re-edited; no new fact was introduced in this fan-out.

## Findings

None. No text change was needed or made. Remaining before publication:
independent proofread round, TO-FILL fills at their dates, and the
coordinator's insert/commit step (not done here).
