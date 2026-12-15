# Proofread round 1 (builder self-proofread) — 2026-w52-ko-nl

Date: 2026-12-14. Takeover of the drained builder's work: the Dutch
explanation layer, ABSTRACT and SVG build were already in place; the
PDFs/KIT were still core copies. This round re-read the full
core-vs-edition diff (content12/34/56/7/8, bslib4, svglib) and fixed
the findings below, then rebuilt. **Not FINAL** — a fresh independent
proofreading round is still required.

## Core verification

Core-ko four SHA recomputed and matched dispatch exactly: text
`cd5d874757e20fedde99efbab9fa42847d0923f518ef88490987cc37b962f1ef`,
print `13fff154091eda55fbbd9ada58011da399c8a573bb76b862c12d28349d8db958`,
web `ac66fdc60cffc3306ece7fa757b86e25b67e755af794c26f333e48b7c02f68e6`,
ABSTRACT `491789d0e15820131185c8e086c2ac6e005faadc0554f2aa454f3810d5565dd1`.
TO-FILL 7 markers carried verbatim.

## Findings fixed in this round

1. Exercise instruction glosslines (17) and the P8 writing glossline
   were still Korean; translated to Dutch so the explanation layer is
   fully Dutch (check_gloss misses dropped 11 → 3 hyphen false
   positives, same as ko-en).
2. 처음 hosting notes (P5/P7) said 지수 presents the SBS Gayo Daejeon
   for the first time; core says first year-end music festival.
   Fixed to "presenteert voor het eerst een eindejaarsfestival".
3. Flu notes: "hoogste aantal sinds de piek van jan. 2020" → subject
   restored, "Griepopnames: hoogste aantal sinds jan. 2020" (also in
   ABSTRACT); 의사환자 분율 notes now carry the denominator
   (per 1.000 polikl. patiënten) incl. the 7–12 figure, and use
   "griepachtig" for ILI instead of "verdachte gevallen".
4. Deadline wording: 예약대기 note now "aanmelden uiterlijk twee dagen
   vóór vertrek" (was "tot"); the 25-dec. waitlist note already used
   "uiterlijk 23 dec.".
5. Reader-letter disclosure restored "geen echte lezersbrief".
6. P8 note subject: "Zondag kijken we thuis series" → "하은 kijkt
   zondag thuis series". Gwangju notes: "handhaaft zich" (was
   "behoudt zich"). Sentinel term: "peilbewaking / peilziekenhuizen".
7. P8 answer flow overflowed (y=2547 > bottom 2540) after the longer
   notes; three notes shortened, flow back to y=2471/2540.

## Checked, no change

- 연휴 counting sweep: every Dutch rendering says three consecutive
  days ("drie aaneengesloten vrije dagen", "vrije kerstdagen" only
  where core says 크리스마스 연휴); 공휴일 = "wettelijke feestdag".
- 처음/처음으로 = "voor het eerst" everywhere (never sequence
  "eerste"); 연장 전반 = "eerste helft verlenging" (3 notes + gloss).
- P3 확인하세요 box carries the Dutch TO-FILL explanation; Dutch
  number format throughout the notes (1.738, 54,1, 68,4%, 21.20 uur).
- Korean core byte-identical except Q137–139 Dutch keys and the Q140
  Dutch stem (key Korean); Han ideographs 0 in source and text.md.
- Dates verified by check_core (Dec 21 Mon – Dec 27 Sun etc.).

## Gates (final build, before render)

run.py TOTAL 150 zero warnings; check_core gloss 0, P7 quotes 8/8,
orphan 0; check_gloss 3 hyphen false positives; p8 compare CLEAN
150/150 keydiff [137,138,139]; freeze diff added CJK 90 (Hangul
quoted in Dutch notes on P7/P8, no Han); occlusion 0 flags;
boxtitle 102 titles 0 DEFECT; spill 0 SPILL. Render/PDF gates and
card viewing recorded in WEEKLY-KIT.md.
