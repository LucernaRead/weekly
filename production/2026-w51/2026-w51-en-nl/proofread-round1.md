# Proofread round 1 — 2026-w51-en-nl (builder self-pass, 2026-12-07)

Full round on the rendered product: all 8 cards viewed end to end, plus
mechanical gates re-run on the final build (build 2). Target-language
content verified byte-identical to the core via the text diff (only
explanation-layer lines differ) and the registry keydiff ([150] only).

## Findings fixed during this round

- F1 (boxtitle gate, build 1): P1 SEARCHES caption "De zoekbelangstelling
  verandert in de loop van de dag." overflowed its box by +63.5px
  (core −22.0px). Shortened to "De zoekbelangstelling verandert
  overdag." in content12.py (edition dir + scratch build copy).
  Rebuilt + re-rendered (build 2); boxtitle gate now 0 DEFECT,
  0 OBSERVE, 0 marginal. Post-map adjustment; the applied source is
  authoritative (map.json keeps the original entry).
- F2 (three_way_check.py, scratch): the (c) key-in-article check still
  filtered on the Spanish type name "Completar la frase", so it checked
  0 items while reporting "150 checked". Fixed to "Maak de zin af" and
  to count actually-checked items. Re-run: 31 checked, 0 missing.
  (Not a product defect — a gate-script defect, fixed in scratch only.)
- F3 (export header, found on final re-read): the copied export script
  still wrote "Reader language: Spanish (es)." in the .text.md header.
  Fixed the script to "Dutch (nl)." and re-exported (51,589 B;
  the re-export also picks up the F1 caption shortening). Key check
  re-run on the final .text.md: all 150 keys byte-identical to the
  core except Q150's translated label; Ex. 71 key "accounts"
  unchanged. The export header title "# The Lucerna · VOL.8 — …"
  matches the core and the FINAL W51 en-es sibling (and W50 en-nl)
  verbatim — it is the shared export format, not a defect.

## Card-by-card visual check (build 2 cards, 1950×2700)

- P1: top strip / kicker / learners' line all spaced; "THE BIG STORY Kop";
  gloss "Uitleg: a verdict = …" fits; SEARCHES captions fit inside the
  box; TRY IT NOW + LIGHTNING QUIZ Dutch instructions; TO-FILL T1/T2
  boxes present; lead "THREE FINALS, TWELVE DAYS"; footer "Pagina 1
  van 8". No overflow, no overlap.
- P2: gloss box, AND YOU? box, "Drie manieren om de datum te zeggen",
  "Antwoorden op pagina 8. Zoek ze op via het vraagnummer.",
  "Herschrijf met will + werkwoord …", SAY IT strip; weather article
  text verbatim from the core (no invented temperatures). Footer
  "Pagina 2 van 8".
- P3: gloss, "Uitleg: vijf zinnen — …", "Herschrijf in de past simple
  (dingen die al gebeurd zijn).", "Lees het artikel op pagina 3 …",
  "Maak de zinnen af met de woorden uit het artikel."; TO-FILL T3 box.
- P4: gloss, "Uitleg: korte zinnen zijn levend Engels — …",
  "Herschrijf in de past simple (wedstrijden die al gespeeld zijn).";
  TO-FILL T4/T5 boxes; MATCHWEEK 16 box.
- P5: gloss, "Uitleg: treble 20 = 60 punten; …", "Herschrijf in de
  present continuous (dingen die nu gebeuren)."; Ex. 71 stem "Meta
  removed 1,536,000 ___." with key "accounts" unchanged.
- P6: gloss, "Uitleg: een naam is een getal — …", "Uitleg: de rente
  is een prijs — …", "Lees de decembergrafiek hierboven …"; TO-FILL
  T6 box; chart numbers verbatim from the core.
- P7: all six glosses ("Uitleg — verdict / breach / present perfect /
  past simple / the passive / second conditional"); "Gouden zinnen
  (de eigen woorden van de krant) — …"; "Vul de gaten in met: …";
  error clinic "Verbeter het"; Readers' Corner Dutch para +
  disclosure; example letter kept in English (target content);
  NEXT WEEK VOL.9 preview.
- P8: "Opties:", "Koppel de woorden", "— Pagina 1 —" … "— Pagina 8 —"
  separators; "ANSWERS Alle antwoorden met korte toelichting
  (pagina 1–8)"; keys block ends with Q150 "open vraag — zie het
  schrijfblok; voorbeeldtekst in het blok (Beoordeeld op
  inhoudspunten)" — last baseline 2562.8 SVG units, 33.2 units clear
  of the footer rule at 2596, identical to the core; no clip, no
  footer intrusion. MODEL box intact (99 words). Footer
  "Pagina 8 van 8".

## D2 watch item (glyph gaps at English/Dutch junctions)

Measured on the rendered print PDF (PyMuPDF word bboxes; 1pt ≈ 1.33px
on the 1950px card): P1 top strip min gap 5.5pt (22 words); P1 kicker
min 7.5pt; P1 learners' line min 2.9pt; all 8 footers min 3.1pt;
every "Uitleg —" gloss junction on all pages — zero gaps < 1pt.
No eaten space anywhere; the D2 defect is NOT present in this
Latin/Latin edition. (U+3000 separators render as full gaps.)

## Gates (final build 2, re-run on final artifacts)

- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE;
  TOTAL 150; MODEL 99 words; P8-keys 2532/2560.
- freeze.py baseline (core self-reproduction): 8/8 SVGs byte-identical.
- freeze.py diff (core vs edition): added CJK only U+3000 ×9; added
  Latin 274 (all Dutch explanation layer); all 220 removed strings
  reviewed — furniture, glosses, instructions, Readers' Corner paras,
  P8 answer-note wrap fragments only; no article text, headlines,
  stems, or keys removed.
- p8.py extract: noted set 74/150 (core 74). Compare vs core: CLEAN,
  missing=[] extra_count=0 keydiff=[150] (Q150 translated label only).
- occlusion_audit.py: selftest OK (6 planted classes fired), 0 flags.
- boxtitle_check.py: 22 titles, 193 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- spill_sweep.py: 36 boxes, 151 candidates, 0 SPILL, 151 OBSERVE.
- pdftotext print vs web: byte-identical, 46,728 bytes.
- Three-way check: (a) registry vs core 149/150 (Q150 label only);
  (b) printed keys parsed 142/150, missing=[1, 11, 28, 46, 64, 82,
  100, 112] — identical to the core's own print PDF parsed with the
  same method (page-group-first keys; the parse method, not the
  content, is the limiter; p8.py's SVG parse finds all 150 keys);
  (c) key-in-article 31 checked, 0 missing.
- Font minima (PyMuPDF, print PDF): P8 min 11.25pt, P8 answers-zone
  min 11.25pt, whole-doc min 11.25pt — at the SOP §1.1 target.
- TO-FILL: 6/6 present verbatim (T1–T6). Ex. 71 key "accounts"
  unchanged. P2 weather box verbatim from the core.

## Reader-facing sweep

No internal labels/codes/process language/week numbers/"cover"/
language·country kickers on the reader-facing pages; excerpt in
English (shared across natives, in the .text.md header); title
contains no masthead name. F-MAIL: editor's example + disclosure
carried over; no reader letter invented. No international politics
(core complies; target content untouched). EN non-US preference
honoured by the core.

**Verdict: FINAL — 0 issues.**
