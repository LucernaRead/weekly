# Proofread round 1 — builder self-check (not FINAL)

2026-w53-fr-ko, VOL.10. Builder self-check only; a fresh independent
round is still required before FINAL (SOP §8.4).

## What was checked

- Full visible text read page by page (8 cards viewed in full, plus
  qc/ crops of P8 all printed notes, P5 gloss, P7 phrases).
- Korean explanation layer: 해요체 throughout, native phrasing,
  furniture from W52 fr-ko / W53 de-ko precedent; gloss headwords
  36/36 present in the French body; Hanja 0; digit-space-digit
  thousands-separator class 0 (1,605명 with comma).
- All 150 answer keys re-derived against stems via registry compare
  with core (n/page/level/type identical, key diff only #150 writing
  label, note diffs 142); P8 printed-note set equal to core
  (p8.py CLEAN, 121=121).
- Dates/weekdays verified with TZ='Europe/Paris' date -d (28 Dec Mon
  … 3 Jan Sun, 4/6 Jan, 9/10/15/28 Jan, 1 Feb, 18 Apr, 2 May).
- TO-FILL 14 literal markers verbatim, same order/dates as core;
  nothing pre-written; no answer depends on them.
- Gates: run.py TOTAL 150 zero warnings; freeze baseline 8/8 +
  diff (added CJK 2,844, Hangul + U+3000); occlusion 0 flags;
  boxtitle 0 DEFECT; spill 0; seam scan 523 junctions, min ink gap
  0.54 pt; pdftotext print=web byte-identical; KR fonts only
  (emb/sub/uni yes); .text.md internal-semantics grep 0.

## Fixes during build (expl.py only, count-asserted replaces)

- P7 gp3 orphan line (말해요. alone at column top) shortened to
  문법 | 단순미래 — sera (1월 2일 토요일).
- P4 bridge_micro4 mid-word wrap shortened (완성하세요 → 채우세요).
- box_senat, etvous_note, zoom_note shortened for wrap.
- P8 note 104 written 반과거: était from the start (était is
  imparfait); note 113 현재형 propose, 상영해요.

## Retained as-is, with reasons

- head_zoom «ZOOM　LA FÈVE» French head retained (W52 fr-ko precedent;
  the Korean note below it carries the explanation).
- French captions, section heads and matching definitions remain
  French (core layer, SOP §6), as W52 fr-ko.
- Korean per-character line breaks inside words occur in gloss boxes
  (system wrap for CJK, same as W52); no orphan punctuation found.

## Conclusion

Builder self-check complete; no open defect known to the builder.
Not FINAL — awaiting independent proofread. Nothing published.
