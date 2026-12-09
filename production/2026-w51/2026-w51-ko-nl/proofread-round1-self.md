# Self-proofread round 1 — W51 ko-nl (builder self-check, SOP §8)

Builder: fanout-ko-nl-dec08. Date: 2026-12-08. Artifacts: build 3 SVGs +
rendered cards + print/web PDFs (2026-12-08 21:32 UTC) + `.text.md`
(40,424 bytes, 1,130 lines). **Not FINAL** — independent proofread follows.

## What was checked

1. **Full read-through of the exported text** (`2026-w51-ko-nl.text.md`,
   lines 1–1130, pp. 1–8): Korean core text, Dutch furniture/glosses/notes,
   exercise stems, answer-header text, P7 quotes + translations + page
   attributions, P8 sections A–H. All 150 exercises present in order;
   numbering continuous.
2. **SVG text checks**: P8 extract 150/150; compare CLEAN (keydiff
   [137, 138, 139] only); three-way check (a) 147/150, (b) 149/149, (c) 1
   artifact (Q42, see below); checks_ko_nl rc=0 (gloss 0 fails, P7 phrases
   8/8 verbatim, orphan 0, dates verified).
3. **Visual check of all 8 rendered cards** (`cards/p1–p8-*.png`, read in
   full): masthead/footer on every page; no overlaps, no spills, no missing
   content; P2 calendar strip 1-line each after fix 3; P6 `Economiecijfers`
   box title clear of the feature headline; P7 clinic column + photo +
   teaser all in-column; P8 answers block complete to Q150 with clear space
   to the footer.
4. **D2 boundary re-check** (core fix, re-verified after re-render): P3
   `DDP, 보신각` — space visible in card and in SVG text (`DDP, 보신각`
   1×); P5 `'Afterglow', 김지웅의` — space visible in card and SVG
   (`'Afterglow', ` with trailing space).
5. **P7 attributions in-column**: all 8 quotes carry their Dutch translation
   and page attribution (1면/2면/3면/4면/5면/6면), verified in the card and
   by checks_ko_nl (8/8 verbatim).

## Findings: 0 blocking

## Observations (not findings — for the independent proofreader)

1. Q140 key is the core's frozen Korean sentence (`토요일에는 가족들과 행사가
   가요.`); its Dutch note cross-references `Zie P8, deel C, vraag 130.`
   Both are core content, unchanged by this fan-out. Flagged only so the
   independent round knows it was seen.
2. Three-way check (c) misses Q42 key `1000`: the article writes the fee as
   `1,000원` (`.text.md` lines 351/385); the core carries the identical key
   + article text, so the core misses it identically. Check artifact, not a
   defect.
3. A first glance at the P8 card seemed to show `143. 스케이트장-` with a
   trailing hyphen; a 2× crop (`scratch-fanout-ko-nl-dec08/qc-p8-F.png`)
   shows `143. 스케이트장` with no hyphen, and the SVG text runs confirm
   it (`143. ` + `스케이트장`). Card-resolution misread only.
4. Dutch spot-checks (titles, gloss lines, answer notes, P7 translations):
   no typos found. Trimmed notes (fix 2/3) read as terse but correct Dutch;
   the full list is in FIX-LOG.md.

## Dutch layer verified in print

- Masthead `KOREAANS WEEKBLAD VOL.8`, `Pagina {n} van 8` on all 8 pages,
  `Antwoorden op pagina 8` headers, `Uitleg — ` gloss prefixes, lowercase
  REG types, `Woorden en toelichting` / `Woord en betekenis`,
  `Foutenkliniek`, `Patroon van de week`, `Lezersbrieven`,
  `De zinnen van de week (letterlijk uit de artikelen)`,
  `Volgende week (VOL.9)`, `Toets en antwoorden`,
  `Antwoorden — per pagina gerangschikt; zoek je nummer`.
- P7 example letter + disclosure in Dutch (`Voorbeeldbrief — geen echte
  brief.` / `Opmerking: vóór de deadline waren er geen echte brieven of
  beste P8-teksten binnen, dus drukken we het voorbeeld opnieuw af;
  doorgeschoven naar VOL.9.`).
- No Chinese explanation residue: `.text.md` Han characters only `中` 1×
  (P7 clinic note, intended); print text layer contains no Chinese
  explanation strings (only the frozen Q150 key + the `中` note).
