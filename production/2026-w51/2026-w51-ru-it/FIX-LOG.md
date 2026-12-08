# FIX-LOG — 2026-w51-ru-it

## FIX1 — P2 word-card spill (found by spill_sweep, fixed before render)

- **Defect:** P2 word card, Italian example line `una cartolina gratuita
  in piazza Manezhnaya` measured 388.2px > 378.5px card width, so it
  wrapped and `Manezhnaya` fell 8.76px below the box bottom (y=1768).
- **Fix:** shortened the example to `cartolina gratuita in piazza
  Manezhnaya` (350.8px, fits on one line). Only the third word-list
  element (`cn`) was translated; the Russian `lab` definition was kept
  — the same precedent as W51 ru-es.
- **Files changed:** the Italian map (`tr_it_w51.json`), the applier
  (`apply_map_it.py`), and the build copy; run.py re-ran (run2).
- **Verification:** `spill_sweep.py` after the fix: 0 SPILL, 203 OBSERVE
  (rc=0); the card on the rendered P2 shows the line inside its box.

## D2 watch — no fix needed

- **Measured:** 353 spaced Cyrillic↔Latin junctions on the rendered
  cards (PNG pixel probe at every spaced letter-letter boundary).
  0 real defects.
- **17 zero-gap hits:** all dark-band probe artifacts — band titles
  (y=142), band subtitles (y=168) and the P7 next-week band (y=2464),
  light text on a dark green band. Re-probed with a light-ink probe:
  light gaps 7–50px at every one of them; three crops viewed
  (`ЖИЗНЬ　VITA`, `УРОВЕНЬ A2`, `НЕДЕЛЯ (VOL.9)`) — clear visible gaps.
- **1 marginal at 2px:** P8 y=874.9, `университет | · B.` — the `·`
  separator element; crop viewed, clear visible gap.
- **15 at 3–4px:** visible gaps, renderer characteristic, not defects.
- **Conclusion:** no D2/D3 port. `svglib.py` is byte-identical to the
  core (the ko D2 fix / zh-tw-pt D3 rule were not needed here); the
  junction class is clean without it, as in W51 ru-es (460/0).

## FIX2 — P6 palladium date cascade (from core-ru fix round 2, 2026-12-07)

- **Defect (core):** P6 lead paragraph said the palladium paper "вышла
  2 декабря в журнале Nature Communications" — false. The Nature
  Communications article (DOI 10.1038/s41467-026-77431-1, Gurevich et
  al.) was published 11 September 2026; 2 December 2026 is the Skoltech
  press-announcement / news date. Core-ru fix round 2 (round-4
  independent proofread FINAL, 0 issues) corrected it; this edition
  cascades the same one-sentence fix.
- **Change (`content56.py:130`, P6 lead paragraph, last sentence):**
  - OLD: «Работа вышла 2 декабря в журнале Nature Communications.»
  - NEW: «О работе сообщили 2 декабря: она вышла в журнале Nature
    Communications 11 сентября.»
- **Pre-edit verification (before touching the sentence):**
  - `content56.py:130` held the OLD sentence (confirmed present in
    `2026-w51-ru-it.text.md:469` too); core-ru already holds the NEW
    sentence at its `content56.py:130`.
  - The other two "2 декабря" in this edition are correct and untouched:
    `content34.py:18` (Nutcracker dates, incl. 19–22 декабря) and
    `content34.py:119` (Kornev's 50 m butterfly gold, 2 Dec — a
    different, separately verified fact).
  - No exercise key/stem depends on the journal date: `content7.py` /
    `content8.py` "декабря" hits are all 14–20 Dec dates (Nutcracker,
    derby, rink day, holidays); the only palladium exercise refs are
    the date-free headline «Нейросеть нашла палладий»
    (`content7.py:117`, `checks.py:27`). No key changes.
- **Files changed:** `content56.py` (one sentence), `svg/p6-razbor.svg`
  (only), `Lucerna-VOL8-ru-it.pdf`, `Lucerna-VOL8-ru-it-web.pdf`,
  `2026-w51-ru-it.text.md`, `WEEKLY-KIT.md` (§3 SHAs + Gates pdftotext
  bytes), this log. `svglib.py` untouched (byte-identical to core-ru;
  the ru template already contains the D2 fix). P5 title untouched at
  24pt; the +40.3px boxtitle overhang is the inherited core geometry
  (observe, do not fix). No commits, no pushes; core dir untouched.
- **Render:** `run.py` ran only in the scratch copy
  (`hidden_files/w51/scratch-cascade-ru-it-dec07/edition/`, never in
  the edition dir): TOTAL 150 (A2 41 / B1 84 / B2 25; by page
  10/18/18/18/18/18/12/38). Only p6 SVG differs from shipped; the
  other 7 are byte-identical. Text-node diff of p6 verified: the ONLY
  content change is the sentence replacement (identical 3077-char
  common suffix; the rest is pure reflow). New p6 installed
  (`p6-razbor.svg` sha256 `9a3a4d93ed1f71e9…`).
  Render under the render lock in the edition dir: lock claimed
  19:35:04Z (waited on ja-en, then cascade-zh-tw; 5-second polling,
  no other holder's lock touched; memory available 1263 MB ≥ 500 MB
  gate); print render rc=0 19:36:43Z, webpdf rc=0 19:37:39Z, lock
  released cleanly.
- **Gates (all green):**
  - `run.py`: TOTAL 150.
  - `checks.py`: PASS.
  - `check_core.py`: GOLDEN 8 (all ×2), BAD 0, gloss fails 0, orphan
    line-starts [], same-baseline collisions 0; P8 SVG text chars 9140.
  - `freeze.py` baseline: 8/8 SVGs byte-identical (reproduction from
    the edition sources); shipped SVGs unchanged by the run.
  - `p8.py` extract: noted set 150/150; compare vs core-ru p8:
    **CLEAN** (missing=[] extra_count=0 uncertain=[] keydiff=[]).
  - `occlusion_audit.py`: selftest OK, 0 flags (core 0, NEW vs core 0).
  - `boxtitle_check.py`: 1 DEFECT + 1 OBSERVE, both inherited core
    geometry — P1 `[BODY] 2026 ` +16.7px, P5 `[TITLE] КТО` +40.3px;
    re-measured core-ru the same run: 2 DEFECT, P1 +16.7px / P5
    +40.3px — same shape, nothing else.
  - `spill_sweep.py`: 0 SPILL, 203 OBSERVE (same as before the fix).
  - `dump_cjk.py`: only U+3000 separators (76 lines).
  - `pdftotext` print vs web: byte-identical (plain 59,175 B each;
    `-layout` 113,387 B each).
  - P8 last key baseline measured on the rendered card: y=2547.28
    (`119. A — 11 gennaio`, col 3; NOT the flow cursor 2275.34);
    footer hline 2596, 48.72px clear; inside the 2560 guide. Pixel
    probe on the card: lowest dark-ink row in the keys area 2548.
    Unchanged from pre-fix (P8 untouched).
  - 8/8 rendered cards viewed: P6 new sentence intact and clean
    («О работе сообщили 2 декабря: она вышла в журнале Nature
    Communications 11 сентября.»), no overflow/overlap; P1–P5, P7, P8
    clean (P2 FIX1 word-card line still on one line; P4 Kornev
    «2 декабря — 50 метров баттерфляем» intact).
  - PDF text layer (fragment grep — the sentence wraps across
    lines/columns, so no whole-sentence grep): «О работе сообщили» 1×,
    «Communications 11 сентября» 1×, «Работа вышла 2 декабря» 0× in
    both PDFs. Old sentence 0× in all `.py` and in the regenerated
    `.text.md` (new sentence 1×).
- **Measured outputs (new):**
  - `Lucerna-VOL8-ru-it.pdf` (print): 16,996,956 B, sha256
    `04c0414011f014e869d1ad4b0e1b06e0950dd1653766ff31461187ac661bd6a9`
    (was 16,996,921 B /
    `120bb01b396c57a4406c4fd175e2f5b66994c4a71296a07a6199ba129c3972c8`).
  - `Lucerna-VOL8-ru-it-web.pdf`: 2,465,528 B, sha256
    `3fab36f0fbdb1461c8e2bda09b3c5dd5a5afc35969d45056d821b4872c05e586`
    (was 2,465,526 B /
    `b9bb8569639e50ac595eaaf1a468e2f2b207c9a1b94a3bf4f074df6577c10280`).
  - `2026-w51-ru-it.text.md`: 66,144 B, sha256
    `d55c021735513f22d00056ceef4c7bbb25fc93de95e290ced2702909a8a06f68`
    (was 66,096 B /
    `4afec4a1cabafe5460d4e7b666e0bb5d2259987937deb4be7d4c50c2ccaeacc1`;
    150 exercises, 288 blocks).
