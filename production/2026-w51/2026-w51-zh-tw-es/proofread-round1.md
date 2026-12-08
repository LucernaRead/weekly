# Self-proofread round 1 — 2026-w51-zh-tw-es (2026-12-07)

- **Edition:** zh-tw × es, VOL.8, week 2026-12-14–2026-12-20. Slug `2026-w51-zh-tw-es`.
- **Product inspected:** final rendered print PDF `Lucerna-VOL8-zh-tw-es.pdf` (12,058,440 B) + web PDF `Lucerna-VOL8-zh-tw-es-web.pdf` (2,168,034 B) + 8 full-page cards `cards/p1-front.png` … `cards/p8-test.png` (1950×2700), all rendered 2026-12-07 13:57–14:10 UTC from the final sources (freeze baseline 8/8 byte-identical on re-run).
- **Method:** viewed all 8 cards in full; verified the 150 printed keys against their stems (p8.py extract 150/150 + compare CLEAN vs core — same noted set, same keys, keydiff []); checked Spanish throughout the explanation layer, no Chinese residue in explanations, no Spanish in target content, facts unchanged from the core, TO-FILL intact, reader-facing rules clean; ran all gates (see WEEKLY-KIT.md).

## Defects found and fixed (gates + visual, before the final render)

All seven were found by the gates on the first build and fixed in the sources; each was re-verified by re-running the gate, and the final render was inspected card by card afterwards.

1. **P3-main FLOW OVERFLOW** (`run.py`): Spanish glosses pushed the flow to y=2946 (bottom 2560); the 420px column guard also fired, wasting a column. Shortened the 4 P3 glosses to the core's line counts (Dune 7→5, Monet 7→5, Andy 7→4, Taichung 7→4 lines). Re-run: P3-main ends 2357 — exactly the core's value. No overflow.
2. **P4-main FLOW OVERFLOW** (`run.py`): flow ended y=1280 (bottom 1020, chart starts 1070) — the gloss boxes would have overlapped the timeline chart. Shortened the 3 P4 glosses to the core's line counts (marathon 5→4, Braves 6→4, HBL 6→3 lines). Re-run: P4-main ends 826 — exactly the core's value. Chart clear.
3. **P7 HEAD TOO WIDE ×3** (`run.py`): `A2 流星雨的話 Palabras de meteoros` (470px), `B1 漲價與福袋的話 Palabras de precios` (493px), `B2 馬拉松的話 Palabras de carrera` (443px) all exceeded the 422.5px column. Shortened to `Meteoros` / `Precios` / `Carreras` (328 / 349 / 315px). Re-run: no warnings.
4. **P8-keys FLOW OVERFLOW** (`run.py`): keys ended y=2603 (bottom 2560). Shortened 12 two-line key notes to one line each (16 occurrences across content12/34/56/7/8 — e.g. `#59` "El 19 de dic., dos partidos y la carrera del desayuno.", `#108` "Vincular el teléfono antes del 31 de dic.", `#90/#97/#128` "Un tercio de las espátulas inverna en Tainan."). Notes stay accurate — each still identifies its answer. Re-run: keys end 2488 (72px margin).
5. **P7-b1 flow 17px past its bottom** (1577 vs 1560, no warning): trimmed the b1 word-column para by one line ("solo vinculadas a Facebook" → "solo de Facebook", same meaning). Re-run: b1 ends 1543.
6. **boxtitle DEFECT, P5** (`boxtitle_check.py`): box title `福袋小檔　Ficha de la bolsa de la suerte` overflowed its box by +68.5px (core −22.0px). Shortened to `福袋小檔　La bolsa de la suerte` (370.0px vs 400.5px budget). Re-run: 49 titles, 743 body lines, 0 DEFECT.
7. **spill_sweep 3 SPILL**: (a) P2 「你呢？」 box — Spanish para was 3 lines in a fixed-height (250px) hand-drawn box, last line `¡Escríbenos!` fell 14.8px below the box (and the line above it was flagged as spilling into the weather box below — same root cause). Shortened to 2 lines ("¿El invierno suave es bueno o malo? ¿Ya vinculaste tu teléfono? ¡Escríbenos!"). (b) P5 福袋小檔 box — Spanish summary was 4 lines in a fixed-height (470px) box, last line `de 2027.` fell 11.5px below. Shortened to 3 lines (dropped "(2 ganadores)", already in the Chinese fact lines above). Re-run: 42 boxes, 158 candidates, 0 SPILL.

## Visual inspection of the final 8 cards — no further defects

- **P1:** masthead, top strip `台灣　香港　TAIWÁN Y HONG KONG`, badge line with Spanish, lead + Dune stories with Spanish Notes glosses, right-rail boxes (Ficha de meteoros / Esta semana / Palabra de la semana), quiz 1–10 with `Completar` labels. Clean.
- **P2:** warm-winter / LINE / 健康幣 articles with Spanish glosses, 練習例子 box, exercises 11–28 + match 25–28, fact box, 「你呢？」 box (Spanish now 2 lines, inside the box), weather box `本週天氣　Tiempo（待補）` with TO-FILL intact. Clean.
- **P3:** Dune / Monet / Andy Lau / Taichung / German-market articles, shortened glosses inside their boxes, exercises 29–46 + match 43–46, right-rail fichas. Exercises end inside the page. Clean.
- **P4:** marathon / Braves / HBL articles, glosses clear of the timeline chart, chart dots in place, word card, exercises 47–64. Clean.
- **P5:** Wrapped / blueberry / anime / lucky-bag articles, 練習例子 box, exercises 65–82, right-rail boxes; `福袋小檔　La bolsa de la suerte` title fits, Spanish summary 3 lines inside the box. Clean.
- **P6:** deep-read articles, timeline chart, exercises 83–100, right-rail boxes. Clean.
- **P7:** three language columns with one-word Spanish heads (Meteoros / Precios / Carreras), error clinic (3 items, Spanish notes), sentence frame, readers' corner (editor's example letter + Spanish disclosure "Una carta de ejemplo de la redacción, no una carta real. La promesa pasa ahora a VOL.9."), 8 quotes with `pág. N` glosses, VOL.9 preview. Clean.
- **P8:** test A–F (113–150), writing task + 140-char model essay, answer keys 1–150 in 4 columns ending inside the page. Spot-checked keys against stems: #1 B (晚上10點), #2 C (150顆), #11 A, #47 C, #59 C, #71 周杰倫 (kept per task instruction), #108 A, #113 A, #139 C, #150 ✓. All match. Clean.

## Checks

- Spanish throughout the explanation layer (glosses, notes, heads, bylines, box second lines, P7 columns, P8 key notes, badge, footers); no Chinese residue in explanations; no Spanish in target content (articles, headlines, stems, options, keys, captions, quotes, model essay all byte-identical to the core — freeze diff: added CJK is only the badge characters 西班牙語).
- Facts unchanged from the core (same stories, dates, figures, keys).
- TO-FILL intact: 1 occurrence in SVG (P2 weather box), same as core; also present in the text.md and both PDFs.
- Print-vs-web pdftotext: non-blank lines identical as a multiset; raw extraction order differs only for the P1 top-strip element — the same ordering artifact the core's own print/web pair shows (its date + "TAIWAN AND HONG KONG" lines reorder the same way).
- Font minima (PyMuPDF, both PDFs): [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt; 0 spans below 9.75pt — identical to the core.

## Verdict

**0 issues remaining. Ready for independent proofread.**
