# Proofread round 1 (builder self-check) — 2026-w52-de-ru

Not FINAL. Independent proofread still required (SOP §8.4).

## Scope checked in full

- Core FINAL four SHA recomputed at start, unchanged; German core frozen
  (freeze baseline 8/8, freeze diff adjudicated, registry page/level/
  key/note identical 150/150, p8 CLEAN keydiff=[]).
- Every Russian string read in source and on the 8 rendered cards:
  furniture/badge/footer/page line, bridges, glosses, vocab lists,
  etvous ×4, P7 intro/tb/defer/word box, phrases + tags, clinic notes,
  instr/type labels, P8 band/MUSTER/ANTWORTEN headers, ABSTRACT.
- 150 answers: keys/notes byte-identical to core registry; numbering
  continuous; MUSTER 100 words; TO-FILL 10 verbatim, same order
  (text.md + pdftotext grep).
- Dates/weekdays `date -d` Europe/Berlin: 21 Mon, 23 Wed, 24 Thu,
  27 Sun, 29 Tue, 31 Thu, 1 Jan Fri, 8 Jan Fri — as printed.

## Defect-class checks

- Example mistranslation / Euro amounts: clinic note keeps ein Euro /
  fünf Euro / die Euros; phrase gloss «Глинтвейн: в среднем 4,60 евро»
  matches core average, Pfand not merged into price.
- Deadlines inclusive: no Russian deadline weakening introduced;
  «Перерыв до 8 января» mirrors core «Pause bis zum 8. Januar»;
  defer «к сроку сдачи номера» keeps press-time bound, marker verbatim.
- Modality/scope: «тысячи поют» (expected thousands, not a counted
  figure); «Кто не востребует, потеряет деньги» keeps conditional
  forfeiture of the 3.539 Euro annual amount (German quote frozen).
- First vs order: «впервые» for erstmals (women at all four hills,
  frozen German); no ordinal shifted in Russian layer.
- Tense: future kept future («они появятся в VOL.10», «Вы ещё пойдёте
  на рождественский базар?»); no present-for-future.
- Sternsinger chalk: German frozen text 20*C+M+B+27, 20/27 = 2027,
  stars = Stern von Bethlehem; Russian layer adds no contrary gloss;
  ABSTRACT repeats 20*C+M+B+27 verbatim.
- Adventskranz: P1 photo shows four flames, three violet + one rose,
  matching frozen caption; Russian layer does not redescribe candles.
- Russian number format: decimal comma (4,60 / 14,60 / 13,90), «с. N»,
  «стр. 1–8», «89 человек», «В 14 часов»; no German thousands dot
  imported into Russian strings.
- Cyrillic word spacing: serif runs measured 5.2–5.3 px space at
  21.5 px, positive, no overlap; identical to shipped W52 fr-ru.
  Sans Russian spacing normal on cards.
- Proper/team names: no Russian re-spelling of German names in the
  explanation layer (Union Berlin etc. stay in frozen German); no
  same-string mistranslation (map counts verified; «Umschreiben»
  type/instr split by context).
- Box titles: boxtitle 0 DEFECT; text.md carries all box titles
  (dump_reg export, 1,931 lines).
- Fact-box labels/page refs: «Цифры недели», «Ответы на с. 8»,
  «Подробнее на с. 7» follow Russian convention.

## Gates (see WEEKLY-KIT Measurements)

run TOTAL 150 zero warnings; verify rc=0; occlusion 0 flags;
boxtitle 0/0; spill 0 SPILL; freeze baseline 8/8 + diff adjudicated;
p8 CLEAN keydiff=[]; pdftotext print=web 49,372 B byte-identical;
both PDFs 8 pages; web/print flate q80 render diff worst
0.000331/0.000091 ≤0.0005; 8/8 cards viewed, no overflow/tofu.

## Findings

Zero defects found in this self-check round. Retained as-is, by family
convention: P8 keys/notes and `— SEITE n —` separators stay German
(W52 de-family); serif Cyrillic word spacing narrow but measured
positive and identical to fr-ru. Awaiting independent proofread.
