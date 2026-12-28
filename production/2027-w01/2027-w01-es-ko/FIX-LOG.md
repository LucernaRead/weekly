# FIX-LOG — 2027-w01-es-ko (VOL.11)

Fix for proofread-round2-independent.md NOT FINAL item 1 (only item).

- Change (explanation layer only, Spanish core byte-untouched):
  `content56.py:229` answer note 91
  «2,000유로 이하는 복권 판매점에서 지급» →
  «2,000유로 미만은 복권 판매점에서 지급»
  (matches P6 body: menos de 2.000 administración / 2.000 o más banco).
  Key 91 remains C. Applied via exec Python replace script (count=1).
- Rebuild: tools/run_build.py wrapper, scratch
  hidden_files/w01/scratch-fix-es-ko-note91 (run,render), render lock
  atomic mkdir+owner.txt claimed at MemAvailable 548MB, own lock
  released; run.py never run in edition dir. No FLOW OVERFLOW /
  HEAD TOO WIDE / BOX warnings; TOTAL 150, MODELO 83.
  SVG diff vs pre-fix: p1–p7 byte-identical, only p8 changed.
  Outputs (svg/cards/print/web) copied back; .text.md re-exported.
- Gates re-run, all pass: checks.py PASS (badge1 footer8 TO-FILL11
  Han0 kana0); freeze diff rc=0 (added CJK 3,145, added Latin 131
  adjudicated fragments); p8 extract 150/150, p8 compare CLEAN
  missing=[] extra=0 keydiff=[137,138]; occlusion 0 flags NEW 0;
  boxtitle 64 titles 0 DEFECT; spill 38 boxes 0 SPILL;
  style_check rc=0 badges141 mismatch0; pdf_edge_scan 0 TOUCH/NEAR;
  pdftotext print=web byte-identical 54,862 B, TO-FILL 11 each;
  both PDFs 8 pages 1462.5x2025pt; pdffonts KR faces only
  (Noto Serif/Sans CJK KR / kr subsets), emb/sub/uni yes;
  8 cards viewed in full, no overflow/overlap/footer intrusion,
  P8 note 91 now reads 미만은.
- New four SHA-256 / bytes:
  - text 54,314 B c3ee5bb22aac63465dacfc6e4062c0610457a3e135ddb40467b28030268a51c5
  - print 599,744 B 77585a7affba3fae601a1710069729d504cde2a9b0967c4074aac0a274665b40
  - web 608,231 B 2d79b2ca32f99150f1f042cd556a2d603fe9d5436434096f469bad22a0cc480a
  - ABSTRACT 341 B 262d6655f3ee46ca8e627279526e23561602e339db0f935d4e14325ab752cdb8 (unchanged)
- WEEKLY-KIT.md SHA/bytes updated to post-fix values.
- Not FINAL: fresh full independent zero-problem round still required
  (SOP §8.4). Not published, no git.
