# FIX-LOG — 2027-w01-it-de (VOL.11)

## Fix round after proofread-round2-independent (NOT FINAL, 1 finding) — 2026-12-28
- P3 Befana credit: «Immagine: Bartolomeo Pinelli — Wikimedia Commons, CC0» → «Bild: Bartolomeo Pinelli — Wikimedia Commons, CC0» (content34.py; German explanation layer only, Italian core untouched).
- Rebuilt: run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE / NOSPACE; dump_reg.py text export 1,863 lines; render.py + webpdf.py + flate_to_jpeg q80 under render.lock.d (claimed avail 1,760 MB, released).
- Gates: occlusion_audit 0 flags (selftest fired); boxtitle_check 28 titles/207 lines, 0 DEFECT/OBSERVE; spill_sweep 29 boxes/91 candidates, 0 SPILL, 91 OBSERVE; p8 compare CLEAN 150=150, missing=[] extra=0 uncertain=[] keydiff=[]; freeze diff added CJK 49 (all U+3000), added Latin 482 = German layer.
- pdftotext -layout print vs web byte-identical (109,812 B each); «Bild: Bartolomeo» present once; TO-FILL exactly 8 retained; P3 card viewed, credit clean, no overflow/overlap/footer intrusion.
- Gate logs: scratch-fanout-it-de/fix-round2-*.log (hidden_files/w01).
- Awaiting fresh independent zero-finding proofread round before publication. No git/publish/insert.

## Deliverable hashes (2026-12-28, after fix)
    a6c83ee1dfb8917de569334e7645ed088d0f534a7eed860112930fc23e5db238  2027-w01-it-de.text.md (50,471 bytes)
    59a01aa833035fb3396a39b8714ff361d3fee83346ad3916eacc4d9212a1e807  La-Lucerna-VOL11-it-de.pdf (463,323 bytes)
    5717ca764efca392a02405c8feb638ba87d930ae4f2f17fc2c72e01b72ad36a8  La-Lucerna-VOL11-it-de-web.pdf (360,821 bytes)
    8e26c79a5a192c80a0ccf557df061af20da83b13a7135283520b1443e48ef0af  ABSTRACT.txt (352 bytes)
