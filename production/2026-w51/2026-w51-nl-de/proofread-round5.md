# Independent proofread round 5 — 2026-w51-nl-de (FINAL)

Independent proofreader, 2026-12-09. Build 9 (FIX5), verified from scratch;
nothing in the edition dir was modified except this report. All gate re-runs
were done in
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-de-r5-dec08/`
(`run.py` re-run in a scratch copy of the edition dir, never in the edition
dir itself). No render was performed, so the render lock was never claimed;
`tools/render.lock.d/` held another agent's owner.txt at the end of this
round — left alone throughout. Kinsoku sweep: not applicable (de-reader, no
Japanese text). SOP read in full before starting
(`hidden_files/w51/SOP-2026-w51.md`); FIX5-LOG.md read first, then every
claim in it re-verified from the files.

## SHAs verified (all four match the expected post-FIX5 values exactly, re-checked at the end of the round)

- text.md `a3f89e52945265e5a7fef06a3708d7be99cc424c2776a0c2dd5b38abd9135efc`
  (56,568 B, 1,355 lines)
- print `6ba7d79b299368a3be0b23de4f942928eb16162b91fddfc21e85cb7e6331c70a`
  (20,278,476 B)
- web `f3df5ef485a004597801371ac2479c719fcf9d9380487000bb363f5f593faa25`
  (435,624 B, slimmed)
- ABSTRACT.txt `887f66700183a2baaff1a6e4d50cb8134cdd916d8df02417633123528f496bf4`
  (450 B, German, 1 line, 0 ASCII quotes)
- Core untouched: core text.md `aca27485…`, print `d6ae1870…`,
  web `85b62728…`, ABSTRACT `ecbe357b…` — all match the FIX4-recorded values.

## The FIX5 fix — Q48 + Q124: wrong key and wrong score — VERIFIED

Article support (text.md:469, P4): "Feyenoord verloor verrassend met 1–0
bij hekkensluiter Willem II." — home-first score (Willem II 1, Feyenoord 0),
so option B (1–0) is the only correct key, and the note must read 1:0.

- Source `content34.py:161` (Q48) and `content8.py:39` (Q124) both now read
  key `"B"` and note `"Feyenoord verliert auswärts mit 1:0 gegen Willem II"`
  (digits only). Question bodies untouched: options
  `A. 0–1 · B. 1–0 · C. 1–1` are correct as printed.
- text.md answer lines 1151 (Q48) and 1303 (Q124) both read
  `48./124. [B1] Mehrfachauswahl — B (Feyenoord verliert auswärts mit 1:0 gegen Willem II)`.
- P8 SVG: the 1:0 note occurs 2×, the 0:1 note 0×. P8 answer nodes:
  `48. B — Feyenoord verliert auswärts mit 1:0 gegen Willem II`
  (x=538.5, y=1656.34) and
  `124. B — Feyenoord verliert auswärts mit 1:0 gegen Willem II`
  (x=1439.5, y=1608.44), neighbours 47.B/49.B and 123.B/125.B correct.
- Both PDF text layers contain "48. B — Feyenoord verliert auswärts mit 1:0"
  and "124. B — … 1:0" 1× each; "0:1 gegen Willem II" 0× in both.
- P4 SVG: Q48 stem "Feyenoord verloor bij Willem II met... A. 0–1 ·
  B. 1–0 · C. 1–1" and the article sentence "Feyenoord verloor verrassend
  met 1–0 bij hekkensluiter Willem II." both render correctly.
- Q47 stays B (`PSV gewinnt auswärts mit 2:1 gegen AZ`, content34.py:160;
  article: PSV won 1–2 at AZ). Q62 untouched: its note "Feyenoord verlor
  mit 0:1" is a subject-first reading (Feyenoord lost 0:1), correct as
  written; the Q62 stem ("Feyenoord won met 1–0 van Willem II") is false,
  so Niet waar is correct.
- `Marquês` 0× / `Marques` 1× in text.md, all content*.py, all 8 SVGs, and
  both PDF text layers (José Marques, P4 darts paragraph, renders correctly).

## Gates re-run from scratch (all green)

- `run.py` (scratch copy): TOTAL 150 (A2 47 / B1 71 / B2 32; by page
  10/18/18/18/18/18/12/38), zero `!!`, no overflow; model essay 98 words.
  All 8 regenerated SVGs byte-identical to the shipped SVGs.
- `freeze.py baseline`: 8/8 SVGs byte-identical; core integrity confirmed
  (shipped core SVGs unchanged by the run).
- `freeze.py diff`: added CJK 6 × U+3000 only; added Latin 449.
  Word-level ⊆ check re-run independently over all 394 added Latin strings
  against core + edition sources + tables.json furniture:
  **0 unknown words** (356 pure-digit tokens are P8 key numbers,
  render-time compositions, excluded as in R2/R3/R4).
- `p8.py extract`: 150/150 noted. `p8.py compare`: CLEAN, keydiff=[48, 124, 137, 138]
  (deliberate [48, 124] + inherited [137, 138]; Q150 prints ✓ in both).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent); real run **0 flags, 0 NEW vs core**.
- `boxtitle_check.py`: 0 DEFECT, 1 OBSERVE (P4 inherited, +40.5 px).
- `spill_sweep.py`: 1 SPILL (P2 inherited, +7.77 px), 74 OBSERVE.
- `pdftotext` print vs web: byte-identical, plain 54,429 B each and
  `-layout` 116,187 B each.
- Web PDF slimming: all 8 images DCTDecode (one per page), verified with
  pypdf; 435,624 B.
- D2 boundary scan (own script, 2,062 SVG text nodes): 0 Latin↔CJK
  adjacencies without a space on all 8 pages.
- `style_check.py`: rc=0; P8 min font 10.12 pt (≥ 9.75), all other pages
  11.62 pt; paper #fbfaf6 present; badges 144, no mismatches; VOL.4/5
  count 0; CJK chars in visible text 0.
- `pdf_edge_scan.py`: rc=0; 8 pages, 0 TOUCH, 0 NEAR.
- Fullwidth audit: `：` count 0, `（）` count 0 in text.md, all
  content*.py, and all 8 SVGs.
- P8 baseline (measured): last key in document order Q150 y=2442.24;
  max-y key Q77 y=2548.72; footer rule y=2596, footer text y=2624;
  clearance 47.3 px.
- Own full 150-key token-aware key-in-article check
  (`key_in_article_r5.py`, R3/R4 script re-run on the new text.md):
  146/150 present; Q150 N/A (open task, printed ✓). Misses exactly the
  adjudicated exceptions Q46 `1981`, Q59 `scoorde`, Q76 `winnen`,
  Q79 `delen`; no other key missing.

## Full read of text.md (1,355 lines)

- German reads correctly throughout; Dutch core untouched (the only
  change vs build 8 is the two answer lines 1151/1303, confirmed by the
  source diff and the P8 node diff). All 150 answers re-verified against
  stems, articles and charts: arithmetic Q46 2000−19=1981, Q85 41+29=70,
  Q87 41+29+18+12=100; chart Q83–87 match the P6 bars (41/29/18/12);
  matching keys Q25–28 and Q141–144 match their definitions; Q137 note
  `Siehe Seite 1` and Q138 note `Originalsatz von Seite 4` are correct;
  Q139/Q140 are German→Dutch translations of the P2/P6 sentences; Q150
  model essay 98 words.
- All weekday claims re-verified with `date -d` (Europe/Amsterdam):
  14 Dec 2026 Mon, 15 Dec Tue, 16 Dec Wed, 17 Dec Thu, 18 Dec Fri,
  19 Dec Sat, 20 Dec Sun, 13 Dec Sun, 24 Dec Thu, 7 Dec Mon, 4 Dec Fri,
  3 Dec Thu, 3 Jan 2027 Sun, 4 Jan 2027 Mon, 1 Dec Tue, 2 Dec Wed,
  30 Nov Mon, 6 Dec Sun, 11 Dec Fri, 12 Dec Sat, 20 Nov Fri, 23 Nov Mon,
  8 Dec Tue, 12 Nov Thu, 17 Nov Tue, 27 Dec Sun, 30 Dec Wed,
  17 Jan 2027 Sun, 28 Feb 2027 Sun, 10 Nov Tue, 12 Nov Thu, 15 Nov Sun.
  All match the text. Advent check: 20 Dec 2026 is the 4th Sunday of
  Advent (Q129–132 passage correct). A Christmas Carol published
  19 Dec 1843 (P3 correct).
- 5 TO-FILL items reproduced verbatim, none filled: Top 2000 top 10
  (not announced at press time), full list Mon 14 Dec (preview only),
  Belastingplan vote Tue 15 Dec (preview only), speelronde 16 results
  (`nog niet bekend`), reader letters (editor example + disclosure +
  promise to VOL.9).
- ABSTRACT facts all match the issue (Buma 17 Dec, Top-2000 list
  14 Dec, Eerste Kamer 15 Dec, Serious Request 18 Dec Arnhem, fatbike
  age 14, 150 exercises A2–B2).

## 8 cards viewed (build 9 PNGs)

All clean: no overflow, overlap, truncation, orphan, wrong image, or
footer intrusion on any page. Photos + credits correct on P1 (Binnenhof
1934), P2 (Westertoren), P3 (boat), P4 (1912 team), P5 (island), P6
(cyclists), P7 (books), P8 (notebook/pen). P7 col3 ends 1858.5, clear of
the golden-sentences rule at 1937. P8 answers complete to Q150.
2× crops `crop-p8-q48-r5.png` / `crop-p8-q124-r5.png` in scratch: both
notes read "B — Feyenoord verliert auswärts mit 1:0 gegen Willem II",
neighbours correct, no overlap.

## Inherited adjudications — verified independently, stand

- P2 SPILL +7.77 px: the line `lijnnummers IC, ICD en S.` sits on plain
  white paper below the WIST JE DAT box, above the EN JIJ box,
  overlapping nothing (seen on the P2 card).
- P4 boxtitle OBSERVE +40.5 px: `SPEELRONDE 16: NOG ONBEKEND` runs to
  the box edge but crosses neither the page edge (~47 px clear) nor any
  content; fully legible (seen on the P4 card).
- keydiff=[137,138] (plus deliberate [48,124]); 5 TO-FILL deferred;
  Q59 `scoorde` (see key check).

## Observations (not issues, no action)

- P3 Q32 (`Het Dickens Festijn is in…`, answer Deventer) and Q45
  (`34e editie`) test facts stated on P2, although the P3 section
  header says "Lies den Artikel auf Seite 3". Inherited core design
  (Dutch stems byte-identical to core); core is FINAL. Not an edition
  defect; recorded only so it is not mistaken for a new finding.
  (Carried from R2/R3/R4.)

## Issues

None.

## Verdict

**Verdict: FINAL — 0 issues.**
