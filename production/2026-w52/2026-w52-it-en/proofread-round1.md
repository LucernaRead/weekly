# Builder self-check round 1 — 2026-w52-it-en (not FINAL)

Builder self-proofread, 2026-12-14. This is the builder's own check,
not an independent proofread and not a FINAL verdict.

## Scope checked
- Core FINAL verdict and four SHA recomputed and matched to dispatch
  before any work.
- All 8 cards visually inspected page by page (P1–P8): no overflow,
  overlap, footer intrusion, caption/image mismatch. Captions and
  credits in English under every image (1950s San Siro postcard
  labelled as such, panettone, Mina 1960, Stadio Olimpico, CC0
  singer, Manzoni/Hayez, Vermeer letter).
- All 150 answer keys + English notes read against stems (registry
  dump): numbering 1–150 continuous, page separators correct,
  chart arithmetic 39−34=5, 34+34=68, model text 95 words (80–100).
- English explanation layer read in full on the cards: glosses,
  bridges, instructions, match definitions, P7 mistake explanations
  and sentence-of-the-week notes, editors'-example disclosure.
  Italian remains only as core text, quoted terms, gloss word lists
  and verb-form notes (W51 it-en pattern).
- Dates/weekdays verified with `date -d` Europe/Rome: 21 Mon …
  27 Sun Dec 2026; 28 Mon, 31 Thu Dec; 1 Fri, 2 Sat, 6 Wed, 7 Thu
  Jan 2027 — all as printed.
- TO-FILL literal markers: exactly 11 in text.md and 11 across the
  8 SVGs; no result pre-written anywhere.

## Mechanical gates (builder run)
- run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE.
- checks.py PASS; freeze baseline 8/8 byte-identical; freeze diff
  adjudicated (added CJK only U+3000 ×44; no article text removed);
  p8 extract 150/150, compare CLEAN keydiff=[]; occlusion 0 flags
  (selftest fired); boxtitle 24 titles/201 lines 0/0; spill 0 SPILL
  (77 OBSERVE adjudicated); pdftotext print vs web byte-identical
  plain 48,553 B and -layout 105,784 B; JPEG q80 text-identical,
  worst render diff print 0.000045 / web 0.000312; P8 min font
  9.75 pt, last answer baseline 1902.3 pt.

## Observations (not defects, for the independent proofreader)
- Match-set instruction «Match words to definitions» ends at the
  column edge on P4/P8 (same geometry as W51 it-en); occlusion
  audit 0 flags, no text overlapped.
- P1 contents line «Pag. 3 Natale al cinema e presepi A2→B1» is
  tight against its level badge, byte-identical geometry to core.

## Verdict
No builder-found defects. Ready for independent full proofread.
Not FINAL; nothing published.
