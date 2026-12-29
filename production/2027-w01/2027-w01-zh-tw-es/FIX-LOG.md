# FIX-LOG — 2027-w01-zh-tw-es

- 2026-12-28 core-sentence sync fix (zh-tw-nl proofread-round2
  problem 1, core layer P6): content56.py:130
  「比連假前後各多一天多」→「比連假前多兩天、後多一天，共多三天」
  (verbatim core fix). Nothing else changed: Spanish layer
  untouched, TO-FILL 31 preserved, zh-cn not consulted.
- Rebuilt in scratch-zh-tw-es-syncfix (edition dir run.py not run);
  render under render.lock.d (avail 3381 MB, own lock released):
  render.py + webpdf.py + flate_to_jpeg q80 + font_dedup both PDFs.
- Gates: TOTAL 150 (10/18/18/18/18/18/12/38), zero overflow;
  checks.py PASS; freeze --strict-cjk added CJK 0 except P6 +8
  (the synced sentence vs pre-sync core SVG); p8 CLEAN 150/150;
  occlusion 0 flags NEW 0; boxtitle 46/577 0/0/0; spill 46 boxes
  0 SPILL 159 OBSERVE; pdftotext print=web byte-identical
  106,409 B, 8 pp 1462.5x2025; pdffonts TC face only;
  P6 card + P1/P8 spot-viewed clean, new sentence correct.
- New four SHA: text 6e1fcc7267278c20594e7c65aec9162e27866149bdf7b70832d7873853d5002a
  (50,005 B); print 010791ef91ee4d366244137cc642ef88b384ca66dc3b3a3fc73081d40a5534a1
  (1,099,954 B); web ccb19a91f09fc13faa9a4d74b2650ecfe945e04c408e3a1acb3d1fcfb2729719
  (902,594 B); ABSTRACT a07e5aae54ea0eb05ac9847ff28188fc2e893b0f653c6f78bc9acaddffb15075
  (534 B, unchanged). Old text 9da4a1ae… superseded.
- Not published, no git, not self-certified FINAL.
