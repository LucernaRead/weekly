# SYNC-LOG — 2026-w51-de-ru

## 2026-12-09 (build, de-ru-build-dec09)

- Fan-out from finalized core-de (round 5, 0 issues) with de-en as donor.
- Translation map: 89 plain EN→RU rules + 84 note translations (`map_ru.py`);
  two-phase count-asserted apply (`apply_map.py`); targeted patches
  (`patch_build.py`). Type labels translated to Russian (departing from W50
  de-ru, per the W51 brief: explanation layer fully in Russian).
- Registry freeze: 150/150 page/level/key identical to core; 84 note diffs
  (all intended Russian translations).
- Gates: freeze baseline 8/8 byte-identical; freeze diff adjudicated PASS
  (added CJK 6 U+3000, added Latin 199 run-split fragments);
  p8 compare CLEAN (150/150, keydiff=[]); occlusion audit 0 flags;
  boxtitle 0 DEFECT; spill 1 SPILL (pre-existing P1, verified benign —
  identical in core + de-en); pdftotext print vs web byte-identical
  (109,906 B).
- Fixes: P7 NOCH EIN WORT SPILL — Russian gloss shortened to 3 lines
  (W50 de-ru fix1 precedent), re-verified 0 SPILL; verify.py pageline/
  subtitle checks switched to joined-text matching.
- Render under the shared lock (memory 883–1019 MB): print PDF 7,620,854 B;
  web PDF slimmed 1,304,685 → 458,404 B, 5/5 DCTDecode, render diff worst
  0.000332 ≤ 0.0005 (see SLIM-LOG.md).
- `.text.md` exported from source + Answers appendix (150/150 verified,
  item 150 intact); EXERCISE 124/124, MATCH 24/24 vs de-en.
- Proofread round 1: all 8 cards + P8 keys at native resolution, 0 issues;
  final verdict FINAL candidate.
- SHAs: text.md 55,805 B `e2a8c4189a3bd392901ed36fe72fd5c4cc96812794f3e5d504d5f3fe77cfc3b8`;
  print PDF 7,620,854 B `dba7947046a57d64cd53d157d53c626ae3ab10662dd6b26f639c071a3240c61e`;
  web PDF 458,404 B `a1cab27984fd1c86d9ed356b4e1cbe4bce184ef8ecf09fe75fadfb9bbe23d420`;
  ABSTRACT 659 B `5a289966563e21eeef0509f6f0130cc3e8c27ec658325be5ef726658d79803bc`.
- NOT published: no insert/commit/push, no index.json edits (per brief).
