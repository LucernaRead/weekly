# SYNC-LOG — 2027-w01 ru-nl (VOL.11)
Builder sync log. Not published: no insert, commit, push, or index.json change.
Core, other editions, other weeks and weekly-direct untouched.
- Core copied to edition directory; core itself unmodified (four SHA re-verified,
  matched dispatch/core KIT). Copied core artifacts moved to scratch core-copies/.
- Explanation layer translated to Dutch throughout; Russian articles, headlines,
  stems, options, match lefts/rights, keys, side-box bodies/titles, TO-FILL markers,
  model text and golden quotes frozen verbatim.
- Translation by scratch map, not hand-edited sources:
  scratch-fanout-ru-nl/make_map.py -> map.json -> apply_map.py (two-phase).
  Map: 274 entries, 459 replacements. Old strings/counts reused from the
  verified core->ru-en map; Dutch strings written natively for this edition.
- Trend file hidden_files/w01/trend-ru.md already existed; reused, not rewritten.
## Fixes during build
1. Occlusion LINEX P1 («Kerstmis.»): word-box line shortened; re-run 0 flags.
2. Boxtitle P1 overflow: IN HET NIEUWS -> NIEUWS, IN DIT NUMMER -> INHOUD; re-run clean.
3. Web flate q80 diff 0.000533 > 0.0005; re-flated q88: max 0.000274.
## Render lock
Atomic mkdir render.lock.d, owner.txt self-verified, memory >= 500 MB, trap
releases only own lock. Claimed 2026-12-28T15:54:58Z avail=1490MB, rc 0,
own lock released; re-flate claimed separately avail=2985MB, own lock released.
No other lock touched.
## Result
Final four files and SHA/bytes in WEEKLY-KIT.md. TO-FILL 6 carried verbatim.
Builder self-check only; independent proofread still required.
