# Proofread round 1 (builder self-check) — 2026-w52-es-ko, VOL.9

Not FINAL. Independent proofread still required.

## Scope checked (takeover, 2026-12-15)
- SOP, fan-out brief, repo AGENTS read in full. Core-es independent
  round 3 FINAL; core four SHA re-verified against core KIT.
- Predecessor progress verified before reuse: Korean layer complete,
  SVG 8, run TOTAL 150, freeze/occlusion/p8 logs present; missing
  cards/PDF/KIT/proofread/SYNC, text.md header kept, body re-exported.
- Full Korean layer read (all gloss/note/furniture strings): survey
  denominators and institutions, OCU scope, tax per-décimo,
  proclamación status at 14 Dec close, dates/weekdays vs
  `TZ='Europe/Madrid' date -d`.
- 150 registry keys/notes checked against stems; keydiff 137/138 are
  the Korean translation keys. 8 cards viewed full-page.

## Fixes made this round (Korean layer only, Spanish frozen)
1. décimo qualifier at every gloss/note (10 places): bare 복권 한 장 /
   한 장에 -> 복권 10분의 1 몫 한 장 (P1 bridge, LOS PREMIOS, EL SORTEO
   EN CIFRAS, Q3/Q4 notes, P6 Q87 note 면세 한도 10분의 1 몫 한 장당,
   P7 quote gloss, P8 Q126/Q145/Q146 notes).
2. presidir as preside, not become president (3 places): P6 cifras
   의장 1차 투표 -> 의회 주재, 1차 투표 176표 필요; mesa de edad
   연령 의장단으로 시작 -> 연령 의장단이 주재; P7 quote gloss
   의장이 되려면 -> 의회를 주재하려면. (Q90 note already 주재.)
3. 연휴 sweep: 0 occurrences; fiesta rendered 공휴일 (P2/P7/Q12/Q22),
   parón rendered 휴식기 — no holiday/consecutive-holiday confusion.

## Gates after fix (all re-run)
run.py TOTAL 150 zero warnings; checks.py PASS (8 phrases ×2, badge,
footer ×8, TO-FILL 10, Han 0); freeze baseline 8/8, diff added CJK
3,386 / Latin 116 adjudicated; p8 CLEAN keydiff=[137,138];
occlusion 0 flags NEW 0; boxtitle 69/740 0 DEFECT; spill 38 boxes
0 SPILL; junction min 0.843pt, below 0.5pt 0; style rc=0 P8 min
10.12pt, last baseline y=2551.30 clearance 44.70px; pdftotext
print=web 56,514 B; KR faces only; web q80 diff worst 0.000072;
8 cards viewed clean.

## Remaining
TO-FILL 10 verbatim (see KIT). Awaiting independent proofread;
not inserted/committed/pushed.
