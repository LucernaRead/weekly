# FIX-LOG — 2026-w52-pt-de

- **F1 (P2 gloss overflow):** first build reported
  `FLOW OVERFLOW [P2-feature] col 2 y=1265 need 277 bottom 1540` — the
  German P2 gloss was longer than the Portuguese. Shortened in-map
  (ceia/panetone/varejo/temporário/ano letivo glosses compressed; map.json
  and gen_map.py kept in sync). Rebuild: zero FLOW OVERFLOW / HEAD TOO
  WIDE, P2-feature ends y=1483/1540.
- **F2 (Q134 key):** `p8.py compare` reported `keydiff=[134]`. The answer
  note string «O Natal é na sexta, 25.» (Q146) is byte-identical to the
  Q134 registry key, so the literal map replaced both. Key restored to
  Portuguese in content8.py; registry keys then 150/150 identical to core
  (AST check) and p8 compare CLEAN with keydiff=[].
- **F3 (P5 facts box):** visual check of card P5 showed the third
  OS JOVENS EM NÚMEROS item in German. The Q68 note string «Em Portugal,
  as aulas voltam na segunda, 4 de janeiro.» is byte-identical to that
  core facts line, so the map replaced both. Facts line restored to
  Portuguese (content56.py line 37); the Q68 note stays German. A
  systematic audit of every map entry's core occurrences (line-context
  classification, scratch) found no other core-content hit.
- After F3: full rebuild, text re-export, re-render, all gates re-run
  (results in WEEKLY-KIT.md).

- **F4 (P1 gloss mistranslation, independent round 2 sole finding):**
  `feriado prolongado — der Feiertag am Wochenende` (literally a public
  holiday falling on the weekend, i.e. swallowed by it) corrected to
  `feriado prolongado — das lange Wochenende` in content12.py line 39
  (map.json/gen_map.py in scratch synced). Same-class sweep of all German
  glosses/bridges/notes for feriado/fim de semana and self-contradictions:
  no other hit (P7 bridge «Für die Pläne an den Feiertagen» and Q116 note
  «Langes Wochenende: drei Tage» already correct; all other glosses
  P1–P6 verified against the Portuguese). New gloss is shorter; P1 card
  re-viewed, gloss column fits with no overflow. Full rebuild +
  re-render (lock claimed 2026-12-14T15:27:52Z, 2,469 MB available,
  attempt 762 at 1.5-s poll; render/webpdf/flate q80 all rc 0, lock
  released 15:29:44Z) and all gates re-run — results in WEEKLY-KIT.md.
  Only svg/p1-capa.svg changed; p2–p8 SVG sha256 identical to before.
