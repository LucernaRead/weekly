# SYNC-LOG — 2026-w52-ru-fr

- 2026-12-14 (predecessor): copied core-ru to edition dir; applied
  scratch map.json (gen_map.py) translating only the explanation layer
  to French; built 8 SVGs (TOTAL 150), rendered print/web PDFs
  (web flate q85), exported text.md, wrote ABSTRACT.txt. Killed by
  restart drain after rebuilding sources/SVG (16:06–16:07 UTC) and
  re-exporting text.md (16:11), before re-render and before
  WEEKLY-KIT.md / proofread-round1.md / SYNC-LOG.md.
- 2026-12-14 (takeover): core four SHA recomputed, match dispatch.
  Predecessor output audited, not trusted blindly: full text.md read
  vs core, Russian core layer line-audit, TO-FILL 19 = core 19,
  150 answers re-derived, weekdays date -d verified, 8 cards viewed.
  Rebuilt from sources: 8 SVGs byte-identical to predecessor's.
  Gates re-run green (see WEEKLY-KIT.md). Takeover re-render was
  queued under the shared render lock for ~75 min without claiming
  it; predecessor PDFs were kept at that point. That retention was
  wrong: proofread-round2 showed the PDFs/cards carried the old
  long byline on p1/2/3/5/6, unlike the current source/SVG.
- Deliverables + SHA in WEEKLY-KIT.md. Self-check proofread-round1.md
  (not FINAL). No insert/commit/push; weekly-direct and index.json
  untouched.
- 2026-12-14 (fix takeover): proofread-round2 blocking defect
  fixed by clean re-render from current source (short byline
  «Rédaction de Lucerna　Niveau : …» adjudicated). Render lock
  claimed atomically 22:31:28Z after tight polling, owner.txt
  written, only own lock released 22:39:00Z; MemAvailable
  1,476,960 kB at claim, ≥867,452 kB before each heavy step.
  run.py TOTAL 150 rc=0 → render.py 8 cards + print raw
  2,510,594 B → webpdf web raw 1,300,284 B → flate q80 print
  779,075 B, flate q85 web 599,439 B. Content unchanged.
  Gates and new SHA in WEEKLY-KIT.md / FIX-log.md. NOT FINAL:
  fresh full independent proofread round still required.
  No insert/commit/push; weekly-direct untouched.
