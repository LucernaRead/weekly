# Self-proofread round 1 (builder) — 2026-w52-pt-en, 2026-12-14

**Conclusion: CLEAN after fixes. This is not a FINAL certification** —
an independent full proofreading round must follow (SOP §8.4).

## Scope checked

- Core FINAL verdict + four SHA recomputed and matched dispatch/core KIT;
  core SVG sha256s match core KIT §4.
- Full visible text read via the 1,377-line text export; all 8 cards
  viewed (P5 re-viewed after fix 2); English explanation layer checked
  against the Portuguese core for meaning, numbers and dates
  (weekdays verified with `date -d` America/Sao_Paulo: 21 Mon, 25 Fri,
  26 Sat, 31 Thu, 1 Jan Fri, 4 Jan Mon — all as printed).
- All 150 answer notes checked against stems/keys; registry keys
  150/150 byte-identical to core; p8 extract 150/150, compare CLEAN
  keydiff=[]; gloss headwords 25/25 present in the text; model text
  86 words (80–100 asked); TO-FILL exactly 2, verbatim from core.
- Gates: run TOTAL 150 zero warnings; freeze baseline 8/8, diff eyeballed
  (added CJK 1×U+3000 masthead only); occlusion 0 flags; boxtitle
  0 DEFECT; spill 0 SPILL/62 OBSERVE (= core); pdftotext print vs web
  byte-identical plain + layout; P8 min font 10.125 pt, last answers
  baseline 1913.5 pt, 30.8 pt clear of the footer line.
- Leakage scan: no TODO/FIXME/stale week or volume labels in reader text
  (VOL.8/VOL.10 mentions are the P7 disclosure and next-week preview,
  as in core); no Portuguese explanation residue in sources except
  `gates_core.py` (inherited core checker, not reader-facing).

## Findings and fixes (all fixed, sources restored from core + map re-applied)

1. Q134 key `O Natal é na sexta, 25.` was translated to English because it
   is string-identical to Q146's answer note (caught by p8 keydiff=[134]).
   Map entry context-scoped to the note; key restored, keydiff=[].
2. P5 fact-box line `Em Portugal, as aulas voltam na segunda, 4 de
   janeiro.` was translated because it is string-identical to Q68's note
   (caught viewing the P5 card). Context-scoped; fact box is Portuguese
   again, answer note stays English. Full same-string audit run: these
   were the only two non-note collisions.
3. English polish: `Is your Christmas a beach one or a coat one?`;
   verb-form notes restored to `eu vou + ver/viajar: …` formula form.

After fixes: rebuilt, all gates re-run green, re-rendered, cards re-checked.

## Retained as in core/reference (not defects)

- Section/box heads, band subtitles, bylines, error clinic, quotes and
  next-week preview stay Portuguese (core layer, as in W51 pt-en).
- English notes use English decimal points (44.6%) while keys/stems keep
  Portuguese decimal commas (44,6) — deliberate, keys unchanged.
- TO-FILL ×2 are registered pending items (results after press time),
  not defects of this round.
