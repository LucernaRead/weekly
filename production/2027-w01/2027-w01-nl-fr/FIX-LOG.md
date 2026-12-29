# FIX-LOG — 2027-w01-nl-fr VOL.11, French-layer fix round (2026-12-28)

Source: independent proofread NOT FINAL, 4 finding classes (dispatch
summary; proofread-round3-independent.md in this dir is the core-nl
FINAL copy). Core layer byte-untouched: core-nl text
6de5e3af08aeb7beab07b16c9bf789f1cb7360fce7db798bd8f640a2ee41b7ee
re-hashed unchanged; old edition text
038b1bb10136caaac13c4591c287a5176841785df8139fe1e62fec936588b2cf.
Render under tools/render.lock.d (atomic mkdir + owner.txt, avail
2268MB at claim, own lock released). No git, no publishing.

## Fixes (French explanation layer only, same-class sweep included)
1. EK mistranslated as bare "Europe" (8 places + P4 gloss): all now
   "championnats d’Europe" — P1 strap, answer notes 4/9/47/61/115/124,
   P4 SPORTAGENDA, P4 gloss "het EK championnats d’Europe".
   Same class NK: "national de cyclo-cross" -> "championnat national
   de cyclo-cross" (P4 agenda, note 50); note 62 "championnat
   national à Gemert"; note 61 "championnats d’Europe et nationaux
   à Thialf". P4 gloss shortened by dropping the redundant
   "de sprint sprint" item (sprint still glossed in note 52) after
   the longer EK gloss overflowed P4-feature by one line.
2. P1 "Toutes les citations : pages 2–6" ->
   "Toutes les dates et horaires : pages 2–6".
3. Answer-note wording: 51 "12 places européennes, 3 par classe" ->
   "12 places néerlandaises, 3 par catégorie"; 69 "MolTalk : Geraldine
   et Quinty, nouvelles" -> "Nouvelles présentatrices : Geraldine et
   Quinty"; 89 "Allocation seule : max. 140 euros/mois" ->
   "Allocation personne seule : 140 euros/mois max.".
4. P7 voornemen gloss "un projet pour toi, mieux petit et concret" ->
   "un projet pour toi ; petit et concret, c’est mieux"; golden
   sentence "le sport brûle" -> "Janvier est froid, mais le sport
   réchauffe." (warm).
Full-edition sweep after fix: no remaining bare-Europe EK, no
"national de cyclo-cross" without championnat, no citations/brûle/
par classe/allocation seule/mieux petit (grep, correct
"championnats d’Europe de patinage" forms only).

## Gates (re-run after fix)
- run.py TOTAL 150 (A2 46/B1 72/B2 32; pages 10/18/18/18/18/18/12/38),
  zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE; model 81 words.
- occlusion_audit.py svg: selftest OK, 0 flags.
- boxtitle_check: 25 titles, 219 body lines, 0 DEFECT, 0 OBSERVE.
- spill_sweep: 26 boxes, 0 SPILL (62 OBSERVE, neighbours).
- p8.py compare vs core-nl: CLEAN 150/150, missing=[] extra=0,
  keydiff=[137,138] (fr translation keys, informational).
- freeze.py diff core-nl vs edition: added CJK 0 on all 8 pages.
- pdftotext print vs web byte-identical, 51,480 B each (>0);
  pdfinfo 8 pages both, 1462.5x2025 pt.
- Cards P1/P4/P7/P8 viewed clean (strap, agenda, gloss, voornemen
  box, golden sentence, answer notes 4/9/47/50/51/61/62/69/89/115/124).
- .text.md re-exported from new SVG source order (exporter verified
  byte-identical on previous SVG/text); diff vs previous text exactly
  the fix locations above. TO-FILL still 9, unchanged.
- registry.tsv regenerated (dump_reg.py, TOTAL 150).

## Four SHA (after fix)
text 99e2f789371e6f3a346c934b7fc541155e28d7ea90f2363fb41e5272a81aea6e 50,318 B
print bafb286444ffd1ee288c9f3108e5c88882902e7fb50f1f83a556363e6057a64d 850,607 B
web dcb15204bd9e64e75982c342215d76ea5519cd89e4454a9f95b1e0ee34dfd838 455,219 B
ABSTRACT 83857fc107bc9c4520b5f64e10d267087cfa8a3f0df270ac3fef7bf0d3b58091 437 B (unchanged)
