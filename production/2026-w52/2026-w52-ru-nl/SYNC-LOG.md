# SYNC-LOG — 2026-w52-ru-nl (takeover, 2026-12-15)

- Predecessor builder(s) were killed by restart drain before render:
  edition dir already held the Dutch explanation layer
  (content12/34/56/7/8.py, bslib4.py, render.py), 8 SVGs,
  `2026-w52-ru-nl.text.md` and `ABSTRACT.txt`, but no cards, no PDFs,
  no WEEKLY-KIT, no proofread record. Scratch
  `hidden_files/w52/scratch-fanout-ru-nl/` held map.json, gen_map_nl.py,
  apply_map.py and gate logs (takeover..takeover4).
- Takeover verification before trusting the layer: full read of the
  text export (910 lines) against core-ru; TO-FILL list byte-identical
  to core (19, diff of extracted lists empty); diff vs core confined to
  explanation strings + footer/page-line/gloss prefix in bslib4.py +
  print-PDF name in render.py; Russian core strings, keys, captions'
  credits and TO-FILL bodies unchanged.
- One defect found and fixed by takeover: `svglib.py`
  `_D5_READER = "cjk"` -> `"latin"` (Dutch reader; sibling ru-de
  precedent). Routing branch is identical for cjk/latin, so the 8 SVGs
  rebuilt byte-identical in size; the value is now correct on record.
- Rebuilt with run.py (TOTAL 150, 0 overflow), re-exported text.md
  (69,261 B, 150 exercises, 304 blocks, 51 `###` headings = core
  parity), re-ran all gates (takeover5 logs in scratch), then rendered
  cards + print + web under the shared render lock.
- Not published: no insert, commit or push; `index.json` untouched.
