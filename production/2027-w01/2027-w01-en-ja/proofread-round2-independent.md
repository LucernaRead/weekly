NOT FINAL — 2027-w01-en-ja independent proofread (round 2)

## Problem (1)
- P8 cloze Q115 / answer key 115: stem “the crowd (115)__ pink in Sydney”, options A. wears B. wear C. wearing; printed key “115. wear (wear＝複数)”. Should be A. wears (note: wears＝三人称). Evidence: same issue P7 Error Clinic Q110 marks “The crowd wear pink on Wednesday” as wrong verb and corrects to “The crowd wears pink”; P1/P8 model also use “the crowd wears pink”. The key and its Japanese note contradict the issue's own teaching. Inherited from core-en (content8.py registry “wear / wear = plural”), so fixing requires core correction + fan-out rebuild, not a Japanese-layer edit alone.

## Verified clean
- Four SHA-256 recomputed and match dispatch/KIT: text 76d6e516…a6cf2 (61,514 B), print f2b39243…d64e (861,961 B), web 6ff2b308…bea0 (744,236 B), ABSTRACT df31beb0…2f0d (595 B); core-en text d0be91a1…b2d5 matches.
- Full text read (P1–P8 + 150 answers): numbering 1–150 continuous, A2 60/B1 68/B2 22; all other keys rechecked against stems/chart (346−228=118; league 5+4+1=10); Japanese explanation layer native, glossed words occur in body, no residual English instructions; ABSTRACT single-line Japanese, no ASCII double quotes.
- Dates/weekdays rechecked with `date -d` Europe/London (2026-12-25 Fri … 2027-01-25 Mon): all printed pairs agree; facts consistent with trend-en.md, no new facts in fan-out; Readers' Corner disclosure and VOL.12 roll-over present.
- Gates rerun: occlusion_audit selftest OK, 0 flags; boxtitle_check 30 titles/333 lines, 0 DEFECT/0 OBSERVE; p8 compare CLEAN 76=76, keydiff=[150] only; freeze diff added CJK 2,533 (Japanese layer), added Latin 333 rewrap fragments; pdftotext print=web byte-identical 50,266 B; both PDFs 8 pages 1462.5×2025 pt; pdffonts JP faces only (Noto Serif/Sans CJK JP), emb=yes.
- All 8 cards viewed in full: no overflow/overlap/footer intrusion/tofu; captions match images with credits; CJK↔Latin seams clean.
- TO-FILL 6 markers (T1×2, T2, T3, T4, T5) present in text/print/web, per design and dispatch ruling not blocking FINAL; no answer depends on them.
