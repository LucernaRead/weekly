# FIX-LOG — 2026-w51-nl-ko (fan-out from core-nl FINAL)

Core-nl is FINAL (round-3 proofread, 0 issues, 2026-12-07). This log records
only changes made in this edition's explanation layer. No core file was
touched; no other edition was touched.

## Fix 1 — P6 gloss overflow (build 1 → build 2)

- Symptom: `run.py` build 1: 1 FLOW OVERFLOW — P6-main col 2 y=1352 need 221
  bottom 1560, ended 1781. Root cause: the Korean P6 gloss wrapped to 5
  lines vs Chinese 4; `_fit` clamps y to bottom (1560) then draws the box
  there, so end = 1560+221 = 1781.
- Change (map, in-map): gloss terms shortened —
  신분증 소지 의무→신분증 의무, 헬멧 착용 의무→헬멧 의무 — and the same
  two P6 exercise notes (Q94/Q95 notes), for consistency. Gloss now 4
  lines at inner width 386.5.
- Result: build 2, 0 warnings; P6-main 1544 = core exactly.

## Fix 2 — Wijnand katakana typo (build 2 → build 3)

- Symptom: freeze-diff adjudication caught a typo I introduced in the map:
  `베이나ント` (Wijnand) — a katakana ン mixed into Hangul. Only occurrence
  (content8.py:90 note, Q146 answer note).
- Change (map, in-map): corrected to `바인란트`.
- Verification: no other non-Hangul CJK/kana in any map new string.
- Result: build 3, 0 warnings.

## Fix 3 — P1 numbers-box title overflow (build 3 → build 4)

- Symptom: `boxtitle_check.py` 1 DEFECT (P1 [TITLE] over=+35.7 px right,
  core=−7.8) + `occlusion_audit.py` 2 TEXTX flags on P1. Root cause: the
  Korean box title `DE WEEK IN CIJFERS　숫자로 보는 이번 주` measured
  467.0 px at 23 pt bold vs the box's 404.5 px title width, overflowing the
  column's right edge into column 2, where the SVG run `이번` (x=954.7,
  y=1374.655) overlapped Q6's body line `op ___ december.` (x=989.0,
  y=1374.1). Real defect, not inherited.
- Change (map, in-map): title shortened to
  `DE WEEK IN CIJFERS　이번 주 숫자` (398.2 px; core title 396.7 px) —
  "이번 주 숫자" = "this week's numbers", a faithful translation of
  数字看本周.
- Result: build 4, 0 warnings; boxtitle 0 DEFECT; occlusion 0 flags.

## D2 port (before build 1)

- `svglib.py` carries the D2 fix ported verbatim from core-ko `svglib.py`
  (16-line block: trailing-space runs advance by unkerned width). Diff vs
  core svglib is exactly that block. A control run with pristine svglib
  produced identical flow numbers, proving D2 does not change layout.
- Re-test on final build-4 PDFs/SVGs (`eaten_space_scan.py`, Hangul-aware):
  print align ratio 1.0000, 8 intended Latin↔CJK spaces, 0 EATEN; web
  identical; sets identical.

## Inherited items (NOT fixed in-map; reproduced faithfully from core)

- P2 SPILL: `'lijnnummers IC, ICD en S.'` BELOW +7.77 px at x=1461.5,
  y=1107.5 (WIST JE DAT? box). Identical SPILL exists in core-nl (same
  text, same box, same +7.77 px). Cause: the `sh` height formula in
  `content12.py` undercounts by 7.77 px — a core layout bug in Dutch text.
  Already adjudicated non-blocking by the coordinator (see
  `coordinator-adjudication-round1.md` in the nl-ja and nl-fr edition
  dirs). Not fixed unilaterally.
- P4 boxtitle OBSERVE: `SPEELRONDE 16: NOG ONBEKEND` +40.5 px, inherited
  from core (core's own boxtitle run: same line, same +40.5 px).
  Adjudicated non-blocking by the coordinator; not fixed in-map.
- 5 TO-FILL items (core KIT §8, deferred to VOL.9): Top 2000 top 10; full
  Top 2000 list; Belastingplan Senate vote Tue 15 Dec; Eredivisie
  round-16 results; reader letters + best P8 texts. Not filled.
- p8 keydiff [137, 138]: expected reader-language translation keys
  (Korean answers where core has Chinese).
- Q22 answer note wording («지역 대중교통 임금은 2년에 9.5% 오른다») is a
  faithful translation of the core's own note («地区公交工资两年涨 9.5%»);
  the article text is unchanged from core. Flagged in the self-proofread
  as an inherited wording observation, not changed in-map.
