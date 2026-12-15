# SYNC-LOG — 2026-w52-de-nl

- 2026-12-14: Fan-out from FINAL core-de (round 4) per
  brief-fanout-builder.md. Previous builder translated the explanation
  layer to Dutch (scratch map.json + apply_map.py, two-phase
  count-verified, plus fix_takeover.py) and passed the mechanical gates
  in scratch, then was killed by a restart drain before rendering.
- 2026-12-14/15 takeover: verified existing progress (sources + ABSTRACT
  in edition dir, build copy + gate logs in scratch, core four SHA
  match), full core→edition diff review of the Dutch layer, three
  count-verified Dutch fixes in content7.py (herstart phrase gloss,
  opvraagt, taalleerders), rebuilt in scratch copy, all gates re-run
  green (see WEEKLY-KIT.md).
- Render + webpdf under render.lock.d (atomic claim, tight poll,
  owner `w52-fanout-de-nl-takeover2-66329`, available 790 MB at claim,
  741 MB before webpdf; own lock released, foreign locks untouched).
  Print/web flate_to_jpeg q80, render diff ≤0.0005, pdftotext
  print = web byte-identical.
- Final svg/cards/print+web PDFs/text.md/reg.json copied into the
  edition dir; ABSTRACT.txt Dutch one line, no ASCII double quotes.
- Builder self-proofread round 1 done (proofread-round1.md, not FINAL).
- No insert, no commit, no push, index.json untouched,
  weekly-direct untouched. Awaiting independent proofread.
