# Proofread round 1 (self-proofread) — 2026-W52 es-it (VOL.9)

Self-proofread by the fan-out builder. This is NOT an independent proofread and
does NOT certify FINAL; an independent proofread round is still required.

## What was read / checked

- Full edition text `2026-w52-es-it.text.md` read through in chunks, including
  all 150 registry answer notes on P8.
- Italian furniture/glosses present throughout; Spanish article text, stems,
  keys, model text, bylines, TO-FILL slots and 29-N wording frozen verbatim
  except the designed translation-layer exceptions (Q137/Q138 keys + note,
  Q139/Q140 Italian stems, Q150 registry key/printed note).
- Modality: `se plantea regalar de segunda mano` rendered `pensa di regalare
  usato` / `pensa di regalare di seconda mano` — not strengthened to
  decide/want.
- Deadlines: `entro cinque giorni`, `Riscossione entro il 22 marzo 2027`
  (`entro` includes the stated day).
- Italian preposition+article contractions checked (e.g. `a pagina 8`,
  `di pagina 2`, `in tutta la Spagna`, `nelle Baleari`, `dell'Epifania`,
  `della Vigilia`, `alle 21:00`).
- Italian number format in the explanation layer: dot thousands, comma
  decimals (`400.000`, `8,6%`, `42,7%`, `70,4%`, `24,6%`, `15.304`, …).
- Dates/weekdays verified with `date -d` (Europe/Rome): 2026-12-21 Mon,
  22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon, 31 Thu;
  2027-01-01 Fri, 01-02 Sat, 01-05 Tue, 01-06 Wed, 03-22 Mon.
  Italian forms `lunedì, martedì, mercoledì, giovedì, venerdì, sabato, domenica`.
- TO-FILL: all 10 core slots present verbatim (whitespace-normalized), unfilled.
- Golden sentences: 8/8 core quoted sentences occur exactly 2× (body + P7).
- Registry vs core: 150/150, level/page diffs none, key diffs [137, 138, 150]
  by design. `p8.py compare` CLEAN, keydiff [137, 138].
- Q150 prints with check mark and Italian model-text note; model text 89 words.
- 29-N: `no imprime escaños por partido como resultado oficial` present;
  no party seats printed as official results.

## Fixes made from this round

- Note 14: `Cabalgata il 5 gennaio nel pomeriggio` →
  `Sfilata dei Re Magi il 5 gennaio, pomeriggio` (native Italian).
- Note 80: `Campioni diversi: numeri non fondibili in una media` →
  `Campioni diversi: non si fondono in una media` (awkward wording).
- Visual card inspection (all 8 cards): P1 top strip collided with the date
  line → shortened to `CADA SEMANA EN ESPAÑOL　LO SPAGNOLO DEGLI SPAGNOLI`;
  P2 exercise bridge orphaned across columns → one line
  `Leggi pagina 2 e scegli la risposta giusta.` Rebuilt and re-rendered;
  P1/P2 re-inspected clean. P3–P8 cards clean on first inspection
  (masthead badge/kicker, boxes, P7 quotes/errors/word/letter/preview,
  P8 exercises, swan-pen image/caption, answers, footer clearance).

## Gates re-run on final artifacts

- Build TOTAL 150, MODELO 89, 0 FLOW OVERFLOW / HEAD TOO WIDE.
- `checks.py` PASS (8 SVGs, badge ×1, footer ×8, TO-FILL 10, CJK ideographs 0,
  ABSTRACT one line, no ASCII double quotes).
- Occlusion 0 flags (NEW vs core 0); boxtitle 0 DEFECT/0 OBSERVE/0 marginal;
  spill 0 SPILL (163 OBSERVE).
- PDFs 8 pages each; `pdftotext` print vs web byte-identical (54,651 B),
  `-layout` byte-identical; web text layer real.
- style_check: paper `#fbfaf6`, CJK visible 0, badges 138 mismatches none,
  P8 min font 10.12pt. Edge scan 0 TOUCH / 0 NEAR.
- q80 image compression page-weighted render difference ≤0.0005
  (print max 0.000219; web max approx. 0.000474); no q85 fallback.

## Observations

- Note 13 (`Per la maggior parte, ultimo giorno martedì 22`) relies on the
  school-calendar context of its stem; acceptable.
- P4 box subtitle `Si corre` is terse (shortened to fit the box title);
  acceptable.
- `svglib.py` retains CJK in comments/docstring only (not rendered);
  PDF CJK font subsets serve only U+3000/full-width punctuation.
- Independent proofread still required before any FINAL certification.
