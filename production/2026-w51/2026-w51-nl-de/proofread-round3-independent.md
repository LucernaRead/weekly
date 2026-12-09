# Independent proofread round 3 — 2026-w51-nl-de (NOT FINAL)

Independent proofreader, 2026-12-09. Build 7 (FIX3), verified from scratch;
nothing in the edition dir was modified except this report. All gate re-runs
were done in
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-de-r3-dec08/`
(`run.py` re-run in a scratch copy of the edition dir, never in the edition
dir itself). No render was performed, so the render lock was never claimed;
`tools/render.lock.d/` held another agent's owner.txt during this round and
was left alone. Kinsoku sweep: not applicable (de-reader, no Japanese text).

## SHAs verified (all four match exactly, re-checked at the end of the round)

- text.md `e0fa4b1a0c61e581321838fb12ab148c04aa21021ddd82c7523c8eb834b74576`
  (56,567 B, 1,355 lines)
- print `126989c5ff38b5196c9166b38def124684aef60130cc3d4b565142b5b730fbf7`
  (20,278,458 B)
- web `ba82ecdf020d43b0a1263696c857a516c5b38524827203a5e09d1820117be05c`
  (435,602 B, slimmed)
- ABSTRACT.txt `887f66700183a2baaff1a6e4d50cb8134cdd916d8df02417633123528f496bf4`
  (450 B, German, 1 line, 0 ASCII quotes)
- Core untouched: core text.md `aca27485…`, print `d6ae1870…`,
  web `85b62728…`, ABSTRACT `ecbe357b…` — all match the KIT-recorded values.

## The three FIX3 fixes — all verified

### Fix 1 — P1 numbers box: space before `(` (content12.py:45–48) — VERIFIED

Source rows now read `niet haalt (die Frist, die Buma verpasst)`,
`januari (der Rat kommt erst dann)`, `CDA (drei Parteien)`,
`advies (Jetten bittet Buma um Rat)`. P1 SVG text nodes: first lines
y=1438.38 / 1517.38 / 1596.38 / 1675.38, second lines y=1465.38 / 1544.38 /
1623.38 / 1702.38 — all four rows still wrap to 2 lines. P1-headline flow
ends y=1408 (bottom 1828), as build 6. 2× crop `crop-p1-numbers-r3.png`
in scratch: all four rows spaced, clean, no reflow.

### Fix 2 — P6 gloss box: `HINWEIS` prefix restored (content56.py:137) — VERIFIED

Source now reads `HINWEIS　minimumleeftijd Mindestalter · …` with fullwidth
space U+3000, size 19, fill `#f0eee5`, gap 12. P6 SVG: `HINWEIS` node at
x=1007.0, a separate U+3000 node at x=1096.2, gloss text from x=1115.2 —
rendered exactly as `bslib4.gloss()` renders the prefix on P2/P3/P4/P5.
Gloss wraps to 4 lines (baselines y=1389.48 / 1417.03 / 1444.58 /
1472.13); box rect y=1352.48 h=169.2 (bottom 1521.68); P6-main flow ends
y=1534 (bottom 1560) — the exact nl-ja build-2 numbers. 2× crop
`crop-p6-gloss-r3.png` in scratch: prefix present, 4 clean lines, box ends
inside the page.

**The `de` drop — judged ACCEPTABLE (documented deviation, no defect).**
The article `de` was dropped before `minimumleeftijd` only; all 5 Dutch
term + German gloss pairs and all 5 German glosses are kept. On its merits:
the box reads correctly without it — `minimumleeftijd Mindestalter` is
unambiguous, term and gloss are both present and correct, and no wrong
information is shown. No gender information is actually lost: all five
terms in this box are `de`-words, `de` appears four times in the same box,
the term appears as `de minimumleeftijd` in the article body (P6 fatbike
box: `14 jaar: de minimumleeftijd`) and in the P6 exercise word list and
P8 key. The alternative (size 18.5, 5 lines) would break the 4-line pattern
shared with nl-ja. Accepted explicitly; no fix needed.

### Fix 3 — P4 darts name: `Marquês` → `Marques` (content34.py:126) — VERIFIED

`Marquês` count is 0 in text.md, in all 8 SVGs, in all content*.py, and in
both PDF text layers (pdftotext print + web); `José Marques` is 1× in
text.md and 1× in each PDF text layer, and renders correctly in the P4
card darts paragraph. SVG diff vs build 6 (R2 scratch `build-copy`):
ONLY P1, P4, P6 differ; P2/P3/P5/P7/P8 byte-identical.

## Gates re-run from scratch (all green except the one issue below)

- `run.py` (scratch copy): TOTAL 150 (A2 47 / B1 71 / B2 32; by page
  10/18/18/18/18/18/12/38), zero `!!`; model essay 98 words (registry
  count; whitespace-token count 98 incl. 2 standalone em-dashes, 96 excl.
  — inside the 80–100 range either way). All 8 regenerated SVGs
  byte-identical to the shipped SVGs.
- `freeze.py baseline`: 8/8 SVGs byte-identical; core integrity confirmed
  (shipped core SVGs unchanged by the run).
- `freeze.py diff`: added CJK 6 × U+3000 only (was 5 — the restored
  `HINWEIS　` prefix adds one U+3000 on P6, exactly as expected);
  added Latin 448 (was 446: P4 +1 changed darts string, P6 +2 reflowed
  gloss lines). Word-level ⊆ check re-run independently over all 393
  added Latin strings against map NEWs + core + edition sources +
  tables.json furniture: **0 unknown words** (356 pure-digit tokens are
  P8 key numbers, render-time compositions, excluded as in R2).
- `p8.py extract`: 150/150 noted. `p8.py compare`: CLEAN, keydiff=[137, 138]
  (expected translation keys; Q150 prints ✓ in both).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent); real run **0 flags, 0 NEW vs core**.
- `boxtitle_check.py`: 0 DEFECT, 1 OBSERVE (P4 inherited, +40.5 px).
- `spill_sweep.py`: 1 SPILL (P2 inherited, +7.77 px), 74 OBSERVE.
- `pdftotext` print vs web: byte-identical, plain 54,487 B each and
  `-layout` 112,635 B each (build 6: 54,478 — +9 B exactly accounts for
  the 4 added spaces, the `HINWEIS　` prefix, and the dropped `de`).
- Web PDF slimming: all 8 images DCTDecode (one per page), verified with
  pypdf; 435,602 B.
- D2 boundary scan (own script, 2,061 SVG text nodes): 0 Latin↔CJK
  adjacencies without a space on all 8 pages.
- `style_check.py`: rc=0; P8 min font 10.12 pt (≥ 9.75), all other pages
  11.62 pt; paper #fbfaf6 present; badges 144, no mismatches; VOL.4/5
  count 0; CJK chars in visible text 0.
- `pdf_edge_scan.py`: rc=0; 8 pages, 0 TOUCH, 0 NEAR.
- Fullwidth audit: `：` count 0, `（）` count 0 in text.md, all
  content*.py, and all 8 SVGs.
- P8 baseline (measured, not flow cursor): last key baseline y=2537.3;
  footer rule y=2596, footer text y=2624; clearance 58.7 px — identical
  to build 6.
- Own full 150-key token-aware key-in-article check
  (`key_in_article_r3.py`, R2's script re-run on the new text.md):
  146/150 present; Q150 N/A (open task, printed ✓). Misses exactly the
  adjudicated exceptions Q46 `1981`, Q59 `scoorde`, Q76 `winnen`,
  Q79 `delen`; no other key missing.

## Full read of text.md (1,355 lines)

- German reads correctly throughout; Dutch core untouched (text.md diff
  vs build 6 is exactly the 6 lines of the three fixes). All 150 answers
  re-verified against stems, articles and charts: arithmetic Q46
  2000−19=1981, Q85 41+29=70, Q87 41+29+18+12=100; chart Q83–87 match
  the P6 bars (41/29/18/12); matching keys Q25–28 and Q141–144 match
  their definitions; Q137 note `Siehe Seite 1` and Q138 note
  `Originalsatz von Seite 4` are correct; Q139/Q140 are German→Dutch
  translations of the P2/P6 sentences; Q150 model essay 98 words.
- All weekday claims re-verified with `date -d` (Europe/Amsterdam):
  14 Dec 2026 Mon, 15 Dec Tue, 16 Dec Wed, 17 Dec Thu, 18 Dec Fri,
  19 Dec Sat, 20 Dec Sun, 13 Dec Sun, 24 Dec Thu, 7 Dec Mon, 4 Dec Fri,
  3 Dec Thu, 3 Jan 2027 Sun, 4 Jan 2027 Mon, 1 Dec Tue, 2 Dec Wed,
  30 Nov Mon, 6 Dec Sun, 11 Dec Fri, 12 Dec Sat, 20 Nov Fri, 23 Nov Mon,
  8 Dec Tue, 12 Nov Thu, 17 Nov Tue. All match the text. Advent check:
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

## 8 cards viewed (build 7 PNGs)

All clean except the one issue below (which is visible on the P8 card):
no overflow, overlap, truncation, orphan, wrong image, or footer
intrusion on any page. Photos + credits correct on P1 (Binnenhof 1934),
P2 (Westertoren), P3 (boat), P4 (1912 team), P5 (island), P6 (cyclists),
P7 (books), P8 (notebook/pen). P7 col3 ends 1858.5, clear of the
golden-sentences rule at 1937. P8 answers complete to Q150.

## Inherited adjudications — verified independently, stand

- P2 SPILL +7.77 px: 2× crop `crop-p2-spill-r3b.png` confirms the line
  `lijnnummers IC, ICD en S.` sits on plain white paper below the
  WIST JE DAT box, above the EN JIJ box, overlapping nothing.
- P4 boxtitle OBSERVE +40.5 px: 2× crop `crop-p4-boxtitle-r3b.png`
  confirms `SPEELRONDE 16: NOG ONBEKEND` runs to the box edge but
  crosses neither the page edge (~47 px clear) nor any content.
- keydiff=[137,138]; 5 TO-FILL deferred; Q59 `scoorde` (see key check).

## Issue (1)

### Issue 1 — P8 answer note Q42: German auxiliary `haben` in a Dutch example

- **Location:** `content34.py:95` (P3 exercise Q42 note); printed in
  text.md:1139 and on the P8 card, answers section, PAGINA 3 column,
  SVG node y=1430.48: `42. hebben meegezongen — zingen im Perfekt:
  haben meegezongen`.
- **Evidence:** the note reads `zingen im Perfekt: haben meegezongen`.
  `haben` is the German auxiliary; the Dutch perfect of `zingen` with
  plural subject `Veel kinderen` is `hebben meegezongen` — which is
  exactly what the key itself says (`42. hebben meegezongen`). The
  sibling notes Q39–41 all give the Dutch form
  (`heeft geschreven` / `heeft gewerkt` / `heeft gestaan`), so Q42
  breaks the pattern. `haben` occurs exactly 1× in the whole edition
  text.md (this note) and 0× in the core text.md. The core's
  `content34.py:95` has the correct Dutch note
  (`zingen 的完成时：hebben meegezongen`), so this typo was introduced
  in the fan-out — it is NOT inherited from core. It was present in
  build 6 and unchanged by FIX3 (R2 did not flag it). `p8.py compare`
  cannot catch it: it compares keys only, and the key is correct — the
  defect hides in the note text.
- **Why it is a defect:** a language-learning paper's printed answer
  note teaches the wrong Dutch auxiliary form. `haben meegezongen` is
  neither correct Dutch nor correct German (German would be
  `haben mitgesungen`). A learner copying the note learns a wrong form.
- **Fix:** in `content34.py:95`, change the note from
  `zingen im Perfekt: haben meegezongen` to
  `zingen im Perfekt: hebben meegezongen`; then re-render and re-run
  the full gate set (the fix touches only the P8 note text, so P1–P7
  SVGs must stay byte-identical).

## Observations (not issues, no action)

- P3 Q32 (`Het Dickens Festijn is in…`, answer Deventer) and Q45
  (`34e editie`) test facts stated on P2, although the P3 section
  header says "Lies den Artikel auf Seite 3". Inherited core design
  (Dutch stems byte-identical to core); core is FINAL. Not an edition
  defect; recorded only so it is not mistaken for a new finding.
  (Carried from R2.)
- Builder's turn recorded 11 failed exec calls (per coordinator
  adjudication R1); build 7 nevertheless completed with all gates
  green. Observation only, no action. (Carried from R2.)

## Verdict

**Verdict: NOT FINAL — 1 issue.**
