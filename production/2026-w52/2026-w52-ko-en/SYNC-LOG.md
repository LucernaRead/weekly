# SYNC-LOG — 2026-w52-ko-en (fan-out from core-ko)

Date: 2026-12-14. Builder sync record; not FINAL, independent proofread follows.

## Core verification (before any work)

Core-ko round-3 FINAL (`proofread-round3-independent.md`, whole round zero
findings). Four SHA recomputed personally, all match dispatch/KIT:
text 39,888 B `cd5d8747…f1ef`; print 725,160 B `13fff154…958`;
web 1,494,217 B `ac66fdc6…8e6`; ABSTRACT 320 B `491789d0…dd1`.
No unlisted new core problem found; core untouched throughout
(freeze baseline re-hash confirms shipped core SVGs unchanged).

## What changed vs core (explanation layer only)

- Copied core to edition dir (no .git/__pycache__); core-only artifacts
  (ko-zh-cn text.md, core proofreads, core FIX-LOG) moved to
  scratch `core-copies/` for preservation, not deleted.
- Translation map: 265 entries / 499 literal replacements, count-verified
  on in-memory copies before writing (`map.json` + `apply_map.py` in
  scratch). Covers furniture, glosses, instructions, type names, answer
  notes, P7 quote translations, disclosures, ABSTRACT (rewritten English).
- Paths repointed to edition dir (OUT/BASE/ED now `__file__`-relative);
  `_D5_READER` set to `"latin"` (Newsreader Latin, KR Hangul, no SC face).
- Q137–139 keys English; Q140 stem English, key Korean (W51 precedent).
- 3 self-proofread fixes after build 1 (see proofread-round1.md), then
  full rebuild + re-render + gates re-run.

## What did not change

Korean articles/headlines/stems/keys (except Q137–139)/facts/captions/
credits/model text/section heads; 7 TO-FILL markers with surrounding
honest wording verbatim; images; page geometry; exercise numbering/levels.

## Sync checks

- freeze baseline 8/8; freeze diff added CJK 11 (P7 quoted Korean in
  English notes, adjudicated); p8 compare CLEAN keydiff [137,138,139];
  occlusion 0; boxtitle 0 DEFECT; spill 0; check_core gloss 0, quotes 8/8;
  pdftotext print = web (51,890 B); TO-FILL 7 in text.md/PDF/cards.
- Edition four SHA: text 40,404 B `c93907db…d58`; print 585,360 B
  `583e242d…b78`; web 1,175,184 B `7cc8a722…2bb`; ABSTRACT 389 B
  `2848959a…aef`. Full values in WEEKLY-KIT.md.
