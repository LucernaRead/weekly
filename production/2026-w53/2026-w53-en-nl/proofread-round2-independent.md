FINAL

# Proofread round 2 (independent) — 2026-w53-en-nl, VOL.10

Date: 2026-12-21. Independent proofreader, sceptical full round on the
rendered artefacts. No source edited, no git, no publish. Zero problems
found in this round.

## Four SHA (recomputed at start and at end, identical both times)

- text 2026-w53-en-nl.text.md — 63,417 B —
  c5d54baba5436805abce4c3afc739db8064e9251c603a7d5b4d7ec5fc7dc12ee
- print The-Lucerna-VOL10-en-nl.pdf — 810,072 B —
  98921692f7941f16bf4e2fd75373a7bc561c3730f968a7595e321ae947ebe422
- web The-Lucerna-VOL10-en-nl.web.pdf — 360,114 B —
  727f0cf928c5a1fa1442091be39cf943baa85d229c5559174e6f151ac1aae8ab
- ABSTRACT.txt — 497 B —
  1602c2f84a5dfd10d11fa13990792f1068e92be280d9eddd58b58778f3f394b3

All four match the dispatch/KIT values at both checks.

## Mechanical gates (self-run, scratch-proof-en-nl-ind/)

- freeze.py diff core vs edition: added Latin 339 strings, all Dutch
  explanation layer (furniture, glosses, instructions, captions, notes);
  removed strings all English originals of the same layer (longest removed
  string is the P1 Sky Tower caption; no article text, stem, headline or
  key removed); added CJK 16, all U+3000.
- p8.py compare vs core: CLEAN, noted set 73/150 = core 73, missing=[],
  extra_count=0, uncertain=[], keydiff=[] (printed keys identical).
- occlusion_audit.py: selftest OK (all 6 planted classes fired), 0 flags.
- boxtitle_check.py: 29 titles, 239 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- spill_sweep.py: 45 boxes, 203 candidates, 0 SPILL, 203 OBSERVE.
- style_check.py: rc=0, 8 pages, P8 min font 11.25pt, paper #fbfaf6,
  VOL.4/VOL.5 count 0, CJK in visible text 0, badges 121 (A2 42 / B1 57 /
  B2 22), badge mismatches none.
- pdf_edge_scan.py: rc=0, 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web: byte-identical, 51,565 B each.
- pdfinfo: both 8 pages, 1462.5 x 2025 pts.
- pdffonts print and web: all 30 fonts each embedded/subset/unicode.

## Content (full, not sampled)

- text.md read line by line P1–P8 plus the 150-answer registry appendix.
  English core text unchanged from the FINAL core; Dutch explanation layer
  fully Dutch (glosses, instructions, captions, answer notes, Readers'
  Corner promise + editor's-example disclosure, CHECK YOURSELF, EN JIJ? /
  YOUR TURN); no residual English explanation. Every glossed term occurs
  in the body (countdown, fireworks, vantage point, resolution, challenge,
  bank holiday, Hogmanay, the bells, first footing, ceilidh, fixture,
  transfer window, quarter-final, comeback, tie, vineyard, honour,
  citation, medal, service, will, past simple vs present perfect, passive,
  second conditional).
- All 150 answers checked against stems, articles and chart; numbering
  1–150 continuous, levels A2 60 / B1 68 / B2 22; keys identical to core
  (p8 keydiff=[]). Q139 key "In Britain, days grow longer after Dec 21."
  verified against core content8.py line 88 and the core P8 SVG (the stale
  core scratch registry wording is not printed). Arithmetic rechecked:
  31 days, 60 hours, £5m total / £1m winner, 1,157 honours with nearly
  nine in ten BEM/MBE/OBE, 107th swim (since 1920), 18 United Cup
  countries, 628 nautical miles, searches bars labelled practice data in
  Dutch. Model text 94 words. No answer depends on a TO-FILL result.
- Dates/weekdays verified with date -d (Europe/London): Dec 21 Mon,
  Dec 25 Fri, Dec 26 Sat, Dec 28 Mon, Dec 29 Tue, Dec 30 Wed, Dec 31 Thu,
  Jan 1 Fri, Jan 2 Sat, Jan 3 Sun, Jan 4 Mon, Jan 5 Tue — all as printed.
  Dutch forms correct (oudejaarsavond, Nieuwjaarsdag, 21.00/13.00/5.46 uur,
  1.157, do./vr./zo.).
- TO-FILL: marker sequence identical to core, same order — T1/T2, T7, T2,
  T1, T6/T7, T3/T4, T5, T8 — equivalent wording, no result pre-written;
  press-time line (Monday, December 21, 2026) kept; reader-letter
  disclosure in Dutch, example letter with no name/city, promise rolled
  to VOL.11.
- Golden sentences: all 8 verbatim, each occurring exactly twice in the
  text export (article + P7 list), attributions in Dutch.
- ABSTRACT.txt: Dutch, single line, no ASCII double quote, names the real
  topics, VOL.10, A2–B2, 150 exercises.
- No internal structure semantics in reader-facing PDF text (no SOP /
  proofread / lint / registry wording; export-only artefacts such as
  "middle"/"P1-headline" are not in the PDF and match the core export).
- Special checks: P1 week line "WEEK VAN 28 DEC. 2026 TOT EN MET 3 JAN.
  2027" sits clear of the middle top strip on the card, no overlap
  (occlusion 0 flags confirms). The three Dutch wording improvements are
  in place — "een belofte aan jezelf" (P2 and P7), "rounds =
  wedstrijdrondes", "page = een kant van het papier" — and the old
  wordings are absent.

## Visual inspection (all 8 cards)

P1 masthead/kicker/badge fit, week line clear, Sky Tower above trees as
captioned; P2 English Bay old postcard (its own "Vancouver, B.C."
lettering visible), phrase panels and lexicon fit; P3 Edinburgh Castle
above the Grassmarket; P4 Alexandra Palace; P5 Sydney summer sky with the
bridge at the edge, caption matches what is visible; P6 chart and honours
text fit inside the column; P7 Samuel Johnson portrait, Uitleg boxes,
Readers' Corner Dutch text fit; P8 answers end well above the footer
rule. No overflow, overlap, footer intrusion or caption/credit mismatch
on any card. Image credits printed verbatim (August Dominus CC0, Unknown
author public domain, George Washington Wilson public domain,
Robert-brook CC0, Dinkum CC0, Sir Joshua Reynolds public domain, all via
Wikimedia Commons).

## Problems

None. Zero problems in this full independent round — FINAL.
