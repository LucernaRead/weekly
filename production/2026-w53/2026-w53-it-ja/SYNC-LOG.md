# SYNC-LOG — 2026-w53 it-ja

- Source: `core-it` (FINAL, independent proofread round 6, 2026-12-21).
  Core four SHA verified before and after; unchanged.
- Edition created as a copy of core-it minus deliverables; `svglib.py`
  replaced with the W53 en-ja Japanese layer verbatim (JP face layering,
  kern-off measurement, kinsoku, Latin→CJK junction pad).
- Translation: map.json two-phase count verification — 271 entries,
  503 replacements + 5 per-file ESERCIZI headings. Italian core layer
  frozen; explanation layer Japanese throughout. Furniture from W52 it-ja
  same slots, VOL.9 → VOL.10.
- Fixes (count-asserted scripts in scratch `scratch-fanout-it-ja/`):
  fix1 P2/P6 gloss shortening (flow overflow), P7 B1 head 23.5 pt;
  fix2 P1 word-of-week title revert (occlusion EDGE);
  fix3 P1 top-line shortening (overlap with date line), match instruction
  意味を合わせなさい (column overflow);
  fix4 P1 bridge rewording (line break).
- Build: run.py TOTAL 150 zero warnings; dump_reg.py registry + text export.
  Render under `tools/render.lock.d` (atomic mkdir + owner.txt, memory
  gate ≥500 MB; claimed with 0 waits both times, released own lock only).
  Print: flate q80 + font_dedup. Web: webpdf + flate q80.
- Gates: freeze baseline 8/8 + diff rc0 (added CJK 3,805 = Japanese
  explanation layer); p8 CLEAN 150/150; occlusion 0; boxtitle 0/0/0;
  spill 0; seam scan 724 joins 0 flags; pdftotext print == web ==
  raws byte-identical; render diff worst print 0.000032, web 0.000264;
  pdffonts CJK JP only; 8 cards inspected, QC crops in scratch `qc/`.
- TO-FILL 11 occurrences / 8 groups, same order as core, unfilled.
- Deliverable hashes in WEEKLY-KIT.md.
- Not published: no insert, commit, push, git operation, or index.json
  change. Awaiting independent proofread; not FINAL.
