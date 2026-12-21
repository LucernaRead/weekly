# SYNC-LOG — W53 nl-de fan-out (2026-12-21)

Base: core-nl FINAL (proofread-round6-independent, zero findings); core
four SHA recomputed and matched core KIT exactly before copying.
Method: copied core *.py + assets/ to the edition dir; German explanation
layer via scratch trans1–4.py → map.json (254 entries, 492 occurrences)
+ apply_map.py two-phase count-verified (coverage check: every CJK
string literal in core is in the map or a known special; specials:
page line Seite {n} von {total}, model-text line, _D5_READER=latin;
D2 trailing-space fix ported into svglib.py). Dutch core layer frozen;
freeze baseline 8/8 byte-identical, freeze diff added CJK = 15 × U+3000
only, added Latin 453 strings.

Layout shortenings after first build (German strings only; each mirrored
into trans*.py + map.json so the map reproduces the shipped sources):
1. P3 gloss (FLOW OVERFLOW P3-feature): articles dropped and
   Spendenendstand → Endstand so the gloss box is 4 lines
   (oudejaarsconference Silvesterkabarett · cabaretier Kabarettist ·
   podium Bühne · eindstand Endstand · laatste uur letzte Stunde).
2. P5 gloss (FLOW OVERFLOW P5-main): de Mol der Maulwurf (Saboteur in
   der Show) → de Mol Maulwurf (Saboteur).
3. P1 kicker (occlusion TEXTX vs date line): NIEDERLÄNDISCH,
   WÖCHENTLICH → Jede Woche.
4. P1 box title (occlusion TEXTX): DE WEEK IN CIJFERS　Die Woche in
   Zahlen → DE WEEK IN CIJFERS　In Zahlen.
5. P7 golden translations (occlusion COVER, last line under the
   VOLGENDE WEEK box): NK/Mol/F1/Klein translations shortened
   (Mo., 28. Dezember: … / Sa., 2. Jan., 20.30 Uhr, NPO 1: … /
   Nur F1, ganzjährig ab 12: … Fontänen. / Klein anfangen schlägt
   große Vorsätze.), saving two wrapped lines in the right column;
   a remaining descender clip on the card crop was cleared by the
   F1 shortening and re-verified on a qc crop.
6. P1 agenda/contents titles (boxtitle 2 DEFECT): Die Woche im
   Überblick → Wochenüberblick; In dieser Ausgabe → Inhalt.

Final gates (2026-12-21): run.py TOTAL 150 zero warnings; freeze
baseline+diff as above; p8 compare CLEAN 150/150 keydiff [137, 138];
occlusion 0 flags NEW 0; boxtitle 0 DEFECT/0 OBSERVE; spill 0 SPILL
(69 OBSERVE); registry vs core page/level 150/150, keydiff
[137, 138, 150] sanctioned; render under render.lock.d (own lock,
MemAvailable 1,930 MB final render, released); print/web flate_to_jpeg
q80, pdftotext print == web 53,429 B byte-identical, render diff
≤0.0005; 8 cards viewed. TO-FILL T1–T6 (8 printed markers) verbatim
from core, nothing pre-written. No git, no publish, index.json
untouched, core and other editions untouched.
