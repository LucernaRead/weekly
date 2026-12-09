# Proofread — Round 2, independent (2026-w51-de-nl)

**Verdict: FINAL — 0 issues.**

Independent second-round proofread of the rendered product, done 2026-12-09
by a proofreader independent of the builder. Nothing below relies on the
builder's self-proofread or gate logs: every gate was re-run, every page
was read end to end from the shipped print PDF / cards, and every answer
was re-verified against stem, article, chart or table. The builder's
round-1 report was read only after the checks, as a cross-reference.

## Files verified (SHA-256, re-measured by this round)

- Print `Die-Lucerna-VOL8-de-nl.pdf`: 7,428,844 B,
  `54f1697aec39b9dfcff70a7d8c8456f012d1795ae42c129a4fdef21895ff0850`
- Web `Die-Lucerna-VOL8-de-nl.web.pdf`: 347,511 B,
  `adbc6f87245fb22ce759caa1a38b848a45352b7c9ba31b54776f9a9f32020f29`
- `2026-w51-de-nl.text.md`: 48,802 B,
  `9f7c08773bcb6edffb171794b7dc3812b253ff12bbcd858ae6fb92eb1e11458b`
- `ABSTRACT.txt`: 386 B,
  `f9c3d9939cf9b6549cc7e6b16f8f0b22ae0638505b4a776f83278b4adb53b56e`
- All four match the values the coordinator supplied in the brief.
  SHAs re-checked after all work: unchanged — nothing in the edition
  dir was modified except this report.

## 1. Full text read (print PDF, all 8 pages, end to end)

Read from `pdftotext -layout` output (103,394 B, 865 lines) and
cross-checked against the cards. German core layer: spelling, umlauts,
agreement, conjugation, punctuation, repeated words, truncated
sentences — no errors found. Dutch explanation layer: every gloss,
word-list entry, instruction, toolbox line, clinic note, Sätze gloss
and furniture string checked item by item against the German text it
explains — all glosses are correct Dutch, and every glossed German term
really occurs in the article it annotates. No Dutch line introduces a
fact outside the core paper.

Spot list of the Dutch checks (all pass):

- P1 gloss: der Adventskranz / die Hauptrunde / der Bundesrat ("de kamer
  van de deelstaten") / die Mehrheit ("meer dan de helft van de
  stemmen") / die Winterpause ("de winterstop").
- P2 gloss: der Fahrplanwechsel ("de dag waarop de spoorwegen nieuwe
  tijden invoeren"), der Zwischenhalt ("een stop onderweg"),
  je laufendem Meter ("per meter lengte"), vorläufig ("nog niet
  definitief"), die Geldbörse ("de portemonnee").
- P3 FESTWÖRTER + gloss: der Preisdeckel ("een maximumprijs die de
  staat vaststelt"), der Brennpunkt ("een plek met veel toeristen"),
  das Pfand ("geld dat je terugkrijgt voor de beker"),
  die Wintersonnenwende ("de kortste dag van het jaar"), frisch
  ("helemaal nieuw, niet oud").
- P4 gloss: der Tabellenführer ("het team op plaats 1"),
  die Verlängerung ("30 minuten extra na 90 minuten"), das Podium
  ("de plaatsen 1, 2 en 3"), der Massenstart ("iedereen start samen"),
  der Zwischenstand ("de stand nu").
- P5 gloss + JUGENDWÖRTER: abstürzen ("snel en hard vallen"),
  die Verschlüsselung ("de bescherming van gegevens"), das Gerücht
  ("nieuws dat niemand heeft bevestigd"), die Zwangsliquidation
  ("de gedwongen verkoop"), der Pfeil ("de dartpijl"),
  der Titelverteidiger ("de vorige winnaar"), der Audio Twin
  ("een luisteraar zoals jij").
- P6 gloss: der Entlastungsbetrag ("geld dat gezinnen helpt bij
  alledaagse hulp"), verfallen ("verloren gaan als je het niet
  gebruikt").
- P7 toolbox: "20. Dezember = vierde advent", "die Kerze = een licht
  van was", "anzünden = een kaars aansteken",
  "Es steht noch aus. = De uitslag staat nog open.",
  "verfallen = verloren als je het niet gebruikt",
  "Meiner Meinung nach ... = Ik vind ...".
- P7 Sätze der Woche: all 8 Dutch glosses correct and all 8 German
  quotes verified verbatim against the articles on the cited pages
  (P1 ×2, P2, P3, P4, P5, P6 ×2), page attributions correct.
- P7 Fehlerklinik notes: "Het werkwoord staat op de tweede plaats —
  ook als het onderwerp niet aan het begin van de zin staat.",
  "sinken betekent: omlaag. steigen betekent: omhoog. 393 is meer dan
  131 — dus stijgt het bedrag.", "Euro heeft geen meervoud met -s:
  één euro, vijf euro. Maar: de euro's in de spreektaal.",
  "In een bijzin met „weil“ staat het werkwoord aan het eind — niet
  op de tweede plaats." — all correct Dutch and correct pedagogy.
- P7 LESERBRIEFE disclosure ("Bij het ter perse gaan waren er nog
  geen echte brieven of teksten binnen — ze verschijnen in VOL.9.")
  matches the German editor's note; NOCH EIN WORT ("«der
  Adventskranz» (pagina 1): een krans met vier kaarsen. Op de vierde
  advent branden ze alle vier.") matches P1.
- Furniture: "DUITS WEEKBLAD VOL.8", "TEKSTEN IN HET DUITS / UITLEG
  IN HET NEDERLANDS", "ELKE WEEK EEN NUMMER", "Pagina N van 8" on
  all 8 pages, "Antwoorden op pagina 8" (6 occurrences in .text.md),
  "Lees pagina 1 en kies het juiste antwoord", "Meer op pagina 3",
  "Meer op pagina 3 en 7." — all correct Dutch, no leftover English
  or German furniture anywhere (grep over .text.md and svg/ for
  "Answers on page 8", "HINWEIS", "ERKLÄRUNGEN AUF DEUTSCH", "Cloze",
  "Multiple choice", "Antworten auf Seite 8", "DEUTSCHE
  WOCHENZEITUNG", "TEXT AUF DEUTSCH": 0 hits).

## 2. All 150 answers re-verified

- Numbering: continuous 1–150, no gaps, no duplicates — checked in
  three places: print-PDF answers block (normalized text), web-PDF
  answers block, and `.text.md` answers section (150/150, missing [],
  dups []).
- Every key re-checked against its stem and its source (article,
  table, chart, or grammar rule). Arithmetic re-computed:
  2×25=50, 2×33=66, 2×17=34, 2×22=44, 10+50%=15, 393−131=262,
  393=3×131, 27 goals in 9 MD12 games (1+4+4+2+2+3+3+1+7),
  Bitcoin (58,900−40,800)/58,900 ≈ 30.7% ≈ 31%, AfD 39/83, majority
  42, missing 3. All correct.
- The five answers the builder said a naive regex once misreported
  (43/45/73/75/110) were verified independently three ways —
  normalized pdftotext of the print PDF, the `.text.md` answers
  section, and visually on the printed pages at 2×:
  - 43. "Am 20. Dezember ist der vierte Advent. (Verb an 2. Stelle)"
  - 45. "Am 21. Dezember ist die Wintersonnenwende. (Verb an 2. Stelle)"
  - 73. "Gerücht (unbestätigte Nachricht)"
  - 75. "Titelverteidiger (letzter Sieger)"
  - 110. "wird (Passiv: werden + Partizip II)"
  All five are present on the printed pages. The earlier regex miss
  was a `pdftotext -layout` line-break artifact, as the builder said.
- Specifically re-checked per the brief: ex. 98 Kurzzeitpflege (stem
  "Der Jahresbetrag gilt für Verhinderungs- und ___" — correct);
  ex. 51 Zweiter im Sprint (article: "Philipp Nawrath Zweiter im
  Sprint", key C — correct); MD14 times (Bayern–Bremen Friday 18 Dec
  20:30, Leipzig–Dortmund Saturday 19 Dec 18:30, consistent across
  P1, P4 table, P8 cloze and P8 reading text); Schindler–
  Vandenbogaerde Friday 18 December; Leipzig–Dortmund Saturday.
- MUSTER model text counted by hand: exactly 100 words, as labelled.
- P7 ex. 112 key B ("Passiv: das Geschehen steht im Mittelpunkt")
  matches the B2 lesson's own definition; ex. 116 B (schaut,
  3. Person) and ex. 118 A (spielt, 3. Person) match their stems
  ("sie schaut die Darts-WM", "Leipzig spielt gegen Dortmund").
- Ex. 57 "später (18.30 > 15.30)" and ex. 58 "früher
  (Hamburg–Schalke vor Topspiel)": keys are internally consistent
  with their notes; the underlying fixture times are core content,
  unchanged by this fan-out (freeze diff shows no core change).

## 3. Facts and dates/weekdays re-checked (`date -d`, Europe/Berlin)

All 18 weekday+date pairs in the issue verified independently:
Sonntag 20 Dec, Freitag 18 Dec, Mittwoch 2 Dec, Dienstag 8 Dec,
Montag 21 Dec, Freitag 11 Dec, Samstag 19 Dec, Dienstag 15 Dec,
Donnerstag 24 Dec, Donnerstag 17 Dec, Sonntag 13 Dec, Samstag 5 Dec,
Mittwoch 9 Dec, Mittwoch 16 Dec, Dienstag 1 Dec, Freitag 4 Dec,
Sonntag 6 Dec, Montag 7 Dec. Short forms Di 01.12., Fr 04.12.,
Mi 02.12., Mo 07.12., Sa 05.12., So 06.12., So 13.12. — all correct.
Also verified: Advent 2026 = 26 days (29 Nov–24 Dec), Wintersonnenwende
Monday 21 Dec 21:50, Avengers Wednesday 16 Dec, Dune Thursday 17 Dec,
Vorpremieren Tuesday 15 Dec, Champions League Tuesday 8 Dec /
Wednesday 9 Dec.

## 4. Visual inspection — all 8 cards

Each card viewed full-page; P2 RECHNEN region and P6 ZAHLEN box also
viewed at 2× (crops in
`scratch-proof-de-nl-r2-dec09/p2-rechnen-2x.png` and
`p6-zahlen-2x.png`); P8 answers block viewed at 2× in both halves
(`p8-keys-left-2x.png`, `p8-keys-right-2x.png`).

- P1: masthead, subtitle, tagline, headline, gloss, "DIE WOCHE IN
  ZAHLEN", contents, word of the week, Advent photo + caption,
  BLITZQUIZ 7–10, footer. Clean; no overlap, no cut text.
- P2: feature, gloss box, col-3 boxes, UND SIE?, DIE ADVENTSZEIT,
  exercises 11–28. RECHNEN region at 2×: the green rule sits clearly
  below the "Jahr." line with clean space — no strikethrough; all
  three calculation lines legible and correct. The de-en fix is
  intact.
- P3: article, gloss box, FESTWÖRTER, UND SIE?, DER TIPP, 1930
  market image + caption, exercises 29–46. Clean. (The word-bank
  split "Wintersonnenwende · Pfand" across the top of col 2 is the
  core's own layout, carried over unchanged.) Ex. 43 and ex. 45
  visibly present on the page.
- P4: article, results table (all rows legible, consistent with the
  article), gloss box, UND SIE?, exercises 47–64. The sentence
  "Leipzig gewann in Leverkusen mit 5:4 nach Verlängerung" reads
  correctly across the column break and matches the table
  (Leverkusen–Leipzig 4:5 n. V.). Clean.
- P5: article, Bitcoin chart (bars proportional: 58.9 > 48.5 > 40.8,
  values match the article), gloss box, JUGENDWÖRTER, UND SIE?,
  exercises 65–82. Ex. 73 and ex. 75 visibly present on the page.
- P6: article, comparison box ("dreimal so viel"), bar chart (393 bar
  is 3× the 131 bar), ZAHLEN box at 2×: all five rows have clear
  number/description separation; the "131 → 393" row wraps cleanly;
  DIE DEBATTE, gloss box, exercises 83–100. Clean.
- P7: three lessons (A2/B1/B2), DER WERKZEUGKASTEN, LESERBRIEFE,
  NOCH EIN WORT, SÄTZE DER WOCHE, FEHLERKLINIK, VOL.9 teaser band,
  Library of Congress photo + caption. Ex. 110 visibly present.
  Clean.
- P8: battery A–H (113–150), MUSTER model text, ANTWORTEN block.
  Both halves of the answers block at 2×: fully legible, footer
  clear, no text pressed against the footer line. Ex. 110 present
  in the block. Clean.
- No Dutch line on any page is struck through by a rule; no text
  overflows, overlaps, or invades the footer on any page (also
  confirmed by the occlusion audit, 0 flags).

## 5. Mechanical gates — all re-run independently by this round

Logs in
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-de-nl-r2-dec09/`.

- `tools/p8.py compare` (core P8 vs edition P8, total 150):
  **CLEAN** — core 150 noted, edition 150 noted, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
  (`p8-compare.json`)
- `tools/occlusion_audit.py` (edition svg/, `--core` core svg/):
  selftest OK (all 6 planted classes fired, clean controls silent);
  **0 flags** on the edition, 0 on the core, 0 NEW vs core.
  (`occlusion.log`, `occlusion.json`)
- `tools/freeze.py diff` (core svg/ vs edition svg/): rc=0.
  Added CJK = 6 characters, all U+3000 ideographic-space separators
  (p1 ×3, p8 ×3) — no added CJK letters. Added Latin strings 255
  total (p1 22, p2 31, p3 43, p4 26, p5 41, p6 24, p7 48, p8 20).
  Every added and removed string was read in full
  (`freeze-strings-r2.txt`, 424 lines): all added strings are Dutch
  explanation-layer or Dutch furniture; all removed strings are the
  corresponding German explanation-layer or furniture. No article
  text, no key, no note, no exercise stem was added or removed.
  The builder's claimed counts (CJK 6 × U+3000; Latin 255) match this
  re-run exactly. Adjudication: PASS.
- `tools/freeze.py baseline` (core re-render, extra check beyond the
  brief's three gates): **8/8 SVGs byte-identical**; shipped core
  SVGs unchanged by the run. (`freeze-baseline.log`)
- `pdftotext` print vs web: byte-identical in both modes (default
  46,545 B; `-layout` 103,394 B). Web PDF carries a real text layer.
- Web PDF slimming re-measured: `pdfimages -list` 5/5 `enc: jpeg`;
  pikepdf filter census 5/5 `/DCTDecode`, 0 Flate; 8 pages,
  1462.5 × 2025 pts, same as print.
- P8 minimum span: 9.75pt on BOTH print and web PDFs (321 spans
  each) — at the SOP floor, as the builder reported.
- `.text.md`: 150/150 answers, no duplicates; no leftover
  English/German furniture; 0 CJK characters. The "# The Lucerna"
  header line is the shared export template — the de-en donor export
  carries the identical line; the printed masthead correctly reads
  "Die Lucerna". Not a defect.
- ABSTRACT.txt: Dutch, single line, real topics of this issue
  (vierde advent, handbalfinale, Bondsraad/zorghervorming,
  Saksen-Anhalt, bitcoincrash, Spotify Wrapped, WK darts,
  jungle camp), 150 oefeningen, A2–B2. No invented facts.

## Notes (not defects)

- P3 word-bank split "Wintersonnenwende · Pfand" across the top of
  column 2 is the core's own layout, inherited unchanged.
- Ex. 57/58 fixture times (Dortmund–Augsburg 15:30, Hamburg–Schalke)
  are core content not printed elsewhere in the issue; keys are
  consistent with their own notes and the core is frozen.
- The edition's `verify.py` was deliberately NOT run in place (the
  KIT forbids it: an in-place run rewrites the shipped SVGs); the
  gates above were run against the shipped files instead, and the
  SHAs were re-measured afterwards to confirm nothing changed.

## Defects found in this round

None. Zero issues in the full round.
