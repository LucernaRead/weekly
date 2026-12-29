# FIX-LOG — 2027-w01-nl-ja

## 2026-12-28 round2 D2: cards PNG CJK<->Latin/digit junction overlap
Independent proofread round 2 (proofread-round2.md): P8 answers
49/50/51/61/64/89/128/133 glyph overlap at CJK->Latin/digit
seams on cards/p8-toets.png; print/web PDF and SVG coordinates
clean. Whole-edition same-class sweep: all fractional-size CJK
runs (13.5/13.8/18.5/19.5/20.5/21.5) affected in proportion to
run length; Latin->CJK seams checked too.

Root cause (probe 2026-12-28): CairoSVG card raster hinting
rounds the CJK advance to a whole pixel — pitch = round(size)
per full-width glyph (13.5->14, 19.5->20, 20.5->21, 13.8->14;
integer sizes exact). PIL measurement used the true advance, so
a 16-glyph run at 13.5 drew 8px wider than measured and ate the
space before the next Latin run. PDF rendering uses the true
advance, hence clean.

Fix (svglib.py, seam-widening precedent it-ru/en-ru + en-ja
junction pad):
- _measure: CJK-face (serif/sans cls) kern-off width scaled by
  round-half-up(size)/size, so wrap, anchored totals and run x
  match the card renderer; PDF gains that much junction air.
- _junction_extras (new, wired into text_w and Page.text total
  + per-boundary advance): Latin->CJK no-space boundary gets
  unkerned-minus-kerned delta + 2.5% of the Latin run (en-ja);
  CJK->Latin/digit no-space boundary gets flat 0.15em pad
  (pitch fix alone left 対PSV/門3 only 2-3px ink gap).
  Space/U+3000 and CJK closing-punctuation boundaries get none.
- content34.py P4 gloss: de winterstop 冬の中断 -> 冬休み.
  Pitch-scaled measurement rewrapped the gloss 3->4 lines
  (FLOW OVERFLOW P4-feature); shortening keeps 3 lines.
  Explanation layer only; Dutch core layer untouched.

Rebuild: scratch copy (hidden_files/w01/scratch-fix-nl-ja-r2/
build, OUT scratch-relative), run.py TOTAL 150 zero
FLOW OVERFLOW/TOO WIDE. Gates re-run: occlusion_audit 0 flags
(selftest OK); boxtitle 25 titles/341 lines 0 DEFECT/0 OBSERVE;
spill_sweep 26 boxes 0 SPILL (77 OBSERVE); freeze diff added
CJK 2978, added Latin 59 strings (CJK-boundary rewrap fragments,
adjudicated); p8 compare CLEAN 150/150 missing=[] extra=0
keydiff=[137,138]. Render under render.lock.d, memory gate
avail 2398/1581 MB (>=500), own lock released. pdftotext
print = web byte-identical 54,472 B; TO-FILL 9/9/9; both PDFs
8 pages 1462.5x2025 pt; pdffonts CJK JP only emb/sub/uni yes.
8 cards viewed in full; flagged P8 junctions native-pixel crops
re-checked — clear air at every seam; no overflow/footer
intrusion. P8 last answer baseline y=2551.3 unchanged.

New SHA-256 / bytes:
- 2027-w01-nl-ja.text.md 84d776c27ab93c5a86f6eed6c0b36a538d2ea9dc27e67758ba4b3014cabb3838 53,513 B
- De-Lucerna-VOL11-nl-ja.pdf 629c099edaa62d76113a0e5d5093548184c5d1f66e32b4fae2b2704308bad056 1,068,346 B
- De-Lucerna-VOL11-nl-ja-web.pdf 5e998dba610fbd897059184e41a000a8f740c7ee3e85b3da208ce288b931b110 907,823 B
- ABSTRACT.txt a30ef1ebdd2284c981eb6e70e26f67dbae3bff0b55e1582d3005a2fdfbac1a10 654 B (unchanged)

Not FINAL, not published, no git. Independent re-proofread of
the fix required.
