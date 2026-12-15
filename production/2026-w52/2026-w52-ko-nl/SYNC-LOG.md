# SYNC-LOG — 2026-w52-ko-nl (fan-out from core-ko)

Date: 2026-12-14. Takeover builder sync record; not FINAL, independent
proofread follows.

## Core verification (before any work)

Core-ko four SHA recomputed personally, all match dispatch:
text 39,888 B `cd5d8747…f1ef`; print 725,160 B `13fff154…958`;
web 1,494,217 B `ac66fdc6…8e6`; ABSTRACT 320 B `491789d0…dd1`.
TO-FILL 7. Core untouched throughout.

## Takeover state found

Previous builder (drained) had completed the Dutch explanation layer
(map.json + apply_map.py in scratch), ABSTRACT.txt and an SVG build with
gates run at 17:13, but Lucerna-VOL9.pdf / Lucerna-VOL9-web.pdf were
still byte copies of core and WEEKLY-KIT.md was the core KIT verbatim.
No SYNC-LOG/proofread file existed.

## What changed in this round (explanation layer only)

- Full core-vs-edition diff re-read; 7 finding groups fixed via
  count-verified scripts (`fix_takeover.py`, `fix2_takeover.py` in
  scratch): Dutch instruction glosslines, 처음 hosting scope, flu
  subject/ILI denominator/term, uiterlijk deadline, reader-letter
  disclosure, P8 note subject/Gwangju phrasing/sentinel term, P8 keys
  overflow shortened back to y=2471/2540. See proofread-round1.md.
- Rebuilt (run.py TOTAL 150 zero warnings), re-exported text.md/reg,
  re-ran all gates, rendered under render.lock.d (claimed
  2026-12-14T21:28:34Z, avail 1109MB, 0.05s tight poll; released
  21:31:37Z), slimmed print/web q80.
- Wrote this edition's own WEEKLY-KIT.md, SYNC-LOG.md,
  proofread-round1.md.

## What did not change

Korean articles/headlines/stems/keys (except Q137–139 Dutch keys,
Q140 Dutch stem)/facts/captions/credits/model text; 7 TO-FILL markers
verbatim; images; geometry; numbering/levels.

## Sync checks

- freeze diff added CJK 90 (Hangul in Dutch notes, no Han); p8 compare
  CLEAN 150/150 keydiff [137,138,139]; occlusion 0; boxtitle 102/0;
  spill 0; check_core gloss 0 quotes 8/8; check_gloss 3 hyphen false
  positives; pdftotext print = web 53,150 B; TO-FILL 7; 8 cards viewed.
- Edition four SHA: text 40,829 B `3e3015c7…f35`; print 590,536 B
  `0639ef7d…a01`; web 1,180,207 B `90c75cfe…f89`; ABSTRACT 536 B
  `d01588fe…f1f`. Full values in WEEKLY-KIT.md.
- Own scratch large intermediates (raw/jpg PDFs, text extracts) removed
  after verification; logs/scripts kept in
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-ko-nl/`.

## Round-2 fix (2026-12-14)

Independent round 2 NOT FINAL, 6 Dutch-layer groups; all fixed
(count-verified, same-class sweep clean), rebuilt TOTAL 150 zero
warnings, re-rendered under lock (claimed 22:10:05Z avail 882MB,
released 22:18:42Z), q80 slimmed (raster diff print max 0.000083,
web max 0.000278 ≤0.0005, no q85), all mechanical gates green
(freeze added CJK 90 Hangul-in-notes; p8 CLEAN keydiff=[137,138,139];
occlusion 0; boxtitle 102/0; spill 0; check_core 0/8-8;
pdftotext print=web 53,208 B; TO-FILL 7; KR face only).
Detail: `fix-round2.md`. New four SHA: text 40,851 B `c41861d0…4ab`;
print 590,637 B `811afada…50e5`; web 1,180,309 B `79fa96d9…a73`;
ABSTRACT 536 B `d01588fe…f1f` unchanged. Korean frozen; no
insert/commit/push. Fresh independent proofread follows.
