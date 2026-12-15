# FIX-LOG — 2026-w52-it-ko

Build 1 (2026-12-14): fan-out from core-it via it-en sibling swap
(493 replacements), KR font layer, D2/D2b port. All gates green;
visual inspection found 2 items:

1. P7 FRASI DELLA SETTIMANA page refs printed Italian «(Pagina 1)»
   etc. → «(1면)» … «(6면)» in content7.py.
2. P8 keys CJK↔Latin junction spaces collapsed at 13 px
   («크리스마스는12월», gap ≈0.6 px measured). Root cause: Hangul run
   advance used PIL kerned width (12.56/glyph at 13 px) while
   CairoSVG draws per-glyph rounded advances (13/glyph); a 6-glyph
   run eats 2.6 px of the 3.2 px following space. D2/D2b only covered
   runs ending with a space. Fix D2c in svglib.py: CJK-class
   (serif/sans) runs advance by per-glyph rounded sum regardless of
   trailing space; wrap widths unchanged, no line reflows.

Build 2: full rebuild (TOTAL 150, zero warnings), re-render under
render lock (available 2632 MB), flate_to_jpeg q80 + font_dedup,
dump_reg re-export. Gates rerun: checks PASS; freeze baseline 8/8;
freeze diff adjudicated (added CJK 3,695, Hangul+U+3000 only);
p8 compare CLEAN keydiff=[]; occlusion 0 flags; boxtitle 0/0;
spill 0 SPILL; pdftotext print/web byte-identical plain (51,294 B)
and -layout (106,082 B); render diff worst print 0.000045 / web
0.000312. P7/P8 zooms visually clean. Final hashes in WEEKLY-KIT §5.

Build 3 (2026-12-15): D-1 fix (independent proofread round 2, NOT
FINAL for this one class). P8 answer notes at 9.75 pt: Latin word /
digit directly followed by a Korean particle with no space
(«vedere의», «arrivare는», «1위부터») overlapped in true ink — 18
negative gaps (worst −1.07 pt, «La Vigilia는»), 7 more at
+0.03…+0.24 pt. Root cause: D2/D2b only corrected runs ending with
a space and D2c only CJK-class runs; a Latin/digit run not ending
in a space still advanced by PIL's kerned width, but CairoSVG
draws Latin unkerned (per-character advance sum), so the drawn
Latin ink overran the advance and the following Hangul run started
too far left (e.g. «76. vedremo — vedere» at 13 px: kerned
129.36 px vs drawn 131.58 px). Even with unkerned advance, natural
bearings at some junctions (a→는 ≈0.26 pt) stay under the 0.5 pt
gate, so a minimum ink-gap pad is required.

Fix D2d in this edition's local svglib.py copy only (shared tools
untouched): at every no-space run boundary where exactly one side
is Hangul (Latin/digit/punctuation ↔ Hangul, both directions),
advance = max(existing advance, unkerned drawn width − right ink
bearing of last glyph − left ink bearing of first glyph of next
run + 1.2 px target gap [= 0.9 pt] − letter-spacing). Bearings are
true-ink (PIL getmask2 at 400 px, offset-aware, cached) using the
edition's own font faces (bold/italic/KR honoured). Advance only
grows; spaced boundaries and wrap widths (text_w) are unchanged,
so no line reflows and spaced junctions keep their old gaps. The
guard also covers same-mechanism punctuation junctions the narrow
report scan did not count (»는 −0.51 pt, 요. −0.30 pt before).

COORDINATOR PROMOTION NOTE: the same svglib engine ships in every
Korean-reader edition (and any edition whose reader layer attaches
particles/counters to Latin words or digits without spaces), so
D2d should be ported to the shared engine / other ko editions
rather than rediscovered per edition. Only this edition's local
svglib.py was changed here.

Rebuild: run.py TOTAL 150, zero warnings; SVG text nodes identical,
only x positions moved right (max +3.5 px on P8, y unchanged).
Re-render under render lock claimed 2026-12-15T19:03:41Z
(available 1614 MB, gate ≥500), released own lock 19:05:43Z;
cards + print raw (cairosvg+pypdf) + web raw (tools/webpdf.py),
flate_to_jpeg q80 both, font_dedup print. Gates: junction rescan
on final print PDF — 313 no-space Latin/Digit↔Hangul junctions,
min +0.829 pt, 0 negative, 0 below 0.5 pt (L→H min +0.853,
D→H min +0.829, H→D +2.871, H→L +3.373); spaced junctions min
+2.262 pt, unchanged. Punctuation-inclusive scan (673 junctions)
min also +0.829 pt. Render diff q80 worst print 0.000019 / web
0.000312 (gate ≤0.0005, no q85). pdftotext print/web byte-identical
plain (51,294 B) and -layout (106,082 B); raw-vs-final text
identical both. Both PDFs 8 pages 1462.5×2025 pt; fonts KR only.
checks PASS; p8 compare CLEAN keydiff=[]; occlusion 0 flags;
boxtitle 0 DEFECT; spill 0 SPILL; freeze baseline 8/8; freeze diff
totals unchanged (added CJK 3,695, added Latin 266); dump_reg
registry 150, text export byte-identical. P8 crops q22/36/41/50/
63/64/71/97/101/102/103/111 visually clean (clear ink gap at every
named junction); P1/P8 cards inspected page-level, no overflow.
New hashes in WEEKLY-KIT §5. Awaiting a fresh full independent
proofread round; not self-certified FINAL.
