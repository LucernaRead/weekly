# Independent proofread round 2 — 2026-w51-nl-de (NOT FINAL)

Independent proofreader, 2026-12-09. Build 6, verified from scratch; nothing
in the edition dir was modified except this report. All gate re-runs were
done in
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-de-r2-dec08/`
(`run.py` re-run in a scratch copy of the edition dir, never in the edition
dir itself). No render was performed, so the render lock was never claimed;
`tools/render.lock.d/` was absent when checked and was left alone.

## SHAs verified (all four match exactly)

- text.md `cb98781d41de3fb403250b72e7f74e5aec37628d7db49726b342266568aa2ad5`
  (56,557 B, 1,355 lines)
- print `2772bd5dbb2c968f8baa91427cf05f6d92a4d10840d95a73bea281297ff53bf8`
  (20,278,494 B)
- web `233cec853a09830e2366fedb02acacc7903fd2fd3252315530d7103769a92fe0`
  (1,562,220 B)
- ABSTRACT.txt `887f66700183a2baaff1a6e4d50cb8134cdd916d8df02417633123528f496bf4`
  (450 B, German, 1 line, 0 ASCII quotes)
- SHAs re-checked at the end of the round: unchanged.
- Core untouched: core print `d6ae1870…`, web `85b62728…`, text.md
  `aca27485…`, ABSTRACT `ecbe357b…` — all match the KIT-recorded values.

## Gates re-run from scratch (all green except the two issues below)

- `run.py` (scratch copy): TOTAL 150 (A2 47 / B1 71 / B2 32; by page
  10/18/18/18/18/18/12/38), zero `!!`; model essay 98 words. All 8
  regenerated SVGs byte-identical to the shipped SVGs.
- `freeze.py baseline`: 8/8 SVGs byte-identical; core integrity confirmed
  (shipped core SVGs unchanged by the run).
- `freeze.py diff`: added CJK 5 × U+3000 only; added Latin 446.
  Word-level ⊆ check re-run independently over all 391 added Latin
  strings (573 distinct words) against map NEWs + core + edition sources
  + tables.json furniture: **0 unknown words**. All 391 added strings'
  words come from the allowed vocab (165 strings are render-time
  compositions — page footers, P7 quote glosses, P8 keys — not verbatim
  in the .py sources, as expected).
- `p8.py extract`: 150/150 noted. `p8.py compare`: CLEAN, keydiff=[137, 138]
  (expected translation keys; Q150 prints ✓ in both).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent); real run **0 flags, 0 NEW vs core**.
- `boxtitle_check.py`: 0 DEFECT, 1 OBSERVE (P4 inherited, +40.5 px).
- `spill_sweep.py`: 1 SPILL (P2 inherited, +7.77 px), 74 OBSERVE.
- `pdftotext` print vs web: byte-identical, 54,478 bytes each (plain and
  `-layout` runs both identical).
- Fullwidth audit: `：` count 0 in text.md, all content*.py, and all 8 SVGs;
  fullwidth parens 0 on every page. Q105 note reads
  `wij + zullen: zullen horen` (text.md:1265, ASCII colon with a space).
- P8 baseline (measured, not flow cursor): last key baseline y=2537.3
  (13.5 pt keys, 159 lines); footer rule y=2596, footer text y=2624;
  clearance 58.7 px. P8 exercises 13.8 pt.
- D2 boundary scan: 0 Latin↔CJK adjacencies without a space on all 8 pages.
- Own full 150-key token-aware key-in-article check
  (`key_in_article_r2.py`, whole-issue body): 146/150 present; Q150 N/A
  (open task, printed ✓). Misses adjudicated, none defects: Q46 `1981`
  (arithmetic 2000−19); Q59 `scoorde` (inherited conjugation item, same
  as core/nl-ja); Q76 `winnen`, Q79 `delen` (infinitives supplied by the
  stems of gaan+Infinitiv pattern exercises).

## Full read of text.md (1,355 lines)

- German reads correctly throughout; Dutch core untouched (spot-checked
  against core). All 150 answers re-verified against stems, articles and
  charts: arithmetic Q46 2000−19=1981, Q85 41+29=70, Q87 41+29+18+12=100;
  chart Q83–87 match the P6 bars (41/29/18/12); matching keys Q25–28 and
  Q141–144 match their definitions; Q137 note `Siehe Seite 1` and Q138
  note `Originalsatz von Seite 4` are correct; Q139/Q140 are German→Dutch
  translations of the P2/P6 sentences; Q150 model essay 98 words.
- All weekday claims re-verified with `date -d` (Europe/Amsterdam):
  14 Dec 2026 Mon, 15 Dec Tue, 16 Dec Wed, 17 Dec Thu, 18 Dec Fri,
  19 Dec Sat, 20 Dec Sun, 13 Dec Sun, 24 Dec Thu, 7 Dec Mon, 4 Dec Fri,
  3 Dec Thu, 3 Jan 2027 Sun, 4 Jan 2027 Mon, 1 Dec Tue, 2 Dec Wed,
  30 Nov Mon, 6 Dec Sun, 11 Dec Fri, 12 Dec Sat, 20 Nov Fri, 23 Nov Mon.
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

## 8 cards viewed (build 6 PNGs)

All clean except the two issues below: no overflow, overlap, truncation,
orphan, wrong image, or footer intrusion on any page. Photos + credits
correct on P1 (Binnenhof), P2 (Westertoren), P3 (boat), P4 (1912 team),
P5 (island), P6 (cyclists), P7 (books), P8 (notebook/pen). P7 col3 ends
1858.5, clear of the golden-sentences rule at 1937. P8 photo placed,
answers complete to Q150.

## Coordinator follow-up fixes — verified

- Q105 fullwidth colon fixed; `：` count 0 everywhere (see gates).
- content56.py ASCII parens + space: **verified good on the rendered
  pages** — P5 `Request (Wünsch dir einen Song für Serious Request)`,
  `kinderbrandwondencentrum (Spende für das Kinderbrandwundenzentrum)`;
  P6 `Dikke banden (Breite Reifen)` / `Zwaar gewicht (Hohes Gewicht)` /
  `Een breed zadel (Breiter Sattel)` — all single-line, no reflow, no
  orphan, no spacing defect (2× crops in scratch). The spaced-paren
  convention itself is confirmed against siblings (nl-en P1
  `niet haalt (the deadline Buma will miss)`).

## Inherited adjudications — verified independently, stand

- P2 SPILL +7.77 px: 2× crop confirms the line
  `lijnnummers IC, ICD en S.` sits on plain white paper below the
  WIST JE DAT box, above the EN JIJ box, overlapping nothing.
- P4 boxtitle OBSERVE +40.5 px: 2× crop confirms
  `SPEELRONDE 16: NOG ONBEKEND` runs to the box edge but crosses neither
  the page edge nor any content.
- keydiff=[137,138]; 5 TO-FILL deferred; Q59 `scoorde` (see above).

## Issues (2)

### Issue 1 — P1 numbers box: German glosses glued to the Dutch words (4×)

- **Location:** `content12.py:45–48` (P1 `DE WEEK IN CIJFERS` box);
  rendered P1 card, middle column.
- **Evidence:** the four rows render with NO space before the ASCII
  opening paren (2× crop `crop-p1-numbers.png` in scratch):
  `niet haalt(die Frist, die Buma verpasst)`,
  `januari(der Rat kommt erst dann)`,
  `D66, VVD en CDA(drei Parteien)`,
  `advies(Jetten bittet Buma um Rat)`.
  The same attachment is in the SVGs and in text.md.
- **Why it is a defect:** German typography requires a space before a
  parenthetical; glued `haalt(die` reads as a typo at normal size.
  It is inconsistent with (a) every sibling nl edition, which spaces
  these same four glosses — nl-en `niet haalt (the deadline Buma will
  miss)`, nl-es/nl-fr likewise; and (b) this edition's own P5/P6 boxes,
  which were fixed to spaced parens in the same round (Fix 4). The
  Fix 4 space-adding step covered `content56.py` only and missed
  `content12.py` — the core used fullwidth parens （）, which are
  self-spacing, so the attachment was invisible until the parens
  became ASCII.
- **Fix:** add one space before `(` in each of the four rows in
  `content12.py:45–48`, exactly as was done for `content56.py`; then
  re-run `run.py` and confirm wrap counts unchanged (each row is
  2 lines) and all gates still green.

### Issue 2 — P6 gloss box has NO `HINWEIS` prefix (adjudication: defect)

- **Location:** P6 gloss box, `content56.py` (`f.box("", [...])`
  replacing the `f.gloss(...)` call); rendered P6 card, col 2.
- **Evidence:** the box renders as 4 clean lines starting directly with
  `de minimumleeftijd Mindestalter · de …` and ending `… Anbieter.`
  (2× crop `crop-p6-gloss.png`). No `HINWEIS` node exists anywhere in
  `svg/p6-verdieping.svg`, while `HINWEIS` nodes exist on P2, P3, P4
  and P5 of this same edition.
- **Why it breaks the furniture pattern:** the gloss prefix is the
  edition's own furniture convention (KIT: gloss prefix `HINWEIS　`;
  tables.py furniture). Within this edition 4 of 5 gloss boxes carry
  it; P6 is the sole exception. Across the nl family, every sibling
  keeps its prefix on P6: nl-en `Note — de minimumleeftijd minimum
  age …`, nl-es `Nota — de minimumleeftijd mínima …`, nl-fr
  `Note — minimumleeftijd (âge minimum) …`, nl-ja `訳注｜` — all in
  4 lines. The builder's cited "nl-ja Fix 1 precedent" for dropping
  the prefix is factually wrong: nl-ja KEPT `訳注｜` on P6 and solved
  the same space problem by shortening two glosses and rendering the
  box at size 19 (nl-ja FIX-LOG.md:20–26). So there is no sibling
  precedent for dropping the prefix; the deviation is unique to this
  edition.
- **Fix:** restore the `HINWEIS　` prefix on the P6 gloss box. To fit
  4 lines at the 1560 bottom (pre-gloss y 1352, 208 px available),
  follow the actual nl-ja precedent: render this one box at size 19
  with the prefix, or shorten the German glosses; then re-run `run.py`
  and confirm the P6-main flow still ends inside its bottom and all
  gates still green. (The gloss text itself is unchanged and correct;
  only the missing label is at issue.)

## Observations (not issues, no action)

- P3 Q32 (`Het Dickens Festijn is in…`, answer Deventer) and Q45
  (`34e editie`) test facts stated on P2, although the P3 section
  header says "Lies den Artikel auf Seite 3". Inherited core design
  (Dutch stems byte-identical to core); core is FINAL. Not an edition
  defect; recorded only so it is not mistaken for a new finding.
- Builder's turn recorded 11 failed exec calls (per coordinator
  adjudication R1); build 6 nevertheless completed with all gates
  green. Observation only, no action.

## Verdict

**Verdict: NOT FINAL — 2 issues.**
