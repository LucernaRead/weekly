# Proofread — round 2 (self, builder-side, on the rendered product)

Edition: 2026-w51-en-ru (English target, Russian explanations), VOL.8, week Dec 14–20, 2026.
Method: all 8 rendered cards (`cards/*.png`, 1950×2700, post-cascade render 22:31 UTC
2026-12-07) opened and read in full, plus the gate measurements below.
Scope: this round verifies the cascade fixes (core-en build-7 E1–E4 + the P7 attribution
spacing fix) on the rendered product. It is the builder-side check; a fresh independent
round still follows per SOP §8.
Source: FINAL core `core-en` build 7. Target-language content (articles, exercises, keys,
model text) byte-identical to the core — registry keydiff `[]`, noted set 74 = core 74,
three-way printed-keys check 150/150 in the print-PDF text layer.

## Card-by-card

- **P1 (front):** Unchanged SVG (byte-identical to the round-1 build). `GUILTY ON 114
  CHARGES!`, `THREE FINALS, TWELVE DAYS`, SEARCHES caption `Относительный интерес, не
  цифры.` inside its box, TO-FILL T1 + T2 verbatim, LIGHTNING QUIZ 7–10, footer +
  `Страница 1 из 8` clean.
- **P2 (life):** Unchanged SVG. `Schools Break Up on Friday – and Christmas Begins`,
  THE CALENDAR, DID YOU KNOW? (`less than eight hours of daylight` — the pre-existing
  P2 use of "daylight", unrelated to E3), AND YOU?, SAY IT phrases, exercises 11–27.
  The AND YOU? line `рождественских каникулах?` was re-checked at full resolution:
  the space node is present in the SVG (its own text node at x=1645.1) and the ink gap
  measures 4 px — same class as the round-1 spacing check (space advance present,
  gap consumed by glyph bearings), not a defect. Footer clean.
- **P3 (culture):** E1 verified on the card: lede reads `open two days apart`, closing
  reads `Two films, two days — and one very busy cinema.` Both read in full, fit inside
  the column. TO-FILL T3 verbatim, COMING SOON dates (Dec 16 / Dec 18 / Dec 19) intact,
  THE CINEMA box unchanged. No overflow/overlap; footer clean.
- **P4 (sport):** E2 + E3 verified on the card. `England have made one change: Josh
  Tongue comes in for Gus Atkinson. Mark Wood is already out of the rest of the series
  with a knee injury.` reads in full, reflow fits inside the column. WHY ADELAIDE? box
  reads `The third Test is played in daylight, with a red ball — and the first session,
  in the Adelaide heat, is the hardest time to bat.` in full, fits inside the box.
  TO-FILL T4 + T5 verbatim; Q53 stem (`Pat Cummins ___ to the side after injury.`)
  untouched. No overflow/overlap; footer clean.
- **P5 (youth):** E4 verified on the card: `That is more than double the 750,000 it
  reported at the end of June.` reads in full, fits in the column. THE BAN IN NUMBERS
  (1,536,000 / 1,059,000 / 477,000) intact; Q65 options (750,000 / 477,000 / 1,059,000 /
  1,536,000) intact. No overflow/overlap; footer clean.
- **P6 (deep):** Unchanged SVG. `Fourteen Million Names`, THE BANK TO-FILL T6 verbatim,
  READ THE CHART, exercises 82–99. Footer clean.
- **P7 (lang):** E1 + P7 spacing fix verified on the card. Golden sentence reads `Two
  films, two days — and one very busy cinema.`; Q102 reads `“Two ___, two days — and
  one very busy cinema.”` The 8th golden sentence (`The race is open — and the songs
  are already playing.`) is whole in the middle column and its attribution `—— From
  page 3 of this issue.` sits directly below it in the SAME column; all 8 attributions
  are in the middle column; the drills column top is clean (bridge line first, then
  Q100). The 1.32/1.30 quotes still read normally — no cramped appearance. ERROR
  CLINIC 108–111, TOOLBOX, READERS' CORNER, model letter all intact. Footer clean.
- **P8 (test):** Unchanged SVG (byte-identical to the round-1 build). Keys end above the
  footer rule; `102. films` in the Страница 7 key list; `80. Young people are going
  online.` (no `still`); model text in the box; `Страница 8 из 8` clean. P8 last
  baselines measured on the rendered SVG (`<text y>`): 2558.78 / 2558.78 / 2556.02 —
  inside the 2560 guide, identical to the round-1 measurement.

## Cascade-fix verification (text layers)

- `three days`: 0× in sources, `.text.md`, ABSTRACT, print/web raw and `-layout` layers.
- `under lights`: 0× everywhere. `That is double the`: 0×. `Mark Wood is out of the
  rest` (without `already`): 0×. `comes in, and Mark`: 0×.
- `two days`: 4× in both PDF text layers (lede, closing, golden sentence, Q102 stem).
- E2/E3/E4 full sentences present in both layers (E2/E4 split across pdftotext line
  fragments by the 3-column interleave, as in en-de; verified fragment-by-fragment and
  on the P4/P5 cards).
- ABSTRACT.txt unchanged (sha `8516c638…`): the Russian abstract carries no E1
  occurrence — it does not mention the films' gap (confirmed by the round-1
  independent proofreader). No abstract change was needed.
- `.text.md` regenerated from the fixed sources: diff vs pre-fix is exactly the 6 fix
  lines plus one stale-export correction (P1 caption line 91: the on-disk text.md still
  carried the pre-build-2 wording `Относительный интерес, а не точное число запросов.`;
  the live source and the shipped p1 SVG both say `Относительный интерес, не цифры.`,
  so the new export now matches the shipped page). No other line changed.
- TO-FILL ×6 all present and unfilled (T1–T6), verified in the printed text layer.

## Gates (all green, re-run after the fixes)

- `run.py` (scratch copy only): zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE;
  TOTAL 150; MODEL 99 words. Registry 150; by page 10/17/18/18/18/18/12/39; by level
  A2 58 / B1 68 / B2 24; keydiff vs core [].
- SVG changes vs pre-fix: p3, p4, p5, p7 only; p1/p2/p6/p8 byte-identical. Text-node diff
  of the changed SVGs: exactly the four fixes plus re-wrapping, nothing else.
- `freeze.py diff` core build 7 → edition: TOTAL added Latin strings 148, added CJK
  9× U+3000 — identical to the builder's build-2 freeze state.
- `p8.py extract`: noted set 74/150 (same set as core and as the pre-cascade baseline).
  `p8.py compare`: CLEAN, missing=[], extra=0, keydiff=[].
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired), 0 flags.
- `boxtitle_check.py`: 22 titles, 356 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal
  (355 → 356 from the E2 re-wrap).
- `spill_sweep.py`: 36 boxes, 203 candidates, 0 SPILL, 203 OBSERVE.
- `pdftotext` print vs web: byte-identical, 51,107 bytes (raw), 105,429 bytes (-layout).
  Web PDF carries a real text layer.
- Print PDF 16,788,940 B, sha256
  `9595200fe06ddfe12ae79d082a4ce088f1c653ccdf833fd1b4bd30605d58d66f`; web PDF
  1,950,792 B (< 7 MB), sha256
  `60ed374e1f7ca4f360fce93a4dc6f7143cfdd97e8308d37bc09d481dc0cb81be`; `.text.md`
  58,004 B, sha256 `730c20e12d44ab170db8af398d2f032bb55d30bb05f44b2df695d21019f35e50`.

## Notes (checked, not issues)

- The P2 AND YOU? spacing observation above (4 px ink gap, space node present) — same
  adjudicated class as round 1, not a defect.
- The round-1 independent proofreader's E2/E3 suggested wordings differ from core build 7
  (`still out — ruled out after Perth` / `day Test with a red ball — play starts at
  10:30`); the cascade follows core build 7 verbatim per the coordinator brief, as do
  all other en-* editions. Not a discrepancy.
- Render lock: first driver killed by a runtime restart at ~21:59Z (log stops at
  attempt 31); restarted 22:00:32Z; claimed the free lock 22:30:07Z at tight-poll attempt 285 (1,490 MB
  available); render.py + webpdf.py rc=0; lock released cleanly 22:31:53Z. No other
  holder's lock touched; no stale-lock removal needed (the en-fr holder that died at
  ~21:59Z had its lock re-claimed by another agent before my driver could act).

**Verdict: FINAL — 0 issues.**
