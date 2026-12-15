# Proofread round 1 (builder self-check) — 2026-w52-de-fr

Date: 2026-12-14. Builder self-check only — NOT FINAL, not a
certification. Independent proofread still required.

Scope: full text export read page by page (German core + French
explanation layer); all 8 rendered cards viewed; all 150 answers
checked against the core registry (page/level/key/note identical
150/150, p8 compare CLEAN keydiff=[]); dates/weekdays re-verified
with `date -d` (Europe/Paris); mechanical gates re-run (see KIT).

## Findings

1. **P7 NOCH EIN WORT spill (found on first build, fixed).**
   spill_sweep flagged 1 SPILL: last line "des chants." +15.33px below
   the fixed 150px box. The French sentence wrapped one line longer
   than the German. Shortened to «das Weihnachtssingen» (page 1) : des
   milliers chantent ensemble au stade, bougies à la main. Rebuilt,
   re-exported text, spill 0 SPILL / 88 OBSERVE, occlusion 0 flags,
   P7 card re-viewed: text sits inside the box.

No other findings in the final state.

## Checks performed (final build)

- French explanation layer read in full: bridges/glosses (German term
  kept, French explanation), vocab lists P3/P5, etvous x4, P7 intro /
  toolbox / defer / phrases / clinic notes, furniture, instr and type
  labels — spelling, accents, agreement checked; no leftover German
  bridges or furniture (verify forbidden list: ERKLÄRUNGEN AUF
  DEUTSCH, HINWEIS, Antworten auf Seite 8, Und Sie? — all absent).
- Gloss headwords occur in their articles (das Weihnachtssingen,
  die Arena, das Mitglied, die Wintersonnenwende; der Feiertag,
  der Brückentag, die Autobahn, je Meter, das Tauwetter;
  der Durchschnitt, das Pfand, das Ritual, die Krone, der Segen;
  die Winterpause, der Tabellenführer, die Schanze, die Eröffnung,
  erstmals; der Köder, Provokantes, der Algorithmus, die Aufrufe;
  die Anpassung, der Haushalt, geheim, verfallen).
- German core unchanged: freeze baseline 8/8, freeze diff added CJK
  only U+3000 x6, registry freeze 150/150, p8 note-set equal
  (150/150, CLEAN, keydiff=[]), P7 verbatim quotes >=2 each.
- TO-FILL: 10 markers verbatim in text.md, print PDF and web PDF.
- Dates: 21 Mon … 27 Sun Dec 2026; 18 Fri, 20 Sun, 29 Tue, 31 Thu
  Dec; 1 Fri, 3 Sun, 8 Fri Jan 2027 — all as printed.
- Visual: 8/8 cards viewed. No overflow/overlap/footer intrusion.
  P1 Adventskranz: four flames (three violet, one rose) match caption.
  P3 Dresden market, P4 football, P7 reading room, P8 1905 football
  match captions/credits. P8 keys end inside the 2560 guide
  (last answers baseline 2552.0px), footer clear.
- PDFs: print/web text byte-identical (45,706 B), fat/slim text
  identical, render diff print worst 0.000049 / web worst 0.000293
  (gate <= 0.0005, q80). ABSTRACT French, one line, no ASCII quote.

Known inherited shortfalls (core, unchanged): P8 answers 9.75pt
(floor); P1 headline flow 1841 vs nominal 1828, visually clear of the
1844 rule; no drop cap on P1 lead; TO-FILL results pending by press
date. German heads/box titles/matching definitions/answer notes kept
per W51 de-fr convention (see KIT).
