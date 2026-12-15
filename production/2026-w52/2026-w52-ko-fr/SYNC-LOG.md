# SYNC-LOG — 2026-w52-ko-fr (fan-out from core-ko)

Date: 2026-12-14. Builder sync record; not FINAL, independent proofread follows.
Resumed after previous builder was cut by a runtime restart.

## Core verification (before any work)

Core-ko FINAL round 3. Four SHA recomputed personally, all match dispatch:
text 39,888 B `cd5d8747…f1ef`; print 725,160 B `13fff154…958`;
web 1,494,217 B `ac66fdc6…8e6`; ABSTRACT 320 B `491789d0…dd1`.
No unlisted new core problem found; core untouched throughout
(freeze baseline 8/8 + re-hash confirms shipped core SVGs unchanged).

## Inherited progress and disposition

Previous builder had: copied core to edition dir; applied a 253-entry
count-verified translation map (`map.json` + `apply_map.py` in scratch);
built SVG (TOTAL 150, zero warnings); exported text.md; written French
ABSTRACT; rendered cards + raw print PDF; started webpdf and was killed
mid-run (web PDF in dir was still the core copy, print PDF raw
7,590,837 B uncompressed, KIT/proofread still core copies).
Disposition: audited the map entry by entry and the full text export
before trusting it; kept the translation with 5 self-proofread fixes
(see proofread-round1.md); rebuilt SVG/text, re-rendered under lock,
built web PDF, compressed both PDFs, re-ran all gates personally.
Core-only artifacts (ko-zh-cn text.md, core proofread rounds 2–3, core
FIX-LOG) moved to scratch `core-copies/` for preservation, not deleted.

## What changed vs core (explanation layer only)

- Furniture/glosses/instructions/type names/answer notes/P7 quote
  translations/disclosures/caption credits in French; ABSTRACT French.
- Masthead pairing badge + footer pairing in French; `Page n sur 8`.
- `_D5_READER = "latin"` (Newsreader Latin, KR Hangul, no SC face);
  paths repointed to edition dir; masthead spacing 11.5 → 2.0.
- Q137–139 keys French; Q140 stem French, key Korean.
- check_core.py / check_gloss.py adapted to edition dir + `Note` prefix.

## What did not change

Korean articles/headlines/stems/keys (except Q137–139)/facts/captions/
credits/model text/section heads; 7 TO-FILL markers with surrounding
honest wording verbatim; images; page geometry; exercise
numbering/levels/types.

## Sync checks

- freeze baseline 8/8; freeze diff added CJK 38 (P7 10 + P8 28, Korean
  quoted in French notes / gloss headwords, adjudicated); p8 compare
  CLEAN, note-set 150 = 150, keydiff [137,138,139]; occlusion 0;
  boxtitle 0 DEFECT (1 DEFECT in inherited build, fixed); spill 0;
  check_core gloss 0, quotes 8/8, orphan 0; check_gloss 11 false
  positives adjudicated; pdftotext print = web byte-identical
  (51,402 B); raster diff print max 0.000083 / web max 0.000278
  (≤0.0005, q80); TO-FILL 7 in text.md and print PDF; Han 0.
- Edition four SHA: text 40,660 B `08030865…4423`; print 595,085 B
  `655537e6…cdfd`; web 1,197,779 B `a981eeb0…d3ec`; ABSTRACT 612 B
  `85bb75ae…f84d`. Full values in WEEKLY-KIT.md.
