FINAL — 2026-w52-nl-it (VOL.9), independent proofread round 3, 2026-12-14

Zero findings in a fresh full round after the round-2 fix. The
round-2 finding is fixed and verified; nothing else in this round
was found wrong.

## Round-2 fix verification

- P1 DEZE WEEK agenda subline now reads
  `Agenda van de week　Date della settimana` (content12.py line 71).
  Measured by the proofreader's own right-padding sweep (278 lines,
  ink right edge vs containing cream/cloth rect or shead rule end,
  all 8 pages): agenda line ink right x=1839.2, box right edge
  x=1862.0, right padding 22.8 units (was -0.2). Card p1 confirms
  clear padding visually.
- Same-class sweep, all box sublines / band sublines / column heads
  measured individually: smallest box-line padding 21.6; band
  sublines pad 28.6–30.2 (P2 30.2, P3 28.6, P4 29.9, P5 30.1,
  P6 29.9, P7 30.0, P8 29.4; P1 cloth subline 29.1). The only line
  with pad < 18 is the P6 shead `VOOR WIE IS DIT BELANGRIJK?`
  (ink pad 0.5 vs column rule end, ink x=1411.0 inside edge
  1411.5). It is the frozen Dutch core head, byte-identical string
  and size in core-nl (content56.py line 139 in both), ink inside
  the column, rule spanning the column by design — adjudicated not
  a box-edge defect; shortening it would alter the frozen core.
  No other line touches its edge.

## Scope of this round (full, no sampling)

- Read SOP.md, weekly-git AGENTS.md, brief-proofreader.md, this
  edition's WEEKLY-KIT.md / FIX-LOG.md / proofread-round2-independent.md.
- Read the full `.text.md` (1,427 lines) page by page and the full
  source diff against core-nl (content12/34/56/7/8.py, bslib4.py,
  svglib.py): every Italian string checked against the Dutch core
  string it replaces.
- All 150 answers re-verified against stems, articles and chart
  (incl. 98−10=88, 88+2=90, 2000−19=1981, chart +88/+2/+1/−2,
  MD16 26 goals in 8 matches, model text 92 words). Numbering
  1–150 continuous in both exercises and solutions, levels
  A2 47 / B1 71 / B2 32, pages 10/18/18/18/18/18/12/38.
- All 8 cards viewed full-size (P8 model-text/photo junction also
  cropped and checked: clear); captions/credits match images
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
  12 jaar. No `con dei/delle/degli` partitive constructions
  (`delle luci`, `degli esercizi` are correct articulated
  prepositions).
- Modal strength kept: `Solo i fuochi F1 sono ancora permessi`,
  `sono vietati`, `Le stelline scintillanti sono ancora permesse`,
  `mogen (è permesso) contro verboden (vietato)`,
  `niente biglietto serale il 31 dicembre`, `permesso in deroga`
  for ontheffing. Tense kept: `Il Senato ha votato … il 15 dicembre`
  (stemde), `La Camera bassa lo ha approvato 76 a 74` (had
  aangenomen).
- Ordinals: 16ª giornata, 23ª volta, 28ª Top 2000, 8ª puntata,
  `dal 98° al 10° posto`, `dal 1° agosto`; gender agreement correct
  (giornata/volta feminine, posto masculine, fuochi permessi /
  stelline permesse). Number format in the Italian layer
  consistent (76 a 74, 33 euro, 24 dic., 20:00); Dutch thousands
  dots (25.200, 3.000, 10.000) are frozen core.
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
- No Han characters in content sources, text.md or ABSTRACT; no
  residual Chinese explanation layer.
- ABSTRACT.txt: Italian, single line, no ASCII double quote, facts
  match the issue (Casa di Vetro closes 24 Dec, Top 2000 from
  25 Dec midnight, Jolene 98°→10°, 16ª giornata 6–5, NK at Thialf,
  Winter Efteling evening, fireworks ban, A2–B2, 150 exercises).

## Mechanical gates re-run by proofreader

- Four SHA recomputed, match dispatch and KIT exactly:
  text 36b37d856cef46cc1714bb2e1c80a0779bf4b4451be767677462c0b6597d4812
  (53,840 B); print
  cb90bfdb050363659c755b3c896587e16b2b50a42bf5db8f08686485a444cd09
  (843,811 B); web
  4f1b61d8235c0a435f56d768b1809ac00f49be5b11c1c79ffaa84e8a7a970874
  (504,113 B); ABSTRACT
  576b236ed3e02af1a6d1000b042790ac904426a0ab56a2a6c3c5035b660c7add
  (527 B).
- freeze diff: added CJK 9, all U+3000; added Latin 455 strings
  (Italian explanation layer).
- p8 compare: CLEAN, 150/150 noted both sides, missing=[],
  extra=0, uncertain=[], keydiff=[137, 138]. P8 note-set complete
  and equal to core.
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
  boxtitle_check: 25 titles, 234 body lines, 0 DEFECT/OBSERVE/marginal.
  spill_sweep: 26 boxes, 0 SPILL, 68 OBSERVE (all adjudicated on
  the cards).
- Both PDFs 8 pages, 1462.5×2025 pt; pdftotext print == web
  byte-identical (52,311 B), text layer present, `Date della
  settimana` in extracted text; TO-FILL 9 in both PDF text and
  text.md (T1, T2×2, T3×2, T4, T5, T6, T7, verbatim).
- Scratch-copy rebuild (run.py outside the edition directory):
  TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO
  WIDE, all 8 SVGs byte-identical to the edition's. Cards/PDFs are
  current renders of these SVGs (no stale artifacts).
- KIT is this edition's (nl-it), registry/types/TO-FILL list match
  the printed edition.

## Observations (not counted as findings)

- P2 RADIO box `da Natale a Capodanno`: the Top 2000 ends on
  oudejaarsavond (31 Dec evening); `Capodanno` strictly is 1 Jan.
  Loose period label, same looseness as core. Acceptable.
- P6 band sub `Divieto di fuochi e piano fiscale` shortens
  vuurwerk to `fuochi`; the full `fuochi d'artificio` is used in
  the gloss, notes and ABSTRACT. Space-driven, unambiguous.
- P7 golden-sentence translation for P6 lists only stelline and
  bombette, omitting trektouwtjes/fonteintjes — same omission as
  sibling editions.
- P7 clinic middle column keeps core Dutch `(werkwoord vooraan)`,
  as in all siblings; the Italian explanation line below it is
  complete.
- Answer note 104 `Parola Van Dale annunciata il 15 dicembre`:
  past participle for a 15 Dec announcement in a 21–27 Dec issue;
  the word itself remains TO-FILL T3, so no fact is asserted early.

## Verdict

FINAL — zero findings. No source files were modified; no
insert/commit/push; weekly-direct untouched. Only this report
was written.
