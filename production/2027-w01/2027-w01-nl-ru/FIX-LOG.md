# FIX-LOG — 2027-w01 core-nl VOL.11, fix round 2 (2026-12-28)

Source: proofread-round2-independent.md (NOT FINAL, 4 findings).
Build: scratch copy only (OUT redirected to scratch), render under
tools/render.lock.d (atomic mkdir + owner, available >=500MB at
claim, only own lock released). No git, no publishing.

## Fixes
1. P4 allround distances by sex: women 500/3.000/1.500/5.000 m,
   men 500/5.000/1.500/10.000 m. Ex 60 -> "De mannelijke
   allrounder ___ (rijden) de 10.000 meter in Thialf." (reed);
   ex 63 -> "Vrouwelijke allrounders rijden 500, 3.000, 1.500 en
   5.000 meter. Waar of niet waar?" (Waar). P8 notes 60/63 synced.
2. P4 Eredivisie speelronde 18: ADO Den Haag-Telstar, Sunday
   10 January 14:30, added; all nine fixtures now named.
3. P6 reiskostenvergoeding: 0,25 euro/km onbelast, retroactive
   from 1 January 2026 (Belastingplan 2027), also in 2027;
   0,23 euro in 2025. One P6 jongeren sentence trimmed so the
   P6 flow/gloss stays inside the page (first attempt overflowed).
4. P4 TO-FILL T6 slot shortened ("EK-selectie KNSB, uiterlijk
   4 januari"); lone closing bracket line eliminated (P4 card).

## TO-FILL filled / checked
- T2 FILLED: Serious Request final amount 18.647.121 euro for
  Nederlandse Brandwonden Stichting, P1 brief + P3 article.
  Verified NPO 3FM official (npo3fm.nl, published 2026-12-24 19:48).
- T3 RETAINED: NK Allround & Sprint champions not yet decided
  when checked 2026-12-28 (day 1 leaders only; day-2 finals that
  afternoon/evening, sprint from 15:10 CET). No names invented.
- Remaining 9 slots in print: T1 x3 (P1/P6), T3, T4, T5, T6, T7,
  T8 x1 each. Due dates/sources as in WEEKLY-KIT TO-FILL list.

## Gates (re-run after fix)
- run.py TOTAL 150 (A2 46/B1 72/B2 32), zero FLOW OVERFLOW /
  HEAD TOO WIDE / BOX TITLE TOO WIDE.
- occlusion_audit.py svg: selftest OK, 0 flags.
- boxtitle_check: 25 titles, 322 body lines, 0 DEFECT, 0 OBSERVE.
- spill_sweep: 26 boxes, 0 SPILL (70 OBSERVE, neighbours).
- p8.py extract: noted set 150/150.
- pdftotext print vs web byte-identical, 50,914 B each (>0).
- pdfinfo: 8 pages both, 1462.5x2025 pt.
- Cards P1/P3/P4/P6/P8 viewed clean (P6 gloss back inside page,
  P4 T6 bracket joined, ADO fixture present).
- Full-text self-proofread of new .text.md (all 8 pages, answers
  1-150 spot-recomputed incl. 60/63): zero issues.
- .text.md re-exported from new SVG source order (method verified
  byte-identical on previous SVG); diff vs previous text exactly
  the fix locations above.

## Four SHA (after fix)
text 6de5e3af08aeb7beab07b16c9bf789f1cb7360fce7db798bd8f640a2ee41b7ee 49,933 B
print e8b8ee0de039988e39613ccb98b268821f889a58992d92a2bca2bf7362b63330 2,244,470 B
web 8b6ba4d9bd59eb16d6093d78cb7a412943de4c57e6d22a1224957a3c26196ba2 793,460 B
ABSTRACT 02099bd886e042ae006bb3917b329e48789bd0dbeb57a64b28228bc4aef8da1c 532 B (unchanged)

# FIX-LOG — 2027-w01-nl-ru, proofread-round2 fix (2026-12-28)
Source: proofread-round2.md (NOT FINAL, 2 findings). Dutch core
untouched; content34.py Russian explanation layer only, via
count-asserted Python replaces. Scratch build (OUT in scratch),
render under tools/render.lock.d (avail 2606MB, own lock released).
No git, no publishing, no FINAL self-certification.

## Fixes
1. P4 gloss: de winterstop пауза -> de winterstop зимняя пауза.
2. het veldrijden кросс -> велокросс (gloss); band Коньки, футбол,
   велокросс; agenda чемпионат по велокроссу; answer 50 note
   Чемпионат по велокроссу вс. в Gemert.
Same-class sweep: all 5 gloss boxes + all кросс/пауза occurrences
checked; no other truncated gloss. Gloss box +1 line overflowed
P4 feature flow (need 191 > 169 left): reclaimed by gap 10->4 on
the 5 feature paras ending in col 2 + gloss gap 12->6; flow ended
y=1547 (bottom 1560), zero FLOW OVERFLOW/HEAD TOO WIDE.

## Gates (re-run)
- run.py TOTAL 150 (A2 46/B1 72/B2 32), zero warnings; only p4/p8
  SVG changed vs previous; text.md diff exactly the fix locations.
- occlusion_audit selftest OK, 0 flags (scratch + edition dir).
- boxtitle 25 titles/239 lines 0 DEFECT 0 OBSERVE; spill 26 boxes
  0 SPILL (64 OBSERVE). p8 compare CLEAN 150/150 keydiff=[137,138].
- freeze diff added CJK 15, all U+3000. pdftotext print=web
  byte-identical 57,391 B; q80 text = raw both; render diff 36dpi
  print max 0.000001, web max 0.000235. pdfinfo 8 pp 1462.5x2025pt
  both; web fonts embedded+ToUnicode. P4 card viewed clean.

## Four SHA (after fix)
text b7070a83838de1fbf0ea47d983ed9481339a5748671d676f9396e7f01bc1bf86 56,226 B
print be4cf755178256bedab58b85892216af7497148e96094e6f9fa47fbee9201188 1,133,973 B
web cff4cc090f24ce98e78aaeed0634df5ee5e9b328a8a57ffafe8bf9fa4ef45862 735,409 B
ABSTRACT 1342ab1ae0c88fe65fd4b9ef1dee9ff7494a69066156b2cc1398baab447b3e34 1,112 B (unchanged)
