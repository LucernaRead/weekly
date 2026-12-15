# SYNC-LOG — 2026-w52-en-ko

- Built fresh from core-en (edition dir did not exist; no residue).
- Translation map 166 entries (whole-literal, count-verified, two-phase
  apply); English body frozen verbatim, explanation layer native Korean.
- svglib: KR face layering (Noto Serif/Sans CJK KR), D2b/D2c/D2d
  junction fixes ported from fr-ko.
- Q51 note lengthened pre-render to preserve P8 noted set = 75.
- Render lock claimed 2026-12-15T16:24:23Z avail 1023MB after extreme
  contention; released own lock 16:32:52Z. Print flate_to_jpeg q80 then
  font_dedup (4,022,435 -> 816,466 B); web q80.
- No insert/commit/push; weekly-direct untouched.
- Round2 fix 2026-12-15: svglib kinsoku wrap merge + D2e seam advance
  fix (no content change); rerendered under lock 17:43:35Z avail
  1470MB, released 17:46:48Z; new print/web SHA in WEEKLY-KIT.
- Status: round2 defects fixed, awaiting full independent re-proofread.
