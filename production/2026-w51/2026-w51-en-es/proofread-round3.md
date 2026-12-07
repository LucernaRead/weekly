# Proofread — round 3 (builder-side self-proofread, build 4)

Fix agent, 2026-12-07. Fresh self-proofread of the re-rendered build-4
edition (P7 attribution fix only: golden-sentence line height 1.42 →
1.22, attribution 1.40 → 1.30 in content7.py; no text changed anywhere).
Scope: the full re-rendered edition as shipped — `2026-w51-en-es.text.md`
(1,343 lines, read in full), the 8 rendered cards (viewed one by one),
the exercise registry (re-dumped, 150 entries), and the P7 golden-sentence
block against the articles. This is the builder-side check; a fresh
INDEPENDENT round still follows per SOP §8.

## Method

- Read the whole text export top to bottom (P1–P8 + answers 1–150).
- Checked every exercise key against its stem and the article it draws
  on; spot-verified all four match sets (P2 Q24–27, P3 Q38–41, P4 Q56–59,
  P5 Q74–77, P8 Q141–144) and the P8 cloze keys (Q112–119).
- Checked the 8 P7 golden sentences verbatim against their source
  articles and their attribution page numbers (P1, P2, P3, P4, P5, P6,
  P6, P3).
- Checked the fixed cascade wordings are present and the old wordings
  absent in the printed text layer ("two days" 4×, "three days" 0×,
  "already out of the rest of the series" 1×, "in daylight, with a red
  ball" 1×, "more than double the 750,000" 1×).
- Checked numbers for internal consistency: 1,536,000 = 2.048× 750,000
  ("more than double" correct); chart figures 14m / 10.3m / 4% / 64 of
  65 / £2,166 / £443 / £100 agree between article, chart and keys;
  weekdays agree with the dates (Dec 7 = Monday, Dec 21 = Monday,
  Dec 25 = Friday).
- Checked TO-FILL T1–T6 all present and unfilled in the printed text
  layer.
- Viewed all 8 cards: P7 golden block 8 quotes + 8 attributions
  one-to-one, attribution directly under its quote, drills column top
  clean; P8 last key line clear of the footer; no overflow/overlap on
  any card; footers clean.

## Checks that passed

- Registry 150 entries; by page 10/17/18/18/18/18/12/39; by level
  A2 58 / B1 68 / B2 24 — identical to build 3. Q102 key "films"
  unchanged; Q100–107 keys match the golden sentences.
- Golden sentences: all 8 verbatim in their articles; attribution
  pages all correct. 8th quote "The race is open — and the songs are
  already playing." + "—— From page 3 of this issue." now sits in the
  middle column at y=2538.88 (SVG) / 2538.89 (rendered print PDF),
  57 units above the footer rule.
- No typos found in the full read. Spanish glosses and notes read
  correctly throughout ("la decisión de un tribunal", "una entrada no
  autorizada", "el préstamo para comprar una casa", etc.).
- P6 "The six results above" reads as the six TO-FILL results (T1–T6)
  across the issue, not the seven chart lines — no defect.
- Gates re-run on build 4 (see FIX-LOG.md): run.py TOTAL 150,
  0 overflow; p8 extract 150/150, compare EXTRA_ONLY extra=[38, 41]
  (same adjudicated acceptance as build 3); occlusion 0 flags;
  boxtitle 0 DEFECT; spill 0 SPILL; print vs web text byte-identical;
  web PDF real text layer; P8 last keys-zone baseline y=2558.78,
  inside the 2560 guide.

## Issues

None. 0 issues found.

**Verdict: FINAL — 0 issues.**
