# FIX2-LOG — 2026-w51-nl-it (Q48/Q124 key + note fix)

Fix agent: fix-nl-it-q48-dec08. Scratch:
`hidden_files/w51/scratch-fix-nl-it-q48-dec08/`.
Latest prior proofread: R2 FINAL (`proofread-round2-independent.md`,
0 issues). Prior FIX log: `FIX-LOG.md` (FIX-1..FIX-5 + RESUME-2).

## The fix (genuine error, core-nl source)

The Dutch article (text.md line 469, P4) says Feyenoord
"verloor verrassend met 1–0 bij hekkensluiter Willem II" — lost 1–0
AT Willem II, home-first score (Willem II 1, Feyenoord 0). The edition
had key A with note "0–1" for both occurrences of this question, which
contradicts the article. Correct key is B, correct note uses 1–0.
Fix in-map, edition only; core-nl NOT touched (core SHAs re-verified
unchanged at the end, see below).

Two lines changed, key + score digits only, wording and en-dash kept:

1. `content34.py:161` (Q48, P4 exercise registration):
   `e.ex("B1", "Scelta unica", "A", "Il Feyenoord perde 0–1 in casa del Willem II",`
   → `e.ex("B1", "Scelta unica", "B", "Il Feyenoord perde 1–0 in casa del Willem II",`
2. `content8.py:39` (Q124, P8 answers appendix registration):
   `f.ex("B1", "Scelta unica", "A", "Il Feyenoord perde 0–1 in casa del Willem II",`
   → `f.ex("B1", "Scelta unica", "B", "Il Feyenoord perde 1–0 in casa del Willem II",`

Untouched, as instructed: Q47 stays B; Q62 untouched (its note is a
subject-first true/false reading, "Falso: il Feyenoord ha perso 0–1,
non ha vinto" — still reads that way in the re-rendered P8, by design);
the Q48/Q124 exercise stems ("Feyenoord verloor bij Willem II met...
A. 0–1 · B. 1–0 · C. 1–1") are unchanged — only the key changed.

Precedent: nl-zh-tw FIX3 did exactly this (key B, note 1–0) and passed
R3 FINAL.

## Pre-fix verification (on disk, before any edit)

- 4 SHAs (pre): text.md
  `883674f12f21a9940056d93deb89ee218d74c8e1b2c022438caaf1089f64dad1`
  (56,548 B); print PDF
  `ec36881e620c0d17b5be4307b4d63c4e2e85eaa75e04efaa2af0d40ec415e354`
  (20,270,796 B); web PDF
  `64110da280115054fde732cadb2a201634e3745c093ce71b352404302f465e21`
  (430,772 B, slimmed q80); ABSTRACT.txt
  `8b1990b4acc2d9019f653d0ee8dd08f381b2900717bca6e77a633ecdfc0875ae`
  (530 B). All match the shipped SHAs in FIX-LOG.
- Q48/Q124 as expected: keys A + "0–1" notes in `content34.py:161`,
  `content8.py:39`, text.md lines 1151 / 1303.
- Marquês: already fixed (FIX-5). Counts verified: Marquês 0 /
  Marques 1 in `content34.py:126`, text.md:479, `svg/p4-sport.svg`,
  both PDF text layers. No Marquês fix needed in this round.
- Note: the task brief said the article is at text.md ~line 435;
  the actual line is 469. Same sentence, no material difference.

## Re-export + re-render

- `dump_reg.py` (registry 150) + `export_text_fanout.py` re-ran;
  text.md re-exported (56,548 B, same byte size — "A"→"B" and
  "0–1"→"1–0" are length-preserving). Q48/Q124 now read
  "48. [B1] Scelta unica — B (Il Feyenoord perde 1–0 in casa del
  Willem II)" and "124. [B1] ... — B (Il Feyenoord perde 1–0 ...)".
- `run.py` (run-fix2.log): TOTAL 150, 0 `!!` warnings; P8-keys ends
  2531, P8-ex 940 — identical flow ends to the pre-fix run.
- Render under the lock (`render-driver-fix2.sh`): queued behind the
  sibling nl fix agents (pt → es → de → ja → zh-cn → ko), lock claimed
  06:39:04Z, `render.py` rc=0, `webpdf.py` rc=0, released owner.txt-only
  06:41:04Z. Print PDF 20,270,818 B; web PDF 1,557,372 B (unslimmed).
- One service restart interrupted the first `dump_reg.py` run
  (log 0 bytes, no files changed); re-ran cleanly afterwards.

## Gates re-run from scratch (all logs in scratch-fix-nl-it-q48-dec08/)

- freeze baseline (`freeze-baseline-fix2.log`): 8/8 SVGs byte-identical;
  core integrity re-hash unchanged.
- freeze diff `--strict-cjk` (`freeze-diff-fix2.log`): TOTAL added CJK
  0, rc 0; per-page numbers byte-identical to the resume2b run
  (added Latin 458 = expected translation layer).
- p8 extract (`p8-extract-fix2.log`): 150/150 noted.
- p8 compare (`p8-compare-fix2.log`): CLEAN, missing=[] extra_count=0,
  **keydiff=[48, 124, 137, 138]** — 48/124 are this fix (deliberate),
  137/138 inherited Italian-translation keys.
- occlusion (`occlusion-selftest-fix2.log`, `occlusion-fix2.log`):
  selftest OK (all 6 planted classes fired); real run 0 flags,
  core 0 flags, NEW vs core 0.
- boxtitle (`boxtitle-fix2.log`): 23 titles, 239 body lines,
  0 DEFECT, 1 OBSERVE — inherited P4 `SPEELRONDE 16: NOG ONBEKEND`
  +40.5 px (core +40.5 px).
- spill (`spill-fix2.log`): 1 SPILL, 76 OBSERVE — the SPILL is the
  inherited P2 `lijnnummers IC, ICD en S.` +7.77 px (byte-identical in
  core, visually benign in the gap).
- edge scan (`edge-fix2.log`): 8 pages clean, 0 TOUCH, 0 NEAR.
- style_check (`style-fix2.log`): rc 0; pages 8; P1–P7 min font
  11.62 pt, P8 min font 10.12 pt; paper #fbfaf6 present; VOL.4/5
  count 0; CJK chars in visible text 0; badges 144 (A2 44 / B1 71 /
  B2 29), no mismatches; fills-outside-palette list = chart/photo
  colours, as in the core.
- pdftotext print vs web: byte-identical, 54,134 bytes (checked both
  before and after slimming).
- D2 (`d2-fix2.log`, `d2_check_fix2.py`): rendered Han 0 on all 8
  pages, 0 mixed CJK↔Latin elements; P8 keys-region max baseline
  2555.16, gap 40.84 px to footer hline 2596; P8 min font 13.5 SVG
  units; SVG U+3000 counts 17/16/12/12/13/13/12/14 per page — identical
  to resume2b (footer separators intact); Marques 1 / Marquês 0 in
  p4 svg. (The PDF-layer U+3000 count reads 0 because the separators
  extract as spaces; the SVG-source count is the comparable number.)
- three-way key check (`three-way-fix2.log`): (a) registry vs core
  145/150, diff = [(48,'B','A'), (124,'B','A'), 137, 138, 150] —
  exactly the deliberate + inherited set; (b) printed keys 150/150,
  registry vs printed 149/150 with only the Q150 ✓ exception;
  (c) key-in-article 56/64 accounted for + 8/8 remainder explained
  (same pattern as resume2b).
- All 8 cards viewed: P1–P8 clean. P4 article reads "Feyenoord
  verloor verrassend met 1–0 bij hekkensluiter Willem II" and
  "José Marques"; Q48 stem options unchanged; P8 answers show
  "48. B — Il Feyenoord perde 1–0 in casa del Willem II" and
  "124. B — Il Feyenoord perde 1–0 in casa del Willem II"; Q47 B,
  Q62 note unchanged; photo placed; keys end well above the footer.

## Web PDF slim

- Per-image filters checked by direct path (PyMuPDF on the explicit
  file): all 8 images PNG/FlateDecode in the fresh web PDF.
- Slimmed with `tools/flate_to_jpeg.py --quality 80`: 8 images swapped,
  1,557,372 → 430,791 B (27.7%). Unslimmed web PDF kept as scratch
  backup only (`scratch-fix-nl-it-q48-dec08/De-Lucerna-VOL8-nl-it-web-unslimmed-backup.pdf`).
- Text layer: print vs slimmed web byte-identical, 54,134 bytes.
- Render diff (mean abs pixel diff / 255, 100 dpi, print vs slimmed
  web): P1 0.000914, P2 0.000385, P3 0.000438, P4 0.000339,
  P5 0.000338, P6 0.000594, P7 0.001142, P8 0.000180; worst 0.001142.
  Decomposed: print vs UNSLIMMED web (pure webpdf downscale effect)
  worst 0.001060 (P7); unslimmed vs slimmed (pure JPEG effect) worst
  0.000337 (P7) — the slim itself is under 0.0005 on every page. The
  total-vs-print number exceeds the 0.0005 proxy only because the
  webpdf downscale alone already does, exactly as in the ko-en
  precedent (pure downscale 0.000496, accepted on text-identical +
  A4 naked-eye no difference). Text is byte-identical and the cards
  viewed show no visible difference; accepted on that standard.

## Post-fix SHAs (shipped)

- `2026-w51-nl-it.text.md`: 56,548 B, sha256
  `d5fe15d5b8dd2a7d1436b74eb521b66b16f2e052f04d9915aeec5c719fa75af4`
- Print PDF `De-Lucerna-VOL8-nl-it.pdf`: 20,270,818 B, sha256
  `bc66fa5f73086d648c4bdbbfaab61655a72c5f624418ea7753c34507ad80edf1`
- Web PDF `De-Lucerna-VOL8-nl-it-web.pdf` (slimmed, q80): 430,791 B,
  sha256
  `b3e196c409252c9de4d5a75af80ebef97afe07e96ebf768023e48cf1eedaee44`
- `ABSTRACT.txt`: 530 B, sha256
  `8b1990b4acc2d9019f653d0ee8dd08f381b2900717bca6e77a633ecdfc0875ae`
  (unchanged)

## Core-nl integrity (end of round)

- print `d6ae187025557be021eef2a042a2498ac1f2160ca4b8a0f3033dcb733823cf43`
- web `85b62728126e8d6a0b2bbd7ed3cc46d578187153656b28d1af96403859f331fc`
- text `aca27485d4ba2f5f6c7c9a3f719fb9c117944285b504d6d316c996e901de1bec`
- ABSTRACT `ecbe357b6c47e5b7ee698996ee55c1c76cc3201b7153a24b1d756a67a791c296`
- All four match FIX-LOG exactly: core untouched.

## No git operations

No commit, no push, no `lint --write`, no index.json edits, no other
editions or weekly-direct touched. Ready for the coordinator's
insert/push flow.
