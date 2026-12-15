FINAL — 2026-W52 es-it (VOL.9) independent proofread, round 3 (post-fix)

Independent proofreader (fresh, sceptical). Read in full: SOP
(`/home/hatch/workspace/weekly-direct/SOP.md`), repo AGENTS
(`/home/hatch/workspace/weekly-git/AGENTS.md`), proofreader brief
(`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/brief-proofreader.md`),
FIX-LOG.md, WEEKLY-KIT.md, round-2 report, and the full edition text against
the frozen Spanish core text (full line diff). All 8 cards visually inspected
page by page. Mechanical gates re-run by me, not taken from the KIT/FIX-LOG.
No source file modified; no insert/commit/push; weekly-direct untouched.

## Verdict

FINAL — one complete proofread round, zero findings.

## Round-2 six findings + same-class sweep: all truly fixed

1. Note 29 now `Debutto dello spot: 6 novembre` (old `Prima dello spot` absent).
2. P7 golden-sentence gloss now `Per presiedere al primo scrutinio servono
   176 voti, maggioranza assoluta di 350`, matching the P6 box
   `176 voti al primo scrutinio`.
3. Note 79 now `56% pensa di regalare usato, contro 54% nel 2025` —
   modality and object both preserved, consistent with P5 box / notes 65, 128.
4. Note 82 and P5 box both now `va ancora in negozio fisico`.
5. Note 92 now `Gruppi parlamentari entro cinque giorni dalla costituzione`
   — inclusive deadline with its anchor.
6. P1 gloss `el décimo, decimo del biglietto intero`; note 145
   `un décimo = un decimo del biglietto intero`.
- Sweep verified in print: P1 prizes box `(per décimo)`, figures box
  `(a décimo)`, note 146 `20 euro a décimo` (no `a biglietto` remains);
  P5 boxes `18–24 anni, idee dai social`, `IA in qualche fase dell'acquisto`,
  `budget medio dei giovani`, `regalerà abiti o accessori`;
  P2 sample `(campione di sette città, fine novembre, non nazionale)`;
  note 13 `La maggior parte delle scuole chiude martedì 22`;
  P4 gloss and note 52 `la giornata di campionato`.

## Full round checked clean

- **Four SHA**, recomputed by me, match assignment + KIT + FIX-LOG exactly:
  text `a32f37b6d727ce31f3d3f72eeb28da176297eedfdc2f938982bb3d3d60caf3e5`
  53,859 B; print `240a1eb1499bc9055dc97f08d5d0a51eedd930d17738c52fcae172ff12ba3a8a`
  461,262 B; web `cf32af22a964888a16c1886e6ab843fbce94d3bfa772b190b4b33c36402fe09a`
  278,121 B; ABSTRACT `a17a541ffe1f6494189c6624c13568425bc673a5fd6e290886c5859e8754c110`
  239 B (unchanged).
- **Spanish core frozen**: full core↔edition text diff shows only the Italian
  explanation layer changed, plus the designed exceptions (Q137/Q138 Italian
  keys + `Cfr. l'originale.`, Q139/Q140 Italian stems with Spanish keys,
  Q150 note). Bylines, stems, keys, model text (89 words, recounted),
  TO-FILL slots and 29-N wording verbatim. El Gordo 12-22 and new Cortes
  12-23 as in core; no party seats printed as official
  (`no imprime escaños por partido como resultado oficial` present).
- **Italian layer, sentence by sentence vs core**: no shorten-dropped
  qualifier that changes meaning; scope/denominator preserved (56% of
  respondents thinking of giving used, 42,7% of 18–24, 73% physical shop,
  17 fresh foods / seven-city non-national sample, 176 of 350);
  modality not strengthened (`se plantea` → `pensa di regalare`);
  deadlines inclusive with anchors (`entro cinque giorni dalla
  costituzione`, `Riscossione entro il 22 marzo 2027` for a deadline ending
  that Monday, `fino al 31 dicembre`); first-vs-sequence correct
  (`primo scrutinio`, `prima uscita`, `Debutto dello spot`); tenses kept
  (`scriveremo`, `regalerà`, `sarà estratto`); Italian number format
  throughout the layer (dot thousands, comma decimals: `400.000`,
  `15.304`, `8,6%`, `42,7%`, `70,4%`); preposition+article and partitive
  correct (`a pagina 8`, `l'articolo di pagina 3`, `nelle Baleari`,
  `dell'Epifania`, `sale in media dell'8,6%`; no `con dei` class error);
  0 CJK ideographs in visible text, no residual other-language explanation.
- **Golden sentences / And-you / preview**: all 8 quoted sentences occur
  exactly 2× (body + P7, whitespace-normalized), glosses keep their
  qualifiers (per décimo, tutta la Spagna, 6 novembre, ultima dell'anno,
  per poco, primo scrutinio, netti); And-you glosses complete on P2–P5;
  VOL.10 preview header glossed, Spanish body frozen.
- **150 exercises**: numbering continuous 1–150, answers re-verified against
  stems/body (incl. 176/350, 400.000−40.000=360.000, 20% = 72.000, net
  328.000; second prize net 108.000 = 125.000−17.000); levels/pages
  unchanged vs core. P8 note-set equal to core (see p8 gate below).
- **TO-FILL 10**: all 10 core slots present verbatim (whitespace-normalized
  list identical to core), unfilled, matching KIT.
- **ABSTRACT.txt**: single Italian line, no ASCII double quotes, names
  La Lucerna / spagnolo / El Gordo / nuove Cortes / Liga / regali di seconda
  mano / 150 esercizi / A2–B2 / risposte; topics real.
- **Headers vs core**: section headers carry the core Spanish title plus the
  Italian gloss (VIDA/VITA, CULTURA/CULTURA, DEPORTE/SPORT,
  JUVENTUD/GIOVANI, A FONDO/APPROFONDIMENTO, LENGUA/LA LINGUA,
  EJERCICIOS Y RESPUESTAS/ESERCIZI E RISPOSTE); masthead badge and footer
  state Spanish texts / Italian explanations on all 8 pages.
- **KIT** is this edition's own (es-it, VOL.9); its counts re-measured:
  150 exercises, model 89 words, TO-FILL 10, SHA/byte lists match disk.
- **Dates/weekdays** verified with `date -d` (Europe/Rome): 2026-12-21 Mon
  … 12-27 Sun, 12-28 Mon, 12-31 Thu, 2027-01-02 Sat, 01-05 Tue, 01-06 Wed,
  03-22 Mon — all match printed Spanish and Italian weekday names.
- **Cards (8/8 visually inspected)**: no overlap, clipping, covered text or
  footer intrusion; box titles fit inside their boxes; header right edges
  and exercise-instruction right ends clear of the page edge; images and
  captions match (Teatro Real 1890 engraving P1, bombo illustration P3,
  camera illustration P5, medieval book of hours P7, swan pen P8);
  fixes visible on P1/P2/P4/P5/P7/P8.

## Gates re-run by me

- `occlusion_audit.py` (venv python, edition svg dir, `--core` core svg dir,
  no `--selftest` flag; built-in selftest ran OK): **0 flags**, NEW vs core 0.
- `boxtitle_check.py`: 47 titles, 329 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal (box-title and body-line ink inside box edges).
- `spill_sweep.py`: 38 boxes, 164 candidates, 0 SPILL, 164 OBSERVE.
- `pdf_edge_scan.py`: 8 pages, 0 TOUCH, 0 NEAR (min ink distance to any
  edge ≥ 41.0 pt).
- `p8.py compare` vs core: CLEAN, 150/150 noted both sides, missing=[],
  extra_count=0, uncertain=[], keydiff=[137, 138] as designed.
- `freeze.py diff` core vs edition: added CJK 14, all U+3000; added Latin
  strings 472 — matches KIT.
- PDFs: print and web both 8 pages, 1462.5×2025 pts; `pdftotext` print vs
  web byte-identical (54,773 B each), `-layout` also byte-identical — real
  text layer in the web PDF.
- Freshness: SVGs 21:28–21:29, text 21:29, cards 22:41–22:42, PDFs 22:44
  (UTC, 2026-12-14) — cards and PDFs postdate the final sources.

## Findings

None. Zero problems in this complete round.
