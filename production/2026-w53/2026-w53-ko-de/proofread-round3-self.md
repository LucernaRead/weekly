# Proofread round 3 — builder self-check, 2026-w53-ko-de (VOL.10)

Self-check after the round-3 fix (`fix-round3.md`). This is NOT a
FINAL certification; a fresh full independent proofreading round
must still pass with zero problems before this edition counts as
final.

## The round-2 problem

- P5 gloss now reads `입춘 Frühlingsbeginn` (was `Frühling`),
  consistent with the Q73 answer note and the article's own dating
  (2027년 입춘은 2월 4일 목요일이에요). Verified in source
  (`content56.py` line 26), text.md line 645, pdftotext (2 hits for
  Frühlingsbeginn: P5 gloss + Q73 note) and on the P5 card.
- The gloss's four entries were reordered to pack 2 lines
  (`제시하다 zeigen · 띠 Tierzeichen · 입춘 Frühlingsbeginn · 전망 Ausblick.`);
  no entry wording changed, no other gloss shortened. Entry order
  no longer follows article order in this one gloss — flagged here
  for the independent proofreader.

## Scope of change

- pdftotext diff against the previous print PDF: exactly the two
  P5 gloss lines differ; everything else byte-identical. Korean
  core, stems and keys untouched; Q137–139 German keys, Q140 DE→KO
  stem, unprinted `assets/flu.jpg`, P7's 5 quoted Korean chars all
  as ruled.

## Gates (re-run in full, see fix-round3.md)

run.py TOTAL 150 zero warnings; freeze baseline 8/8, diff added
CJK = 5 on P7 only; p8 extract 150/150, compare CLEAN
keydiff=[137, 138, 139]; occlusion 0 flags; boxtitle 0/0/0;
spill 0 SPILL; check_core/check_gloss fails 0; pdftotext
print = web byte-identical 51,546 B; raw vs slimmed text identical,
raster max diff print 0.000081 / web 0.000289; both PDFs 8 pages;
pdffonts KR only, no SC face; 8 cards viewed, P5 gloss in-box on
2 lines, no footer intrusion; leakage scan 0 hits; Han 0;
TO-FILL 14; badge and page line on all 8 pages.

## New four SHA

- text 40,568 B `65c9d44e2d0eab1f6f13b2bb1b497812b5592eb8bae27263d1023116441f1ae7`
- print 658,593 B `0bbff7ffb74d562056334e1382b2fa89c9e3a2684e6983c44196b89ec2c2c608`
- web 1,233,593 B `1f09ac7f5c75891b833d1f2de3220e0f25405efdacfa8fe501bc42b89dd24480`
- ABSTRACT 551 B `27808ff452cf6eb3f81a5cab199380f68e2f2abf4e10a7173a53458d51f2ed84` (unchanged)

## Self verdict

The single round-2 problem is fixed and no new problem was found
in this self-check. Not final — independent round required.
