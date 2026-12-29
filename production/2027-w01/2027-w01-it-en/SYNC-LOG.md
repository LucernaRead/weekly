# SYNC-LOG — 2027-w01-it-en
- 2026-12-28 builder: copied core-it (FINAL, text SHA 575fa8f7… verified) to
  edition dir; explanation layer translated to English via map.json +
  apply_map.py (269 entries, 516 replacements, two-phase count-verified),
  3 layout fixes; Italian core text unchanged.
- Continuation builder (predecessor killed by restart drain): verified disk
  state (SVG/text/ABSTRACT/proofread-round1 done, PDFs still core copies),
  moved core-copy PDFs to scratch-fanout-it-en/core-artifacts, set render.py
  print name to La-Lucerna-VOL11-it-en.pdf, re-ran all gates zero, rendered
  under lock + memory gate, webpdf + flate_to_jpeg q80 print/web.
- First render print PDF font-bloated (10.9 MB, 6,514 Newsreader subsets,
  transient fontconfig); re-render under lock normal (461,315 B, 26 fonts).
  pdftotext print=web byte-identical; TO-FILL 8 preserved, none filled.
- Not published: no insert/commit/push, index.json untouched.
