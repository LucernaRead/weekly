# FIX-LOG — W51 ru-es (VOL.8), cascade: palladium date correction

- Date: 2026-12-07. Fix agent: cascade-ru-es-dec07 (re-dispatched; see
  note on the previous attempt below). No commit, no push, core dir
  untouched, `svglib.py` untouched.
- Basis: core-ru fix round 2 (FINAL, round-4 independent proofread
  0 findings). The core fix corrects the P6 palladium paragraph's
  journal-publication date: the Nature Communications paper was
  published 11 Sep 2026; 2 Dec 2026 is the Skoltech press-announcement
  date (DOI 10.1038/s41467-026-77431-1, «Published: 11 September 2026»).

## Finding 1 — the source sentence was already new; only the render was stale

- `content56.py:130` in this edition already read the NEW sentence
  (verified before any work):
  - NEW: «О работе сообщили 2 декабря: она вышла в журнале Nature
    Communications 11 сентября.»
  - OLD: «Работа вышла 2 декабря в журнале Nature Communications.»
  - Old sentence: 0× in all `.py` sources of this edition. Its only
    occurrence anywhere in the edition dir is the historical quote in
    `proofread-round1-independent.md:278` (the round-1 record quoting
    the text as printed at the time) — left as-is, as the core left
    its round-3 record as-is. No source edit was needed or made.
- The rendered products were stale: the 18:00 print/web PDFs still
  carried the old sentence (`pdftotext`: old fragment 1×, new
  fragments 0×), and `svg/p6-razbor.svg` was the old hash
  `792b0f4b…`. The fan-out build had copied post-fix core sources but
  rendered pre-fix. This cascade therefore re-rendered; it changed no
  target-layer content.
- The two other «2 декабря» occurrences are correct and untouched:
  `content34.py:18` (Nutcracker dates) and `content34.py:119`
  (Kornev 50 m butterfly gold, 2 Dec — a different, separately
  verified fact).

## Finding 2 — KIT TO-FILL count was already correct (no edit needed)

- Task premise said WEEKLY-KIT.md wrote content34 TO-FILL as 6,
  actual 7. Checked: the KIT already says «content12 2, content34 7,
  content56 1» (line 43) and «TO-FILL 10 occurrences» (line 70).
  Occurrence count confirms it: content34.py has 7 TO-FILL
  occurrences on 6 lines (line 196 holds two). Total 10. No KIT
  change was needed for this item.

## Key-dependency check (before rendering)

- «Nature» occurs only in `content56.py:130`; «11 сентября» nowhere
  else. P6 exercises use «ищет», «показывает», «рассказывает»,
  «готовят», «быстрее», «геном», «тысяче» only — all date-free.
  No exercise stem, key, or note asserts the journal date. No key
  changes. Golden quote «Нейросеть нашла палладий» is from the
  paragraph's earlier clause, unchanged.

## Re-render + gates (2026-12-07, all re-run first-hand)

- `run.py` in a scratch build copy
  (`hidden_files/w51/scratch-cascade-ru-es-dec07/build/`; never in
  the edition dir): rc=0, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE,
  TOTAL 150 (A2 41 / B1 84 / B2 25; by page 10/18/18/18/18/18/12/38;
  model essay 86 words). Only p6 SVG differs from the shipped set;
  the other 7 are byte-identical. New p6 installed in the edition
  `svg/` (hash `91bdcb45efbbaa00`); text-node diff edition-vs-build
  p6: 882 nodes each, 0 differences.
- `gates.py` (edition checks): 17/17 PASS, rc=0
  (TO-FILL == 10, P6 chart labels 34/27/21/18%, gloss items 21,
  P7 quotes 8, images 3/3, P1 headline 42 chars).
- `check_core.py`: GOLDEN 8, BAD 0, gloss fails 0, orphan
  line-starts [], same-baseline collisions 0; P8 SVG text chars 9276.
- `freeze.py baseline`: 8/8 SVGs byte-identical (reproduction from
  the edition sources); shipped core SVGs unchanged by the run.
- `p8.py extract`: noted set 150/150, exit 0. `p8.py compare` vs
  core: CLEAN, missing=[] extra=[] uncertain=[] keydiff=[].
- `occlusion_audit.py`: selftest OK (all 6 classes fired, clean
  controls silent); svg audit 0 flags.
- `spill_sweep.py`: 35 boxes, 204 candidates, 0 SPILL.
- `dump_cjk.py`: only U+3000 separators.
- `boxtitle_check.py`: 1 DEFECT + 1 OBSERVE — both core-inherited,
  verified same-shape by direct measurement (see below).
  - P1 `[BODY] 2026 ` +16.7px: OBSERVE, inherited from core (+16.7px).
  - P5 `[TITLE] КТО` +40.3px: tool verdict says «regression vs core
    (core -78.0px)», but that is a matcher artefact: the title is
    TWO runs on one baseline (x=1735.0 and x=1853.3, same box
    (1439.5, 696.5, 422.5, 442.0)); the tool matched the first run
    (over -78.0) when adjudicating the second run's overflow.
    Direct measurement (svglib ink widths) shows edition == core
    exactly: same x/y/box/ink on both runs, second run over
    +39.9px ≈ +40.3px true-ink in BOTH. Core's own boxtitle run
    flags the same two items (P1 +16.7, P5 +40.3). Inherited core
    geometry, same shape — not a regression.
- Render (under the render lock, in the edition dir; print render +
  webpdf; memory available 969 MB ≥ 500 MB gate): lock claimed
  20:06:16Z, print render rc=0 20:07:37Z, webpdf rc=0 20:09:21Z,
  both released cleanly. Lock note: the 120s polling in the task
  spec missed 3 lock rotations in 11 minutes (19:53–20:04, lock
  held by en-ko → zh-tw-en → zh-tw-es → fr-es in turn); switched
  to foreground 5-second tight polling per the AGENTS.md 2026-11-17
  lesson (sanctioned when 2-minute polling keeps missing) and
  acquired the lock within ~1 minute. No other holder's lock touched.
- Text export re-generated: `2026-w51-ru-es.text.md`, 65,814 B,
  150 exercises, 288 blocks, sha256
  `8bcc01be7566c8e77c3bc27119e888e6a3f18a34a4b8a3d736b255e207ddb03f`
  — byte-identical to the file already in the edition dir (it had
  been re-exported with the new sentence before this cascade; only
  its SHA in WEEKLY-KIT.md was stale and is now corrected).
- Verification (printed): `pdftotext` P6 reads «О работе сообщили
  2 декабря: она вышла в журнале Nature Communications 11 сентября.»
  (line-wrapped; «Communications 11 сентября» confirmed in the text
  layer, count 1× in each PDF); whole-PDF count of
  «Работа вышла 2 декабря» = 0 in both PDFs.
- Cards: 7/8 byte-identical to the 18:00 render (p1–p5, p7, p8);
  only p6 differs. All 8 cards visually checked: p6 sentence intact
  and clean, no overflow/overlap; p5 «КТО» box title as in core;
  p8 keys complete through 150.
- `pdftotext` print vs web: byte-identical, 59,546 B raw
  (112,015 B with `-layout`).
- P8 min font: 9.75pt (both PDFs, PyMuPDF spans; matches core).
- P8 keys LAST BASELINE y=2547.28 on the rendered P8 card
  (`119. A — 11 de enero`, col 3) — NOT the flow cursor 2275.34;
  footer hline 2596, ~45px clear; inside the 2560 guide. Same value
  as the fan-out render. Cross-checked on the print PDF (PyMuPDF
  p8, max key span baseline 1913.04 pt = 2550.7 px bbox bottom,
  baseline ≈2547).

## Measured outputs

- Pre-fix (18:00 render, stale):
  - `Lucerna-VOL8-ru-es.pdf` (print): 17,001,866 B, sha256
    `4e2d8c7144969441868fb13fd3cbcda175c9fb64c0fd14ba580ec832f1ad717d`
  - `Lucerna-VOL8-ru-es-web.pdf`: 2,470,464 B, sha256
    `a6316ef753ad97f485bd427c42dab23e46a9707dbb5693d281756d69e5a66cd6`
  - Text: 65,814 B, sha256
    `8bcc01be7566c8e77c3bc27119e888e6a3f18a34a4b8a3d736b255e207ddb03f`
    (already new; unchanged by this cascade)
- Post-fix (20:06–20:09Z render):
  - `Lucerna-VOL8-ru-es.pdf` (print): 17,001,901 B, sha256
    `a4b5dab69df4453b0f5faee99f9d948d25bdce2785acb245467606410442f3b9`
  - `Lucerna-VOL8-ru-es-web.pdf`: 2,470,499 B, sha256
    `1cc12bc05966361206ec3b27891161dcd2027635a8e8b3419d04f14d237f95b5`
  - Text: unchanged (see above)
- Freeze hashes: p1 `af4437593e929eb4`, p2 `c1172155a77f3805`,
  p3 `45b122abb0afa5fb`, p4 `4b22ea4446d54a8f`, p5 `71fe28bdb952662d`,
  p6 `91bdcb45efbbaa00`, p7 `5cd3c56783f8648a`, p8 `52d7f8e8559fe968`

## Note on the previous attempt

- The re-dispatch brief said the previous cascade agent «did not
  start work». On disk, a previous attempt had in fact run 19:24–
  19:32 (scratch `scratch-cascade-ru-es-dec07/`: run, gates, freeze,
  p8, occlusion, boxtitle, spill, cjk, textmd logs) and had already
  copied the new p6 SVG and the re-exported text.md into the
  edition dir; it was killed while waiting for the render lock
  (its `render.log` stops at the 19:32:58 avail-mem line). This run
  re-ran every SVG gate first-hand (fresh `*-mine.log` files in the
  same scratch dir) and completed the render, the post-render gates,
  the visual card check, this log, and the KIT SHA update. Nothing
  was taken on trust from the earlier logs.
