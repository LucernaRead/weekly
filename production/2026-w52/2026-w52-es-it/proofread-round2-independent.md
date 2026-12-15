NOT FINAL — 2026-W52 es-it (VOL.9) independent proofread, round 2

Independent proofreader (fresh, sceptical). Read in full: SOP
(`/home/hatch/workspace/weekly-direct/SOP.md`), repo AGENTS
(`/home/hatch/workspace/weekly-git/AGENTS.md`), proofreader brief, edition
WEEKLY-KIT.md / SYNC-LOG.md / proofread-round1.md, and the full edition text
against the frozen Spanish core text (line diff). All 8 cards visually
inspected. Mechanical gates re-run by me, not taken from the KIT. No source
file modified; no insert/commit/push; weekly-direct untouched.

## Verdict

NOT FINAL — 6 findings in the Italian explanation layer (below). Everything
mechanical is green; the findings are semantic (modality/scope/qualifier loss
and two mistranslations), so a fix + rebuild + a fresh full round is required.

## Findings

1. **P8 note 29 — mistranslation.** Printed: `29. B — Prima dello spot:
   6 novembre`. Core stem: «El anuncio «Corazonada» se estrenó el… B. 6 de
   noviembre» (core gloss: 广告11月6日首映). Italian `Prima dello spot` reads
   "before the advert", not its premiere. Should be e.g. `Debutto dello
   spot: 6 novembre` / `Prima uscita dello spot: 6 novembre` (cf. note 37
   `estreno = prima uscita`, which is correct).

2. **P7 golden-sentence gloss — mistranslation.** «Para presidir en la
   primera votación hacen falta 176 votos…» glossed `Per presiedere al
   primo voto servono 176 voti…`. `primo voto` = first vote cast;
   `primera votación` = first ballot/round. The edition itself has it right
   on P6 (`176 voti al primo scrutinio`). Should be `alla prima votazione`
   / `al primo scrutinio`.

3. **P8 note 79 — modality/object weakened.** Printed: `79. Verdadero —
   56% pensa all'usato, contro 54% nel 2025`. Core: «El 56 % se plantea
   regalar de segunda mano» (考虑二手礼物). `pensa all'usato` ("thinks
   about used goods") drops *regalar*; the edition's own correct rendering
   elsewhere is `pensa di regalare usato` (P5 box, note 65) and `pensa di
   regalare di seconda mano` (note 128). Note 79 should match.

4. **P8 note 82 + P5 box — scope qualifier dropped.** Printed: `82. Falso —
   73% va ancora in negozio (OBS)`; P5 box `(OBS: va ancora in negozio)`.
   Core: «el 73 % sigue yendo a la tienda física» (仍去实体店), in explicit
   contrast with online buying (P5: «la tienda física sigue llena: el 73 %
   compra también en persona»). Italian `in negozio` alone loses the
   physical-vs-online distinction the figure exists to make. Should be
   `va ancora in negozio fisico` / `nei negozi fisici`.

5. **P8 note 92 — deadline anchor dropped.** Printed: `92. B — Gruppi
   parlamentari entro cinque giorni`. Core gloss: 议会党团成立后五天内组建;
   body: «Constituidas las Cortes, los grupos parlamentarios se forman en
   cinco días». `entro cinque giorni` is correctly inclusive, but *from
   when* (the constitution of the Cortes) is missing, so the deadline is
   unanchored. Should be e.g. `entro cinque giorni dalla costituzione`.

6. **P1 gloss + P8 note 145 — `décimo` unexplained.** P1: `el décimo,
   biglietto`; note 145: `un décimo = un biglietto della lotteria`. Core
   gloss: 彩票（十分之一张） — a décimo is one tenth of a full ticket, which
   is the whole point of the word and of sharing it. Bare `biglietto` does
   not explain it to an Italian reader. Should be e.g. `biglietto (un
   decimo del biglietto intero)`.

### Observations (not counted as findings)

- P1 top strip `CADA SEMANA EN ESPAÑOL　LO SPAGNOLO DEGLI SPAGNOLI`:
  Spanish half carries "weekly", Italian half drops core's "读西班牙人正在
  读的" (the Spanish Spaniards are reading); acceptable as a bilingual
  masthead strip, no collision on the card.
- P4 box subtitle `Si corre` (for CORRER EN NAVIDAD) and P1 `In cifre`,
  `Sommario`, P7 `LA PALABRA / della settimana`: terse/fragment Italian
  subtitles, but the full Spanish header stands beside each and the box
  content matches; acceptable shortening, consistent with KIT layout fixes.
- P2 sample gloss `(campione di sette città, fine novembre)` drops core
  gloss's 不是全国统一价 caution; P5 glosses drop `de 18 a 24 años`,
  `joven`, `de la compra` and render `ropa o complementos` as `abiti e
  accessori`. In each case the adjacent Spanish line carries the qualifier
  verbatim, so no false statement is printed; noted for the builder's
  discretion, not blocking.
- `Che cosa mangi la Vigilia?` (P2) — temporal accusative, acceptable
  Italian. `El Gordo vale 400.000 euro per décimo` (P7) for «deja» —
  acceptable value reading.

## Checked clean

- **Four SHA (edition)**, recomputed, match assignment + KIT exactly:
  text `ef8398c245a45ff696074753ed5e22805918ba7939a3608828151a0ed4d82725`
  53,735 B; print `1aa38249d13e49f37aa7424fd18684cc520f5ba8f326727bf79fefe08306cb5f`
  461,082 B; web `fab909e9a8296f0d59f73c2cee226526feb65108383547efb10e69745145cacd`
  277,941 B; ABSTRACT `a17a541ffe1f6494189c6624c13568425bc673a5fd6e290886c5859e8754c110`
  239 B. Core four SHA also recomputed and match the frozen values.
- **Spanish core frozen**: full core↔edition text diff shows only the
  explanation layer changed, plus the designed exceptions (Q137/Q138
  Italian keys + `Cfr. l'originale.`, Q139/Q140 Italian stems with Spanish
  keys, Q150 note). Bylines, stems, keys, model text (89 words), TO-FILL
  slots, 29-N wording verbatim.
- **Modality** (except finding 3): `se plantea regalar de segunda mano` →
  `pensa di regalare usato / di seconda mano`, not strengthened.
  `presentimiento` → `presentimento` (P1, P3, notes 30/34/108/142).
  `escribiremos` → note 103 `scriveremo` (future kept). Deadlines inclusive:
  `entro cinque giorni`, `Riscossione entro il 22 marzo 2027` (note 95;
  body «el plazo para cobrar termina el lunes 22 de marzo de 2027»).
- **Italian grammar**: preposition+article contractions correct throughout
  (`a pagina 8`, `l'articolo di pagina 3`, `in tutta la Spagna`,
  `nelle Baleari`, `dell'Epifania`, `della Vigilia`, `alle 21:00`,
  `sale in media dell'8,6%` — partitive correct). No residual Chinese or
  other-language explanation (0 CJK ideographs in visible text).
- **Number format** (Italian layer): dot thousands / comma decimals
  (`400.000`, `125.000`, `15.304`, `8,6%`, `42,7%`, `70,4%`, `24,6%`); no
  dot-decimal percentages, no comma-thousands anywhere.
- **ABSTRACT.txt**: single Italian line, no ASCII double quotes, names
  La Lucerna / spagnolo / 150 esercizi / A2–B2 / risposte, topics real.
- **TO-FILL 10**: all 10 core slots present verbatim (whitespace-normalized),
  unfilled, list matches KIT. 29-N: `no imprime escaños por partido como
  resultado oficial` present; no party seats printed as official.
- **150 exercises**: numbering continuous 1–150; answers re-verified against
  stems/body (incl. 176/350, 400.000−40.000=360.000, 20% = 72.000, net
  328.000; second prize net 108.000); levels/pages unchanged vs core.
- **Dates/weekdays** verified with `date -d` (Europe/Rome): 2026-12-21 Mon
  … 12-27 Sun, 12-31 Thu, 2027-01-05 Tue, 01-06 Wed, 03-22 Mon — all match
  the printed Spanish and Italian weekday names.
- **Gates re-run by me**: occlusion_audit selftest OK, **0 flags**, NEW vs
  core 0; boxtitle_check 47 titles / 328 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal; p8 compare **CLEAN**, 150/150 noted both sides, missing=[],
  extra=0, uncertain=[], **keydiff=[137, 138]** as designed; freeze diff
  added CJK 14 (all U+3000), added Latin 470 — matches KIT.
- **PDFs**: print and web both 8 pages, 1462.5×2025 pts; `pdftotext` print
  vs web byte-identical (54,651 B each), `-layout` also byte-identical —
  real text layer in the web PDF.
- **Cards/PDF freshness**: SVGs 17:41, text 17:42, cards 21:07–21:08,
  PDFs 21:10 (UTC, 2026-12-14) — cards and PDFs postdate the final sources;
  all 8 cards visually clean (no overlap, clipping, footer intrusion;
  images/captions match; box titles fit).
- **KIT** is this edition's (es-it, VOL.9), contents/TO-FILL/SHA lists match
  the artifacts on disk.

## Required before FINAL

Fix findings 1–6 in the edition sources, rebuild/re-render, then a fresh
full independent proofread round with zero findings. Observations above are
the builder's discretion.
