# FIX-LOG — 2026-w53-de-zh-tw
## Fix log

- 2026-12-22 fix (independent proofread round 2, sole issue): P7 LESERBRIEFE
  defer line wrapped「將刊登在 VOL.1 / 1。」(VOL.11 split, read as VOL.1).
  Shortened in content7.py (exec replace, count-asserted 1) to
  「將刊於 VOL.11。」— VOL.11 now whole on one visual line (P7 card viewed).
  Whole edition re-rendered, all gates re-run: run TOTAL 150 zero warnings
  (P7 col3 ends 1454.5); freeze baseline 8/8 + diff rc=0 (added CJK 1,994,
  added Latin 221 adjudicated as before); p8 compare CLEAN 150/150
  missing=[] extra=0 uncertain=[] keydiff=[]; occlusion 0 flags;
  boxtitle 30 titles/304 body lines 0 DEFECT/0 OBSERVE; spill 32 boxes
  0 SPILL/96 OBSERVE; kinsoku visual-line scan 1,459 lines 0 violations;
  CJK runs 446 all Noto CJK TC, non-TC 0; Simplified-only probe {};
  .text.md complete (TOC S.2–S.8, SÄTZE DER WOCHE, stems), internal grep 0;
  pdftotext print=web byte-identical 45,218 B, TO-FILL 10/10/10;
  print render diff worst 0.000164 mean 0.000040, web worst 0.000217
  mean 0.000077 (≤0.0005); 8 cards viewed, no overflow/overlap/footer
  intrusion. Render lock claimed atomically (mkdir + owner
  `w53-de-zh-tw-fix-vol11`, MemAvailable 1,606,428 kB ≥500 MB), own lock
  only released after marker check. Four SHA above re-measured after fix.
  Not published; awaiting independent re-proofread.
