NOT FINAL — 2026-w52-nl-it (VOL.9), independent proofread round 2, 2026-12-14

One finding. Everything else in this round was clean; fix the finding,
re-render, and re-proofread a full round before FINAL/insert.

## Finding

1. **P1, DEZE WEEK box, agenda subline touches/overruns the box right
   edge (zero right padding).**
   - Printed: `Agenda van de week　La settimana in agenda`
     (content12.py line 71, 19pt, x = gx + 22 = 1461.5).
   - Box rect in svg/p1-voorpagina.svg: x=1439.5, width=422.5, so the
     right edge is x=1862.0. PIL-measured advance of the full line is
     400.7 units, ending at x=1862.2; ink measured on
     cards/p1-voorpagina.png reaches x=1863, i.e. ~1 px past the box
     edge, with none of the 22-unit right padding every other line in
     the box keeps (agenda rows end at x≤1787). Visually the final
     word `agenda` sits flush against/outside the beige box edge.
   - The Dutch core line (`Agenda van de week　本周大事`) and all
     sibling editions keep clear padding here (nl-en `The week ahead`,
     nl-es `Las citas`, nl-fr `Les rendez-vous`, nl-de
     `Termine der Woche`); the Italian wording is simply too long for
     the slot. Shorten the Italian (e.g. `La settimana` or
     `Gli appuntamenti`) so the line ends with normal box padding.
   - Note: occlusion_audit (0 flags), boxtitle_check (0 DEFECT) and
     spill_sweep (0 SPILL) do not catch this — it is not a box title
     and does not cross the page edge. Found by reading the card.

## Scope of this round (full, no sampling)

- Read SOP.md, weekly-git AGENTS.md, brief-proofreader.md, this
  edition's WEEKLY-KIT.md / SYNC-LOG.md / proofread-round1.md,
  trend-nl.md, and the nl section of w51-promises.md.
- Read the full `.text.md` (1,427 lines) page by page and the full
  source diff against core-nl (content12/34/56/7/8.py, bslib4.py,
  svglib.py): every Italian string checked against the Dutch core
  string it replaces.
- All 150 answers re-verified against stems, articles and chart
  (incl. 98−10=88, 88+2=90, 2000−19=1981, chart +88/+2/+1/−2, MD16
  26 goals in 8 matches, model text 92 words). Numbering 1–150
  continuous, levels A2 47 / B1 71 / B2 32, pages 10/18/18/18/18/18/12/38.
- All 8 cards viewed full-size; captions/credits match images
  (gracht boat, Westertoren, Amsterdam cyclists, 1912 elftal,
  Malaysia bay, Binnenhof 1934, bookshop, fountain pen).
- Dates/weekdays re-checked with `date -d` (TZ=Europe/Amsterdam):
  7/14/21 Mon, 12 Sat, 13/20/27 Sun, 15 Tue, 18 Fri, 19 Sat,
  23 Wed, 24/31 Thu, 25 Fri, 26 Sat, 28 Mon, 2027-01-03 Sun,
  01-04 Mon, 01-08 Fri, 02-28 Sun — all match print.

## Italian layer checks (clean)

- Deadline/inclusion: no `entro` anywhere; `fino al 3 gennaio
  compreso` = tot en met 3 januari; darts `fino al 3 gennaio` =
  duurt tot 3 januari; `ingresso dalle 16:00` = vanaf 16:00;
  `dai 12 anni in su` / `F1 in vendita dai 12 anni in su` = vanaf
  12 jaar. No `con dei/delle/degli` partitive constructions.
- Modal strength kept: `Solo i fuochi F1 sono ancora permessi`,
  `sono vietati`, `mogen (è permesso) contro verboden (vietato)`,
  `niente biglietto serale il 31 dicembre`, `permesso in deroga`
  for ontheffing. Tense kept: `Il Senato ha votato … il 15 dicembre`
  (stemde), `La Camera bassa lo ha approvato 76 a 74` (had
  aangenomen).
- Ordinals: 16ª giornata, 23ª volta, 28ª Top 2000, 8ª puntata,
  `dal 98° al 10° posto`, `dal 1° agosto`; gender agreement correct
  (giornata/volta feminine, posto masculine). Number format in the
  Italian layer consistent (76 a 74, 33 euro, 24 dic., 20:00);
  Dutch thousands dots (25.200, 3.000, 10.000) are frozen core.
- Band/box titles match core column content: LEVEN/Vita quotidiana,
  CULTUUR/Cultura, SPORT/Sport (Pattinaggio, calcio e freccette),
  JONGEREN/I giovani, VERDIEPING/Approfondimento, TAAL/La lingua,
  TOETS EN ANTWOORDEN/Test e soluzioni; In cifre, Ora prova tu,
  Sommario, In breve, Quiz lampo, Ricorda, Tocca a te, Quattro
  parole chiave, Esercizi di pagina N, Grafico, Errori frequenti,
  Parola chiave, Frasi della settimana, La prossima settimana —
  all correspond to what is actually in the column/box. Golden
  sentences are verbatim from this issue's articles (P1–P6).
- Translation exercises: keys 137/138 Italian with Dutch stems,
  stems 139/140 Italian with Dutch keys frozen, writing key 150
  Italian — as sanctioned. Glossary words all occur in the articles.
- No Han characters in content sources, text.md or ABSTRACT; SVG Han
  only the moth `<title>` metadata (3 chars, as core). No residual
  Chinese explanation layer.
- ABSTRACT.txt: Italian, single line, no ASCII double quote, facts
  match the issue (Casa di Vetro closes 24 Dec, Top 2000 from
  25 Dec midnight, Jolene 98°→10°, 16ª giornata 6–5, NK at Thialf,
  Winter Efteling evening, fireworks ban, A2–B2, 150 exercises).

## Mechanical gates re-run by proofreader

- Four SHA recomputed, match dispatch and KIT exactly:
  text c9552f2e797708c8505a82f0a47b9986e7a0fe3b963c958af5e74b5b43ca20fc
  (53,842 B); print
  71dd39176721d19c0f518e993141abcfc8e46889e5b97da4f9120588a6cf0e14
  (843,812 B); web
  563806c3b56b08dfe88c4b976117411cfdf33f21f2e58536038a46ee33f6f560
  (504,113 B); ABSTRACT
  576b236ed3e02af1a6d1000b042790ac904426a0ab56a2a6c3c5035b660c7add
  (527 B). Core-nl four SHA also recomputed, match dispatch.
- freeze diff: added CJK 9, all U+3000; added Latin 455 strings
  (Italian explanation layer).
- p8 compare: CLEAN, 150/150 noted both sides, missing=[],
  extra=0, uncertain=[], keydiff=[137, 138]. P8 note-set complete.
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
  boxtitle_check: 25 titles, 234 body lines, 0 DEFECT/OBSERVE/marginal.
  spill_sweep: 26 boxes, 0 SPILL, 68 OBSERVE (all adjudicated on the
  cards; the finding above is not among them).
- Both PDFs 8 pages, 1462.5×2025 pt; pdftotext print == web
  byte-identical (52,313 B), text layer present; TO-FILL 9 in both
  PDF text and text.md (T1, T2×2, T3×2, T4, T5, T6, T7, verbatim).
- Scratch-copy rebuild (run.py outside the edition directory):
  TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE, all 8 SVGs
  byte-identical to the edition's. Cards/PDFs are current renders
  of these SVGs (no stale artifacts).
- KIT is this edition's (nl-it), registry/types/TO-FILL list match
  the printed edition. W51 nl promises inherited as in core
  (top 10 printed P3, MD16 results printed P4, Belastingplan and
  full-list items carried as TO-FILL T2/T4, reader letters example
  + disclosure rolled to VOL.10).

## Observations (not counted as findings)

- P2 RADIO box `da Natale a Capodanno`: the Top 2000 ends on
  oudejaarsavond (31 Dec evening); `Capodanno` strictly is 1 Jan.
  Loose period label, same looseness as core 跨年. Acceptable, but
  `da Natale a San Silvestro` would be exact.
- P6 band sub `Divieto di fuochi e piano fiscale` shortens
  vuurwerk to `fuochi`; the full `fuochi d'artificio` is used in
  the gloss, notes and ABSTRACT. Space-driven, unambiguous in
  context.
- P7 golden-sentence translation for P6 lists only stelline and
  bombette, omitting trektouwtjes/fonteintjes — same omission as
  nl-en/nl-de siblings (nl-es/nl-fr use an ellipsis).
- P7 clinic middle column keeps core Dutch `(werkwoord vooraan)`,
  as in all siblings; the Italian explanation line below it is
  complete.
- Answer note 104 `Parola Van Dale annunciata il 15 dicembre`:
  past participle for a 15 Dec announcement in a 21–27 Dec issue;
  the word itself remains TO-FILL T3, so no fact is asserted early.

## Verdict

NOT FINAL — 1 finding (P1 agenda subline at/over box edge).
No source files were modified; no insert/commit/push; weekly-direct
untouched. Only this report was written.
