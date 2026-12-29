# FIX-LOG — 2027-w01 ja-es (VOL.11), 2026-12-28

Fixes for independent proofread round 2 findings 1–8 (Spanish
explanation layer + ABSTRACT only; Japanese core byte-identical,
answer keys unchanged — #36 key stays core `4,000`, only its Spanish
note now reads `4.000`; 7 TO-FILL bridges left unfilled by design).
Applied via scratch map (`hidden_files/w01/scratch-fanout-ja-es/`,
map.json 223 entries / 475 replacements, two-phase verify-then-write,
sources recopied from core-ja; pre-fix map kept as map.json.pre-r2fix):

1. ABSTRACT: `las finales de vóley y rugby escolar en Hanazono` →
   `las finales de vóley escolar y de rugby en Hanazono`.
2. P8 note 59: `Campeón anterior: Tōyama` → `…: Higashiyama`.
3. P2 gloss: `松の内 adornos de Año Nuevo` →
   `松の内 periodo de los adornos de Año Nuevo`.
4. P4 gloss: `連覇 títulos　挑む buscar` →
   `連覇 títulos seguidos　挑む aspirar a`.
5. P2 gloss: `小寒 shōkan` → `小寒 shōkan, frío menor`.
6. P7 heading: `(citadas de este número)` → `(tomadas de este número)`.
7. P7 frame: `hazlo antes de la fecha indicada` →
   `hazlo a más tardar en la fecha indicada` (〜までに inclusive).
8. Typography: note 75 `lengua japonesa`; note 36 `4.000 por sesión`;
   P5 gloss `情報 informática`.

Rebuilt: run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
OPTION TOO WIDE (P2 flow y=1463/1540, P4 y=1431/1440); dump_reg +
textmd; render under atomic render lock (claimed
2026-12-28T15:13:13Z, MemAvailable 2,891 MB; 2,539 MB before
webpdf; own lock released 15:17:41Z); print via jpeg_passthrough
q80 + font_dedup, web via webpdf + flate_to_jpeg --quality 80.
Gate logs in scratch `r2fix/`.

Gates re-run: freeze diff --strict-cjk RC=0, added CJK = 0; p8
compare CLEAN 150/150, missing=[], extra=0, keydiff=[137–140];
occlusion RC=0 selftest OK, 0 flags, NEW vs core 0; boxtitle 35
titles / 480 body lines, 0 DEFECT; spill 35 boxes, 0 SPILL, 121
OBSERVE; ja-core-checks kinsoku [], TO-FILL 7, VOL.11×10/VOL.10×0;
pdftotext print=web byte-identical 52,706 B, TO-FILL 7 in PDF;
both PDFs 8 pages 1462.5×2025 pt; pdffonts JP faces + Newsreader +
UnifrakturMaguntia only, no SC; old strings absent, new strings
present in extracted text; 8 cards viewed page by page clean
(no overflow/overlap/footer strike).

Four SHA (also in WEEKLY-KIT.md):
- text 39,251 B ed395d8e4574aeaca2ed8c142b1eeceb5b176650382377bb40f62e77c19f13b2
- print 747,530 B 65126af4f790ba44e0075ef99d5efec15d631bc7b77598db56cb3fa5eb034cb0
- web 1,374,430 B 026a6a640a137f1f33f56f065dd507e1f360c417c5b3f9abcb5e383f306984ce
- ABSTRACT 346 B ca89aeac3d58c890e770b74c6d24d4ac67b9fefc7ad72636418bc4c37688beba

Not published, no git. NOT FINAL until TO-FILL fill + fresh full
independent round (SOP §8).
