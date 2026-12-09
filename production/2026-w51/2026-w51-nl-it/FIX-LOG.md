# FIX-LOG — 2026-w51-nl-it

Build 1 (run1.log, 2026-12-08): TOTAL 150, but three flows overflowed.
All fixes are layout shortenings of the Italian explanation layer only.
Dutch articles, titles, exercise stems and keys are byte-identical to the
core throughout; no Dutch text was changed in any fix.

## FIX-1 (5 edits, after build 1)

Build 1 flow ends vs core: P1-headline 1942 (core 1408), P6-main 1781
(core 1544), P8-keys 2590 (core 2444, 7 overflows), P8-ex 1000 (core 855,
photo NOT placed). Root causes, found by tracing the core and the edition
element by element (see scratch `core-trace.txt` / `ed-trace.txt`):
Italian explanation strings wrap to more lines than the Chinese ones at
column width 422.5, and one extra line can push a box across a column
boundary (P1) or past the page bottom (P6).

1. `content12.py` P1 box item 2, 3 → 2 lines (20 pt / 386.5 px):
   `(intorno al 15 gennaio: arriva il parere)` →
   `(15 gennaio circa: arriva il parere)`. Verb kept.
2. `content12.py` P1 box item 4, 3 → 2 lines:
   `(20 novembre: Jetten chiede il parere a Buma)` →
   `(20 novembre: la richiesta a Buma)`. Recipient kept.
   (Box total 492 → 438; box now ends 1817 ≤ 1828 in col 1, as in core.)
3. `content56.py` P6 gloss, 5 → 4 lines (20.5 pt / 386.5 px):
   dropped `· de leverancier fornitore` and shortened
   `attacco informatico` → `cyberattacco` (standard Italian).
   `leverancier` is still taught in P6-ex §C (word box + key
   `leverancier = fornitore`); the four remaining glosses stay fully
   grammatical. (Gloss total 209 → 180; ends 1543 ≈ core 1544.)
4. `content8.py` P8 keys `lh 1.16 → 1.08` (W50 nl-it precedent, same line).
   Font size unchanged (13.5 pt = 10.125 pt in the PDF).
5. `content8.py` P8 writing bridge, 3 → 1 line (20.5 pt / 422.5 px):
   `Esercizio di scrittura (senza un'unica risposta corretta); vedi il
   testo modello qui sotto.` → `Scrittura: vedi il testo modello.`
   The "no single correct answer" disclaimer is preserved in the H-ex note
   `(esercizio aperto, testo modello qui sotto)` directly below.
   (P8-ex 1000 → 941; photo now places, ends 1253.8, above the 1264 rule.)

Build 2 (run2.log): P1-headline 1408 (= core), P6-main 1544 (= core),
P8-ex 940 with photo placed; P8-keys still overflowed by one key (2589).

## FIX-2 (6 edits, after build 2)

P8-keys `lh 1.08` had pulled 6 of 7 overflowing keys back inside, but the
last key still started at 2546 (needs start ≤ 2531 for end ≤ 2560):
27 keys wrap to 2 lines in Italian vs 5 in the core. Shortened three keys'
notes from 2 lines to 1 (saves 3 × 14.58 ≈ 44 px):

1. `content34.py` Q39–Q42 perfect-tense notes, normalised alike:
   `Il passato prossimo di scrivere/werken/staan/zingen: <form>` →
   `Il passato prossimo: <form>`. The verb is named in the exercise stem
   (`___ (schrijven)` etc.) and the key is the form itself, so nothing is
   lost. Only Q39 tipped to 1 line; Q40/Q41 were already 1 line, Q42
   stays 2 lines — the normalisation is for consistency.
2. `content56.py` Q67 + `content8.py` Q126 (same Lil Kleine note, twice):
   `... in streaming nei Paesi Bassi` → `... in streaming in Olanda`
   (`Olanda` is the common Italian name for the Netherlands, faithful to
   Dutch `Nederland` / Chinese 荷兰). Both tip to 1 line; the parallel
   notes stay identical.

Build 3 (run3.log): zero `!!` warnings. P8-keys 2531 (bottom 2560).

## FIX-3 (1 edit, before render)

`render.py` print PDF name `De-Lucerna-VOL8.pdf` →
`De-Lucerna-VOL8-nl-it.pdf` (W50 nl-it precedent, same pair:
`De-Lucerna-VOL7-nl-it.pdf`). Web PDF `De-Lucerna-VOL8-nl-it-web.pdf`.
The copied core PDFs (`De-Lucerna-VOL8.pdf`, `De-Lucerna-VOL8-web.pdf`)
and the copied core text export (`2026-w51-nl-nl.text.md`) are stale files
in the edition dir; NOT deleted (no-delete rule) — flagged to the
coordinator for removal at insert time.

## FIX-4 (1 edit, after freeze diff)

Freeze diff `--strict-cjk` reported 1 added CJK character per page:
U+3000 (ideographic space). Cause: the fan-out footer had 3 U+3000
separators vs the core's 2
(`De Lucerna　SETTIMANALE OLANDESE VOL.8　TESTI IN OLANDESE　SPIEGAZIONI
IN ITALIANO`). U+3000 is a space, not a Chinese character, but the W51
gate is literal 0 added CJK. Fix in `bslib4.py` line 67 (footer):
the third separator becomes ` · ` (the middot separator already used in
bridges/glosses). All words kept; footer width 838.1 → 833.9 px; gap to
the right-hand page number 861.7 px. After FIX-4: freeze diff
`TOTAL added CJK characters: 0`, rc 0.

## Inherited, not fixed (identical in the core)

- Spill: P2 `lijnnummers IC, ICD en S.` +7.77 px past its rail-box bottom
  — byte-identical in the core (same box, same text, same +7.77 px).
  The text sits in the gap between two rail boxes; core accepted it FINAL.
- Boxtitle OBSERVE: P4 `SPEELRONDE 16: NOG ONBEKEND` +40.5 px (right) —
  inherited from the core (+40.5 px), 0 DEFECT.
- P1's 3 Han characters are the moth logo's non-rendered `<title>`
  (`Lucerna 三色蛾`), identical in the core. Rendered text on P2–P8
  contains 0 Han ideographs; P1 rendered text likewise (the title is
  not rendered text).

## RESUME-2 (2026-12-09 ~02:26–02:45 UTC, second resume builder)

Resumed from the first resume builder's disk state (killed 02:21:54 UTC
by a restart drain after rendering, before gates/self-proofread).
Verified first, re-ran everything, fixed one real error found in
self-proofread (FIX-5 below). Nothing was started over from the core.

### State verified on arrival (all matched the coordinator's 02:23 check)

- text.md 56,549 B, SHA
  `0b52f71d581f4528443e2a48eb7f6816f4e2eb96c8912710d91ccdbded194616`.
- Print PDF `De-Lucerna-VOL8-nl-it.pdf` 20,270,849 B, SHA
  `bd40494d199bc30e38662556fca9179e6f0245720f09f46079833e39cccb916c`;
  web PDF `De-Lucerna-VOL8-nl-it-web.pdf` 1,557,398 B, SHA
  `5ce63d97e8f0ec05180147c8a4aaf37078b9ea1b8f3f8514f1ca61dfc868ff8a`.
- All 8 edition SVGs differ from core-nl's SVGs (hash-compared); all 8
  cards differ from core cards (re-rendered 02:19). No core-named PDFs
  and no core text export remain in the edition dir (coordinator
  deleted them). `assets/` is byte-identical to core's — shared source
  images, kept as build inputs. `__pycache__` is compiled edition code.
- Core SHAs verified at start AND end, unchanged:
  print `d6ae187025557be021eef2a042a2498ac1f2160ca4b8a0f3033dcb733823cf43`,
  web `85b62728126e8d6a0b2bbd7ed3cc46d578187153656b28d1af96403859f331fc`,
  text `aca27485d4ba2f5f6c7c9a3f719fb9c117944285b504d6d316c996e901de1bec`,
  ABSTRACT `ecbe357b6c47e5b7ee698996ee55c1c76cc3201b7153a24b1d756a67a791c296`.
- Q105 (`content7.py:37`) reads `wij + zullen: zullen horen` (ASCII
  colon with a space); fullwidth colon count 0 in text.md and SVGs.
- WEEKLY-KIT.md (11,605 B) and ABSTRACT.txt (530 B) exist; re-verified
  (ABSTRACT content correct: Italian single line, no ASCII double
  quotes, masthead + target + A2–B2 + 150 exercises).
- No FIX-LOG resume entry and no `proofread-round1-self.md` existed
  (both now written by this resume).

### Re-run before FIX-5 (all on the first resume builder's render)

- `run.py` (run6.log): TOTAL 150, 0 `!!`, no overflow; SVGs reproduced
  byte-identically (hash-compared before/after).
- `dump_reg.py` + `export_text_fanout.py`: text.md re-exported
  byte-identically (same SHA `0b52f71d…`); export log identical to
  build-1 and resume-1 logs.
- freeze baseline 8/8 byte-identical, rc 0; freeze diff `--strict-cjk`
  TOTAL added CJK 0, rc 0 (Latin 457, expected translation layer).
- p8 extract 150/150; compare CLEAN, keydiff=[137, 138].
- occlusion selftest OK, 0 flags, NEW vs core 0.
- boxtitle 0 DEFECT, 1 OBSERVE (inherited P4 +40.5 px).
- spill 1 SPILL (inherited P2 `lijnnummers IC, ICD en S.` +7.77 px),
  76 OBSERVE.
- three-way check identical to resume-1 (147/150 vs core; 149/150
  registry vs printed, only Q150 ✓ exception; 64/64 keys accounted for).
- D2: rendered Han 0 on all 8 pages, 0 mixed CJK↔Latin elements;
  footer U+3000 separators render as separate `<text>` elements
  (x=178.3, 483.0); `svglib.py` diff vs core is only the 16-line D2
  insertion. P8 true last keys baseline 2555.16 (gap 40.8 px to footer
  hline 2596); P8 min font 13.5 SVG units = 10.125 pt.
- Web PDF slimmed with `flate_to_jpeg.py` q80 (8 images swapped,
  1,557,398 → 430,817 B); text layer identical print vs web.

## FIX-5 (1 edit, during self-proofread — the only content change of RESUME-2)

`content34.py:126` P4 darts paragraph: `José Marquês` →
`José Marques`. PDC official 2026/27 round-one schedule (pdc.tv,
2026-12-01) lists `(6) Michael van Gerwen v Jose Marques`, Friday
18 December evening session; accent-preserving outlets (dartano.app,
morningdutch.com, pubdartsmanager.com) all write "José Marques".
"Marques" is the Portuguese surname; "Marquês" is the common noun
"marquis". The other two ties in the paragraph, the tournament dates
(11 Dec – 3 Jan), the Littler–Kist opener and the 18 Dutch players
all check out exactly against the PDC schedule. Core untouched (this
is the edition's only deliberate divergence from core article text);
1 occurrence, applied by `scratch/fix5.py` with count assertion.
`run.py` run7.log is byte-identical to run6.log (zero reflow,
P4-feature still ends 1511); only `p4-sport.svg` changed, the other
7 SVGs byte-identical; only the p4 card changed.

### Re-render + full re-gate after FIX-5 (final render)

- Render driver `render-driver-resume2.sh` (lock claimed 02:33:08Z,
  released owner.txt-only 02:36:29Z; the stale-owner.txt case from the
  task brief no longer applied — the lock had passed to other agents
  and was claimed normally after it freed). `render.py` rc=0,
  `webpdf.py` rc=0.
- Web PDF slimmed again with `flate_to_jpeg.py` q80 (8 images,
  1,557,353 → 430,772 B); text layer identical to the unslimmed web
  and to print; "Marquês" 0 / "Marques" 1 in the web text layer.
- run.py TOTAL 150, 0 warnings (run7). freeze diff `--strict-cjk`
  TOTAL added CJK 0, rc 0. p8 extract 150/150, compare CLEAN,
  keydiff=[137, 138]. Occlusion 0 flags, NEW 0. Boxtitle 0 DEFECT,
  1 OBSERVE (inherited). Spill 1 SPILL (inherited P2), 76 OBSERVE.
  Three-way identical. pdftotext print vs shipped web PDF identical,
  54,134 bytes. style_check rc=0 (P8 min font 10.12 pt, paper
  #fbfaf6 present, VOL.4/5 count 0, CJK 0 in visible text, badges 144,
  no mismatches; "fills outside palette" list identical to the core's
  — chart/photo colours). pdf_edge_scan 8 pages clean, 0 TOUCH,
  0 NEAR. D2 re-run: rendered Han 0, 0 mixed elements, P8 baseline
  2555.16, min font 13.5.
- Self-proofread: full read of text.md (1355 lines) + all 8 cards
  viewed; see `proofread-round1-self.md`. Verdict CLEAN (FIX-5 fixed,
  one checked non-issue). This is a SELF check, NOT FINAL.

### Final SHAs (shipped)

- Print PDF `De-Lucerna-VOL8-nl-it.pdf`: 20,270,796 B, sha256
  `ec36881e620c0d17b5be4307b4d63c4e2e85eaa75e04efaa2af0d40ec415e354`
- Web PDF `De-Lucerna-VOL8-nl-it-web.pdf` (slimmed, q80):
  430,772 B, sha256
  `64110da280115054fde732cadb2a201634e3745c093ce71b352404302f465e21`
- `2026-w51-nl-it.text.md`: 56,548 B, sha256
  `883674f12f21a9940056d93deb89ee218d74c8e1b2c022438caaf1089f64dad1`
- `ABSTRACT.txt`: 530 B, sha256
  `8b1990b4acc2d9019f653d0ee8dd08f381b2900717bca6e77a633ecdfc0875ae`
- Unslimmed web PDF kept as scratch backup only
  (`scratch/.../De-Lucerna-VOL8-nl-it-web-unslimmed-backup.pdf`);
  not shipped.
