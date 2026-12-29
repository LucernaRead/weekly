FINAL

# Independent proofread round 2 — 2027-w01 es-nl (VOL.11)

Zero findings in a full round. TO-FILL: 11 spots (P1x1, P3x1, P4x6,
P6x3), verbatim from the core and consistent with the KIT list; per
the coordinator ruling they do not block FINAL.

## Scope
- Read SOP.md and brief-proofreader.md in full; WEEKLY-KIT.md,
  proofread-round1.md, SYNC-LOG.md, trend-es.md, w53-promises.md
  (es entry: cabalgata 5 Jan, Reyes/El Niño 6 Jan, rebajas 7 Jan
  covered head-on; reader letter = editorial example + disclosure,
  promise carried to VOL.12 — all as printed on P7).
- Read all visible text (2027-w01-es-nl.text.md, 1,976 lines) page
  by page: Spanish core unchanged in sense/spelling/accents;
  Dutch explanation layer (glosses, furniture, instructions,
  ¿Y TÚ? prompts, P7 bridges/error notes, golden-sentence glosses,
  150 answer notes, ABSTRACT) grammatical, no residual other-
  language explanation, no Han characters; gloss headwords all
  occur in the Spanish body.
- All 150 answers re-checked against prompts/text/charts:
  numbering 1–150 continuous, pages 10/18/18/18/18/18/12/38,
  levels/badges consistent; translation keys 137/138 Dutch,
  139/140 Spanish keys matching Dutch stems; arithmetic verified
  (200.000−40.000=160.000, 20% = 32.000, net 168.000; second
  75.000 → net 68.000; coat example true previous price 64,
  «antes 100» false; chart bars match values); golden sentences
  8/8 verbatim from this issue with Dutch glosses and correct
  page references; contents box page/level entries correct.
- Dates/weekdays re-verified with `date -d` (Europe/Madrid):
  2027-01-03 Sun … 01-10 Sun, 01-11 Mon, 01-14 Thu — all match.
  Facts cross-checked against trend-es.md sources (Madrid/Alcoy
  parades 1866/1885/1924, El Niño 20 €/200.000/37.922/three
  reintegros/40.000 exempt/20%, rebajas art. 25 since 2012,
  Copa octavos 5–7 Jan, LaLiga J19 8–11 Jan, vuelta al cole
  7/8/11 Jan); no invented results, quotes or polls.
- Viewed all 8 cards: no overflow, overlap, footer invasion or
  caption/image mismatch (Velázquez 1619 PD, Alcoy Zarateman CC0,
  editorial microphone drawing, book of hours PD, swan pen PD).

## Mechanical gates (re-run by proofreader)
- freeze.py diff vs core-es: added CJK 7, all U+3000; added Latin
  strings 444 (Dutch layer + re-wrapped Spanish). rc=0.
- p8.py compare vs core: CLEAN, 150/150, missing=[], extra=0,
  keydiff=[137, 138]. rc=0.
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0. rc=0.
- boxtitle_check: 47 titles, 297 body lines, 0 DEFECT/marginal.
- pdftotext print vs web byte-identical, 52,987 B; both PDFs
  8 pages.

## SHA-256 (recomputed, all match dispatch/KIT)
- text 4b84ec98911b3c9d489573d5208baa665895c0ef630ddd0d564584a5863d935c
- print 617ac5479d7b90465167db2040cb31038690a4d4edb442c2e097328608283c9a
- web d8acca09518086fa2bd22c8b60ee58b168711c41b5182dddae659bda532d9bfb
- ABSTRACT 9f707155d57f3525d6f3e238fa4e7f122234494ea4a5b71bb52acf0ba15a0e84
- core-es text be1c71f8238f647d14d6280e35878346d98a4b89a6fa9029b3920a7cbfe05976 (matches)

No files modified except this report; gate outputs in
hidden_files/w01/scratch-proof-es-nl/.
