# Proofread round 3 (independent, fresh full round) — 2026-w52-ru-de

FINAL — whole round zero issues. (Named ROUND3 because
`proofread-round2.md`, the previous NOT FINAL round, already exists in
this directory; not overwritten.) Print surface had changed after the
4 fixes, so this was a complete re-proof, not a fix-only check:
8 cards viewed page by page, core-vs-edition text.md diff read in
full, all 150 keys/levels/types compared, mechanical gates re-run by
me. SOP `/home/hatch/workspace/weekly-direct/SOP.md`, brief and repo
AGENTS read first. No files modified except this report.

## Four SHA (recomputed, match KIT and dispatch)

- text `2026-w52-ru-de.text.md` 69,896 B
  `572953df373470b6fb41e5b5f1479948435219fb548d0e1af335da2e4cbf449d`
- print `Lucerna-VOL9-ru-de.pdf` 603,258 B, 8 pages
  `8f37aa155db44f5d3091d4455021145483f5dc5830b06d1e42e4361f475d65c7`
- web `Lucerna-VOL9-ru-de.web.pdf` 601,568 B, 8 pages (q85)
  `26eb93bf7a4c287648fe1f75e3c5b6355cd058bdf47f429700570766b925062e`
- ABSTRACT.txt 560 B, German, single line, no ASCII double quote
  `71e285667ee7da1f56dbebc2089c9389be16a112037467a63028ae57a1d64250`

## The 4 previous issues — all fixed on the print surface

1. P4 KHL table prints Russian «Локомотив» — ЦСКА (card + both PDFs);
   `Lokomotive gegen ZSKA` occurs once in PDF text (P8 answer-50
   note, correct German layer), twice in text.md (key line + appendix).
2. P1 head `СЕЙЧАС ВЫ　JETZT SIND SIE DRAN` fits its column on the
   card; old form occurs 0 times in text.md/PDF.
3. WEEKLY-KIT.md is this edition's KIT (German layer, own SHA/gates),
   no longer a core copy; its measured numbers verified below.
4. 7 box titles restored in text.md at core line numbers
   238/311/321/392/491/509/519; 51 `###` headings = core parity.

## Checked clean

- Cards P1–P8 (1950×2700): badges/footers match page and level
  (`Seite N von 8`, `RUSSISCHE WOCHENZEITUNG VOL.9` every page), no
  overflow/overlap/footer collision, box edges not flush to page
  edge, VOL.9/VOL.10 never split (PDF text VOL.9 ×9, VOL.10 ×5, no
  line-broken form; P2 VOL.10 promise and P7 VOL.10 preview inside
  their boxes). Images P1 Red Square / P2 rink / P7 Morozko with
  Russian captions + CC0/PD credits match the pictures.
- Cyrillic word spacing: PyMuPDF 5,463 same-line word pairs,
  negative gaps 0, min gap +2.29 pt (P8 дорого→дороже); no merged
  words. Russian serif is Noto Serif (embedded subsets; web fonts
  Newsreader/Noto Sans/Noto Serif/UnifrakturMaguntia/CJK subsets).
- Russian core frozen: text.md diff vs core touches only the German
  explanation layer, heads and answer notes; articles, headlines,
  stems/options, matching items, captions, TO-FILL bodies unchanged.
  freeze diff: added CJK 71 chars, all U+3000.
- German layer native and complete: glosses, instructions/types,
  answer notes (transliterations Tscheljabinsk/Wologda/Mascha,
  German dates 25. Dezember, 17.–20. Dezember), error clinic,
  golden-phrase comments faithful to core comments (Seite N),
  reader-letter disclosure complete (keine echten Briefe … Beispiele
  der Redaktion … VOL.10), P6 calendar/chart appends, band/box
  bilingual heads. Sie-form consistent throughout; no du.
- Same-class defect scan: qualifiers preserved (mehr als 400,
  etwa 1 300, bis zum 10. Januar, keine eindeutige Antwort,
  11 Tage ab 31. Dezember; main tree ready 22 Dec, Kremlin tree
  25 Dec, work 28–30 Dec — ABSTRACT and golden/And-you/preview
  short strings drop no qualifier). Weekdays verified with
  `date -d` Europe/Moscow: 21 Mon … 27 Sun, 25 Fri, 30 Wed,
  31 Thu, 1 Jan Fri, 7 Jan Thu, 10 Jan Sun, 11 Jan Mon,
  6 Feb 2027 Sat; all printed claims agree, P6 calendar пн–вс right.
- TO-FILL 19 verbatim, list-identical to core (P1×2 P2×2 P3×4
  P4×10 P5×1), in text.md and PDF text layer; none filled.
- 150 exercises: pages 10/18/18/18/18/18/12/38, levels
  A2 41/B1 84/B2 25, types Ausfüllen 54/Ankreuzen 55/Zuordnen 20/
  Sätze bilden 12/Umschreiben 4/Umformulieren 4/Aufsatz 1; model
  text 84 words; P8 answer min font measured 9.75 pt. p8 compare
  vs core CLEAN, missing=[] extra_count=0 keydiff=[] (150 noted).
- Gates re-run: occlusion_audit selftest OK, 0 flags;
  boxtitle 82 titles/868 body lines, 0 DEFECT/OBSERVE/marginal;
  spill 39 boxes, 0 SPILL (200 OBSERVE); check_core golden 8,
  BAD 0, gloss fails 0, orphan line-starts [], collisions 0.
- pdftotext print vs web byte-identical, 65,116 B each; both PDFs
  8 pages, text layer present, fonts embedded.
- text.md first line `# VOL.9 · Russian text · German explanations`;
  285 blocks, 51 `###` = core. KIT card byte sizes, print-raw
  2,512,709 B and web-raw 1,302,413 B verified against files;
  q80/q85 render-diff figures are as recorded in KIT/FIX-LOG
  (shipped web is the q85 file whose SHA is above).
