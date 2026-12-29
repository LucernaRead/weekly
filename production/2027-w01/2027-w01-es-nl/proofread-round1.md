# Builder self-proofread round 1 — 2027-w01 es-nl (VOL.11)

Builder self-pass only; NOT self-certified FINAL. A fresh full
independent proofread round is still required.

## Scope checked

- Core FINAL verdict re-verified (proofread-round3-independent.md,
  zero findings) and core four SHA-256 re-computed, all matched the
  dispatch/KIT: text be1c71f8… (51,131 B), print 7d568f06…
  (2,474,576 B), web ae987e3e… (702,615 B), ABSTRACT e0fb7a23…
  (244 B).
- Spanish core layer frozen: every non-Han string literal of the
  core build sources is present in the edition sources with at
  least the same multiplicity (2,222 literals, 792 distinct; only
  the two render PDF filenames differ, by design). Fullwidth
  parentheses in the Marta example letter kept verbatim.
- Dutch explanation layer read in full (glosses, box titles,
  furniture, bridges/instructions, ¿Y TÚ? prompts, P7 bridges and
  error notes, golden-sentence glosses, 150 answer notes in
  reg.tsv): no Han characters in visible text; gloss headwords
  (cabalgata, carroza, paje, víspera, caramelos, roscón, haba,
  figurita, corona, tique, bando, belén, escalera, balcón,
  octavos, sorteo, jornada, carta, plazo, vale, cuesta, décimo,
  reintegro, exento, gravamen) all occur in the Spanish body.
- 150 answers re-checked against prompts/text/charts via the
  registry (numbering 1–150 continuous; pages 10/18/18/18/18/18/
  12/38; levels A2 43 / B1 79 / B2 28; model text 83 words).
  Translation keys 137/138 are Dutch, as intended.
- Golden sentences: each occurs twice in the exported text
  (body + P7), sentence 5 three times (core pattern), 8/8
  verbatim Spanish with Dutch gloss below.
- Dates/weekdays re-checked with `date -d` (Europe/Madrid):
  2027-01-03 Sun, 01-04 Mon, 01-05 Tue, 01-06 Wed, 01-07 Thu,
  01-08 Fri, 01-09 Sat, 01-10 Sun, 01-11 Mon, 01-14 Thu — all
  match the text.
- Arithmetic re-checked: 200.000−40.000=160.000, 20 % = 32.000,
  net 168.000; second prize net 68.000; coat example true
  previous price 64, «antes 100» false; chart bars match values.
- TO-FILL: 11 spots, verbatim from the core, same order; no
  results pre-written.
- Images unchanged from the core; Spanish captions verbatim and
  matching the images (Velázquez 1619 PD, Alcoy Zarateman CC0,
  editorial microphone line drawing, book of hours PD, swan pen
  PD, moth).

## Fixes during build (explanation layer only)

1. P4 exercise flow ended in column 3 (index 2) at y=2567, which
   put the PARA SEGUIR box (placed at e.y+24 in the fourth
   column) off-page. Lengthened three Dutch instruction bridges
   on P4 (natural wording, one extra line each); flow now ends
   column 4 at y=1954 and the box sits below the exercises.
2. boxtitle_check flagged 6 DEFECTs (Dutch box titles/side line
   too wide): shortened LA SEMANA EN CIFRAS (Dutch part dropped),
   EN ESTA EDICIÓN / Inhoud, TRILOGÍA DE ALCOY / Trilogie,
   LA SEMANA JOVEN / Jongeren, ENERO EN CIFRAS / Cijfers, and the
   P1 side line to «Di. wagens, wo. taart, do. korting.».
   Re-ran run.py (zero warnings) and all gates green.

## Mechanical gates (builder run)

See WEEKLY-KIT.md Measurements. run.py zero FLOW OVERFLOW / HEAD
TOO WIDE / BOX TITLE TOO WIDE, TOTAL 150; freeze baseline 8/8;
freeze diff added CJK 7, all U+3000; p8 extract 150/150, compare
CLEAN keydiff [137, 138]; occlusion 0 flags (NEW vs core 0);
boxtitle 0 DEFECT; spill 0 SPILL.

## Retained, with reason

- Two Chinese comments in svglib.py (core-inherited, not visible)
  and the moth asset metadata: unchanged from the core.
- «LA SEMANA EN CIFRAS» box title carries no Dutch part (width);
  its three lines each carry a Dutch gloss.

## Resume addendum (2026-12-28, continuation builder)

- Found: Dutch SVG/text/ABSTRACT complete, but render had never
  claimed the lock — PDFs, cards and WEEKLY-KIT.md were still core
  copies, SYNC-LOG.md missing. Core round2/3 files in this dir were
  core copies, not this edition's proof.
- Re-ran run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE;
  text re-export byte-identical (51,981 B); Han characters 0;
  TO-FILL 11.
- Rendered under lock (avail 3,523 MB, rc=0, own lock released):
  print 536,500 B, web 301,291 B (flate_to_jpeg q80); cards fresh.
- Gates re-run: freeze baseline 8/8; freeze diff added CJK 7 (all
  U+3000), added Latin 444; p8 extract 150/150, compare CLEAN
  keydiff [137,138]; occlusion 0 flags NEW 0; boxtitle 47 titles
  0 DEFECT; spill 38 boxes 0 SPILL; style_check rc=0 (8 pp, badges
  141 mismatch 0, CJK visible 0, P8 min 10.12pt); pdf_edge_scan
  8 pp 0 TOUCH 0 NEAR; pdftotext print/web identical 52,987 B.
- Cards p1/p4/p8 viewed after render: Dutch furniture/glosses in
  place, no overlap, no footer invasion, TO-FILL visible as core.
- Core-named copies moved to scratch core-copies-backup/ (not
  deleted); WEEKLY-KIT.md rewritten, SYNC-LOG.md added.
- Zero new findings. Not self-certified FINAL; fresh full
  independent proofread still required.
