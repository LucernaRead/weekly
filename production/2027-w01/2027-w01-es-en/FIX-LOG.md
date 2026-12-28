# FIX-LOG — 2027-w01 es-en (VOL.11) builder layout fix

One fix during the build, before render (scratch fix1.py,
count-asserted replaces in content34.py):

- P4 D-section bridge: the core Chinese bridge wraps to two lines;
  the first English bridge ("Rewrite in the present perfect.") took
  one line, saving ~30px. The P4 exercise flow then ended in column 3
  (y=2567) instead of entering column 4, and the PARA SEGUIR box —
  placed at e.y+24 in column 4 by the core layout code — would have
  landed on the footer. Replaced with the full two-line bridge
  "Rewrite each sentence in the present perfect (pretérito
  perfecto)."; P4-ex flow returned to the core values exactly
  (col 3, y=1865). Rebuilt (TOTAL 150, zero warnings), text
  re-exported, all gates re-run, then rendered under the lock.
  Card p4 viewed after render: PARA SEGUIR under Q64, no overlap.

No other source changes after the map application. Core untouched.
