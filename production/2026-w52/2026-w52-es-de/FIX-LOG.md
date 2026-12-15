# FIX-LOG — W52 es-de takeover (independent proofread round 2 findings)

State found on takeover: the previous fixer had already edited the
source (content56.py / content7.py / content8.py), regenerated the
8 SVG and the text export, then was drained before rendering and
before writing the edition KIT / self-proof report. Cards and PDFs
were still the pre-fix build; WEEKLY-KIT.md was still byte-identical
to core-es/WEEKLY-KIT.md; no self-proof report existed. Verified
each item below in source, swept the same class, re-rendered, and
re-ran all gates. Spanish core untouched throughout; no insert,
no commit, no push; weekly-direct untouched.

## Findings and fixes

1. Missing self-proof report -> proofread-round1.md written
   (full-text read, 150 answer notes, 8 cards, dates, gates).
2. WEEKLY-KIT.md was a core copy -> replaced with this edition's
   own KIT (German layer, German ABSTRACT, edition four SHA,
   measurements, build/repro commands with absolute scratch paths).
3. P8 answer 103 tense: "escribir → escribiremos (wir schreiben)"
   -> "(wir werden schreiben)" (content7.py). Future now matches
   neighbours 101 (wird gezogen) and 102 (ich werde essen).
4. Modality strengthened (se plantea): answer 65 "56 % gebraucht
   (Milanuncios)" -> "56 % erwägen Gebrauchtes (Milanuncios)";
   answer 128 "56 % schenken gebraucht" -> "56 % erwägen
   Gebrauchtes" (content56.py / content8.py); P5 chart label
   likewise "erwägen Gebrauchtes (Milanuncios/Appinio)".
   Minor: SYNC-LOG registry keydiff corrected [137, 138, 150] ->
   p8.py compare keydiff=[137, 138] (150 key identical).

## Same-class sweep (tense / modality, whole German layer)

Answer notes 1–150, glosses, bridges, chart labels, furniture:
future kept (16–20 ir a + Infinitiv, 101–103), conditional kept
(106 me gustaría = ich hätte gern), subjunctive kept (109–111,
P7 bridge), obligation kept (140 hay que = man muss), considering
kept (P5 chart, 65, 128). No further flattening or strengthening.

## Rebuild and gates (all green)

- run.py rc=0, zero FLOW OVERFLOW / HEAD TOO WIDE, TOTAL 150,
  MODELO 89; 8/8 SVG byte-identical to the fixed source build;
  text re-export byte-identical (51,974 B).
- Render under tools/render.lock.d (tight poll, available
  >= 500 MB, only own lock released): first claim
  2026-12-14T21:38:39Z (available 1477 MB) killed mid-render by a
  runtime restart after cards p1–p3, PDFs untouched; own stale
  lock removed after verifying the owner pid was dead; second
  claim attempt 166308, available 1340 MB, render rc=0
  (cards 8, print raw 1,043,342 -> 466,453 B, web raw 420,599 ->
  283,328 B, flate_to_jpeg q80 both).
- occlusion_audit 0 flags (NEW vs core 0); boxtitle_check
  47 titles / 323 body lines / 0 DEFECT; spill_sweep 38 boxes /
  0 SPILL; p8 extract 150/150, compare CLEAN keydiff=[137, 138];
  freeze diff added CJK 15 (all U+3000); style_check rc=0
  (8 pages, badges 138 mismatch 0, CJK visible 0, P8 min
  10.12 pt); pdf_edge_scan 0 TOUCH / 0 NEAR; pdftotext print =
  web 52,911 B byte-identical; both PDFs 8 pages; TO-FILL 10
  verbatim; 29-N proclamation not complete, no official seats.
- 8 cards viewed full size: clean; fixes visible on P5 and P8.

## New four SHA-256 (with bytes)

- text b6727ec9268849bb07e43ba1d3688ceb72f0b8a6721efad8657de1e17b8c9435 (51,974 B)
- print cd05677ee66d7f408066d977e5e8659f77eb4b6f8b4a7a0cecbf0c4bb06c301f (466,453 B)
- web ad56ed472976a354fae84ad79fe15db7ea3d5868a2afe9a90586cab0e7a2fa3c (283,328 B)
- ABSTRACT ad327718e58e232acece5a2a11a8f31aa07fe7b575aa3c909902493ffbddcfd6 (356 B)

Scratch (absolute):
/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fix-es-de-takeover/
(render drivers/logs, gate logs/JSON, pdftotext extracts;
cleaned after this round, results recorded above).
Not FINAL: a fresh full independent proofread round is required.
