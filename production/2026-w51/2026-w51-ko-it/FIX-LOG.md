# FIX-LOG — 2026-w51-ko-it

## Build 1 → build 2 (2026-12-08)
**Gate:** `boxtitle_check.py` reported 5 box titles wider than their 386.5px
inner width when measured with `text_w` at 23pt bold (box titles are drawn
unwrapped). Shortened via `fix_boxtitles.py` (count-verified, 5 applied):
- `독감 예방 수칙` → `Prevenzione`
- `12월 문화 달력` → `Calendario`
- `12월 청년 숫자` → `I numeri`
- `이번 주의 경제 숫자` → `I numeri`
- `숫자로 보는 이번 주` → `I numeri`
Kept (fit): `독감 숫자　I numeri dell'influenza` (366.2px),
`연말 달력　Calendario di fine anno` (374.1px).
Build 2: TOTAL 150, no warnings.

## Build 2 → build 3 (2026-12-08)
**Gate:** `boxtitle_check.py` 1 DEFECT — P7 frame box title
`이번 주의 틀　La struttura della settimana` over by +54.0px (core −22.0px).
Shortened via `fix_boxtitle_p7.py` (count-verified):
- `이번 주의 틀　La struttura della settimana` → `이번 주의 틀　La struttura`
Build 3: TOTAL 150, no warnings; boxtitle 0 DEFECT.

## Build 3 → build 4 (2026-12-08)
**Gate:** self-proofread round 1 (full read of the .text.md). Two wrong
Italian glosses, both in `content34.py`, fixed via `fix_glosses.py`
(count-verified):
- P3 `합류 new entry` → `합류 unirsi` ("new entry" is English, not Italian;
  core Chinese 加入 = to join).
- P4 `배출하다 esprimere` → `배출하다 schierare` ("esprimere" = to express,
  wrong; core Chinese 涌现、产生 = to produce/field; context "베스트11에
  7명을 배출했어요" = fielded 7 players → schierare).
Build 4: TOTAL 150, no warnings; all SVG gates re-run green (boxtitle 0,
spill 0, occlusion 0, p8 CLEAN, freeze diff unchanged). Re-rendered
2026-12-08 21:41–21:50Z (lock claimed 21:41:51Z, render.py rc=0, webpdf
rc=0); P3/P4/P7 cards re-viewed on the build-4 render — clean.

## Notes
- D2 fix: present in core `svglib.py:399` (2026-12-07), inherited unchanged;
  re-checked on build-3 SVGs and print-PDF text — 0 eaten spaces, known
  spots verified (`서울광장, DDP, 보신각,`, `'Afterglow', 김지웅의`,
  `DAY6 스페셜`, `DAY6 콘서트는`).
- The moth SVG's internal `<title>Lucerna 三色蛾</title>` (3 Han chars) is
  invisible metadata identical to the core — not a defect.
- Render lock: heavy contention 2026-12-08 evening (zh-cn-en/nl/ru,
  ko-ja/en/de/fr, zh-cn-es/fr, pt-de ahead in the queue). First build-2
  driver claimed after ~30 min; build-3 driver died in a runtime restart
  while waiting (lock held by dead ko-ja pid, later reclaimed by others —
  no lock was touched by this agent); build-4 driver (pid 5382) polled
  60 min, lost two claim races, expired rc=1; restarted 21:01:08Z
  (pid 54622).
