# FIX-LOG — 2027-w01-en-fr (VOL.11), core Q115 sync fix

Date: 2026-12-28. Source: core-en fix round 2 (core FIX-LOG.md);
new core text sha256
22b450cb2ebce7147e8920351ee3bb312ab2d621d8f2c7a4c528c4a9b882ff6e.
Builder self-check only — not FINAL; independent round still required.

## Defect synced (only this item)

P8 cloze Q115 "the crowd (115)__ pink in Sydney" (A. wears B. wear
C. wearing) printed key "wear (wear = pluriel)", contradicting P7
Q110 correction ("crowd wear" wrong verb -> "crowd wears") and
P1/model "the crowd wears pink". Fix: content8.py cloze registry
("A2", "wear", "wear = pluriel") -> ("A2", "wears",
"wears = troisième personne") — French explanation-layer note.
Nothing else touched: text diff = exactly 3 lines (registry key,
note, answer 115); changed SVG exactly p8-test.svg, p1–p7
byte-identical; "wear = pluriel" absent from source/text/SVG/PDF.

## Build

- run.py: TOTAL 150, MODEL 92, zero FLOW OVERFLOW / HEAD TOO WIDE.
- dump_reg: registry 150 (P1–P8 10/17/18/18/18/18/12/39;
  A2 60 / B1 68 / B2 22); text re-exported via scratch
  export_text_fanout.py.
- Render under tools/render.lock.d (atomic mkdir + owner.txt
  "fix-en-fr-q115-w01", claimed 2026-12-28T16:39:44Z after queue,
  available 1469MB >= 500MB gate), own lock released after render;
  web PDF via tools/webpdf.py, both PDFs flate_to_jpeg --quality 80.
- KIT core SHAs updated to new core (text/print/web; ABSTRACT
  unchanged), final-file SHAs updated.

## Gates (re-run on final files)

- occlusion_audit.py svg/: selftest OK, 0 flags.
- p8.py compare vs core-en P8: CLEAN, 76=76 noted, missing=[]
  extra_count=0 uncertain=[] keydiff=[150] (writing note, as before).
- pdftotext print vs web: byte-identical, 49,663 bytes each (>0);
  key prints "115. wears (wears = troisième personne)".
- pdfinfo: 8 pages both, 1462.5x2025 pt.
- P8 card viewed: Q115 options + answer in place, no
  overflow/overlap/footer intrusion. Zero findings in self-check.

## Final files (SHA-256 / bytes)

- 2027-w01-en-fr.text.md — 61,624 B — 31acdddded3b9876ab70399863ec15752df843fb6acb82931a67e023bfe02fe1
- The-Lucerna-VOL11-en-fr.pdf (print) — 741,513 B — a2d32194a502e6d9f3f6a6640b62225a4f51af9ad208f35421919511e489b50c
- The-Lucerna-VOL11-en-fr.web.pdf (web) — 348,322 B — 50aabdd2a5e15c0dc9a69fb0eaf95b301e2b78235afc059601e26f8e080a5fc7
- ABSTRACT.txt — 535 B — 35604ed29203f986eecac502683417ba7689207e8c96d50e3a9dfc9454e6b932 (unchanged)

Nothing published; no insert, commit, push, or index.json change.
