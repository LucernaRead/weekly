# SYNC-LOG — 2026-w53-nl-pt

- 2026-12-22: Fan-out built from FINAL core-nl (independent round 6)
  per brief-fanout-builder.md. Core four SHA verified at start.
  287-rule literal map (scratch trans1.py/trans2.py + map.json +
  apply_map.py, two-phase count-verified, 499 replacements) translated
  the explanation layer to European Portuguese (W52 nl-pt furniture/
  labels VOL.9→10, W53 de-pt frame, nl-en scope); Dutch core layer,
  keys and 8 TO-FILL markers frozen; sanctioned keydiff
  [137, 138, 150]. D2 trailing-space fix ported; _D5_READER=latin.
- Fixes during build (count-asserted Python replace scripts only):
  P3/P5 gloss boxes shortened after FLOW OVERFLOW (cabaret de fim de
  ano; uma resolução pequena); P2 box title Para memorizar → Lembrar
  (W52) after occlusion TEXTX/boxtitle DEFECT; golden-sentence double
  punctuation, P8 model-note double space and IkPas quotes fixed in
  self-proofread; P1 top strip TODAS AS SEMANAS → CADA SEMANA after
  card view showed overlap with the week line. Each fix re-ran run.py
  + export + gates; final gates green (see WEEKLY-KIT.md).
- Render under render.lock.d three times (atomic mkdir, owner.txt
  verified own marker, memory ≥500 MB, own lock released each time;
  foreign locks never touched). flate_to_jpeg q80 on print and web;
  pdftotext byte-identical.
- ABSTRACT.txt Portuguese one line, no ASCII double quotes.
  Stale core PDFs/text/KIT/proofreads moved to scratch stale-core/
  (not deleted).
- Builder self-proofread round 1 done (proofread-round1.md, not FINAL).
- No insert, no commit, no push, index.json untouched.
  Awaiting independent proofread.
