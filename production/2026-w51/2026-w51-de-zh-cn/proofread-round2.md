# Proofread round 2 (independent) — 2026-w51-de-zh-cn

**Verdict: FINAL — 0 issues.**

German core + Simplified Chinese explanations. 8 pages, 150 exercises,
刊期 2026-12-14–2026-12-20, VOL.8. Independent round-2 proofreader,
2026-12-09. Builder's round-1 report was used only as a checklist of
claims to re-verify; every finding below is from my own re-reading of
the rendered print PDF / web PDF / cards and my own re-runs of the
shared tools.

## Method

- Read the full extracted text of the print PDF (`pdftotext`,
  45,941 bytes) page by page, plus the `.text.md` source export for
  true reading order where the PDF text stream interleaves columns.
- Viewed all 8 rendered cards at full size (plus 2× crops of the P8
  answers block), checking overflow, overlap, footer pressure, images
  + credits, and every Chinese line for strike-through/overflow/
  truncation.
- Recomputed every answer against the article text and the printed
  stems (all 150 keys); re-checked numbering continuity, page/level
  distribution, cross-page references, TOC page numbers, and all
  date/weekday pairs with `date -d` (Europe/Berlin).
- Re-checked the explanation layer item by item against the German
  text (glossed words really occur in the article; no fact beyond the
  core); scanned the whole edition for Traditional characters.
- Re-ran the three mechanical gates myself with the shared tools
  (see below); verified the web PDF text layer and image encoding.

## Checks performed (all green)

- **Weekdays:** all 21 date/weekday pairs correct (20.12 Sunday,
  13.12 Sunday, 8.12 Tuesday, 15.12 Tuesday, 18.12 Friday, 21.12
  Monday, 24.12 Thursday, 2.12 Wednesday, 5.12 Saturday, 7.12
  Monday, 11.12 Friday, 16.12 Wednesday, 17.12 Thursday, 19.12
  Saturday, 1.12 Tuesday, 9.12 Wednesday, 29.11 Sunday, 6.12
  Sunday, 4.12 Friday, 12.12 Saturday; 4.1.2027 Monday).
- **Facts re-checked externally:** December solstice 2026 is
  20:50 UTC = 21:50 CET on Monday 21 December — the paper's
  "Montag, 21. Dezember, 21:50 Uhr" is correct. German cinema
  openings: "Avengers: Doomsday" 16 December, "Dune: Part Three"
  17 December, previews 15 December — all as printed.
- **Arithmetic:** P2 RECHNEN (2×25=50, 2×33=66, 2×17=34, 2×22=44,
  10+50%=15); MD12 goal sum 1+4+4+2+2+3+3+1+7=27, and the results
  table sums to the same 27; Bitcoin 58,900 → 40,800 = −30.7%,
  "rund 31 Prozent" correct; P6 393−131=262, 393 = 3× 131; AfD
  39 of 83, 39+3=42 majority; Advent 2026 = 26 days (29.11–24.12);
  chart bar widths 706.8/489.6/582 (Bitcoin) and 288.2/864.6 = 1:3
  (Entlastungsbetrag) as printed.
- **All 150 answers recomputed** against stems + article text +
  tables/charts; every key matches. Numbering continuous 1–150
  (verify.py: TOTAL 150; by page 10/18/18/18/18/18/12/38;
  A2 69 / B1 68 / B2 13; registry page/level/key identical 150/150
  vs core-de). MUSTER hand-counted and machine-counted: exactly
  100 words, and every dated claim in it matches the issue
  (Bayern–Bremen Fri 18.12, Leipzig–Dortmund Sat 19.12,
  Schindler/Pietreczko dates, Wrapped Wed 2.12).
- **Cross-references:** "(Seite 3)", "(Seite 4)", "(Seite 6)",
  "详见第3版", "详见第3版和第7版", "答案见第8版", Sätze der Woche
  page/level tags (Seite 1–6) all point at the right pages; TOC
  S.2–S.8 correct; all 8 Sätze der Woche quotes verified verbatim
  against the articles on their cited pages.
- **Chinese layer:** Simplified only — Traditional-only probe scan
  over the full print text and `.text.md` returns zero characters;
  freeze-diff added-CJK set (393 distinct chars) also contains zero
  Traditional-only characters. Glosses, notes, bridges, word lists,
  UND SIE prompts, P7 clinic notes and golden-sentence glosses all
  read as natural Simplified Chinese; German headwords/terms kept
  and correct. No Chinese text is set in Newsreader: CJK-bearing
  SVG text uses Noto Serif CJK SC for body prose (glosses, UND SIE,
  word lists) and Noto Sans CJK SC for labels/notes/furniture —
  the shared library's deliberate split, not a defect.
- **Visual:** no overflow, no overlap, no footer pressure on any of
  the 8 cards (occlusion audit 0 flags, see below). All 5 images
  present with correct captions and credits (adventskranz4 PHILIP
  János CC0; weihnachtsmarkt1930 Wilhelm Ritter PD; kopfball DVIDS
  PD; lesesaal Carol M. Highsmith PD; fussball1905 unbekannter
  Fotograf PD). P8 keys floor 9.75pt.
- **ABSTRACT.txt:** Simplified Chinese, accurate (topics, VOL.8,
  A2–B2, 150 exercises), 306 B, SHA matches coordinator-verified
  `26313bdc…`.
- **SHAs re-verified:** text `c09c7889…` 48,123 B; print
  `03bdc67f…` 8,498,279 B; web `8a042180…` 634,205 B; ABSTRACT
  `26313bdc…` 306 B — all as briefed.
- **Web PDF:** `pdftotext` print vs web byte-identical (45,941 B);
  `pdfimages -list` shows 5/5 images DCTDecode (jpeg), none Flate.

## Mechanical gates (re-run independently)

- `tools/p8.py compare` (core-de P8 vs edition P8, total 150):
  **CLEAN** — core 150 noted, edition 150 noted, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- `tools/occlusion_audit.py` (edition svg, --core core-de svg):
  selftest OK (all 6 planted classes fired, clean controls
  silent); **0 flags**; core 0 flags; NEW vs core 0. Exit 0.
- `tools/freeze.py diff` (core-de svg vs edition svg): added CJK
  1,793 chars, added Latin 203 strings — exactly the builder's
  numbers. Spot-check adjudication: added CJK set contains zero
  Traditional-only characters; added Latin strings are German
  headwords quoted inside Chinese glosses ("der X: " fragments),
  "VOL.8" furniture, and re-flowed fragments of the same P8 answer
  keys (no new German article text); removed strings are German
  furniture/instructions/glosses and the core's German P8 note
  fragments, replaced by the Chinese explanation layer — no article
  text, stem, or key removed.
- `verify.py` re-run: rc=0; TOTAL 150, numbering continuous,
  MUSTER 100 words, P8 floor 9.75pt, registry freeze vs core
  150/150, SVGs byte-identical after the run.

## Observations (not blocking, no fix) — all three builder notes independently verified

1. **P8 answers: the "46." label is orphaned at the bottom of
   column 1; its key text opens column 2.** Confirmed geometrically
   in the SVG (") · 46." at x=472.3, y=2545.14, column-1 bottom;
   continuation "Nach der Wintersonnenwende werden die Tage länger.
   (werden +形容词…)" at the top of column 2) and visually in the
   2× crop. All 150 keys present, correct and in order
   (`p8.py compare` CLEAN); the continuation is immediately
   adjacent. Same flow-break class as the donor de-en's orphaned
   "45.". No fix: shared answers-flow layout behaviour.
2. **Item 128 key splits across columns** ("128. B (2." at the
   bottom of column 3, y=2551.96 / "Dezember)" at the top of
   column 4). Confirmed in the SVG and in the 2× crop; readable,
   continuation immediately adjacent. Same disposition as (1).
3. **Ex. 57/58 compare kickoff times of fixtures not printed
   elsewhere in the issue** ("Dortmund gegen Augsburg",
   "Hamburg gegen Schalke"). Confirmed: the P4 results table and
   the rest of the issue print no kickoff time for either fixture
   (only Leipzig–Dortmund 18:30 on P1 and Hoffenheim–Bayern 17:30
   preview on P4). Core-verbatim — the stems and the key
   parentheticals (57. später, 18.30 > 15.30; 58. früher,
   Hamburg–Schalke vor Topspiel) are identical in core-de and in
   the de-en donor, and the answers are internally consistent.
   Not fixable in a fan-out; recorded, not blocking.

## pdftotext artefacts (not defects, verified on the rendered cards)

- P6 ex. 98 "Verhinderungsund" in the text stream: the card renders
  "Verhinderungs- / und ___" hyphenated across lines, correctly.
- P8 key 140 "时间在前" split across lines in the text stream: the
  2× crop shows "140. Am 1. Januar 2027 gilt die Pflegereform.
  时间在前)" intact.
- P2 "Millionen natürliche" fragment in the text stream: column
  interleave; the card reads "Rund 16 Millionen natürliche
  Weihnachtsbäume…" correctly.
- P3 ex. 29–33 order in the text stream is column-interleaved;
  true order verified in `.text.md` and on the card (29 Richtig,
  30 Falsch, 31 Richtig, 32 Falsch, 33 Richtig) and matches the key.
- P5 JUGENDWÖRTER spacing after "—": the space is present in the
  SVG/source.

## Verdict

**Verdict: FINAL — 0 issues.**
