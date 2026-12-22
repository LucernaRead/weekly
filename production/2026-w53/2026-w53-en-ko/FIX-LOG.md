# FIX LOG — 2026-w53-en-ko (after proofread round 2 independent, NOT FINAL)

Fixer self-check only, not FINAL. Independent re-proofreading still
required (SOP §8.4). No insert, no commit, no push, index.json untouched.
English frozen body untouched; only the Korean explanation layer and the
.text.md export changed. Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fix-en-ko/`

## Defect 1 — P7 GRAMMAR B2 the passive, 한 사람 → 행위자 (3 places)

Whole-book grep before the fix: 한 사람 occurred exactly 3 times in the
build sources (all in content7.py lines 39–41, the passive box) and 3
times in .text.md; no legitimate "one person" use anywhere, so nothing
was retained. Replacements (exec Python replace, count assertions 1/1/1,
해요체 kept, W52 en-ko 행위자 precedent):

- 「한 사람이 중요하지 않을 때 써요」 → 「행위자가 중요하지 않을 때 써요」
- 「수동태는 한 사람이 아니라 사물을 먼저 놓아요」 →
  「수동태는 행위자가 아니라 사물을 먼저 놓아요」
- 「한 사람이 중요하지 않을 때 수동태를 써요」 →
  「행위자가 중요하지 않을 때 수동태를 써요」

After: 한 사람 = 0 in sources, .text.md and pdftotext print layer;
행위자 ×3 in content7.py and .text.md (lines 1599/1601/1603); P7 card
viewed, all three printed correctly.

## Defect 2 — .text.md build-log lines (8)

Root cause: scratch export_text.py collected every string literal,
including the `print("P1 saved, exercises so far:", …)` build-log
strings. Added an export filter
`P\d saved, (exercises so far|TOTAL exercises):` and re-exported clean.
After: grep `saved,` = 0; grep `saved|exercises so far|TOTAL exercises`
= 0; internal-semantics grep extended with this class (plus standalone
serif/sans, colour codes, font names, flow tags, file names,
SOP/proofread/lint/scratch/registry, EXERCISE:/MATCH:, MODEL words,
col3 ends, P8-keys): 0 hits. Golden sentences still ×2 each, TO-FILL 8,
registry 150.

## Rebuild

run.py TOTAL 150, MODEL 94, zero FLOW OVERFLOW / HEAD TOO WIDE /
BOX TITLE TOO WIDE (P8-keys ends 2552/2560) → dump_reg (150;
10/17/18/18/18/18/12/39; A2 60/B1 68/B2 22) → export_text → render
under render.lock.d (atomic mkdir + owner.txt, claimed after 81×2s
waits, MemAvailable 1,883,096 kB ≥ 500 MB, own lock released) →
render.py + tools/webpdf.py → flate_to_jpeg q80 both PDFs +
font_dedup on print. Print raw 8,073,611 B → 827,873 B;
web raw 1,601,846 B → 699,321 B.

## Gates re-run (all)

- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity clean.
- freeze.py diff: added CJK 3,019 (Korean layer), added Latin 165 —
  removed-string sets and added-Latin sets byte-identical to the
  pre-fix diff on all 8 pages; English freeze zero drift. (P7 added
  strings 708 → 703 from the rewrap; CJK total unchanged, 한 사람 and
  행위자 are both 3 syllables.)
- p8.py compare: CLEAN, noted 73/150 = core 73, missing=[],
  extra_count=0, uncertain=[], keydiff=[] (note-set equality).
- occlusion_audit: selftest OK, 0 flags.
- boxtitle_check: 29 titles, 470 body lines, 0 DEFECT/0 OBSERVE/
  0 marginal. spill_sweep: 45 boxes, 261 candidates, 0 SPILL.
  pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print = web byte-identical, 53,680 B each, also identical
  to print raw; TO-FILL 8 each; both PDFs 8 pages, 1462.5×2025 pt.
- Fonts KR only: print NotoSansCJKkr/NotoSerifCJKkr Regular+Bold
  (+ Newsreader/UnifrakturMaguntia); web LucernaNotoSansCJKKR/
  LucernaNotoSerifCJKKR only; emb/sub/uni yes/yes/yes throughout;
  no SC/TC/JP face.
- Seam scan bidirectional (checks.py): 413 Hangul↔Latin/digit/
  punctuation junctions, minimum ink gap 1.12 units = 0.84 pt,
  0 below the 0.5 pt gate.
- Render diff raw vs final (PyMuPDF 100 dpi mean-abs): print worst
  0.000102, web worst 0.000293 (≤ 0.0005 at q80).
- All 8 cards viewed in full: no overflow, overlap or footer
  intrusion; badge/footer pairing visible; P7 passive box correct;
  P8 answers 1–150 complete, clear of footer.
- 합니다/입니다 = 0 in .text.md (해요체 kept).

## Final files (SHA-256 / bytes)

- 2026-w53-en-ko.text.md — 85f7967fd61bfa68540d2ff0873d6e3045005e856b583bcd5e40af702d2f48c7 — 66,828 B
- The-Lucerna-VOL10-en-ko.pdf — cbbfedb487dc1730a69603353e2d5a1032905297d48c7c18852b43b4e8239560 — 827,873 B
- The-Lucerna-VOL10-en-ko.web.pdf — 1f5f76cae2f1ec1194b382409d7ae4a7961878af447820bd7b26982f90c32f17 — 699,321 B
- ABSTRACT.txt — 58316f4150df19c48c039157d82850087318548188581e20715ed35abbd6fc40 — 495 B (unchanged)

KIT measurements/final-files updated to the measured values above.
