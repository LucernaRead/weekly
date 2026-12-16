# PROOFREAD ROUND 2 (independent, fresh) — 2026-w52-ru-pt VOL.9

Verdict: FINAL — zero findings in a full independent round.

## Four SHA recomputed (match KIT + dispatch exactly)
- text `2026-w52-ru-pt.text.md` 69,415 B
  `8254433200d202ec10d139478b72e56a793a261b1ae267a41b6a1b5385f22829`
- print `Lucerna-VOL9-ru-pt.pdf` 603,454 B
  `3130cdec30db00f2475fb4460d7ff84f344ff7c9e2284e9268dba58062b1c509`
- web `Lucerna-VOL9-ru-pt.web.pdf` 601,796 B
  `d04d2f9f5262a6b66961b989354433311231a9cce50b6862b4f3f1c6a71680a8`
- `ABSTRACT.txt` 565 B
  `3b9b0eeb7e5fda78d937e138ba36dfaf9a93938859b098432a1f6fd62e948cba`

## Visual (8 cards viewed full-page, badge/footer vs image focus)
- P1 badge split around moth verified in SVG + card: left segment
  "TEXTO EM RUSSO　EXPLICAÇÕES EM PORTUGUÊS" ends x=905, right
  "— EDIÇÃO PARA LEITORES DE LÍNGUA PORTUGUESA" starts x=1045,
  moth x=927–1023, clear both sides, no glyph under moth.
- All 8 footers (y=2624) Portuguese, clear of images/boxes; no
  overflow, overlap, box-edge or right-edge defect on any page.
- VOL.9 masthead/footer and VOL.10 preview (P2/P5/P7) unbroken;
  Cyrillic word spacing normal (Noto Serif), small-caps labels legible.
- Images/captions/credits match (Red Square CC0, Bolotnaya CC0,
  Bilibin Morozko 1932 PD); P6 chart bars 357/458/610/811 in order.

## Language / content
- Portuguese layer native European Portuguese throughout (comboio,
  prendas, patinagem, secção, espetáculo, equipas, Moscovo, retalho,
  aluguer, planeamos); no Brazilian forms; formal imperative consistent
  (Leia/Complete/Escolha/Ligue/Ponha/Junte/Olhe/Transforme/Reformule/
  Escreva/Forme; "E VOCÊ?", "A SUA VEZ").
- Russian frozen: 130 keyed stems byte-identical to core, key heads
  identical except Q150 note translated; matching groups 25–28/39–42/
  57–60/75–78/141–144 identical; freeze added CJK only U+3000 ×51.
- Qualifiers preserved: cerca de 1 300 (Q51), mais de 400 eventos
  (Q23), a partir das 9:00 (Q55), até 10 de janeiro inclusive (Q146),
  do 20.º para o 9.º lugar (Q96), bilhetes vendidos antes do primeiro
  dia, dia de descanso transferido (not feriado). Golden phrases,
  And-you and VOL.10 preview keep core qualifiers/disclosure
  (reader letters = redação examples, promise for VOL.10).
- Weekdays date -d verified: 21 Dec Mon, 22 Tue, 23 Wed, 25 Fri,
  28–30 Mon–Wed work, 31 Thu, 1 Jan Fri, 7 Thu, 10 Sun, 11 Mon,
  6 Feb 2027 Sat — all as printed.

## Mechanical gates re-run by proofreader
- occlusion_audit svg: selftest OK, 0 flags. boxtitle_check: 80 titles,
  807 body lines, 0 DEFECT/OBSERVE/marginal. spill_sweep: 39 boxes,
  0 SPILL. check_core: golden 8×2 BAD 0, gloss fails 0, orphans [].
- p8.py compare: core 150 / edition 150, CLEAN, missing=[] extra=0
  keydiff=[] (note-set equal). freeze diff: added CJK U+3000 ×51 only.
- 150 exercises continuous 1–150 (A2 41/B1 84/B2 25 incl. matching
  groups); TO-FILL 19, multiset byte-identical to core; 8 pages both
  PDFs (1462.5×2025 pt); pdftotext print = web byte-identical
  64,270 B, TO-FILL 19 in extracted text; P8 min font 9.75 pt.
- text.md first line "# VOL.9 · Russian text · Portuguese
  explanations"; headings 96 = core 96; ABSTRACT Portuguese single
  line, no ASCII double quote, names VOL.9/A2–B2/150 exercises.
- KIT measured numbers (SHA, sizes, gates, q85, fonts, weekdays)
  all reproduced; no discrepancy found.

No file modified except this report. Not inserted/committed/pushed.
