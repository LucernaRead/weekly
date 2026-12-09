# WEEKLY-KIT — 2026-w51-nl-it

Edition: Dutch target × Italian reader, VOL.8, week 14–20 December 2026.
Slug `2026-w51-nl-it`.

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-nl/`
  (round-3 proofread verdict **FINAL — 0 issues**, 2026-12-07;
  `proofread-round3.md:132`). Core print PDF `De-Lucerna-VOL8.pdf`
  21,727,863 B, sha256
  `d6ae187025557be021eef2a042a2498ac1f2160ca4b8a0f3033dcb733823cf43`;
  core web PDF `De-Lucerna-VOL8-web.pdf` 1,926,453 B, sha256
  `85b62728126e8d6a0b2bbd7ed3cc46d578187153656b28d1af96403859f331fc`;
  core `.text.md` `2026-w51-nl-nl.text.md` 52,361 B, sha256
  `aca27485d4ba2f5f6c7c9a3f719fb9c117944285b504d6d316c996e901de1bec`;
  core `ABSTRACT.txt` 452 B, sha256
  `ecbe357b6c47e5b7ee698996ee55c1c76cc3201b7153a24b1d756a67a791c296`.
  (All four re-verified 2026-12-08.)
- Reference: W50 nl-it fan-out (the pair precedent for which strings
  are translated) and the W51 zh-cn-it KIT (build / gate conventions).
  SOP: `hidden_files/w51/SOP-2026-w51.md`. Trend:
  `hidden_files/w51/trend-nl.md`. W50 promises:
  `hidden_files/w51/w50-promises.md` (§8 nl).
- Scratch (this build):
  `hidden_files/w51/scratch-fanout-nl-it-dec08/` (build_map.py,
  apply_map.py, map.json, port_d2.py, fix1.py, fix2.py, fix3.py, fix4.py,
  run1–4.log, dump_reg.py, registry.json, export_text_fanout.py,
  export.log, export2.log, p8-extract.json, p8-compare.log,
  three_way_check.py, three-way.log, render_driver.sh, render.log,
  freeze-baseline.log, freeze-diff.json, freeze-diff2.log, occlusion
  logs, boxtitle.log, spill.log, spill-core.log, core-trace.txt,
  ed-trace.txt). Resume-2 logs in the same scratch dir: run6.log,
  run7.log, dump_reg-resume2*.log, export-resume2*.log,
  freeze-baseline-resume2.log, freeze-diff-resume2*.json/.log,
  p8-extract-resume2*.json/.log, p8-compare-resume2*.log,
  occlusion-resume2*.log/.json, boxtitle-resume2*.log,
  spill-resume2*.log, three-way-resume2*.log, d2-resume2*.log,
  render-driver-resume2.sh, render-resume2.log, slim-resume2*.log,
  style-resume2*.log, edge-resume2*.log, svg-hashes-*.txt, fix5.py,
  De-Lucerna-VOL8-nl-it-web-unslimmed-backup.pdf.

## Build

- Copied the core's build sources unchanged, then applied a 257-entry
  literal translation map (`map.json`, applied by `apply_map.py` with
  per-entry count verification — 495 occurrences; the applier aborts
  without writing on any count mismatch and checks for U+FFFD).
  Changed lines vs core (diff `^[<>]` count): content12 146,
  content34 156, content56 178, content7 88, content8 104, bslib4 6,
  svglib 16, render.py 2. `.text.md` diff vs core: every changed line
  is an explanation-layer string, a registry-note / type-name line in
  the Answers appendix, or a furniture line — no article paragraph,
  stem, key, caption, chart figure or model-text line changed.
  Core-layer integrity: 0 Han characters in the 6 map files after the
  map; `svglib.py` keeps 20 Han chars in pre-existing code comments
  (lines 96, 293, 357) — not rendered text.
- D2 fix ported verbatim from `core-ko/svglib.py` (trailing-space runs
  advance by unkerned width) into the edition `svglib.py` after the D1
  block; diff vs core svglib shows only the 16-line D2 insertion.
- run.py (build 4, final): rc=0, zero warnings, TOTAL 150 exercises,
  MODEL 98 words. By page 10/18/18/18/18/18/12/38; A2 47 / B1 71 /
  B2 32. Types (Italian names): Completare le frasi 64, Scelta unica 45,
  Abbinare le parole 8, Vero o falso 7, Formare frasi 8, Testo a buchi
  13, Traduzione 4, Scrittura 1.
  Flow ends (build 4): P1-headline 1408/1828; P1-extra 2229/2300;
  P1-quiz 2521/2560; P2-feature 1130/1540; P2-ex 2473/2580;
  P3-feature 1143/1540; P3-ex 2496/2580; P4-feature 1511/1560;
  P4-ex 2435/2580; P5-main 931/1560; P5-ex 2524/2580; P6-main 1544/1560;
  P6-ex 1926/2580; P7-a2 1509/1560; P7-b1 1312/1560; P7-b2 1249/1560;
  P7-col3 1976.0 (flow cursor; last ink baseline 1917.9, golden-sentences
  header baseline 1975.0, ~30 px ink gap, no overlap); P8-ex 940/1252,
  photo placed at 1439.5, y=956.3, ends 1253.8 (ANSWERS rule 1264);
  P8-keys 2531/2560.
  Build history: build 1 had 3 overflows (P1-headline, P6-main,
  P8-keys) — fixed by FIX-1; build 2 clean except P8-keys 1 overflow
  — fixed by FIX-2; build 3 zero warnings; FIX-3 renamed the PDFs;
  FIX-4 fixed the footer U+3000; build 4 zero warnings. Resume-2
  (2026-12-09): run6 reproduced build 4 byte-identically (SVGs +
  text.md); FIX-5 fixed `José Marquês` → `José Marques` (P4,
  content34.py:126, verified against the PDC official schedule);
  run7 log is byte-identical to run6 (zero reflow, P4-feature still
  1511); only p4-sport.svg changed. See FIX-LOG.md.
- Render (memory + lock gated): **DONE (resume-2, 2026-12-09
  02:33–02:36Z)** — driver `render-driver-resume2.sh`, lock claimed
  normally after it freed (previous holder's lock untouched), memory
  available 2267 MB (≥500 MB gate). `render.py` rc=0, `webpdf.py` rc=0.
  The dead builder's 00:01Z driver and the first resume builder's
  02:14–02:21Z driver are superseded; their logs are in scratch.
- Print PDF: `De-Lucerna-VOL8-nl-it.pdf` — 20,270,796 B, sha256
  `ec36881e620c0d17b5be4307b4d63c4e2e85eaa75e04efaa2af0d40ec415e354`.
- Web PDF: `De-Lucerna-VOL8-nl-it-web.pdf` — 430,772 B, sha256
  `64110da280115054fde732cadb2a201634e3745c093ce71b352404302f465e21`
  (slimmed with `tools/flate_to_jpeg.py` q80: 8 images swapped,
  1,557,353 → 430,772 B; text layer identical to print and to the
  unslimmed web PDF; unslimmed copy kept as scratch backup only).
- Text export: `2026-w51-nl-it.text.md`, 56,548 B, sha256
  `883674f12f21a9940056d93deb89ee218d74c8e1b2c022438caaf1089f64dad1`
  (SVG `<text>`-element dump in document order, never from the PDF;
  1355 lines). (Pre-FIX-5 hash was
  `0b52f71d581f4528443e2a48eb7f6816f4e2eb96c8912710d91ccdbded194616`.)
- ABSTRACT.txt (Italian, single line): 530 B, sha256
  `8b1990b4acc2d9019f653d0ee8dd08f381b2900717bca6e77a633ecdfc0875ae`.

## Measurements

- P8 answers min font size: 13.5 SVG units (= 10.125 pt), measured
  from the rendered P8 SVG (distinct sizes on P8: 13.5–46.0). PDF
  measurement (style_check, final render): P8 min font 10.12 pt;
  P1–P7 min font 11.62 pt.
- P8 true last keys baseline: y=2555.16 (Q113's line, in col 2) —
  measured from the SVG text elements in the keys region (y 1328–2560),
  NOT the flow cursor (2531). Footer hline y=2596; clean gap 40.8 px.
  (Q150, the last key, is at y=2516.18 in col 3.)
- D2 junction re-test: the edition's rendered text contains 0 Han
  ideographs on P2–P8 and 0 in P1 rendered text (P1's 3 Han chars are
  the moth logo's non-rendered `<title>`, identical in core). With no
  CJK text left, there are 0 CJK↔Latin junctions to test; the U+3000
  separators sit between Latin runs and render as separate `<text>`
  elements (verified in the SVG: footer U+3000 at x=178.3, 483.0).
  Visual check of the separators on the cards done in resume-2
  (all 8 cards viewed): footer reads cleanly on every page.
- P1 same-baseline furniture-band spacing (FR×RU lesson): top strip
  gaps 595.8 px (left→centre) and 157.9 px (centre→right); band y=524
  gap 513.4 px, y=568 gap 694.8 px; footer gap 861.7 px. No collision.
- Reproduction commands (from the edition dir):
  `/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py`
  → `dump_reg.py` → `render.py` (cards + print PDF, lock-gated) →
  `/home/hatch/workspace/weekly-git/tools/venv/bin/python
  /home/hatch/workspace/weekly-git/tools/webpdf.py svg
  De-Lucerna-VOL8-nl-it-web.pdf` → gates below.

## Gates (final build, re-run from scratch on the final render, 2026-12-09, resume-2)

- run.py: zero warnings (run7, TOTAL 150).
- freeze.py baseline (core self-reproduction): 8/8 byte-identical
  (verified by sha256 of the reproduced SVGs vs the shipped core SVGs).
- freeze.py diff --strict-cjk: TOTAL added CJK characters: 0 on all
  pages (after FIX-4; CJK drops are the translated explanation layer).
- p8.py extract: 150/150 noted; compare vs core: CLEAN, missing=[],
  extra_count=0, keydiff=[137, 138].
- occlusion_audit.py: 0 flags (selftest OK).
- boxtitle_check.py: 23 titles, 239 body lines, 0 DEFECT, 1 OBSERVE
  (P4 `SPEELRONDE 16: NOG ONBEKEND` +40.5 px, inherited from core).
- spill_sweep.py: 26 boxes, 77 candidates, 1 SPILL, 76 OBSERVE (the
  1 SPILL is byte-identical in the core: P2 `lijnnummers IC, ICD en S.`
  +7.77 px).
- pdftotext print vs web: identical, 54,134 bytes (> 0).
- style_check.py: rc 0 — P8 min font 10.12 pt, paper #fbfaf6 present,
  VOL.4/5 count 0, CJK chars in visible text 0, badges 144, no
  mismatches, no non-ASCII badge hits ("fills outside palette" list
  identical to the core's — chart/photo colours).
- pdf_edge_scan.py: 8 pages clean, 0 TOUCH, 0 NEAR.
- D2 re-test (final SVGs): rendered Han 0 on all pages, 0 mixed
  CJK↔Latin elements; P8 true last keys baseline 2555.16, P8 min
  font 13.5 SVG units.
- Three-way key check: (a) registry vs core 147/150 identical, diff
  Q137/Q138 (E-section Italian keys) + Q150 (open-question label);
  (b) registry vs P8-SVG printed keys 149/150, only Q150 (registry
  label `(esercizio aperto, testo modello qui sotto)`, printed as `✓`
  — the standard open-question exception, same as core); (c)
  key-in-article 64/64 accounted for (52/64 strict whole-word in the
  page's article prose + 4 ordinal/issue-wide + 8 explained with
  probe-verified reasons: Q39–42 perfect forms, Q46 2000−19=1981,
  Q59 `scoorde` past form, Q76/Q79 infinitives, Q85 41+29=70).
  See scratch `three-way.log`.

## Translation decisions

Translated into Italian (W50 pair precedent): exercise type names
(Completare le frasi / Scelta unica / Testo a buchi / Abbinare le
parole / Vero o falso / Formare frasi / Traduzione / Scrittura);
`instr` values (Completa / Vero o falso? / Abbina le coppie / Forma
la frase / Traduci in italiano (NL→IT) / Traduci in olandese (IT→NL) /
Scrivi); bridge/gloss prefix (`讲解｜`/`译注｜` → `Nota — `);
masthead badge line (`荷兰语正文　意大利语讲解` → `SETTIMANALE
OLANDESE　VOL.8　BUMA　TOP 2000`); footer left (`De Lucerna　荷兰语周报
VOL.8　LUCERNA DUTCH WEEKLY` → `De Lucerna　SETTIMANALE OLANDESE
VOL.8　TESTI IN OLANDESE · SPIEGAZIONI IN ITALIANO`); footer right
(`第{n}版／共{total}版` → `Pagina {n} di {total}`); furniture labels
keep the Dutch label, translate only the gloss (`HET NIEUWS　IN PRIMO
PIANO`, `DE WEEK IN CIJFERS　IN CIFRE`, `LEVEN　VITA QUOTIDIANA`,
`CULTUUR　CULTURA`, `SPORT　SPORT`, `JONGEREN　I GIOVANI`,
`VERDIEPING　APPROFONDIMENTO`, `TAAL　LA LINGUA`, `TOETS EN
ANTWOORDEN　TEST E RISPOSTE`); exercise notes, P7 glosses / bridges /
clinic notes / golden-sentence translations, P8 ANSWERS header, E-section
keys Q137/Q138 (Italian), Q150 open-question label.

Kept Dutch (byte-identical to core): article paragraphs, titles,
exercise stems, keys (except Q137/Q138/Q150 label), captions +
credits, chart figures, model text, photo credits. **One exception
(FIX-5, resume-2): P4 darts paragraph `José Marquês` → `José Marques`
— the core's spelling is wrong per the PDC official 2026/27 schedule;
core untouched, only the edition's copy changed.** Italian number
style applied in translated strings only (comma decimals: 9,5%;
34,7 milioni; 17ª giornata).

## TO-FILL (carried over from core, none filled)

1. **Top 2000 top 10 preview** — announced Mon Dec 7 17:00–18:00
   (NOT patched — not announced by 16:52 CET on Dec 7; P3 preview
   stands, result to VOL.9).
2. **Full Top 2000 list Mon 14 Dec** — preview in P3 + P7 VOLGENDE
   WEEK; result to VOL.9.
3. **Belastingplan vote Tue 15 Dec (Eerste Kamer)** — preview in P1/P6;
   result to VOL.9.
4. **Speelronde 16 results (12–13 Dec)** — TO-FILL → VOL.9; P4 box
   says so explicitly.
5. **Reader letters + best P8 texts** — none arrived by press time;
   editor's example letter from Joris + disclosure; promise carried
   to VOL.9.
6. **Christmas holidays from Sat Dec 19** — covered P1/P2.

## W50 promises check (from `hidden_files/w51/w50-promises.md` §8 nl)

1. **Top 2000 top 10 announced Mon Dec 7 17:00–18:00** — NOT patched
   (not announced by 16:52 CET); P3 preview stands, result to VOL.9. ✓
2. **Full Top 2000 list Mon Dec 14** — P3 + P7 preview; result to
   VOL.9. ✓
3. **Belastingplan vote Tue Dec 15 (Eerste Kamer)** — P1/P6 preview;
   result to VOL.9. ✓
4. **Reader letters + best P8 texts** — P7: no real letter yet;
   example letter + disclosure; promise carried to VOL.9. ✓
5. **Christmas holidays from Sat Dec 19** — P1/P2. ✓

## Standing rules honoured

- No git operations; no publishing; other editions untouched.
- Render lock: guarded claim/release only; never touched another
  holder's lock.
- F-MAIL: no real letter arrived; the editor's example letter +
  disclosure are printed; no reader letter invented.
- Stale files in this dir (coordinator decision): the copied core PDFs
  (`De-Lucerna-VOL8.pdf`, `De-Lucerna-VOL8-web.pdf`) and the copied
  core text export (`2026-w51-nl-nl.text.md`) were deleted by the
  coordinator on 2026-12-09 (they were byte-identical core copies);
  none remain. `cards/` are the edition's own (re-rendered 2026-12-09
  02:33–02:34Z; only p4 changed in the FIX-5 re-render).

## Proofread record

- Self-proofread round 1: `proofread-round1-self.md` in this directory
  (resume-2, 2026-12-09). Full read-through (full `.text.md` read +
  every key checked against the registry and the P8 SVG + all 8 cards
  viewed). Verdict CLEAN: one real finding fixed (FIX-5, `José Marquês`
  → `José Marques`, verified against the PDC official schedule) and
  one checked non-issue (P5 "la tua numero 1", elliptical, left as is).
  This is a SELF check, NOT independent proofread — it does not certify
  FINAL.
- Independent proofread: pending (this edition is ready for it).
