# proofread-round1 — 2026-w53-pt-nl (builder self-check, NOT FINAL)

Builder self-proofread, 2026-12-21. This is not an independent round and
does not certify FINAL; an independent proofreading round follows.

## Scope checked

- All 8 cards viewed one by one (P8 re-viewed after the Q120 fix):
  Dutch explanation layer read against the Portuguese body; captions
  against images and credits; no overflow, overlap, footer intrusion
  or clipped text.
- All 150 answer notes read in the registry dump and on the P8 card;
  keys unchanged vs core (p8.py compare keydiff=[]).
- Furniture against `tables.py furniture nl --target pt` verbatim
  (badge, footer, `Pagina {n} van 8`, `Uitleg — `).
- Dutch conventions: de/het, verb position, decimal comma (2,5
  miljoen; R$ 6,00; 51,79%), Dutch time notation (11.00/20.45 uur),
  dates (donderdag 31 december, vrijdag 1 januari 2027).
- Open-question bridge: `geen eenduidig antwoord` (not `geen enkel
  antwoord`).
- Gloss headwords all present in the body (aproveitar via «aproveite»,
  P5, as in core); P7 quotes verbatim Portuguese; TO-FILL 14 markers
  verbatim, core order, nothing pre-written.
- Weekdays rechecked with `date -d` (America/Sao_Paulo): 28/12 Mon,
  29 Tue, 30 Wed, 31 Thu, 1/1 Fri, 2 Sat, 3 Sun, 4 Mon, 5 Tue,
  11 Mon, 18 Mon. Arithmetic: 1743−1621=122; 49+32=81; 49−32=17;
  51,79+48,21=100,00.
- English-residue grep on text.md and registry: clean after fix 3.

## Findings (all fixed, whole issue re-rendered after fix 3)

1. FLOW OVERFLOW P1-headline and P4-main on first build: Dutch P1
   bridge and P4 gloss too long. Shortened both (and the P1 caption);
   P1-headline ends y=1822/1828, P4-main y=1069/1105.
2. FLOW OVERFLOW P8-keys (ended y=2589/2560): 26 Dutch answer notes
   shortened; P8-keys ends y=2518/2560, zero warnings.
3. Q120 answer note left in English (`The Mega draw is at 11h on
   Friday, 1 January.`) — string variant not covered by the map,
   found on the P8 card. Rewritten in Dutch; full re-render under the
   render lock; all gates re-run green; P8 card re-viewed.

## Gate evidence (final build)

run.py TOTAL 150 zero warnings; freeze baseline 8/8 byte-identical;
freeze diff added CJK 1×U+3000 only, visible CJK 0; p8 extract
150/150, compare CLEAN keydiff=[]; occlusion 0 flags; boxtitle
0 DEFECT; spill 0 SPILL (63 OBSERVE, adjudicated); style_check rc=0,
P8 min font 10.12pt; pdf_edge_scan 0 TOUCH/0 NEAR; pdftotext print/web
byte-identical plain (53,231 B) and layout (113,530 B); pdffonts
embedded both PDFs.

## Verdict

Self-check complete with the three findings above fixed and re-gated.
**Not FINAL** — awaiting independent proofread.
