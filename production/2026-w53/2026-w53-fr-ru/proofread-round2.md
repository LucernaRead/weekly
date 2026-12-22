# Proofread round 2 — independent (fr-ru, VOL.10)

FINAL — one complete independent round, zero problems found.

Edition 2026-w53-fr-ru (target fr, reader ru), 8 pages, 150 exercises,
against core-fr FINAL. SOP read in full; proofread on the rendered
artefacts (text.md + 8 cards + print/web PDFs), builder self-check
(round 1) not relied on.

## Four SHA recomputed (match dispatch/KIT exactly)
- text.md 55,836 B — 9f143e186dceb6b3d590dafcb7c8ec6c580c1d48454c490e8c73c3225cf6bc23
- print PDF 856,962 B — 167b623d9682cb0683d71279554c2c8c55d048a8413a3fa734de773cc52501f4
- web PDF 578,925 B — 05894c0209f1fab1c8636df8bd6fd767183036d9bcafcf91bdf0f48275c989d7
- ABSTRACT.txt 986 B — 0ae4d6203c81748e6eebd3de417c1b7bf2b0e8a89e3b92f625cec07cb4b6ce4a
- Core four SHA also recomputed, match core KIT (text d1243f2e… 48,087 B;
  print 6092964d… 567,417 B; web f9138649… 314,477 B; ABSTRACT a212249a… 376 B).

## Russian explanation layer (read in full, page by page)
- Furniture/badge/footer/page line/gloss prefix verbatim vs W52 fr-ru
  (VOL.9→VOL.10 only): badge «ТЕКСТЫ НА ФРАНЦУЗСКОМ　ОБЪЯСНЕНИЯ НА
  РУССКОМ — ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ», «Страница {n} из
  {total}», «Пояснение — ». Pairing visible P1, footer every page.
- Case/aspect/prepositions, Russian date/time/number forms checked
  throughout (31 декабря, 1 января, 20:45, 19:00, 1 605, 39 евро за
  шесть); no French explanation residue. French retained only as core
  layer (articles, stems, captions with credits, section heads
  ZOOM LA FÈVE / LA SEMAINE PROCHAINE VOL.11 and P8 A/B/E heads —
  frozen core, same as W52/siblings).
- 133-key reuse claim verified exactly: 133 expl.py keys whose French
  source is byte-identical to W52 core-fr, all 133 reuse the W52 fr-ru
  Russian value; no key reuses a W52 Russian value where the French
  source differs. Reused context-specific items (gp1 tombe, gp7
  commenceront, chart/comp notes) still fit this issue's French.
- Gloss terms: 62 terms (g1–g6 + three word boxes), every term present
  in body text.
- Dates/weekdays re-verified with TZ='Europe/Paris' date -d: 28 Dec Mon,
  31 Thu, 1 Jan Fri, 3 Sun, 4 Mon, 6 Wed, 15 Fri, 28 Thu, 1 Feb Mon,
  2 Feb Tue, 18 Apr 2027 Sun, 2 May Sun; also 7/16/18/19/20/27/30 Dec
  and 9–10 Jan pairs in text. All correct.

## Freeze / answers
- content12/34/56/7/8.py, bslib4.py, run.py, dump_reg.py byte-identical
  to core (cmp); svglib.py differs only _D5_READER cjk→ru, render.py
  only PDF name. expl.py 309 keys, same key set; stem_e1–e5
  byte-identical frozen French.
- Registry re-dumped in scratch copies (not in edition dir): 150,
  numbering 1–150 continuous, pages 10/15/18/18/17/18/12/42, levels
  A2 51 / B1 76 / B2 23. Vs core only 142 note fields and #150 key
  differ; #150 Russian writing key matches prompt (80–100 words,
  «Mon Nouvel An», model alongside) and writing instruction.
- All 150 keys re-derived against stems/articles/chart; reformulation
  answers 135–139 match frozen stems; no answer depends on a TO-FILL.

## TO-FILL
14 markers / 11 items, same values, same order as core (incl. P8 cloze
repeat [TO-FILL 2027-01-03] and chart-note [TO-FILL 2026-12-31] in
Russian «Промульгация бюджета:»); 14 in text.md, 14 in print PDF text.
None pre-filled.

## Mechanical gates (self-run, scratch-proof-fr-ru/gates.log)
- occlusion_audit (selftest fired all 6 classes): 0 flags, NEW vs core 0.
- boxtitle_check: 38 titles, 392 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep: 33 boxes, 0 SPILL / 112 OBSERVE.
- style_check: 8 pages, P8 min font 11.25 pt, paper #fbfaf6, CJK visible
  chars 0, badges 134 with no fill mismatches, no non-ASCII badge text.
  (Non-palette fills are the moth/chart artwork colours, as core.)
- pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- p8.py compare: CLEAN, noted 121/150 both, missing=[] extra=0,
  keydiff=[150] (translated writing label only).
- freeze.py diff: added CJK 28 chars, all U+3000 furniture separators;
  removed strings are the French explanation layer/answer notes only;
  added Latin strings are French terms inside Russian glosses/notes.
- pdftotext print vs web byte-identical (56,296 B each).
- pdffonts web: all fonts embedded/subset/ToUnicode.

## Cards (8 viewed)
No overflow, overlap, footer intrusion or tofu; badges, captions and
credits (Arc de Triomphe CC0, Serre Chevalier PD, galette CC0,
Lens–PSG archive Sept 2020 CC0) correct and matching images.
Build fixes re-checked in place: P3 «la pâte feuilletée — слоёное
тесто» inside its box; P5 «un jeu vidéo — на приставке» and the
mots_photo lines inside their cream box, clear of the page edge.

## ABSTRACT / excerpt / reader face
ABSTRACT single line, Russian, no ASCII double quotes, exercise
framework («150 упражнений по материалам тем этой недели»), facts
true to this issue (Saint-Sylvestre Thursday, Friday 1 Jan holiday,
Champs-Élysées countdown, Dry January, galette before Épiphanie,
Ligue 1 return Lens–PSG, January games/transfers, budget and
presidential polls), VOL.10, A2–B2, answers p.8.
Excerpt seed in KIT verbatim: «Cette année, la Saint-Sylvestre tombe
un jeudi. Le lendemain, vendredi 1er janvier, est un jour férié: le
week-end dure donc trois jours, jusqu'au dimanche 3 janvier.»
exercises=150. No internal-structure semantics on the reader face.

Verdict: FINAL.
