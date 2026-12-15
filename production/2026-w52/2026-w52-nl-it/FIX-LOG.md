# FIX-LOG — W52 nl-it (VOL.9)

## Fix round 2026-12-14 (proofread-round2-independent, 1 finding)

Finding: P1 DEZE WEEK box agenda subline
`Agenda van de week\u3000La settimana in agenda` (content12.py
line 71, 19pt, x=1461.5) ended at x=1862.2 against box right edge
1862.0 — zero right padding, ink ~1px past the beige box edge.

Fix: Italian shortened to `Date della settimana`
(`Agenda van de week\u3000Date della settimana`), count-verified
single replacement in content12.py; Dutch core layer untouched.
Measured (edition svglib PIL advance / boxtitle ink math):
advance 377.6, advance end x=1839.1, ink right x=1839.2,
box right edge 1862.0, right padding 22.8 units (was -0.2).

Same-class sweep (scratch-fix-nl-it/sweep_padding.py, ink right
edge vs containing cream/cloth rect or shead rule end, all 8
pages): 278 lines measured. Before fix, pad <18: the agenda line
(-0.2) and P6 shead `VOOR WIE IS DIT BELANGRIJK?` (0.5). After
fix: agenda pad 22.8; smallest box-line padding 21.6; band
sublines pad 28.6-30.2. The P6 shead is the frozen Dutch core
head at core size (content56.py line 139 identical in core-nl,
text_w 422.3 < column 422.5, no HEAD TOO WIDE, ink inside the
column, rule spans the column by design) — adjudicated not a
box-edge defect and not shortened, as shortening would alter
the frozen core layer. No other line touches its edge.

Rebuild + gates (scratch-fix-nl-it/ logs): run.py TOTAL 150,
zero FLOW OVERFLOW / HEAD TOO WIDE; dump_reg 150; export text;
freeze diff added CJK 9 (all U+3000), added Latin 455; p8
compare CLEAN 150/150, missing=[], extra=0, keydiff=[137,138];
occlusion_audit selftest OK, 0 flags, NEW vs core 0;
boxtitle_check 25 titles / 234 body lines, 0 DEFECT/OBSERVE/
marginal; spill_sweep 26 boxes, 0 SPILL, 68 OBSERVE.
Re-rendered cards/print/web under render.lock.d (atomic claim +
owner.txt, avail 1014 MB at claim, own lock released after);
flate_to_jpeg q80 print+web (q85 pre-authorized for this round,
not needed): print raw 3,989,037 B -> 843,811 B, web raw
1,824,624 B -> 504,113 B; 72dpi mean render diff raw vs q80
print 0.000083, web 0.000140 (<=0.0005); pdftotext print == web
byte-identical 52,311 B, q80 text == raw text both; TO-FILL 9 in
print, web and text.md; both PDFs 8 pages 1462.5x2025 pt.
8 cards viewed full-size; P1 agenda subline padding clear
(crop checked). ABSTRACT unchanged.

Four SHA before fix: text
c9552f2e797708c8505a82f0a47b9986e7a0fe3b963c958af5e74b5b43ca20fc
(53,842 B); print
71dd39176721d19c0f518e993141abcfc8e46889e5b97da4f9120588a6cf0e14
(843,812 B); web
563806c3b56b08dfe88c4b976117411cfdf33f21f2e58536038a46ee33f6f560
(504,113 B); ABSTRACT
576b236ed3e02af1a6d1000b042790ac904426a0ab56a2a6c3c5035b660c7add
(527 B).

Four SHA after fix: text
36b37d856cef46cc1714bb2e1c80a0779bf4b4451be767677462c0b6597d4812
(53,840 B); print
cb90bfdb050363659c755b3c896587e16b2b50a42bf5db8f08686485a444cd09
(843,811 B); web
4f1b61d8235c0a435f56d768b1809ac00f49be5b11c1c79ffaa84e8a7a970874
(504,113 B); ABSTRACT
576b236ed3e02af1a6d1000b042790ac904426a0ab56a2a6c3c5035b660c7add
(527 B, unchanged).

Core nl FINAL four SHA unchanged (text
0d6a19436e56e4ec1042705b0ae423cb1ae6df8e2c8864d61865f72c108c0e40
49,537 B; print
bcfa72d20dd3d09723cecc3f84f6c3c2f420d36112d1c714bba4b4f0bd31ccbe
2,245,521 B; web
fcbff0771a7318386887cf22a387ffd8977b57659f56061439651f5b42c8a507
833,579 B; ABSTRACT
93bce39772fb265a945aa330058d9385d1b5e5ea5c17c452d844e8fbaca93176
506 B). TO-FILL 9 verbatim. No insert/commit/push;
weekly-direct untouched. Not FINAL: a fresh full independent
proofread round is required before FINAL/insert.
