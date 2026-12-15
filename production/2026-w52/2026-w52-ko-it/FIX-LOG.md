# FIX-LOG — 2026-w52-ko-it

1. P8 answer-note overflow (first build): Italian notes pushed column 3
   past bottom 2540; Q148-150 clamped/overlapping at y=2553.
   Fix: shortened 32 notes (scratch fix1.json, count-verified), incl.
   clinic/frame/disclosure notes on P7. Keys flow then y=2397/2540.
2. Boxtitle DEFECT x2: P1 "La settimana in cifre" (+34.9px) and P7
   "Struttura della settimana" (+24.0px). Shortened to "In cifre" /
   "La struttura"; boxtitle 0 DEFECT.
3. Same-string shortening side effect: P7 quote translations and
   Q138/Q139 translation keys had become fragments. Restored full
   sentences in content7.py/content8.py only; answer notes stay short.
   Final keys flow y=2413/2540, zero warnings.
4. Round-2 proofread fixes (takeover verified + completed): 연휴
   "giorni di festa" -> "giorni di riposo consecutivi" at 15 source
   occurrences in content*.py (P1 gloss + word box, P2 et-vous x2
   calc/print, P2 date card shortened to "ultimo giorno di riposo" to
   fit its box, Q23, P5 et-vous x2 calc/print, Q106, P7 quotes x2,
   Q117, Q140 stem, Q141, Q149) + ABSTRACT; Q74/Q112 지수 note ->
   "prima conduzione di un festival musicale di fine anno"; P6 banner
   + ABSTRACT flu subject restored to ricoveri (banner "Ricoveri per
   influenza al massimo dal 2020", matching Q110; ABSTRACT 1.738,
   highest since Jan 2020 week 2); Q90/Q96 denominator restored
   ("ogni 1.000 pazienti ambulatoriali"); Q48/Q62 -> "al 3° minuto
   del primo tempo supplementare"; ABSTRACT "Natale cade di venerdì";
   고위험군 -> "gruppo ad alto rischio". Same-class sweep: no other
   festa/festivo for 연휴 (only 공휴일 = giorno festivo ufficiale),
   no other dropped denominator/scope. Korean frozen, TO-FILL 7,
   keydiff=[137,138,139]. Rebuilt + rerendered; gates in WEEKLY-KIT.md.
