# SYNC-LOG — W53 ja-it (VOL.10)

- 2026-12-21 builder: read SOP + fan-out brief + core-ja KIT +
  ja-fr KIT (donor) + fr-it/es-it KITs + W52 ja-it KIT; recomputed
  core four SHA (match core KIT). Copied ja-fr edition sources
  (Latin explanation layer, SC face already disabled in svglib
  reader routing, Japanese core frozen) to
  `production/2026-w53/2026-w53-ja-it/`; rewrote explanation
  layer FR→IT natively via scratch map_pairs.json/map.json
  (227 pairs, 471 replacements, two-phase count verification,
  zero-count abort). Italian furniture per tables.py
  `furniture it --target ja` + W52 ja-it precedent; type names
  per W52 ja-it.
- fix1 (after first render + 8-card inspection): P1/P6 gloss
  headword splits across lines (区/間, 決/済) shortened;
  whole issue re-rendered. fix2: P1 gloss shortened again
  (articles dropped) until 区間 stayed on one line;
  whole issue re-rendered, P1/P6 crops re-inspected.
- Rendered cards + print/web PDFs under the atomic render lock
  (mkdir claim, owner.txt verified self, own lock released only;
  final render MemAvailable 1,117 MB, 1,578 MB before webpdf);
  print jpeg-passthrough + font-dedup (726,425 B), web flate
  q80 (1,387,541 B), pdftotext print=web 51,358 B byte-identical.
- Self-proofread round 1 complete, zero remaining issues
  (proofread-round1.md); final four SHA in WEEKLY-KIT.md.
  Core four SHA re-verified unchanged at end.
  No insert/commit/push performed.
