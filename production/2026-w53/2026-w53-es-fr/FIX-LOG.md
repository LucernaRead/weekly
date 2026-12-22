# FIX-LOG — 2026-w53-es-fr

- 2026-12-22, published-edition correction (P8 note 148 wrong noun):
  stem "— ¿Dónde está la ___ del Sol? (A. Puerta · B. Liga)", key A.
  content8.py:93 note "¿Dónde está la plaza ? Où est la place ?" ->
  "Où est la Puerta del Sol ?" (correct noun Puerta del Sol,
  cf. correct es-de note "¿dónde está la Puerta del Sol? Wo ist
  die Puerta del Sol?"; explanation written natively in French).
  Count-asserted Python replace (==1) in content8.py and in
  2026-w53-es-fr.text.md; no other change; core-es untouched.
- Re-ran run.py (zero FLOW OVERFLOW / HEAD TOO WIDE, TOTAL 150,
  P8-keys 2443/2560), re-rendered print/web serially under render
  lock (es-en first, then es-fr avail 1,064 MB, separate process,
  own lock released).
- Gates: freeze baseline core 8/8 byte-identical; freeze diff
  added CJK 8 all U+3000, added Latin 445; p8 extract 150/150,
  compare CLEAN missing=[] extra=0 keydiff=[137, 138];
  occlusion 0 flags, NEW vs core 0; boxtitle 48 titles / 305 body
  lines 0 DEFECT; spill 38 boxes / 151 candidates 0 SPILL;
  checks PASS (8 svg, TO-FILL 11, CJK ideographs 0); style rc=0;
  pdf_edge 8 pages 0 TOUCH 0 NEAR; pdftotext print/web
  byte-identical 53,402 B; old note grep 0 ("Dónde está la plaza"
  / "Où est la place") in content8.py, .text.md, P8 SVG and PDF
  text. P8 card viewed full-page + tail crop:
  "148. A — Où est la Puerta del Sol ?" single line, no overlap,
  footer clear.
- New four SHA: text 52,375 B
  3e14b288b1ec5d75fcaf839734ed2cad84789003b16a8a211f162e85067c5e19;
  print 548,827 B
  f0b8a40cafe49914f7b460d418161de133bf05e67c9e676ad08e9f5ec9ae4bb3;
  web 301,125 B
  913916171af1b5e838a07102de6cc662977aae0657c6f3ef92e9c51c259e8535;
  ABSTRACT 348 B
  35a7835bdd49f449c57bc3f5a73e911e01fd7a1a3f02a40bde62069639d350af
  (unchanged). P8 SVG sha256
  df7858db8825e7cc6c72ec44930c3e6b0e1e1076e06233fd2346e0367aa68cae.
- Scratch: hidden_files/w53/scratch-fix-es-en-fr/ (qc/ crops).
  No git, no insert, no index.json change, no publish.
  Not self-certified FINAL; awaiting independent re-proof,
  correction commit by publisher afterwards.
