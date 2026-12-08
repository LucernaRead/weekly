# Proofread round 1 — 2026-w51-es-it (self, 2026-12-08)

Read the full exported manuscript `2026-w51-es-it.text.md` (1383 lines,
53,334 bytes) cover to cover after build 4, plus the registry and the
P8 SVG. Spanish target content is the core's, byte-identical except the
translation map; the check below covers the Italian explanation layer,
dates/weekdays, numbers, TO-FILL spots, and the 8 golden sentences.

## Method
- Full-text read of the .text.md (P1–P8 + Answers).
- Weekdays re-checked with `date -d` (Europe/Rome): 14–22 Dec 2026
  Mon–Tue; 3 Dec Thu, 6 Dec Sun, 10 Dec Thu; 31 Dec 2026 Thu;
  26/28/30 Jan 2027 Tue/Thu/Sat; 6 Feb 2027 Sat. All match the edition.
- Numbers cross-checked between articles, boxes, exercises and notes
  (2.870/98, 205/100.000/1.807, 400.000/125.000/50.000/20, 104, 1786,
  232, 896/18, 176/350/174, 24 days, 47–52 days, 8,6 %/4,1 %/3,5 %,
  588.365/9,1 %/4.234/2,4 M). All consistent.
- TO-FILL: 19 places verbatim, none filled, none invented (P1 RAE 1;
  P3 Goya + Forqué 2; P4 J16 + Champions 2 + Copa-table footer 1;
  P6 result box 10 + pensions figure 1; count per core KIT §6).
- Golden sentences (P7 quotes): 8/8 Spanish verbatim vs P1–P6, each
  with a correct Italian gloss + (Página N).
- Model text: 99 words (run.py MODELO words: 99); H bridge and the
  "99 parole" label agree.

## Findings fixed during this build (before this round)
1. Build 1: P7 col3 +87 px (Italian ldcn 4 lines, corazonada note 4
   lines) pushed the LA PRÓXIMA SEMANA box onto the footer (box
   y=2569.89, bottom 2665.89). Fixed in fix pass 2: corazonada note
   → 2 lines, ldcn → 3 lines; P7 col3 ends 1963.89 again, box
   y=2482.89 as in the core.
2. Build 2 occlusion: P1 LINEX — word-of-week Italian note wrapped to
   2 lines and its 2nd line was struck by the row-B hline at y=1844;
   P7 TEXTX — quote 6 gloss wrapped to 2 lines, cell 132 px vs the
   108 px slot, "(Página 4)" overlapped quote 7. Fixed in fix pass 3:
   note → "décimo = biglietto della lotteria: 20 euro." (1 line; the
   400.000 euro value is in the Spanish definition above it); Q6 gloss
   → "L'ultima giornata prima della pausa di Natale: 19–20 dicembre."
   (1 line). Occlusion re-run: 0 flags.
3. Spill sweep: 1 SPILL — P1 BREVES box, "bajo la lluvia." 10.40 px
   below the drawn box (bottom 2290). Same SPILL exists in the core
   (verified: core spill sweep also 1 SPILL, identical box/line) —
   inherited, not a fan-out regression. Fixed in this edition only
   (core untouched): box height 416 → 432 (bottom 2306; next text at
   y=2348, 42 px clear). Spill re-run: 0 SPILL.

## Observations (accepted, no change)
- O1. P1 "Cinque chiavi" gloss ("Cinque chiavi, nessun numero
  inventato.") condenses the Spanish body "Cinco claves, sin números
  inventados: el resultado llega en el VOL.9." — the ": il risultato
  arriva nel VOL.9" clause is dropped. The same information stands in
  the band text directly above ("MANCANO 8 GIORNI　COMPRA IL DÉCIMO /
  Il risultato nel VOL.9"), so nothing is lost to the reader; glosses
  condense throughout this edition.
- O2. Boxtitle: 0 DEFECT, 2 OBSERVE, both inherited in class from the
  core (core also overflows): P2 "I mercatini di Natale" +204 px
  (core +112) and P5 "In cifre" +53.7 px (core +17.7). Both overhang
  into empty column space; no overlap, no clip (tool-verified).
- O3. P1 citas box ("UNA SEMANA, CINCO CITAS") and P5 "BENIDORM O
  SERIES" box carry no Italian gloss — confirmed against the core
  sources, which have no explanation gloss for either box.
- O4. Registry keydiff vs core: [137, 138, 150]. 137/138 are the A2
  Traduci items whose keys legitimately became Italian; 150 is the
  Scrivi item whose registry key is an explanation-layer label
  ("Domanda aperta — testo modello sotto in questa pagina"), translated
  per the W50 es-it precedent. p8 compare is CLEAN with
  keydiff=[137, 138] (Q150 prints as "✓ {note}", no key, in both).
- O5. P7 letter: the full-width parens "（ejemplo, escrito por la
  redacción）" are core Spanish target content, kept verbatim.

## Verdict
Round 1: no open findings. Italian layer reads correctly; dates,
numbers, TO-FILL and golden sentences verified. Ready to render.
