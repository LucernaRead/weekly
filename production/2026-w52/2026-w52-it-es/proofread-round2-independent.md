# Independent proofread round 2 — 2026-w52-it-es VOL.9 — 2026-12-14

NOT FINAL — 4 findings (all in the Spanish explanation layer; core
layer, answers/keys, geometry and text layer are clean). Independent
proofreader; SOP (weekly-direct/SOP.md) and brief-proofreader.md read
in full; WEEKLY-KIT, proofread-round1.md (self), trend-it.md, W51
promises (it, 5 items) and core-it round-3 FINAL report read. No file
modified except this report; run.py not run in the edition dir;
nothing published.

## Findings (fix, re-render, then a fresh full round)

1. **Deadline mistranslated: «entro il» (by/on) → «antes del»
   (before)** — shifts the legal deadline one day earlier.
   P8 answers 89 and 125: «La manovra debe aprobarse antes del 31 de
   diciembre» (core: «deve essere approvata entro il 31 dicembre»);
   answer 91: «La comisión cierra antes del 16 de diciembre» (core:
   «chiude entro il 16 dicembre»); answer 100: «Sin ley antes del 31
   de diciembre…» (core: «Senza legge entro il 31 dicembre…»).
   Should be «a más tardar el 31 / el 16 de diciembre» (or «para el…»).
2. **Answer 58 note changes the meaning**: key «più bella», core note
   «La finale è la partita più bella della settimana», printed
   Spanish «La final es el mejor partido de la semana» — *mejor*
   (best) ≠ *più bella* (most beautiful); the note no longer mirrors
   the comparative being taught. Should be «el partido más bonito».
3. **Answer 41 note is ungrammatical in both languages**: «svelare con
   avere: ha svelato a los 23 Big» — Spanish personal *a* inserted
   after the Italian verb phrase (core: «ha svelato i 23 Big»).
   Should keep the Italian example intact («ha svelato i 23 Big») or
   go fully Spanish («reveló los nombres de los 23 Big»).
4. **Answer 100 note incomplete Spanish**: «…entra el esercizio
   provvisorio» — *entrar* alone does not carry «scatta»; native form
   is «entra en vigor el esercizio provvisorio».

## Four SHA-256 — recomputed by me, all match dispatch and KIT

- text `2026-w52-it-es.text.md` 48,851 B
  `aeab04eb34e45506d3f26d7c1c0f5ba399b633513f2bb6733a402ca3c826d45a`
- print `Lucerna-VOL9-it-es.pdf` 435,572 B
  `968e0de83120931d0cf28040f744c5ec46a81bd613f9ff3699edef06115d9d01`
- web `Lucerna-VOL9-it-es.web.pdf` 365,535 B
  `7bf5c97cb43ae0b0369856147524491e7722202155cf9d7b6e8625805c796581`
- ABSTRACT `ABSTRACT.txt` 282 B
  `25bd5d089d1578df46db1d6b3ff713717d62404aae17eb6586ea7a422891084c`
  (single line, Spanish, no ASCII quotes; names La Lucerna, italiano,
  A2–B2, 150 ejercicios — SOP §9 satisfied.)

## Full-round checks (all clean apart from findings above)

- **Explanation layer read in full** via core↔edition text diff
  (381 added lines) plus all 8 cards: bridges, IN BREVE, E TU? tails,
  exercise instructions/type names, P7 error explanations and FRASI
  glosses, LETTERE disclosure, RISPOSTE headers, furniture — native
  Spanish, correct accents (¿Y TÚ?, eslálones, clasificación,
  prórroga, penaltis), no residual Italian explanation sentences.
  Italian kept only as target material: headlines/articles/stems/keys,
  captions+credits, gloss word lists, P7 columns, model text.
  «ITALIA SEMANAL» masthead strip, P3 «CULTURA CULTURA» band and P8
  «EJERCICIOS Y RESPUESTAS» are verbatim W51 it-es shipped precedent
  (checked 2026-w51-it-es text), not new defects.
- **24 unchanged notes adjudicated one by one** (16, 17, 40, 44, 45,
  46, 63, 64, 76, 77, 78, 79, 85, 86, 93, 94, 95, 96, 101, 102, 103,
  111, 134, 136): 2 arithmetic (85: 39−34=5; 86: 34+34=68), 5
  «Soggetto + verbo…» word-order labels (44–46, 134, 136), 17
  verb-form notes (infinitive + person/auxiliary label + Italian
  example form, incl. P6 congiuntivo triggers 93–96). None contains
  an explanatory sentence needing Spanish beyond the form label;
  keeping them Italian matches the W51 it-es precedent (33 unchanged
  grammar/arithmetic notes, itself citing W50) and SOP §3 (forms are
  target material). Accepted; the other 126 notes are Spanish.
- **Glossed words occur in the text**: Nota word lists are unchanged
  from core (freeze diff removes none); each listed word (finale
  secca, sosta natalizia, irrinunciabile, avanzi, botteghino,
  presenze, figurante, imbattuta, manche, tormentone, classifica,
  esercizio provvisorio, …) occurs in its page article — core round 3
  verified, spot-rechecked here against the edition text.
- **150 answers rechecked**: numbering 1–150 continuous (scripted);
  keys identical to core (p8 keydiff=[]; ex. 150 prints the ✓ model
  form with Spanish parenthetical, 95 palabras — model recounted in
  core round 3); page separators PÁGINA 1–8 correct; arithmetic and
  percentages (42,0 / 38,8 / 181,60 / 46 %) match the articles;
  contents page numbers and A2/B1/B2 badges match (P1 10 … P8 38;
  A2 46 / B1 71 / B2 33 per KIT, badges seen on cards).
- **Masthead badge + footer pairing**: La Lucerna (Italian article,
  SOP §1); every footer «La Lucerna SEMANARIO ITALIANO VOL.9 TEXTO EN
  ITALIANO EXPLICACIONES EN ESPAÑOL Página N de 8» — target×reader
  pairing visible on all 8 pages, matching tables.json es column.
- **Dates/weekdays** re-verified with `date -d` Europe/Rome:
  21 Mon – 27 Sun Dec 2026; 28 Mon, 31 Thu Dec; 1 Fri, 2 Sat, 6 Wed,
  7 Thu Jan 2027 — all as printed. Facts inherit core-it FINAL
  (round 3, fresh-searched); Spanish layer adds no new fact except
  the deadline shift in finding 1.
- **TO-FILL**: exactly 11 markers in edition text = 11 in core,
  verbatim, still boxed/unfilled (Supercoppa, Dunesday ×2, Serie A
  MD15/MD16, ski ×2, manovra, Ballando — KIT's 7 items).
- **W51 promises (it)**: Dunesday bilancio present as TO-FILL (P1+P3);
  Natale 25 + Santo Stefano 26 covered; Capodanno 31 and Serie A
  2 Jan previewed on P7; reader letters = editor's example + Spanish
  disclosure, promise rolled to VOL.10 (F-MAIL). All honoured.
- **8 cards visually inspected**: no overflow, overlap, footer
  invasion, clipped furniture or broken image; Spanish furniture
  fits its bands/boxes on every page; P8 answers end above the
  footer rule; images match captions/credits (San Siro postcard,
  panettone, Mina 1960, Stadio Olimpico, singer CC0, Manzoni/Hayez,
  Vermeer — all PD/CC0 as credited).

## Mechanical gates — rerun by me (logs in scratch-proof-it-es-r2/)

- freeze diff vs core-it: rc=0; added CJK 44 (all U+3000 separators),
  added Latin 378 (Spanish layer); removed strings are Italian
  explanation/furniture only — no article/headline/stem/key/caption/
  table/TO-FILL string removed.
- p8 compare vs core: CLEAN — 150 noted both sides, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- occlusion_audit: selftest OK (6 planted classes fired), 0 flags.
- boxtitle_check: 24 titles, 201 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep: 29 boxes, 77 candidates, 0 SPILL, 77 OBSERVE.
- pdftotext print vs web: plain 49,992 B and layout 105,536 B, both
  byte-identical; both PDFs 8 pages, 1462.5×2025 pt; web fonts
  embedded/subset/unicode (Newsreader, UnifrakturMaguntia, Noto CJK
  SC for U+3000 only).

Fix findings 1–4 in the explanation source, re-render, and run a
fresh full independent round before delivery (SOP §8.4).
