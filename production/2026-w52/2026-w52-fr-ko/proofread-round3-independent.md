# Proofread round 3 (independent) — 2026-w52-fr-ko
**Verdict: FINAL — 0 issues** (full round on rendered cards/PDF; French core frozen).
## Prior-round fixes re-verified
- P4 box_gagne now 팀이 이겼다고 말할 때 (card + expl.py); 경기가 이겼다고 gone.
- P8 note 92 now 등록 유권자 1,884명 (card + expl.py); frozen French 1 884
  untouched on P6/Q92; expl.py digit-space-digit = 0.
## Verified clean (independently re-run)
- Four SHA recomputed = dispatch/KIT §4: text 726b5f7a…7659 49,428 B; print
  7228adb5…2580 871,462 B; web q85 e7206379…7dd9 732,566 B; ABSTRACT
  4c0540ac…89be 376 B.
- Freeze: content12/34/56/7/8.py, bslib4.py, run.py, dump_reg.py, assets
  byte-identical to core-fr (cmp); scratch rebuild 8/8 SVG byte-identical,
  TOTAL 150, zero FLOW OVERFLOW/HEAD TOO WIDE/NOSPACE. freeze diff: added
  CJK 2,942 (Hangul + U+3000, Hanja 0), added Latin 262 (French fragments).
- 309 expl keys read item-by-item vs core (key set identical; stem_e1–e5
  frozen French identical): scope/denominator/modality/totals/months/
  deadlines kept (prévu vs décidé, peut bouger = 바뀔 수 있습니다, 26일
  알자스-모젤에서만 vs 25일 어디서나, ferme = 닫습니다 closing not deadline,
  moyenne vs médiane, 1차/최종 투표, 1위 준우승); golden sentences/여러분은요/
  접속 짧은串 intact; 여러분 consistent (여러분의 ×3, 여러분은요 ×1, no 당신/너);
  Korean number formats clean; no facts added beyond core.
- 150 keys: registry n 1–150 continuous, page/level/type = core 150/150
  (10/15/18/18/17/18/12/42; A2 51/B1 76/B2 23), keydiff=[150] only, notes
  translated 145/150. p8 compare CLEAN: noted 121 = core 121, missing=[] extra=0.
- Gates self-run: occlusion_audit 0 flags (selftest fired); boxtitle_check
  0 DEFECT (54 titles/649 lines); spill_sweep 0 SPILL/142 OBSERVE; checks.py
  PASS (badge ×1, footer ×8, TO-FILL 10, page lines ×8). TO-FILL = 10 in
  text.md/SVG/pdftotext, core dates.
- Anchors: Christmas Fri 25 Dec long weekend, P6 2027 poll (18 Apr 2027 first
  round, Ifop 1,884), TO-FILL 10; weekdays TZ='Europe/Paris' date -d verified
  (21 Mon…25 Fri…27 Sun, 2026-12-12 Sat, 2027-01-06 Wed, 2027-04-18 Sun).
- text.md first line Le Lucerna 프랑스어 주간지 VOL.9 + Korean theme/header,
  no English stub; ABSTRACT single-line Korean, practice framing, no ASCII
  double quotes, 93 Hangul.
- PDFs 8 pp 1462.5×2025 pt; pdftotext print = web byte-identical 49,408 B;
  pdffonts KR faces only (print NotoSans/SerifCJKkr, web
  LucernaNotoSans/SerifCJKKR), 0 SC/TC/JP.
- 8 cards viewed full-page: badge P1, footer pairing + 제 n 면/총 8 면 every
  page, images match captions/credits; no right-edge touch, CJK↔Latin
  junction sticking, orphan punctuation, or VOL.9/10 break defects seen.
