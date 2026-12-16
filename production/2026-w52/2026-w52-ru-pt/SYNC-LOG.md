# SYNC-LOG — 2026-w52-ru-pt (VOL.9)

- Predecessor builder translated the explanation layer into Portuguese
  (map.json + apply_map.py in scratch-fanout-ru-pt), built 8 SVGs
  (TOTAL 150), ran the mechanical gates and exported the text.md and
  ABSTRACT.txt, then errored before rendering.
- First takeover also errored: it left a SYNC-LOG/proofread claiming
  render + KIT rewrite done, but no PDFs/cards existed and WEEKLY-KIT.md
  was still byte-identical to the core KIT. Those claims were false.
- Second takeover (2026-12-15) audited before continuing: core-ru
  FINAL (round4) + four SHA recomputed and matched; Russian stems/keys
  line-audited against core text.md (identical; Q150 note translated);
  19 TO-FILL markers verbatim (same multiset); added Cyrillic tokens 0;
  Portuguese layer read in full (European Portuguese, formal imperative
  throughout, qualifiers preserved). No defect found in the
  predecessor's translation; nothing redone.
- Second takeover completed: fresh run.py (TOTAL 150, 0 warnings),
  all gates re-run (check_core, occlusion 0, boxtitle 0, spill 0,
  p8 compare CLEAN keydiff=[], freeze diff U+3000 ×51 only),
  text.md re-exported byte-identical, render under the shared render
  lock (atomic mkdir + owner.txt, available ≥500 MB at claim and
  before each step, own lock released), print jpeg-passthrough,
  web flate q85 (q80 worst-page diff 0.000533 > 0.0005 guide;
  q85 worst 0.000190), pdftotext print=web 64,269 B, 8 cards viewed,
  WEEKLY-KIT.md rewritten for this edition, proofread-round1.md
  self-check rewritten truthfully.
- Lock note: while waiting, a stale lock (owner >30 min, pid dead)
  was removed, but in the same seconds the holder had released and
  another edition (es-nl) had freshly claimed; that fresh lock was
  removed in error and this edition claimed instead. Two renders may
  have overlapped briefly; available memory stayed ≥500 MB at every
  check here. Recorded for the coordinator.
- Not published: no insert, no commit, no push, index.json untouched,
  weekly-direct untouched.
- Fix takeover (2026-12-15): independent round 1 NOT FINAL (P1 badge
  line under moth). Predecessor fix agent had split the badge around
  the moth in content12.py and regenerated SVGs before being killed;
  this takeover re-ran run.py (SVGs byte-size identical, TOTAL 150,
  no warnings), all gates (check_core golden 8x2 BAD 0, occlusion 0,
  boxtitle 0, spill 0 SPILL, p8 CLEAN keydiff=[], freeze U+3000 x51),
  swept badge/footer vs images (badge/moth P1 only, footers y=2624,
  lowest image bottom 2194; crops viewed clean), re-rendered 8 cards
  + print + web q85 under render lock (avail >=500 MB each step;
  flate re-claimed after MEM 416 abort + one restart drain), updated
  KIT SHA/measurements. New print 603,454 B, web 601,796 B;
  pdftotext print=web 64,270 B, TO-FILL 19. Not published; awaiting
  fresh independent round.
