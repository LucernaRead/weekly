# FIX-LOG — 2027-w01-en-it Q115 core-sync fix (2026-12-28)

Problem: P8 Q115 "the crowd (115)___ pink" key was wear
(wear = plurale), contradicting P7 Q110 error-clinic correction
("The crowd wears pink", crowd vuole wears). core-en already fixed;
this edition synced to it. Nothing else changed.

Change: content8.py cloze_defs Q115 entry
("A2", "wear", "wear = plurale") -> ("A2", "wears", "wears = terza persona").
Registry + text export regenerated (dump_reg.py, export_text_fanout.py).
Diffs vs pre-fix: SVG p8-test.svg only (other 7 byte-identical);
text.md Q115 lines only (key, note, answers list).

New core-en identity (recomputed, matches dispatch text SHA):
- text 22b450cb2ebce7147e8920351ee3bb312ab2d621d8f2c7a4c528c4a9b882ff6e (51,796 B)
- print 6c9148c3f089cff5af8caccdf9efe6b146ef4012e0afef43a56d5776210843a7 (733,808 B)
- web 6fc15350ce3cf3c4963ef914c82c0fc777f0b5d0cdaeaf4bdf845790d3368f46 (340,613 B)
- ABSTRACT 55cab0d70f67337aed5df2cf4ca067efeaf0f655782e767246a7d1ae466a482b (425 B)
KIT core SHA updated accordingly.

Render: under tools/render.lock.d (claimed after 1,445 x 2s waits,
available 4,864MB >= 500MB; own lock released after). render.py ->
cards + print raw 3,811,615 B; webpdf.py -> web raw 960,927 B;
flate_to_jpeg q80 both.

Gates (all pass):
- run.py TOTAL exercises 150, MODEL 92, no FLOW OVERFLOW / HEAD TOO WIDE.
- occlusion_audit.py svg/: 0 flags (positive control fired).
- p8.py compare vs new core: CLEAN, noted 76/150 = core 76,
  missing=[], extra=0, keydiff=[150] (pre-adjudicated Italian Q150;
  Q115 now matches core).
- pdftotext print = web, byte-identical, 49,236 B; "115. wears
  (wears" present, "wear = plurale" absent.
- pdfinfo: 8 pages both, 1462.5x2025pt.
- P8 card visually checked: Q115 options + answer
  "115. wears (wears = terza persona)" clean, no overflow/footer hit.

New four SHA (SHA-256 / bytes):
- 2027-w01-en-it.text.md — 60,920 B — 9b14dafc3454d14a4bc0ff8c200a13c82adfced71e8e8d4cafd48ec9795f72aa
- The-Lucerna-VOL11-en-it.pdf (print) — 738,815 B — 6d0a41354d0826d97e5087d000a2f46dc359f9c74ce6fd8789a630d0879d1508
- The-Lucerna-VOL11-en-it.web.pdf (web) — 345,634 B — e968a784725f0ff01a7e885007806abb220f3b25e082f6f9a040ff73d9a05927
- ABSTRACT.txt — 458 B — 702b13ed5bb2d943f27beb13d0d13a87f9d0dac33061cab1a2581b0279cc3632 (unchanged)

No insert/commit/push/index.json; no other edition touched.
