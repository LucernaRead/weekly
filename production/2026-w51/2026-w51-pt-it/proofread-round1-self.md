# Self-proofread round 1 — 2026-w51-pt-it (builder, 2026-12-08)

Edition: Portuguese target × Italian reader, VOL.8, issue week
2026-12-14 – 2026-12-20. Fan-out of core-pt (round-3 FINAL, 0 issues).
**This is a builder self-check, NOT a final certification** — an
independent proofreading round follows (per brief).

## Method

- Full read of `2026-w51-pt-it.text.md` (1,333 lines): P1, P7 and the
  Answers appendix read line by line; P2–P6 spot-checked line by line
  (all glosses, bridges, captions, prompts, exercise instructions) and
  every one of the 206 map new-strings reviewed in
  `scratch/map-new-strings.txt` before the build.
- All 8 rendered cards viewed after the final render (overflow, overlap,
  truncation, orphans, wrong image, footer intrusion).
- All gates re-run after the post-fix rebuild (see WEEKLY-KIT.md).

## Findings

### Fix 1 (found by the occlusion gate, fixed, see FIX-LOG.md)

- P8 match-set instruction `Abbina la parola alla definizione` overran
  into column 3 by 34.8 px and overlapped the model-text lines.
- Fixed in-map: shortened to `Abbina parola e definizione`; sources
  restored from core-pt, map regenerated (206 entries), re-applied,
  rebuilt from scratch. Occlusion audit after the rebuild: **0 flags**.

### No other defects

- Italian translations: grammar, dates (mer./gio./ven./sab./dom./lun./
  mar.), numbers, PT headwords kept, notes concise. No defect found in
  the 206 map strings themselves.
- Deliberate keeps (precedent: en-it KIT, pt-de + pt-fr): P7 quotes
  glosses and `(Página N)` in Portuguese; the P4 press-time note
  (`Nota: esta edição fechou em 7 de dezembro…`) in Portuguese; the
  Q150 writing stem in Portuguese; the P3 Multishow `[TO-FILL: …]`
  placeholder in Portuguese (inherited from core).
- P1 quiz ends tight (flow 2559/2560) but the last printed baseline is
  2517.9 px and no ink crosses the footer line — verified on the P1 card.
- P8 lowest printed baseline 2547.5 px (answer 79, col 1), footer hline
  2596 — 48.5 px clean gap (flow cursor 2299 is only the last column's
  end, not the page's lowest line). Verified on the P8 card and by SVG
  measurement.
- Spill-sweep OBSERVE items (68, all below-threshold near-box texts):
  checked visually on the cards — none is a spill.
- D2: `_D5_READER = "latin"`; the D2 fix block is present in
  `svglib.py` (line 304, ported from core-ko via zh-tw-pt, same block
  as pt-de). This edition has no CJK text (Latin reader, PT target);
  the only CJK-adjacent characters are the U+3000 furniture separators,
  which render correctly on all 8 cards (masthead/foot lines verified
  visually).

## Inherited from core (not changed, for the independent reader)

- P7 A2 column repeats the «em»-with-date point twice (deliberate
  recapitulation, noted in core round 3).
- P3 «PALAVRAS DA MÚSICA» and «Nota» boxes use «·» as list separator
  (established glossary-box style, noted in core round 2).
- The Multishow TO-FILL (§10 of WEEKLY-KIT.md).
- Q56–59 comparatives compare goals to points (number-only practice,
  as core).
- Q145–149 stems begin with «–» (core stem format for the G section).
- Readers' corner disclosure mentions VOL.7 (core sentence: no real
  letters arrived in time; promise carries to VOL.9).

## Conclusion

**CLEAN.** One defect found (Fix 1) and fixed with a rebuild and a
full gate re-run. **Not FINAL** — independent proofreading follows.
