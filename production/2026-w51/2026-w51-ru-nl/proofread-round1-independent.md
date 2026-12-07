# Independent proofread — round 1 — 2026-w51-ru-nl

Proofreader: independent round-1 (fresh check; builder's `proofread-round1.md` was
read only after the checks below were run, and no conclusion was taken from it).
Date: 2026-12-07. Scratch:
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ru-nl-dec07/`
(`build-copy/`, `run.log`, `gates.log`, `check_core.log`, `occlusion.log`,
`boxtitle-ed.log`, `boxtitle-core.log`, `spill.log`, `freeze-diff.json`,
`freeze-diff.log`, `freeze-baseline.log`, `p8-compare.log`, `junction.log`,
`junctions.json`, `junction-crops/`, `card-half/`, `textmd-diff.txt`,
`added-lines.txt`, `freeze-removed.txt`, `freeze-added-latin.txt`).
All Python gates/tools run with `tools/venv/bin/python`. `run.py` was run only
in the scratch copy, never in the edition directory. No edition file was
modified (edition mtimes still 2026-12-07 19:01–19:06; only the pre-existing
`FIX-LOG.md`/`WEEKLY-KIT.md`/`proofread-round1.md` at 19:20–19:21 predate this
round). No commit, no push.

## 1. Target layer (Russian) vs core-ru — byte parity

- `run.py` in scratch copy: rc=0, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE,
  TOTAL 150; by level A2 41 / B1 84 / B2 25; by page 10/18/18/18/18/18/12/38;
  model essay 86 words — all identical to the core/KIT.
- Scratch re-run SVGs are byte-identical to the edition SVGs and to
  `WEEKLY-KIT.md` §5, all 8 hashes (e.g. p1 `123eb743…`, p8 `ae3d5fe4…`).
- `freeze.py baseline` on core-ru: 8/8 SVGs byte-identical, core integrity
  re-verified (shipped core SVGs unchanged by the run).
- `freeze.py diff` core vs edition: added CJK only U+3000 (50 total —
  see Observation O1 re the KIT's "51"); added Latin strings 392, all
  scanned individually — Dutch only, 0 Spanish, 0 English (accents found
  are Dutch `één`/`vóór`); removed strings 666 entries, longest 18 chars,
  all explanation-layer fragments (Russian gloss/note words, P8 key-line
  fragments such as `22. 9 000 — 9 000 ` whose key is unchanged and whose
  Dutch note is appended) — no article sentence removed.
- `2026-w51-ru-nl.text.md` vs core text: 376 removed / 376 added lines,
  all explanation layer. Exercise stem+key parity parsed for 130 exercises:
  only ex. 150 differs, and only in its parenthetical note
  (`(открытое задание, образец ниже)` → `(Open opdracht, voorbeeldtekst
  hieronder)` — the note is explanation layer; stem and key identical).
  Ex. 71 key `трилогия` confirmed in both text files and on P8.
  No plain-body article paragraph changed.
- Palladium sentence (P6, `content56.py:130`, `text.md:469`, P6 card col 1,
  both PDFs 1× each): «О работе сообщили 2 декабря: она вышла в журнале
  Nature Communications 11 сентября.» — byte-identical to core-ru.
  Old sentence «Работа вышла 2 декабря…»: 0 hits in edition sources,
  text.md, SVGs, print PDF and web PDF.
- P5 box title 24 pt: SVG `font-size=24`, bold 700, at x=1735.0/1853.3,
  y=738.5 — identical to core (see §4).
- Assets (`assets/`) byte-identical to core (`diff -rq` clean), incl. the
  P7 Pushkin portrait (its band-crop cutting the top of the head is core
  geometry, unchanged).

## 2. Explanation layer — Dutch only, correct

- Full read of all 376 added lines in the text.md diff (glosses, notes,
  instructions, furniture, P7 clinic, P8 keys/notes, disclosure):
  correct idiomatic Dutch throughout, e.g. `Valieva is de Rattenkoningin`,
  `de ijsbaan en de ski's`, `«Метель» komt van «мести»: de sneeuw veegt
  als met een bezem`, `Masja is studente`, `huurschaatsen`,
  `het voltooide aspect`, `de datief`, `Zie de voorbeeldtekst in deel H
  op deze pagina (86 woorden)`.
- No Spanish words anywhere in edition sources, text.md or SVGs (grep for
  `palabras|ejercicio|respuesta|…` → 0 hits; the FIX-LOG §1 Spanish remnant
  `palabras` is gone). No English in the Dutch layer (only `## Page N`
  export headers, same as the core export). No `December`, no VOL.7 residue.
- `ABSTRACT.txt`: Dutch, one line, week `14 tot 20 december 2026`,
  levels A2/B1/B2, `150 oefeningen met antwoorden en uitleg in het
  Nederlands`, practice framing, no ASCII double quotes. Matches the W50
  ru-nl abstract pattern (week dates correct for W51).
- P7 disclosure (card, right column): «Er zijn geen echte brieven
  binnengekomen: hier zijn voorbeelden van de redactie. De belofte geldt
  voor VOL.9.» — correct Dutch, matches the text.md line.
- P7 quotes: 8/8 with Dutch summaries + `Страница N` page tags (gates
  check). Furniture Dutch throughout: `IN DE MEDIA`, `INHOUD`,
  `HET WOORD`, `SNELQUIZ`, `DE WOORDEN VAN DE WEEK`, `OEFENINGEN VAN
  PAGINA n`, `Pagina n van 8`, footer `RUSSISCH WEEKBLAD VOL.8 …
  UITLEG IN HET NEDERLANDS`.

## 3. Geometry — occlusion, cards, P8 baseline

- `occlusion_audit.py --selftest` on the edition SVGs: 0 flags (selftest
  OK, all 6 planted classes fired on controls).
- `gates.py` (scratch copy): 17/17 PASS, rc=0 (footer VOL.8, TO-FILL == 10,
  P1 top-strip gap 74.0 px ≥ 40, same-baseline collisions 0, page-frame
  crossings 0, min margins L/R/T/B = 47.0/7.7/35.0/32.0, P6 chart labels
  34/27/21/18% coverage 0.0, gloss items 21, P7 quotes 8, readers-corner
  disclosure, images+credits 3/3, P7 quotes clear of preview box 2372.67,
  headline 42 chars ≤ 56).
- `check_core.py` (scratch copy): rc=0 — GOLDEN 8/8, gloss fails 0,
  orphan line-starts [], same-baseline collisions 0.
- All 8 cards visually inspected at half scale (1950×2700 PNGs in
  `cards/`): no occluded text, no overflow, no orphaned line-break words.
  P1 masthead/headline/lead, P2 words list, P3/P4 tables with TO-FILLs,
  P5 «КТО ЕСТЬ КТО» box, P6 chart + calendar strip, P7 three language
  columns + quotes + disclosure, P8 test + full key table — all clean.
- P8 last key baseline, measured three independent ways (NOT the flow
  cursor 2346):
  - edition SVG `p8-test.svg`: last key baseline y=**2546.33** (`tijd`,
    x=538.5, size 13) — identical baseline in the core SVG (`время`,
    y=2546.33);
  - print PDF via PyMuPDF p.8: `tijd` span bottom 2549.77 px → baseline
    ≈2546.5 px (descent ≈3.3 px);
  - rendered P8 card pixel probe: last dark row in the keys band
    (y 2400–2595) is y=**2547** (the descender of `tijd`); core card 2548.
  All inside the 2560 guide; footer hline 2596 is ~49 px clear.
  P8 min font 9.75 pt (PyMuPDF spans, matches core).
- P5-ex cursor-vs-ink note (KIT): pixel probe on the P5 card confirms
  last ink row in the exercise area y=2561, footer hline 2596 — 35 px
  clear; the 2594 flow cursor is bookkeeping overshoot, not ink.

## 4. boxtitle_check.py + spill_sweep.py

- `spill_sweep.py`: 0 SPILL, 203 OBSERVE, rc=0.
- `boxtitle_check.py` on the edition: P1 `[BODY] 2026 ` +16.7px OBSERVE
  (inherited from core +16.7px) and P5 `[TITLE] КТО` +40.3px, which the
  tool labels DEFECT via its `regression vs core (core -78.0px)` line.
  That regression line is wrong — verified directly, not trusted:
  (a) `boxtitle_check.py` run on core-ru itself flags the identical
  P5 `[TITLE] КТО` +40.3px and P1 `[BODY] 2026 ` +16.7px;
  (b) the SVG elements are byte-identical in edition and core
  (P5 title: x=1735.0/1853.3, y=738.5, size 24, bold 700; P1 `2026 `:
  x=1757.8, y=92, size 17);
  (c) full-res crops of the P5 title from the ED and CORE cards are
  byte-identical images (same sha256).
  The title overhangs its cream box onto white paper but stays inside the
  page (ink ends x=1902.3 < 1950) and collides with nothing. Inherited
  core geometry — observe, do not fix, per the W50 precedent and the task
  brief. No other DEFECT in either run.

## 5. D2 — Russian↔Dutch junctions (own enumeration, not the builder's)

- Own SVG probe (adjacent same-baseline run pairs, advance-width gaps via
  the edition's `svglib.text_w`): 462 cross-script junctions total.
  Direct letter-to-letter junctions (Cyrillic letter immediately followed
  by a Latin letter or vice versa, no punctuation/space between): 101,
  tightest advance gap **3.53 px** (`читаю | Lucerna:` on P8) — a normal
  word space. Next tightest are the repeated `редакции | Lucerna` footer
  brand lines at 4.15 px, inherited from the core.
  The 130 sub-0.5 px gaps are all punctuation/space-mediated
  (`. —`, `»`, `? A.`, `XVIII ` + space) — advance boxes nearly touch
  but the glyphs are separated by the punctuation glyph itself.
- Visual check at 3× on the rendered cards: tightest direct junction
  (`читаю Lucerna:`, P8 y=749.2) and the −0.04 px case (`XVIII века`,
  P3 y=369.9) both show a clean space, no touching glyphs.
  Corroborated by gates/check_core same-baseline ink collisions = 0 and
  occlusion audit 0 flags. **0 real D2 defects.**

## 6. P8 keys, PDFs, freeze, TO-FILL

- `p8.py compare` core vs edition (`--total 150`): CLEAN — 150/150 noted
  in each, missing=[] extra_count=0 keydiff=[].
- Independent key-order check on the edition P8 SVG: key numbers 1–150
  present, sequential, no duplicates, no gaps.
- `pdftotext -layout` print vs web: byte-identical, 111,494 B each;
  8 pages each; old palladium sentence 0×, new sentence 1× in both.
- `freeze.py baseline` (core reproduction): 8/8 (§1).
- TO-FILL: 10 occurrences in the edition text.md and in the gates count,
  same 10 as the core (Grand Prix Final, First Channel Cup ×3 + closing
  para, KHL derby, «Ёлки 13», Moscow weather, «Щелкунчик» Navka show) —
  all carried over verbatim, none filled.
- `dump_cjk.py`: only U+3000 separators. The other CJK characters in the
  SVGs (`色/蛾/三`) are the moth brand-mark `<title>Lucerna 三色蛾</title>`
  in the P1 logo, present identically in the core — not text.

## Observations (not issues)

- **O1 — KIT count:** `WEEKLY-KIT.md` says added CJK is "U+3000 (51)".
  Fresh `freeze.py diff` and a direct count both give **50**
  (edition 105 − core 55). KIT miscount only; the product is unaffected
  (added CJK is U+3000 only either way). Suggested fix: correct the KIT
  number to 50.
- **O2 — `%` spacing in the text export only:** the edition text.md notes
  read `(27 %)` / `(18 %)` (ex. 86/87) while the rendered P8 key lines
  read `27%` / `18%` (matching the core). Cosmetic export-only
  inconsistency; the rendered edition is correct and the key values are
  right. Not flagged as an issue; fix optionally by aligning the map note
  to `27%` / `18%` in a future touch-up.
- **O3 — inherited core geometry, observed not fixed:** P5 `КТО` title
  +40.3 px past its cream box edge, P1 `2026 ` +16.7 px, P7 Pushkin
  portrait band-crop cutting the top of the head — all byte-identical to
  the FINAL core (verified by tool runs on the core itself, SVG element
  comparison, and identical card crops). Per the W50 precedent and the
  task brief, these are observations, not defects, and were not "fixed"
  in this fan-out.

## Verdict

**Verdict: FINAL — 0 issues.**
