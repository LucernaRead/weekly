# Proofread round 1 (builder self-check) — 2027-w01-it-de

NOT FINAL. Builder self-check only; needs a fresh independent
zero-finding round before any publication.

- Core verified before copying: core-it four SHA match dispatch/KIT
  (text 575fa8f7… 49,869 B; print c5901722… 454,004 B;
  web ba5d545a… 351,490 B; ABSTRACT 9c540c9c… 331 B).
- Explanation layer translated to German via map.json + apply_map.py
  (268 entries, 512 replacements, two-phase count-verified), plus
  fix1 (P8 answer-note shortening, flow overflow) and fix2 (P3 gloss
  box column push / LINEX, three box titles). Whole issue rebuilt
  after each fix; final build TOTAL 150, zero FLOW OVERFLOW /
  HEAD TOO WIDE / BOX TITLE TOO WIDE / NOSPACE.
- Full read of the German layer in 2027-w01-it-de.text.md (bridges,
  glosses, captions, instructions, furniture, all 150 answer notes):
  no leftover Italian explanation strings except core furniture kept
  by precedent (UNDICESIMA EDIZIONE top line, contents list, band
  subtitles' Italian half, exercise/article headings, bylines,
  week calendar and fact boxes — Italian core content).
- All 150 answer notes re-checked against stems/keys; keys unchanged
  (p8 compare CLEAN, keydiff empty). Dates/weekdays re-verified with
  date -d Europe/Rome (4 Mon – 10 Sun Jan 2027).
- TO-FILL: 8 literal markers preserved, same places as core
  (P1 Lotteria, P3 box office, P4 Serie A ×2 + sci + programme line,
  P6 manovra article + Hinweis bridge).
- Reader-letters disclosure and VOL.12 rollover preserved in German.
- Retained style items: headings bilingual Italian+German where they
  fit the column, Italian alone where German overflowed the box
  (IL PROGRAMMA, LEGGERE I NUMERI, ERRORI TIPICI); grammar-formula
  notes (congiuntivo) keep Italian terms; «E tu?» prompts keep the
  Italian question with German writing instruction (W53 precedent).
- Gates: freeze baseline 8/8, freeze diff added CJK only U+3000,
  p8 CLEAN 150=150, occlusion 0 flags, boxtitle 0 DEFECT,
  spill 0 SPILL. Cards viewed page by page (see KIT).
- Findings retained: none. Ready for independent proofread.

- Continuation (restart-drain successor): render+webpdf+flate q80 under own lock 15:17:41Z avail 2498MB, released 15:18:18Z; pdftotext print=web 109820B, flate text identical, render diff <=0.000231; 8 cards viewed clean; KIT/SYNC-LOG written with four SHA.
