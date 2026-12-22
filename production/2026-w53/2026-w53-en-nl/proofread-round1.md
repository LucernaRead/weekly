# Proofread round 1 (builder self-proofread) — 2026-w53-en-nl, VOL.10

Date: 2026-12-21. Builder self-proofread; NOT a FINAL certification —
independent proofreading is assigned separately by the coordinator.

## Scope read

- Full text export `2026-w53-en-nl.text.md` P1–P8 plus the 150-answer
  registry appendix, read in full.
- Dutch explanation layer read in full against the English it explains:
  masthead strip/week line/kicker/badge, furniture, Uitleg glosses
  (countdown, fireworks, vantage point, resolution, challenge, bank
  holiday, Hogmanay, the bells, first footing, ceilidh, fixture, transfer
  window, quarter-final, comeback, tie, vineyard, honour, citation, medal,
  service, will, past simple vs present perfect, passive, second
  conditional), instructions, captions, answer notes, Readers' Corner
  promise + editor's-example disclosure, golden-sentence attributions,
  EN JIJ? / YOUR TURN prompts, CHECK YOURSELF. Every glossed term occurs
  in the body text (unchanged from core; spot counts in scratch checks).
- All 150 answers checked against stems, articles and chart; keys identical
  to core (p8.py compare keydiff=[], registry page/level/key identical to
  core source; the core scratch registry.json is stale at Q139 — edition key
  "In Britain, days grow longer after Dec 21." matches core content8.py and
  the core P8 SVG verbatim). Arithmetic rechecked: 31 days, 60 hours,
  £5m total / £1m winner, 1,157 honours with nearly nine in ten BEM/MBE/OBE,
  107th swim, 18 United Cup countries, 628 nautical miles, searches bars
  labelled practice data. No answer depends on a TO-FILL result.
- Dates/weekdays re-verified with `date -d` Europe/London: Dec 21 Mon,
  Dec 25 Fri, Dec 26 Sat, Dec 28 Mon, Dec 29 Tue, Dec 30 Wed, Dec 31 Thu,
  Jan 1 Fri, Jan 2 Sat, Jan 3 Sun, Jan 4 Mon, Jan 5 Tue — all as printed.
  Dutch date/time forms checked (oudejaarsavond = Dec 31, Nieuwjaarsdag =
  Jan 1, 21.00 uur = 9 p.m., 13.00 uur = 1 p.m., 5.46 uur = 5:46 a.m.,
  1.157 = 1,157 in the chart note).
- TO-FILL: 8 boxes, markers T1/T2 + T7 (P1), T2 (P3), T1 + T6/T7 + T3/T4
  (P4), T5 (P5), T8 (P6), verbatim from core, same order, no result
  pre-written. Reader-letter disclosure kept in Dutch; example letter
  unchanged, no name/city. No internal structure semantics in
  reader-facing text.
- Golden sentences: all 8 occur exactly twice in the text export.

## Issues found and fixed

1. Occlusion audit TEXTX on P1 (first build): the Dutch week line
   "WEEK VAN 28 DECEMBER 2026 TOT EN MET 3 JANUARI 2027" overlapped the
   middle top strip by 32.6px. Shortened to "WEEK VAN 28 DEC. 2026 TOT EN
   MET 3 JAN. 2027" (map.json/make_map.py updated), rebuilt, re-audited
   to 0 flags.
2. Dutch wording (self-read): resolution gloss "een voornemen dat je aan
   jezelf belooft" → "een belofte aan jezelf" (P2; P7 likewise);
   "rounds = rondes wedstrijden" → "rounds = wedstrijdrondes";
   "page = één kant van papier" → "page = een kant van het papier".
   Rebuilt, re-rendered, all gates re-run, P2/P7 cards re-viewed.

## Visual inspection (all 8 cards)

P1 masthead kicker/badge fit, top line no overlap after fix, Sky Tower
caption matches image (tower above trees); P2 English Bay postcard caption,
phrase panels and lexicon fit, EN JIJ? box fits; P3 Edinburgh Castle above
Grassmarket caption; P4 Alexandra Palace caption; P5 Sydney summer-sky
caption matches what is visible (bridge at edge); P6 chart and honours text
fit, flow ends inside column; P7 Johnson caption, Uitleg boxes, Readers'
Corner Dutch text fit; P8 answers end above the footer rule (last baseline
1919.09 pt of 2025, minimum answer font 11.25 pt). No overflow, overlap or
footer intrusion on any card.

## Mechanical gates (final build)

run.py TOTAL 150 / MODEL 94, zero warnings; freeze baseline 8/8
byte-identical; freeze diff added Latin 339 strings (all Dutch explanation
layer), added CJK 16 all U+3000, removed strings verified explanation-layer
only; p8 extract noted 73/150, compare CLEAN keydiff=[]; occlusion 0 flags
(selftest OK); boxtitle 29 titles 0 DEFECT/0 OBSERVE; spill 45 boxes
0 SPILL; style_check rc=0 (badges 121, no mismatches); pdf_edge_scan
0 TOUCH/0 NEAR; pdftotext print/web/raw byte-identical (51,565 B);
pdffonts all embedded/subset/unicode both PDFs; render diff raw vs q80
worst print 0.000102, web 0.000293 (≤0.0005).

## Result

Zero issues in the final round. Not a FINAL certification — independent
proofreading still required.
