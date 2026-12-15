# Proofread round 1 (self) — 2026-w52-nl-it, VOL.9

Takeover self-check, 2026-12-14. NOT independent proofread; does not
certify FINAL. Ready for independent proofreader.

## Scope read
- All 257 translation-map entries (Chinese explanation -> Italian)
  read against the core strings, plus FIX-1/FIX-2/FIX-3 shortenings.
- Full `.text.md` (1,427 lines) skimmed page by page; all 8 cards
  viewed at full size; P8 crop compared with core card.
- Registry vs core: 150/150, levels/pages identical, keydiff only
  137/138 (NL->IT keys) + 150 (open-task label); stems 139/140
  Italian with Dutch keys frozen.
- Dates/weekdays verified with `date -d` (TZ=Europe/Amsterdam):
  21 Mon, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon, 31 Thu,
  15 Tue, 20 Sun, 23 Wed, 2027-01-04 Mon — all match print.

## Findings fixed in takeover
1. Footer case deviated from tables.json Italian furniture template:
   `Testi in olandese　Spiegazioni in italiano` ->
   `TESTI IN OLANDESE　SPIEGAZIONI IN ITALIANO` (bslib4.py and the
   scratch export stub, which hardcodes the footer).
2. Italian parenthetical glosses lacked the space before `(` (core
   Chinese full-width convention carried over): P1 cijfers box x4,
   P5 ZO DOE JE MEE x4, P6 VUURWERK box x2 (+ `)—` -> `) —` x2).
   Rebuilt: run.py zero warnings, all gates re-run green, re-rendered.

## Checked, no change
- Deadline semantics: `Vacanze di Natale fino al 3 gennaio compreso`
  (tot en met), `ingresso dalle 16:00` (vanaf), `dai 12 anni in su`,
  `fino al 3 gennaio` (darts), `entro` not used ambiguously.
- Tense: `Il Senato ha votato ... il 15 dicembre` matches core past
  tense `stemde` (issue week starts 21 Dec); outcome stays TO-FILL T2.
- Modal strength kept: `sono ancora permesse / sono vietati`,
  `niente biglietto serale il 31 dicembre` (Falso note correct:
  no evening ticket that day).
- Ordinals/sequence: 16ª giornata, 23ª volta, 28ª Top 2000,
  8ª puntata; `sale dal 98° al 10° posto`, `+88 posti`.
- Partitive/prepositions: no `con dei/delle` constructions;
  `grigliare a tavola in padelline`, `pane natalizio con frutta e
  pasta di mandorle` read natively.
- Number format in Italian layer: ordinals with ª/°; Dutch core
  thousands dots (25.200, 3.000) frozen as core layer.
- TO-FILL: 9 printed markers verbatim in text.md and SVG
  (T1, T2 x2, T3 x2, T4, T5, T6, T7); none filled, none invented.
- Captions/credits kept Dutch incl. `publiek domein` (W51 nl-it and
  W52 nl-en precedent: captions+credits are core layer).
- P8 model-text last line sits above the photo, identical geometry
  to core card (crop compared); occlusion 0 flags.
- ABSTRACT.txt: Italian, single line, no ASCII double quote, 527 B.

## Verdict
Self-check clean after the two fixes above. Independent proofread
still required before FINAL/insert.

## Takeover 2 addendum (2026-12-14)
Full text.md re-read page by page (1,427 lines) and all 8 re-rendered
cards viewed: no new findings. Italian checks re-verified by grep:
no `entro`, no `con dei/delle`; ordinals 16ª/23ª/28ª/8ª and
`dal 98° al 10°`; P6 fireworks box parenthetical spaces present.
TO-FILL 9 markers verbatim. Still self-check only; independent
proofread required before FINAL/insert.
