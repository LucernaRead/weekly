# FIX-LOG — 2027-w01-ko-ru
- 2026-12-28 (proofread-round2 finding 1): P7 Фразы недели page refs
  `(1면)` digit overlapped by 면, `(2면)`-`(7면)` touching — Cyrillic
  sans line width under-measured at Latin/CJK junction. Fix: pg strings
  in content7.py `1면`..`7면` -> digit + U+2002 en-space + 면 (8 refs);
  Korean core untouched. Same-class scan (all pages, long Noto Sans run
  -> CJK junction): only these 8 digit-direct refs affected; P1 hot-list
  refs are Korean serif with clear gap, other junctions space-buffered.
- Rebuild: scratch copy run.py (TOTAL 150, no warnings), textmd 562 items,
  render lock + MemAvailable gate (2999MB), flate_to_jpeg q80 +
  font_dedup print, flate web; copied back svg/cards/PDFs/text.md.
- Gates rerun: occlusion_audit selftest OK, 0 flags, NEW vs core 0;
  boxtitle 97 titles 0 DEFECT/OBSERVE; spill 53 boxes 0 SPILL;
  p8 compare CLEAN 150/150 keydiff=[137,138,139]; freeze diff added
  CJK=5 (날/에/기/팀/전, sanctioned); check_core gloss 0, phrases
  verbatim, orphan 0; check_gloss 0; pdftotext print=web identical
  59,817 B; 8pp 1462.5x2025pt; pdffonts KR only, no SC face.
- Visual: P7 quotes crop — all 8 refs digit clear of 면.
- New SHA/bytes: text a1d098ad18d30a2161543278d38a969b06ef7e20571b536de086b28c321f587e/43414B;
  print ad4142a9c50eef8d264cba84f93d0f0e29369e0d97baa64cd6f3ed0d52223b5a/838254B;
  web 87a6813a9388de6139c7f0ef4f1002834a4e6c8dc8c973b1d6be64598940a452/1382018B;
  ABSTRACT c151c73d521067ab447c600b4829d3fb553e349fb93413a22f50c3aad8360313/802B (unchanged).
- Not published, no git, not FINAL — independent re-proofread follows.
