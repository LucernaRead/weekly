# SYNC-LOG — 2026-w53-es-ru

- 2026-12-21: built from core-es (FINAL, round-6 independent proofread).
  Core four SHA recomputed and matched core KIT before building.
- Spanish core frozen verbatim; Russian explanation layer rewritten
  natively. Source-level check: every non-CJK (Spanish) string literal in
  the core build sources is present in the edition sources with at least
  the same multiplicity, except three accounted items: `latin` →
  `_D5_READER = "ru"` in svglib, and the two render output filenames
  (`La-Lucerna-VOL10-es-ru.pdf`, `La-Lucerna-VOL10-es-ru-web.pdf`).
- Furniture: no `ru` column in tables.py; W52 es-ru published strings
  reused, VOL.9 → VOL.10 (provenance in WEEKLY-KIT §4).
- Translation keydiff vs core: [137, 138] only (es→ru keys in Russian;
  139–140 Russian prompts, Spanish keys unchanged).
- TO-FILL: 11 spots, same values/order as core, none pre-written.
- Fit fixes (Russian length): P2/P4 gloss and box parentheticals
  shortened; P8 answer notes shortened; P1 claves line and P5/P6/P7 box
  titles shortened after boxtitle DEFECTs; P7 quote glosses shortened
  after an occlusion TEXTX. No Spanish body text changed.
- Serif Cyrillic seam fix in edition svglib (see WEEKLY-KIT §7): without
  it, isolated Newsreader space runs rendered glued between Russian
  serif words on the P8 card. Verified fixed by zoomed card crops.
- Gates (final build): run.py zero warnings TOTAL 150; freeze diff added
  CJK = 8 × U+3000 only; occlusion 0 flags (NEW vs core 0); boxtitle
  0 DEFECT; spill 0 SPILL; p8 extract noted set 150/150, compare CLEAN
  keydiff [137, 138]; style rc=0 (P8 min font 10.12 pt, CJK visible 0,
  badge mismatches none); edge 0 TOUCH / 0 NEAR; pdftotext print/web
  byte-identical; all 8 cards visually inspected.
- Not done by builder: git, insert, index.json, publication, FINAL
  certification. Independent proofread still required.
