# SYNC-LOG — 2026-w52-de-zh-cn

- 2026-12-14 predecessor builder: copied core-de, translated explanation layer to
  Simplified Chinese via map.json literal rules + two-phase apply_map.py (counts
  verified before write), _D5_READER=cjk SC faces in svglib.py, furniture in
  bslib4.py, ABSTRACT.txt written. Gates green: freeze baseline 8/8, freeze diff,
  p8 CLEAN 150/150 keydiff [], occlusion 0, boxtitle 0, spill 0 SPILL,
  verify rc=0 TOTAL 150. Killed by drain before rendering (no cards/PDFs);
  render lock wait was still polling another builder's lock.
- 2026-12-14 takeover: core four SHA re-verified against core KIT §7 (match);
  full text export re-read (2,206 lines); four Simplified Chinese gloss fixes
  (P7 Glühwein shorten: 2026年热红酒平均约4,60欧元； P7 Pflege shorten:
  须在12月31日前申领最高3.539欧元的年度余额，不申领就会失效；
  P6 geheim scope: 秘密投票，谁投了什么票不得公开； Q41 note 约1.000)
  via literal replace with count checks; rebuilt run.py TOTAL 150 zero warnings,
  dump_reg.py, verify.py rc=0; gates re-run all green (freeze baseline 8/8 +
  diff added CJK 2,026 / Latin 206 adjudicated, p8 CLEAN keydiff [],
  occlusion 0 flags, boxtitle 0/0, spill 0 SPILL, registry key diffs []);
  rendered under render.lock.d tight poll (own lock only, MemAvailable
  1,361 MB at claim after 462,952 tries), 8 cards viewed incl. CJK↔Latin
  junctions, print flate q80 + font_dedup 779,774 B, web webpdf + flate q80
  657,789 B (q85 pre-authorized, unused: worst render diff 0.000331 ≤ 0.0005;
  print worst 0.000091); pdftotext print/web byte-identical 45,066 B;
  TO-FILL 10 preserved. WEEKLY-KIT.md / proofread-round1.md written.
- Not inserted/committed/pushed. Awaiting independent proofread.
