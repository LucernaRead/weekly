# WEEKLY-KIT — A Lucerna VOL.7 · PT fan-out, reader EN · 2026-W50

Edition: `2026-w50-pt-en` (target pt, reader native en).
Issue week: Mon 2026-12-07 – Sun 2026-12-13. VOL.7.
Core: `production/2026-w50/core-pt/` (edition `2026-w50-pt-pt`).
Source core fingerprint (verified before fan-out):
print `A-Lucerna-VOL7.pdf` 13,532,846 bytes, sha256
`b3577f8f46e997d11287c471ed8866eede8cbcab5f1bc8892367583489de987e`;
web `2026-w50-pt-pt.web.pdf` 1,045,401 bytes, sha256
`74ae2fd6bc37b03b9c78e4403766ebaf24d56b185ab24cc4b0564f30febcf029`;
text `2026-w50-pt-pt.text.md` 40,625 bytes, sha256
`be2907ca178ca1509288c3a0444c728547544587fef80b9a174586c42fc49132`.
Target-language text, numbers, facts and answer keys are FROZEN from
the core — only the explanation layer is rewritten in English, natively
(never translated from Simplified Chinese, never machine-translated).
Build: `hidden_files/w50/scratch-pt-fanout-A/` (transform50.py +
tables_en50.py + make_gates50.py + freeze_adjudicate2.py +
export_text50.py, W49 PT fan-out machinery adapted for W50).

## Deliverables

- Print PDF: `A-Lucerna-VOL7.pdf`, 13,533,894 bytes, 8 pages,
  sha256 `32e374e3c2f648033e1055ddc6c7f3f7c9c81e920ccabc01a8b881b897552cd4`.
- Web PDF: `2026-w50-pt-en.web.pdf`, 1,046,476 bytes, 8 pages,
  47,414 text bytes, sha256
  `288a42866314571fb0ac5587e41f2cb54e75af022591cb9d7095bb572ad9d39b`.
- Text: `2026-w50-pt-en.text.md`, 40,592 bytes, 1037 lines (wc -l),
  sha256 `f5d72282c2f5f041a986eb646aace72df010c9d16ccdae12eb4dab4cda4c3dca`.
- Cards: `cards/` p1–p8 PNG, 1950×2700.
- ABSTRACT.txt: English one-liner, no ASCII double quotes, 456 bytes,
  sha256 `298011e036a7734ba832b389a207ed8c102e34094810c0524d82790e3d300ad7`.
- TO-FILL slots ×7 (12 occurrences: P1×2, P4×6, P5×4) passed through
  unchanged; fill round is 2026-12-06, not this task.

## Gate records

- `run.py`: exit 0, TOTAL 150, by level A2 48 / B1 71 / B2 31, by page
  10/18/18/18/18/18/12/38, by type Complete the sentence 74 /
  Multiple choice 49 / Vocabulary 12 / Sentence building 7 /
  True or false 3 / Rewrite 4 / Writing 1, model words 85,
  0 FLOW OVERFLOW. (Rebuilt via `tools/run_build.py` into scratch
  `hidden_files/w50/scratch-pt-en-fix1/rebuild/`; only `p5-jovens.svg`
  and `p5-jovens.png` changed vs the pre-fix build, all other SVGs/cards
  byte-identical; the new p5 SVG + cards + print PDF were then promoted
  into the edition dir under the render lock. A first
  attempt to run it in the edition dir under the render lock was
  SIGTERM-killed while waiting for the lock; nothing was written.)
- `gates.py`: **17/17 PASS**, FAILURES: none (P7-quote gate: all 8 quotes
  count 2×; gloss headwords survive in render: 0 missing; P1 masthead
  fits 1820: {330: 1463.0, 372: 858.0}; same-baseline collisions 0;
  P7 quote-region max baseline 2136.67, clear of the preview box).
- `occlusion_audit.py`: selftest OK (6 planted classes fired, clean
  controls silent); **0 flags** (core 0 flags; NEW vs core 0).
- `p8.py extract --total 150`: noted set = **150 of 150**.
  `p8.py compare` vs core: **CLEAN**, missing=[] extra=[] keydiff=[].
- `freeze.py baseline` (self-reproduction): **8/8 SVGs byte-identical**.
- `freeze.py diff` core vs edition: added CJK characters 3, all U+3000
  (furniture separators); 388 added Latin strings — all the translated
  explanation layer (furniture, instructions, notes, P8 answer notes).
  Removed strings are the same explanation layer in Portuguese; no
  frozen core string was removed. (Pre-fix the total was 392: the 4
  extra strings were the two M1 English facts-box lines, each wrapping
  into 2 SVG text fragments on p5; p5 went +35/−35 → +31/−31. The
  remaining p8 English notes for Q67/Q68/Q82 are the legitimate
  explanation layer and stay.)
- PT-freeze decisive test (corrected — see "Fix1" below):
  383 frozen strings rendered in the core; **379 present verbatim** in
  the edition SVGs. The 4 absent strings are the four `E você?`
  prompts, each a frozen Portuguese question followed by a translated
  instruction clause (ETVOUS key → English): the question half is
  present verbatim, only the instruction tail was translated, exactly
  per the fan-out rule. This 379/383 count was re-verified by an
  independent AST audit in fix1 (see `FIX1-LOG.md` §3 in
  `hidden_files/w50/scratch-pt-en-fix1/`), not by
  `freeze_adjudicate2.py` alone.
- Print/web text layer: 8 pages each, 47,414 text bytes each
  (pdftotext), whitespace-normalised text **byte-identical**.
  (Pre-fix: 47,411 bytes; +3 = the two restored Portuguese facts lines
  are 3 bytes longer than the English ones they replaced.)
- P8 answer-region minimum font **9.75pt** (PyMuPDF, both PDFs p. 8;
  min 9.75, max 34.5). SOP §1.1 floor is 9.75pt; the edition uses the
  floor value (content8.py answer notes at 13 SVG units, reduced from
  the core's 13.5, because the translated notes run longer than the PT).
- Visual check: all 8 cards viewed (P1–P8). English furniture
  throughout (masthead, footer, page line, instructions, glosses,
  readers' corner, answer key); Portuguese body text, numbers, facts
  and answer keys unchanged; images + credits 5/5; no overflow, no
  overlap, no stray Portuguese in the explanation layer. (Fix1: the new
  p5 card was viewed — the "OS JOVENS EM NÚMEROS" box is all
  Portuguese again; see `FIX1-LOG.md` §4.)

## Fix1 (2026-11-30, after proofread round 1 — 1 medium finding M1)

- **Finding:** P5 box "OS JOVENS EM NÚMEROS" had 2 of 3 lines in English
  (frozen Portuguese body text translated). Root cause: the two sentences
  are also the P8 answer notes for Q67/Q68, so they sat in the `EX_NOTES`
  table (`scratch-pt-fanout-A/tables_en50.py:120–121`) and the global
  quoted-form string replace in `transform50.py` §7 replaced the
  body-text occurrence in the `facts` list too.
- **Fix:** `content56.py` `facts` list only — the two lines restored to
  the core Portuguese verbatim (`A Unesp tem 65.706 candidatos para
  5.850 vagas.` / `A CCXP26 foi de quinta, 3, a domingo, 6.`,
  byte-identical to `core-pt/content56.py:34–36`). The Q67/Q68 P8
  answer notes stay in English (explanation layer, correct).
  Full fix log + independent re-audit:
  `hidden_files/w50/scratch-pt-en-fix1/FIX1-LOG.md`.
- **Re-audit (fix1, independent of `freeze_adjudicate2.py`):** AST
  extraction of every string literal from the core build files with
  role inference + verbatim-presence check in the edition, plus a
  whole-string scan of all 126 `EX_NOTES` keys against the core
  sources. No other body text lost: the only other multi-occurrence
  keys are note arguments, substrings inside longer paragraphs, or
  protected 3rd-arg answer keys.
- **KIT correction (freeze misjudgment):** the pre-fix KIT's freeze
  claim ("379/383 present, 4 absent = the `E você?` prompts") was
  wrong. `freeze_adjudicate2.py` excludes **all** `EX_NOTES` keys
  wholesale from its frozen set, so a body-text occurrence of a note
  string is never checked — the two M1 lines were absent in Portuguese
  and the adjudicator never saw them. The true pre-fix count was
  377/383; after this fix it is 379/383, 4 absent = the `E você?`
  prompts only. `freeze.py diff` likewise cannot distinguish the M1
  English lines from legitimate explanation-layer additions. The
  corrected claim above is backed by the fix1 AST audit, not by the
  adjudicator alone. Tool note for the coordinator: the adjudicator
  should not exempt note-table keys that also occur as body text, or
  the transform should scope note mappings to note contexts only.
- **Re-render (fix1):** `tools/run_build.py` (run + render) into
  scratch; only `p5-jovens.svg` / `p5-jovens.png` changed, other 7
  SVGs/cards byte-identical; promoted under the render lock
  (`pt-en-fix1`, noclobber take, verified-owner release); web PDF via
  `tools/webpdf.py`; text re-exported (`export_text50.py`, 150
  exercises, numbers 1–150 complete). New hashes are in
  "Deliverables" above; pre-fix values were print 13,533,917 B /
  `5a534acb…c087`, web 1,046,510 B / `55d04ebb…bb8d4`, text 40,589 B /
  `5d8171ef…0d7a`.
- **Status after fix1:** all gates re-run green (see "Gate records"
  above). The edition now awaits an independent proofread round 2.

## Notes

- P8 separator stays PT (`— Página n —`) per W49 shipped precedent.
- The ES edition's first render hit Disk quota exceeded (the shared
  disk was at its ~105G quota); the render was retried after clearing
  74M of stale W47-era freeze scratch
  (`tools/scratch/freeze-core-de-pre` + `freeze-core-de-post`, both
  only build-copy + SVG reproductions; their verdict JSONs were kept).
  This edition was unaffected (rendered before the quota incident).
