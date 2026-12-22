# FIX-LOG — 2026-w53-es-en

- 2026-12-22, published-edition correction (P8 note 148 wrong noun):
  stem "— ¿Dónde está la ___ del Sol? (A. Puerta · B. Liga)", key A.
  content8.py:93 note "Where is the square?" ->
  "Where is the Puerta del Sol?" (correct noun Puerta del Sol,
  cf. correct es-de note "¿dónde está la Puerta del Sol? Wo ist
  die Puerta del Sol?"; explanation written natively in English).
  Count-asserted Python replace (==1) in content8.py and in
  2026-w53-es-en.text.md; no other change; core-es untouched.
- Re-ran run.py (zero FLOW OVERFLOW / HEAD TOO WIDE, TOTAL 150,
  P8-keys 2411/2560), re-rendered print/web serially under render
  lock (claimed avail 1,034 MB, own lock released; es-fr rendered
  after in same lock hold, separate process).
- Gates: freeze baseline core 8/8 byte-identical; freeze diff
  added CJK 8 all U+3000, added Latin 448; p8 extract 150/150,
  compare CLEAN missing=[] extra=0 keydiff=[137, 138];
  occlusion 0 flags, NEW vs core 0; boxtitle 48 titles / 301 body
  lines 0 DEFECT; spill 38 boxes / 151 candidates 0 SPILL;
  checks PASS (8 svg, TO-FILL 11, CJK ideographs 0); style rc=0;
  pdf_edge 8 pages 0 TOUCH 0 NEAR; pdftotext print/web
  byte-identical 52,249 B; old note "Where is the square?" grep 0
  in content8.py, .text.md, P8 SVG and PDF text. P8 card viewed
  full-page + tail crop: "148. A — Where is the Puerta del Sol?"
  single line, no overlap, footer clear.
- New four SHA: text 51,254 B
  120e6af73928527dcc2635b1428c2f10150e80ccb0481b5a6de268ec4cc9ebf8;
  print 547,943 B
  84f116483cf4b0f4027ffad20cfc066b10b4c995f87a137ab2f71aea1f9e0679;
  web 300,185 B
  f9e51cea0eabdd22c7e44cec9cd898570d9dca95182708c70a2cf41799605d2b;
  ABSTRACT 307 B
  65064583ea9c252b01c40784bbb5c3547fad92644b206113c5203bef1456ec00
  (unchanged). P8 SVG sha256
  6afc4fbc33a8fc1e6ac664fb444123f184a090de39dafcdd4731c9564a63dda6.
- Scratch: hidden_files/w53/scratch-fix-es-en-fr/ (qc/ crops).
  No git, no insert, no index.json change, no publish.
  Not self-certified FINAL; awaiting independent re-proof,
  correction commit by publisher afterwards.
