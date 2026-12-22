FINAL — 2026-w53-it-nl correction independent re-proof, 0 findings.

# Independent correction proofread — 2026-w53-it-nl (2026-12-22)

Fresh skeptical full-edition re-proof of the published-edition P7 correction
(restored second trigger «è bello che»). SOP and proofreader brief read in
full; WEEKLY-KIT.md and FIX-LOG.md read. No files changed except this
report; nothing published. run.py was run only in a scratch copy.

## Correction verified
- P7 B1 note in place, verbatim (wrap aside): `Uitleg — na «spero che» en «è bello che»: de aanvoegende wijs, sia, faccia, vinca.`
- Both triggers present: `spero che` x6, `è bello che` x2 in .text.md and in
  pdftotext (Italian core sentence + restored note).
- Diff vs the published edition
  (/home/hatch/workspace/weekly-direct/issues/2026-w53/2026-w53-it-nl/): .text.md
  diff and web-PDF pdftotext diff each show exactly one change — the P7
  note gaining the second trigger (re-wrap only). No other text changed.

## Full proofread
- All visible text read page by page (P1-P8): Italian core spelling/accents/
  agreement/conjugation/punctuation, Dutch explanation layer throughout
  (glosses match words actually in the text; no residual other-language
  explanation), captions match images and credits.
- All 150 answers re-checked against stems, articles and chart, including
  arithmetic (84: 57,78-33,27=24,51; 86: 582+679=1.261); numbering 1-150
  continuous, contents/cross-page references, page lines 1-8 and level
  badges correct. Model text 88 words.
- Dates/weekdays re-verified with date -d (Europe/Rome): 28 Dec 2026 Mon,
  31 Dec Thu, 1 Jan 2027 Fri, 2 Jan Sat, 3 Jan Sun, 5 Jan Tue, 6 Jan Wed,
  16 Feb Tue, 20 Feb Sat, 4 Oct 2027 Mon — all as printed.
- TO-FILL = 11, unfilled, matching KIT section 7; reader-letters promise
  rolled to VOL.11 with disclosure; every VOL.11 occurrence is a single
  unbroken token (SVG text nodes checked, incl. P7 next-week band).
- ABSTRACT.txt read: one line, Dutch, no ASCII double quotes.

## Mechanical gates (independently rerun)
- Scratch-copy run.py: TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE;
  all 8 scratch SVGs byte-identical to the shipped SVGs.
- checks.py: PASS (footer x8, badge x1, page lines 1-8, TO-FILL 11,
  forbidden strings 0, 8 FRASI quotes at measured counts).
- freeze baseline: 8/8 core SVGs byte-identical, core unchanged.
- freeze diff rc=0: added CJK 35 (all U+3000), added Latin 439.
- p8.py extract 150/150; compare CLEAN, missing=[], extra_count=0,
  uncertain=[], keydiff=[].
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 24 titles, 202 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep: 29 boxes, 99 candidates, 0 SPILL, 99 OBSERVE.
- pdftotext print = web byte-identical (plain 52,546 B, layout 114,938 B); both PDFs 8 pages,
  1462.5x2025 pt, text layer present.
- .text.md internal-semantics grep: all classes 0; adjacent duplicate lines [].

## Visual inspection
- All 8 cards (1950x2700) viewed page by page: no overflow, overlap, footer
  intrusion or caption/image mismatch; images and credits present.
- P1 masthead zoom viewed: La Lucerna masthead, VOL.10 line and pairing
  badge clean, no clipping or overlap.
- P7 B1 column viewed enlarged: restored note shows both triggers, Manzoni
  image and caption retained, no overflow.

## Four SHA-256 (recomputed, match KIT section 5 / FIX-LOG)
- Print `La-Lucerna-VOL10-it-nl.pdf`: 455,201 B `623789ab01030b3d1688b80e7bd24899e26aa84c420eadb0c150bda806b65c3e`
- Web `La-Lucerna-VOL10-it-nl.web.pdf`: 377,437 B `8307df8f99c5ce90d8ea5f67a5848a5566d293490bf4592b0bb210a7c51aceb8`
- Text `2026-w53-it-nl.text.md`: 51,354 B `52a0f071072ec4e4c8b16bfe2e799c48fd18b71e0fdc5bf496fa38a06b2b9c5c`
- `ABSTRACT.txt`: 387 B `ad0ab2362eb12184d7c6abf669545c47aac0cd408ede946621cdf0a16c5bad20`

Verdict: FINAL, zero findings. The correction is exactly the one P7 note;
the edition is otherwise unchanged from the published version.
