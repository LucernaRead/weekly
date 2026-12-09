# FIX-LOG — 2026-w51-de-it

## F1 (not applicable) — P4 gloss box

- The de-fr F1 class (P4 `Note —` gloss wrapping to 7 lines and overflowing
  the P4-main flow) does NOT occur in this edition. The Italian P4 gloss
  (`der Tabellenführer: la squadra in testa · ...`) wraps to 6 lines; the
  box ends at 1050.05 and P4-main ends at 1062, identical to the core and
  both siblings. No shortening was needed; the map keeps the full gloss.
  Checked on the first build (`run.py`: 0 overflows, P4-main 1062) and
  visually on the P4 card (gloss box ends cleanly above the results table).

## F2 (blocking) — P2 RECHNEN rule cut through `Jahr.` (found on the first build)

- **Symptom:** the first build's P2 col-3 box4 ended at 1493.6 (identical to
  de-fr), so `dy = sy3 + sh + 26` put the full-width RECHNEN rule at
  y=1507.6, through the P2 feature flow's col-0 last line `Jahr.`
  (baseline y=1518.1, ink to ~1525). Same defect class as de-en, de-es and
  de-fr this week.
- **Root cause:** the RECHNEN section's `dy` was computed from the col-3
  boxes only; the shorter Italian UND SIE box pulled box4 to 1493.6.
- **Fix:** `content12.py` — `dy = max(sy3 + sh + 26, 1545)` (rule at 1533,
  ~8 clear below the `Jahr.` ink bottom). A higher floor (1566) was already
  known from de-en to overflow the P2 exercises flow, so the floor stays at
  the minimum that clears. Applied to the edition sources and the scratch
  build copy.
- **Re-verification:** rebuilt (`run.py` rc=0, TOTAL 150, zero overflows;
  P2-ex ends 2270/2560, fits); `verify.py` rc=0; occlusion 0 flags
  (selftest OK); P2 card re-rendered and the fix region checked visually
  at 2× — the rule sits clearly below `Jahr.` with clean white space
  (crop `crop-p2-rechnen-rule.png` in the scratch dir). All other gates
  re-run on the fix build (see WEEKLY-KIT.md §6).

## D2 — trailing-space run advance ported from core-ko (brief requirement)

- **What:** core-de's `svglib.py` lacks the 2026-12-07 D2 fix that core-ko
  carries (CairoSVG strips the trailing whitespace of a `<text>` element,
  so a run ending with a space under-measures its advance and the next run
  starts too far left, eating the space). Ported verbatim from
  `core-ko/svglib.py` (~line 399) into this edition's `svglib.py` (and the
  scratch build copy); the only `svglib.py` diff vs core-de is this block.
  The de-en/de-es/de-fr siblings shipped without the port; this edition
  follows the brief (D2 is mandatory, not skipped because the last round
  did not measure it).
- **Verification:** generalized eaten-space scan over all 5,988 intended
  spaces in the SVG text runs (Latin–Latin boundaries included, not only
  Latin–CJK): print 0 EATEN, web 0 EATEN, align ratio 1.0000 on both PDFs
  (`own_checks.py`, `own_checks.log` / `own_checks2.log`). No line
  reflowed: all `run.py` flow ends are identical to the core except the
  explanation-driven ones (P2-ex 2270 vs core 2326, P3/P5 col-3 boxes
  shorter); P8-keys still ends 2327; freeze baseline 8/8.

## Slim — web PDF re-encoded with flate_to_jpeg q80

- The shipped web PDF was built with `tools/webpdf.py` (1,195,207 B) and
  then slimmed with `tools/flate_to_jpeg.py --quality 80`: all 5 Flate
  images re-encoded in place at identical pixel dimensions
  (783,126→55,442 B; 210,888→22,181 B; 182,709→15,152 B; 183,618→22,793 B;
  37,269→10,835 B), output 348,926 B (29.2% of input), 0 skipped.
  Text, fonts, vector art, geometry and image dimensions untouched.
- Re-verified after slimming: `pdftotext` print vs web byte-identical
  (46,675 bytes default; 105,134 bytes layout), 8 pages, 1462.5 × 2025 pts;
  span-overlap scan 0 pairs on the slimmed web PDF; eaten-space scan
  0 EATEN on the slimmed web PDF; key token check 150/150.

## R1 (no product impact) — core leftovers removed from the edition dir

- The initial `cp -r` from core-de left stale core copies in the edition
  dir (core print/web PDFs, core `proofread-round1..5.md`, core `gates/`,
  `__pycache__/`). All deleted before the final gates; the edition dir now
  holds only the edition's own files. Verified: `ls` shows no
  `Die-Lucerna-VOL8-de*.pdf`, no `proofread-round*.md`, no `gates/`; the
  edge scan's "exactly 1 print PDF" check passes only after this cleanup
  (it was BLOCKED before it). The core itself was never touched: core SHAs
  re-verified at the end (print `cc4747e5…`, web `1a850756…`, identical to
  the KIT).

## Q150 — checked per edition (not assumed from the PDF)

- Printed P8 key (verified on the rendered P8 card at 2×, crop
  `crop-p8-keys-tail.png`): `150. offene Aufgabe (frei bewerten)`.
  The de-family print path (`content8.py` keys flow) prints no ✓ for the
  writing exercise — the `150. ✓ {note}` branch belongs to the ko/nl
  `append_answers.py` exporter, whose fullwidth-`（` trap does not apply
  here (this edition's exporter appends `n. [level] type — key (note)`).
- text.md Answers line 150: `150. [B1] Scrittura — offene Aufgabe
  (frei bewerten)` — translated type label, frozen key and note, exactly
  matching the printed P8 key. No raw-key/✓ mismatch.
