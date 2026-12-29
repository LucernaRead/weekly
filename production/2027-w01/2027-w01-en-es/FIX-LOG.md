# FIX-LOG — 2027-w01-en-es

## Q115 key sync fix (2026-12-28)

Core-en fix round 2 corrected P8 cloze Q115 "the crowd (115)__ pink
in Sydney" (A. wears B. wear C. wearing): printed key "wear (wear =
plural)" contradicted P7 Q110 correction ("crowd wear" wrong verb ->
"crowd wears") and P1/model "the crowd wears pink". New core text
sha256 22b450cb2ebce7147e8920351ee3bb312ab2d621d8f2c7a4c528c4a9b882ff6e.

Fix (only this item): content8.py cloze registry
("A2", "wear", "wear = plural") -> ("A2", "wears", "wears = tercera
persona") (Spanish explanation layer). Nothing else touched: text
diff = exactly 3 lines (key, note, answers line); changed SVG exactly
p8-test.svg, p1-p7 byte-identical. WEEKLY-KIT core four SHA updated to
the new core (all four re-hashed, match).

Rebuilt run.py TOTAL 150, MODEL 92, zero overflow warnings;
re-rendered under tools/render.lock.d (available 1875MB >= 500MB),
own lock released; web via tools/webpdf.py, both PDFs
flate_to_jpeg --quality 80.

Gates: occlusion_audit svg/ 0 flags (selftest OK); p8 compare vs core
CLEAN 76=76 missing=[] extra_count=0 uncertain=[] keydiff=[150]
(writing note translated, as before); pdftotext print=web
byte-identical 49,440 B, key prints "115. wears (wears = tercera
persona)", "wear = plural" absent; both PDFs 8 pages 1462.5x2025 pt;
P8 card viewed, no overflow/overlap/footer intrusion. Builder
self-check only — not FINAL; independent round still required.

### Final files after Q115 fix (supersede KIT history)

- 2027-w01-en-es.text.md — 61,995 B — 255c4b14e90a6430ffda92bbd42c90a9c33041dea9c5c5561030d3a83c39f3f5
- The-Lucerna-VOL11-en-es.pdf (print) — 742,529 B — df8a27b632f63da21a3a0a5df872e920711b139230dec13729027c0fdf2d900b
- The-Lucerna-VOL11-en-es.web.pdf (web) — 349,356 B — 23c646cd0bf55fe8b8c343c7b61725bd6374c19153592a9d800f880d1999210a
- ABSTRACT.txt — 560 B — 3219b32afd21dddabbdf365eca7ee9d08a15ebb9a0e9307f1dafccffca9adaad (unchanged)

No insert, commit, push, index.json (coordinator's job).
