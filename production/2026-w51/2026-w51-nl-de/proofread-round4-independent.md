# Independent proofread round 4 — 2026-w51-nl-de (FINAL)

Independent proofreader, 2026-12-09. Build 8 (FIX4), verified from scratch;
nothing in the edition dir was modified except this report. All gate re-runs
were done in
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-de-r4-dec08/`
(`run.py` re-run in a scratch copy of the edition dir, never in the edition
dir itself). No render was performed, so the render lock was never claimed;
`tools/render.lock.d/` held another agent's owner.txt
(fix-nl-ja-marques-dec08) at the start of this round and was empty by the
end — left alone throughout. Kinsoku sweep: not applicable (de-reader, no
Japanese text).

## SHAs verified (all four match exactly, re-checked at the end of the round)

- text.md `4ab1bc703228a2c71f0d1a821e144986bc43dba9264fbd87be4c4533c3728c80`
  (56,568 B, 1,355 lines)
- print `723cbbee3aab457140e04ac5f0145d2a540512a0eb190004a6d13c12549030a6`
  (20,278,467 B)
- web `c9f94d0f852df3f956f874d29c4235fb7ce0fe3001ff97ce5d64c27216e33fe2`
  (435,618 B, slimmed)
- ABSTRACT.txt `887f66700183a2baaff1a6e4d50cb8134cdd916d8df02417633123528f496bf4`
  (450 B, German, 1 line, 0 ASCII quotes)
- Core untouched: core text.md `aca27485…`, print `d6ae1870…`,
  web `85b62728…`, ABSTRACT `ecbe357b…` — all match the KIT-recorded values;
  core `content34.py:95` already has the correct Dutch note.

## The FIX4 fix — P8 answer note Q42: `haben` → `hebben` — VERIFIED

Source `content34.py:95` now reads
`e.ex("B1", "Satz vervollständigen", "hebben meegezongen", "zingen im Perfekt: hebben meegezongen", …`.
`haben` count is 0 in text.md, in all 8 SVGs, in all content*.py, and in
both PDF text layers (pdftotext print + web). text.md:1139 reads
`42. [B1] Satz vervollständigen — hebben meegezongen (zingen im Perfekt: hebben meegezongen)`.
Word-multiset diff build 7 → build 8 on the print text layer: only
`haben` 1× → 0× and `hebben` 1× → 2×; no other token changed.

## The wrap side-effect — VERIFIED, clean

P8 SVG diff vs FIX3 build (R3 `shipped-svg-build7`): P1–P7 byte-identical,
ONLY p8-toets.svg differs. Node-level diff (`p8_diff_r4.py`):
- Q42 node split into 2 lines: `42. hebben meegezongen — zingen im
  Perfekt: hebben` (y=1430.48) + `meegezongen` (y=1446.14). Node count
  400 → 401 (+1 wrapped node).
- Column 1 (x=538.5): Q39–Q42 unshifted; Q43–Q77 shifted down exactly
  +15.66 px (35 key nodes; 37 nodes incl. the 2 section separators).
- Columns 2 (x=989.0) and 3 (x=1439.5): node sets identical, same y.
- Q150 stays at y=2442.24; P8-keys flow ends y=2458 (bottom 2560);
  0 `!!` in run.py.
- Lowest key is now Q77 at y=2548.72; footer rule y=2596, footer text
  y=2624; clearance 47.3 px (was 58.7 px).
- 2× crops `crop-p8-q42-r4.png` / `crop-p8-footer-r4.png` in scratch: the
  note reads correctly, clean 2-line wrap, no overlap with Q43; Q77 is
  clear of the footer rule with the footer text below it.

## The FIX3 fixes — all verified surviving intact

1. **P1 numbers box:** all four rows spaced before `(` in the P1 SVG
   (`niet haalt (die Frist, die Buma verpasst)`, `januari (der Rat kommt
   erst dann)`, `CDA (drei Parteien)`, `advies (Jetten bittet Buma um
   Rat)` — each 1×). P1 SVG byte-identical to build 7.
2. **P6 gloss box:** `HINWEIS` node at x=1007.0 y=1389.48, separate U+3000
   node at x=1096.2, gloss text from x=1115.2; 4 lines at baselines
   y=1389.48 / 1417.03 / 1444.58 / 1472.13
   (`minimumleeftijd Mindestalter ·` / `de identificatieplicht
   Ausweispflicht · de` / `helmplicht Helmpflicht · de cyberaanval` /
   `Cyberangriff · de leverancier Anbieter.`); P6-main flow ends y=1534
   (bottom 1560). P6 SVG byte-identical to build 7. The `de` drop before
   `minimumleeftijd` re-judged on its merits and still ACCEPTABLE: the
   box reads correctly without it, all 5 term + gloss pairs are kept,
   `de` appears four times in the same box, and the term appears as
   `de minimumleeftijd` in the article body, the P6 exercise word list
   and the P8 key. Not re-added.
3. **`Marquês` 0×** in text.md, all content*.py, all 8 SVGs, and both PDF
   text layers; `José Marques` 1× in text.md and renders correctly in
   the P4 card darts paragraph.

## Gates re-run from scratch (all green)

- `run.py` (scratch copy): TOTAL 150 (A2 47 / B1 71 / B2 32; by page
  10/18/18/18/18/18/12/38), zero `!!`; model essay 98 words. All 8
  regenerated SVGs byte-identical to the shipped SVGs.
- `freeze.py baseline`: 8/8 SVGs byte-identical; core integrity confirmed
  (shipped core SVGs unchanged by the run).
- `freeze.py diff`: added CJK 6 × U+3000 only (as build 7); added Latin
  449 (was 448: +1 is the new wrapped `meegezongen` node on P8).
  Word-level ⊆ check re-run independently over all 394 added Latin
  strings against core + edition sources + tables.json furniture:
  **0 unknown words** (356 pure-digit tokens are P8 key numbers,
  render-time compositions, excluded as in R2/R3).
- `p8.py extract`: 150/150 noted. `p8.py compare`: CLEAN, keydiff=[137, 138]
  (expected translation keys; Q150 prints ✓ in both).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent); real run **0 flags, 0 NEW vs core**.
- `boxtitle_check.py`: 0 DEFECT, 1 OBSERVE (P4 inherited, +40.5 px).
- `spill_sweep.py`: 1 SPILL (P2 inherited, +7.77 px), 74 OBSERVE.
- `pdftotext` print vs web: byte-identical, plain 54,429 B each and
  `-layout` 116,187 B each.
- Web PDF slimming: all 8 images DCTDecode (one per page), verified with
  pypdf; 435,618 B.
- D2 boundary scan (own script, 2,062 SVG text nodes): 0 Latin↔CJK
  adjacencies without a space on all 8 pages.
- `style_check.py`: rc=0; P8 min font 10.12 pt (≥ 9.75), all other pages
  11.62 pt; paper #fbfaf6 present; badges 144, no mismatches; VOL.4/5
  count 0; CJK chars in visible text 0.
- `pdf_edge_scan.py`: rc=0; 8 pages, 0 TOUCH, 0 NEAR.
- Fullwidth audit: `：` count 0, `（）` count 0 in text.md, all
  content*.py, and all 8 SVGs.
- P8 baseline (measured, not flow cursor): last key in document order
  Q150 y=2442.24; max-y key Q77 y=2548.72; footer rule y=2596, footer
  text y=2624; clearance 47.3 px.
- Own full 150-key token-aware key-in-article check
  (`key_in_article_r4.py`, R3's script re-run on the new text.md):
  146/150 present; Q150 N/A (open task, printed ✓). Misses exactly the
  adjudicated exceptions Q46 `1981`, Q59 `scoorde`, Q76 `winnen`,
  Q79 `delen`; no other key missing.

## Full read of text.md (1,355 lines)

- German reads correctly throughout; Dutch core untouched (the only
  change vs build 7 is the one word at line 1139, confirmed by the
  word-multiset diff). All 150 answers re-verified against stems,
  articles and charts: arithmetic Q46 2000−19=1981, Q85 41+29=70,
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
  17 Jan 2027 Sun, 28 Feb 2027 Sun. All match the text. Advent check:
  20 Dec 2026 is the 4th Sunday of Advent (Q129–132 passage correct).
  A Christmas Carol published 19 Dec 1843 (P3 correct).
- 5 TO-FILL items reproduced verbatim, none filled: Top 2000 top 10
  (not announced at press time), full list Mon 14 Dec (preview only),
  Belastingplan vote Tue 15 Dec (preview only), speelronde 16 results
  (`nog niet bekend`), reader letters (editor example + disclosure +
  promise to VOL.9).
- ABSTRACT facts all match the issue (Buma 17 Dec, Top-2000 list
  14 Dec, Eerste Kamer 15 Dec, Serious Request 18 Dec Arnhem, fatbike
  age 14, 150 exercises A2–B2).

## 8 cards viewed (build 8 PNGs)

All clean: no overflow, overlap, truncation, orphan, wrong image, or
footer intrusion on any page. Photos + credits correct on P1 (Binnenhof
1934), P2 (Westertoren), P3 (boat), P4 (1912 team), P5 (island), P6
(cyclists), P7 (books), P8 (notebook/pen). P7 col3 ends 1858.5, clear of
the golden-sentences rule at 1937. P8 answers complete to Q150; Q42
wraps cleanly to 2 lines with no overlap (2× crop verified).

## Inherited adjudications — verified independently, stand

- P2 SPILL +7.77 px: 2× crop `crop-p2-spill-r4.png` confirms the line
  `lijnnummers IC, ICD en S.` sits on plain white paper below the
  WIST JE DAT box, above the EN JIJ box, overlapping nothing.
- P4 boxtitle OBSERVE +40.5 px: 2× crop `crop-p4-boxtitle-r4.png`
  confirms `SPEELRONDE 16: NOG ONBEKEND` runs to the box edge but
  crosses neither the page edge (~47 px clear) nor any content; fully
  legible.
- keydiff=[137,138]; 5 TO-FILL deferred; Q59 `scoorde` (see key check).

## Observations (not issues, no action)

- P3 Q32 (`Het Dickens Festijn is in…`, answer Deventer) and Q45
  (`34e editie`) test facts stated on P2, although the P3 section
  header says "Lies den Artikel auf Seite 3". Inherited core design
  (Dutch stems byte-identical to core); core is FINAL. Not an edition
  defect; recorded only so it is not mistaken for a new finding.
  (Carried from R2/R3.)

## Issues

None.

## Verdict

**Verdict: FINAL — 0 issues.**
