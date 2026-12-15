# Self-proofread round 1 — 2026-w52-ko-it (builder, NOT FINAL)

Scope: full read of 2026-w52-ko-it.text.md (558 items, pages 1-8) against
core-ko Korean prose; all Italian glosses, furniture, et-vous lines, P7
clinic/frame/letters/quotes, and every P8 answer note checked against the
Korean stem/key and the core Chinese note. Cards checked after render
(see WEEKLY-KIT). Independent proofread still required.

Checks done:
- Korean core frozen: only explanation layer translated (250-pair map +
  fix rounds); TO-FILL markers exactly 7, wording/dates unchanged.
- 처음/처음으로 = per la prima volta (Q31, Q74, Q109, Q112, match notes),
  never per primo. 안유진 fifth year = per il 5° anno (ordinal, distinct).
- 마감/entro: lista d'attesa entro il 23 dicembre (day included);
  예약대기 entro due giorni prima della partenza.
- Answer-note logic vs stems: Q97 1.738 < 1.956 (틀리다), Q98 more than
  double 708 (맞다), Q99 30-day definition (맞다), Q100 children 65,6%
  below over-65 77,3% (틀리다) — notes state the true fact, matching keys.
- Names/titles quoted in Hangul in Italian notes (아이데일, 지수, 안유진,
  하은, 천천히 강렬하게, 에밀리, 파리에 가다, 기프트); no invented
  romanization. Gayo Daejeon / KBS Entertainment Awards kept as names.
- Italian prepositions/partitives checked (con consonante finale,
  nei giorni di festa, in due serate, da venerdì a domenica); no
  con dei-type errors found.
- Numbers in Italian notes use Italian format (1.738, 54,1, 68,4%);
  keys keep core format.

Defects found and fixed during build:
1. P8 answer notes overflowed column 3 (3 clamped lines, Q148-150
   overlapping at y=2553). Shortened 32 notes; keys flow ends y=2413/2540.
2. Boxtitle DEFECT x2 (P1 In cifre, P7 La struttura titles too long);
   shortened; boxtitle 0 DEFECT.
3. Same-string shortening had turned P7 quote translations and Q138/Q139
   translation keys into fragments; restored full sentences in
   content7.py/content8.py only, notes stay short.

Verdict: CLEAN after fixes, builder self-proofread only — not FINAL.
