# Proofread round 1 — 2026-w51-fr-it (French target, Italian explanations)

Full round on the rendered product (print PDF, 8 pages at 110 dpi, plus the
web PDF text layer, the `.text.md` export, and the SVG sources). 2026-12-10,
01:53–02:05 UTC. No issues found.

## A. Translation layer (the only thing this edition changes vs the core)

- `expl.py`: 309 keys, key set byte-identical to the core (verified
  programmatically: 0 missing, 0 extra). French headwords kept; glosses,
  headings, bridges, notes and furniture in Italian, following the W50
  same-pair edition (`Nota — ` prefix, `Pagina {n} di 8`, badge `TESTI IN
  FRANCESE　SPIEGAZIONI IN ITALIANO — L'EDIZIONE PER I LETTORI ITALIANI`).
- No French furniture leftovers in the printed text: `EXPLICATIONS EN
  FRANÇAIS` 0, `Page 1 sur 8` 0, `Réponses page 8` 0, `Lisez la une` 0.
  No English leftovers either: `EXPLANATIONS IN ENGLISH` 0, `Page 1 of 8`
  0, `Read the front page` 0, `NOTE　` 0. Italian furniture present:
  `SPIEGAZIONI IN ITALIANO` 9, `Pagina 1 di 8` 1 (per page, 8/8),
  `TOCCA A TE!` 4, `Nota —` 9, `LIVELLO A2` 3 / `LIVELLO B1` 3 /
  `LIVELLO B2` 2, `Punto di grammatica` 8.
- `stem_e1`–`stem_e5` frozen French, byte-identical to the core.
- Target-language content byte-identical to the core: `content12.py`,
  `content34.py`, `content56.py`, `content7.py`, `content8.py`, `bslib4.py`,
  `run.py` all `cmp`-identical. Only deliberate differences: `expl.py`
  (replaced), `svglib.py` (`_D5_READER` `cjk` → `latin`), `render.py` (BASE
  path + print PDF name). No `content12.py` title-size patch was needed:
  `IL BILANCIO IN TRE FRASI` fits at 23 pt (build r1, 0 HEAD TOO WIDE).
- Spot-checked translations against the French originals: ex. 53
  `moins vite` → `Più lento che nel calcio`; Q119 `jeudi 26` → `La CMP
  fallisce il 26 nov.`; cloze 109 `mardi` → `Il 15 dicembre è martedì`;
  gp3 `voce passiva: est versée`; `n_lyon6` `La più anziana ha 38 anni`;
  `bridge_fill5`/`bridge_micro6` keep the French answer words (`samedi /
  Brieuc / Soprano / 9 / Dune / 2 décembre`, `a échoué / ont adopté / a
  autorisé / peut / 18 avril 2027`).
- P8 section headers A/B/E (`TEXTE À TROUS`, `CHOIX MULTIPLE`,
  `REFORMULATION`) are hardcoded French in `content8.py` — the same in
  every edition including fr-en (verified against the fr-en P8 render);
  not a translation gap. The reader-language words appear beside them
  where `expl.py` supplies them (`C LECTURE Lettura`, `D PHRASES Frasi`,
  `F LES MOTS Parole`, `G DIALOGUE Dialogo`, `H ÉCRITURE Scrittura`,
  `MODÈLE Modello`, `Scelte:`).
- P2 weather box: there is no P2 weather box with temperatures in this
  edition; the only temperature printed is the core's P6 climate sentence
  (`15 °C`, Météo-France estimate), carried over byte-identical via the
  frozen `content56.py`. No temperatures invented anywhere.

## B. Weekday check (`date -d`, Europe/Paris — re-verified after translating)

French pairs in the printed text: lundi 14, mardi 15, mercredi 16, jeudi 17,
vendredi 18, samedi 19, dimanche 20 décembre; lundi 7, mardi 8, mercredi 9,
vendredi 11, samedi 12 décembre; dimanche 6 décembre; lundi 4 janvier —
all match `date -d`. Italian pairs (translated `date_14`–`date_20` +
`date_sub`): Lunedì 14, Martedì 15, Mercoledì 16, Giovedì 17, Venerdì 18,
Sabato 19, Domenica 20 dicembre — all match. 2027-04-18 is a Sunday
(`18 apr. 2027`, first round); 2027-01-15 is a Friday (grand oral
postponement); 2026-12-25 is a Friday. No weekday error introduced by the
translation.

## C. Exercises and answers (150)

- 150 exercises: A2 51 / B1 76 / B2 23; by page 10/15/18/18/17/18/12/42
  (registry dump vs core registry dump).
- Registry keys vs core: 149/150 identical; the single difference is #150,
  the writing label (`writing_key`), legitimately translated — not an answer
  key. Ex. 71 key `Dune` unchanged vs core (registry + printed P8
  `71. Dune (Avengers e Dune, il 16)`).
- Three-way check (`three_way_check.py`): (a) 149/150 + #150 translated
  label; (b) printed P8 keys parsed 150/150 from the print PDF, prefix
  149/150; (c) key-in-article check clean. PASS. The single (b) prefix
  mismatch (#138) is a documented pdftotext column-order artifact, not a
  PDF defect: pdftotext emitted the 139–150 column before the 109–138
  column and split `Ce soir, nous allons préparer nos affaires.` across
  the chunk boundary (`138. Ce` + the Atget caption + `soir, nous allons
  préparer nos affaires. (Futuro prossimo + préparer)`). Verified: the key
  is contiguous in the SVG source and both halves plus the note are in the
  PDF text layer; all other 149 keys are contiguous in the print text
  layer (see `three-way-138-note.log`). Exact equality is already proven
  by `p8.py compare` CLEAN (parses the SVG P8 directly).
- `p8.py extract`: noted set 121/150 (design value). `p8.py compare` vs
  core: **CLEAN** (`missing=[]`, `extra_count=0`, `keydiff=[150]`).
- `.text.md` contains all 150 answers in reading order (P8 keys flow,
  `— Pagina N —` separators), with the Italian notes; tail verified 1–150.
- P8 minimum font: 11.25 pt print and web (PyMuPDF, ≥ 9.75 pt floor).

## D. Technical gates (all re-run on the rendered build)

| Gate | Result |
|---|---|
| `run.py` (build r1, scratch copy) | 0 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`; TOTAL 150. P8-keys flow ends 2096/2560 (inside the 2560 guide, measured on the rendered card; core: 2155). Tight flows unchanged from core: P2-ex 2540, P3-main 2484, P6-ex 2555 (5 px margin — do not add lines to P6-ex). |
| `freeze.py baseline` | **8/8 SVGs byte-identical** |
| `p8.py extract` | 121/150 noted (design value) |
| `p8.py compare` | CLEAN, 0 differences (keydiff=[150] translated label) |
| `occlusion_audit.py` | **0 flags**; selftest 6 classes all fired, clean controls silent |
| `checks.py` | **PASS** (8 golden sentences verbatim with core-identical counts 2/3/4/4/2/4/4/2, badge ×1, footer VOL.8 ×8, no literal TO-FILL/week codes/`cover`/TODO in SVG text, `Pagina N di 8` on all 8 pages) |
| Print vs web text layer | byte-identical (51,920 bytes each, single explicit `pdftotext` input per file) |
| Web PDF slimming | `flate_to_jpeg.py --quality 80`: 1,318,496 B -> 379,606 B; 7/7 images DCTDecode (pdfimages + pikepdf); render diff worst 0.000206 (P1), all ≤ 0.0005 |
| Print PDF | 8 pages, 14,713,864 B, SHA-256 `5a912dba4969059d04079b37f0e9a1fab7a016fffe7c820dd5f3a965321c56ea`, 1462.5 × 2025 pts |
| Web PDF | 8 pages, 379,606 B (< 7 MB), SHA-256 `a8cebd51d5cf4ae461894a1780e8312c9bc44be923b414bf0f8c922050bfc6d5` |

No fixes were needed before this round: build r1 was green on every gate.
No content-file change vs the core.

## E. Visual check (8 pages, print PDF at 110 dpi)

- P1–P8: no overflow, no overlap, no truncation, no orphan lines; images
  in place with captions + credits; footers `Pagina N di 8` on all pages;
  P1 badge visible; P4 footer clean; P7 teaser box white text only (no
  yellow duplicate line — the core round-2 fix holds); Q105 `83 M€` on one
  line; P8 all 150 answers printed and readable; P7 F-MAIL box (editor's
  example + disclosure) complete; VOL.9 teaser complete.
- P5: `Dix-sept élèves` (round-3 fix) and grand-oral postponement to
  Friday 15 January 2027 both in place; ex. 71 in place.
- P6: calendar 9 rows + `Programma previsto, soggetto a cambiamenti — non
  sono risultati.` + `Il voto del Senato del 9 dicembre e la decisione del
  17 dicembre saranno completati.`; ex. 95/96 inside the page.
- P7: Vaugelas image + caption in place; `LES PHRASES DE LA SEMAINE　Da
  questo numero` + 8 `Punto di grammatica` lines; `CLINICA DEGLI ERRORI`
  + 4 clinic items; `LE COURRIER DES LECTEURS　LETTERE DEI LETTORI` with
  Italian comment + disclosure.
- P2 third-column whitespace after the NOTE box: same structure as the
  core (observation, not a problem). P7 teaser dark-green box whitespace:
  same as core (observation, not a problem).

## F. W50 promises (fr, 10 items) — 10/10 carried as in the core

1. Téléthon total P1/P2 ✓; 2. Ligue 1 J13 P1/P4 ✓; 3. Ligue 1 J14
   TO-FILL ✓; 4. Miss France TO-FILL ✓; 5. Senate 9 December vote TO-FILL
   + 17 December deadline as schedule ✓; 6. Fête des Lumières round-up P3
   (attendance TO-FILL) ✓; 7. handball final TO-FILL ✓; 8. Star Academy
   5 December reported P5 + 11 December prime TO-FILL ✓; 9. readers' letters
   (editor's example + disclosure, P2 still collecting, best texts promised
   VOL.9) ✓; 10. 2027 polls conditional (Ipsos 3 December / Ifop 27–30
   November / Minute News used, sources + dates given) ✓.

## G. TO-FILL (core KIT §9, 9 items) — all future tense, unfilled

Senate 9 December vote; Ligue 1 J14 results; Miss France winner; Star
Academy 11 December prime; handball semi-finals/final; PSG Doha final;
budget decision 17 December; Coupe de France round of 32; Fête des
Lumières 2026 attendance. Article pointers `seront dans ce numéro` ×2 /
`sera dans ce numéro` ×3 in the SVGs — identical counts to the core. The
core round-4 count of `seront complétés` ×1 was the P6 chart note
(`chart_note`, explanation layer), correctly translated here to `saranno
completati.` — that is the only count difference vs the core, and it is the
translation working as specified. Printed text contains no literal
`TO-FILL`, `W51`, `2026-w51`, `cover` (grep 0 each).

## H. Other compliance

- **Red line**: no international politics; all political content is French
  domestic politics (budget, 2027 election polls). ✓
- **Reader-visible rules**: printed text has no internal labels/codes/week
  numbers/`cover`/language·country kickers; P1 badge pairing visible
  (`TESTI IN FRANCESE　SPIEGAZIONI IN ITALIANO — L'EDIZIONE PER I LETTORI
  ITALIANI`); excerpt in French, shared across natives (see ABSTRACT.txt);
  title contains no masthead name. ✓
- **F-MAIL**: P7 prints the editor's example + disclosure (`Nota della
  redazione: al momento di andare in stampa non era arrivato nessun testo
  di lettore. Questo testo è quindi un esempio della redazione, indicato
  come tale — non una lettera di lettore.`); no invented reader letter. ✓
- **Abstract**: `ABSTRACT.txt` is Italian, practice-framed (150 exercises
  based on this week's topics — never news framing); contents match the
  edition.
- **8 golden sentences** (core KIT §6): verbatim, counts match the core
  per file (article 1× + P7 lesson + phrases box). ✓

## I. No issues found in this round

**Verdict: FINAL — 0 issues.**
