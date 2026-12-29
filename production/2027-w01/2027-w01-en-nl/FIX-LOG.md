# FIX-LOG — 2027-w01-en-nl round2 fixes (2026-12-28)

Source: proofread-round2-independent.md (4 problems + 1 ambiguity).
Explanation layer / ABSTRACT only; core en untouched (core text
sha256 22b450cb…ff6e re-hashed, unchanged). TO-FILL 6 markers kept;
Q115 key "wears" unchanged.

## Fixes
1. ABSTRACT: "de eerste maandag van het nieuwe schooljaar" ->
   "de eerste maandag van de nieuwe schoolperiode" (Jan 4 opens the
   spring term, not a new school year). Still single line, no ASCII
   double quotes.
2. P2 AND YOU?: "Hoe is je eerste week terug?" -> "Hoe bevalt je
   eerste week weer op school of aan het werk?"
3. P4 caption: "Het Masters-toernooi snooker opent hier" ->
   "Het snookertoernooi The Masters opent hier".
4. P5 gloss: "a medal = een ronde onderscheiding van metaal" ->
   "a medal = een rond metalen ereteken".
5. Q111 note (P7 registry, printed P8): "voorgestelde dingen: past
   simple" -> "dingen die je je voorstelt: past simple" (as P7 gloss).
6. Same-class sweep of the Dutch layer (all gloss/caption/note/
   instruction strings scanned): one more hit fixed — Q50 note
   "het Masters nodigt zestien uit" -> "The Masters nodigt zestien
   uit". No other calque / malformed compound found.

Text-export diff vs previous version: exactly the 7 lines above
(Q50 and Q111 notes appear twice: source + answers appendix).

## Rebuild
Scratch copy (hidden_files/w01/scratch-fix-en-nl-r2/build, OUT
repointed there; edition dir never ran run.py). Render under
tools/render.lock.d, owner fix-en-nl-r2-w01, claimed
2026-12-28T18:02:03Z at avail 1521MB after 122 polls; own lock
released. render/webpdf/flate-print/flate-web all rc 0. Outputs
copied back to the edition dir (svg/, cards/, both PDFs, text.md).

## Gates (all re-run)
- run: TOTAL 150, MODEL 92, zero FLOW OVERFLOW / HEAD TOO WIDE.
- freeze baseline: 8/8 core SVGs byte-identical, core integrity OK.
- freeze diff: added Latin 355, added CJK 21 (all U+3000).
- p8.py compare vs core: CLEAN, noted 76=76, missing=[] extra=0
  uncertain=[] keydiff=[150].
- occlusion_audit svg/: selftest OK, 0 flags.
- boxtitle_check: 30 titles, 261 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep: 46 boxes, 0 SPILL (212 OBSERVE).
- pdftotext print = web byte-identical, 49,458 B each; TO-FILL 6.
- 8 cards inspected visually: clean; AND YOU? box fits, P4 caption,
  P5 gloss and P8 Q111 note render correctly, no overflow/footer
  intrusion.

## New four SHA (bytes / sha256)
- 2027-w01-en-nl.text.md — 60,317 B — a6db5e8eed876be41039bfc7ae3fa7361d434e7678fb457840877895ff239c75
- The-Lucerna-VOL11-en-nl.pdf — 737,969 B — 4ff3c4a9444708984a9b392c01776441ffd2baecaa949ac08c9e2ee427607c2e
- The-Lucerna-VOL11-en-nl.web.pdf — 344,779 B — 45c2b489f9f8a95d437995d20b992f9fcf6a8d73947814ce2e84de521e7eceb1
- ABSTRACT.txt — 528 B — 600aba536b1dba2214d0095586d6a322cc41edd2e7d36a17643f6891dd34a925

Not self-certified FINAL — awaiting a fresh independent proofread.
