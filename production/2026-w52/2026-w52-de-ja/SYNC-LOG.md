# SYNC-LOG — 2026-w52-de-ja

- 2026-12-14 predecessor builder: copied core-de, translated explanation layer to
  Japanese via map.json literal rules + two-phase apply (counts verified before
  write), JP CJK face + -kern measurement + kinsoku in svglib.py, furniture in
  bslib4.py, ABSTRACT.txt written. Gates green: freeze baseline 8/8, freeze diff,
  p8 CLEAN 150/150, occlusion 0, boxtitle 0, spill 0 SPILL. Killed by drain
  before rendering (no cards/PDFs).
- 2026-12-14 takeover: core four SHA re-verified against dispatch (match);
  full text export re-read (1,904 lines); four Japanese gloss fixes
  (geheim, P5 UND SIE, Wintersonnenwende, Euro clinic scope) via literal
  replace with count checks; rebuilt run.py TOTAL 150 zero warnings,
  dump_reg.py, verify.py rc=0; gates re-run all green (freeze diff added CJK
  2,001 / Latin 73 adjudicated, p8 CLEAN keydiff [], occlusion 0 flags,
  boxtitle 0/0, spill 0 SPILL, checks registry diffs []);
  rendered under render.lock.d (own lock only, MemAvailable 1,204 MB),
  8 cards viewed, print flate q80 + font_dedup, web webpdf + flate q80
  (q85 pre-authorized, unused: worst render diff 0.000332 ≤ 0.0005);
  pdftotext print/web byte-identical 46,535 B; TO-FILL 10 preserved.
- 2026-12-14 fix round (proofread-round2 NOT FINAL): 4 Japanese fixes
  (P6 原級→原形, P2 実家へ→家へ, P3 香辛料で温めた→香辛料入りの温かい,
  P6 geheim→誰がどう投票したか分からないこと), same-class sweep clean
  (原級 left 1 = P4 correct, 実家 0), rebuilt TOTAL 150, all gates green
  (freeze baseline 8/8 + diff added CJK 2,006, p8 CLEAN, occlusion 0,
  boxtitle 0, spill 0 SPILL), re-rendered under own render lock
  (MemAvailable 1,592 MB), print q80+dedup / web q80 (q85 pre-authorized,
  unused), pdftotext identical 46,553 B, TO-FILL 10, 8 cards viewed.
  New SHA in FIX-LOG.md / WEEKLY-KIT.md.
- Not inserted/committed/pushed. Awaiting fresh independent proofread.
- Scratch cleaned: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-de-ja
