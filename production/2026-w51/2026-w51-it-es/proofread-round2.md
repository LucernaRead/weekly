# Proofread — Round 2 (independent) — 2026-w51-it-es

Scope: the rendered product (final build 2: print + web PDFs, all 8 cards,
`2026-w51-it-es.text.md`, ABSTRACT.txt). I did NOT build this edition.
Verified against the product, not the builder's claims. SHAs re-checked:
print `5b6191db50511bccd21388bd294340da712d9eac8ca081776f7b3921e832b622`
(334,497 B), web `e938dadd44ee355377b7233ed89f259c5d4bf40ad037f7a292a6af12f6d41e9d`
(961,990 B), text `b0129bdb06a35c09271a166cf2b4780966fb6cf34a7132475777d118993cc0d4`
(50,770 B), ABSTRACT `a54398b7481a7d68600aca1559bbbb956f8c1ad06a45d2ac536ac01392a3d523`
(252 B) — all match WEEKLY-KIT.md.

## Extra-care items (from build history)

### P3–P6 exercise headers now numbered — CONFIRMED
- Text: `ESERCIZI　EJERCICIOS PÁGINA 2/3/4/5/6` on all five headers
  (text.md lines 241, 355, 499, 611, 763).
- SVGs: `PÁGINA 3/4/5/6` present in p3/p4/p5/p6 SVGs; cards p3–p6 visually
  show the numbered headers. Build-1 defect is fixed.

### P8 last baseline — MEASURED INDEPENDENTLY
- SVG `<text y>` for `73. tesoretti — tesoretti = los premios extra del programa`:
  **2548.90 SVG units**.
- Print PDF span origin for the same text: **1911.68 pt → 2548.91 SVG units**
  (×4/3). The two agree to 0.01.
- Guide 2560 → **margin 11.09–11.10 units inside**. Confirmed.
- (The run log's "flow ended y=2559" is the flow cursor, not a baseline;
  it does not contradict the measurement.)

### Slim print PDF image quality — CHECKED
- Print PDF 334,497 B (fat was 10,980,521 B). No fat PDF survives on disk
  to A/B against, so I judged the rendered cards: all 7 photos (dune desert,
  mercatino, Mina 1960, stadio, concerto, Manzoni, Vermeer) are clean at
  full-card view — no blockiness, banding or blur.
- `pdfimages -list`: 7 JPEGs, effective 61 PPI on the 1462.5×2025 pt design
  canvas = 150 PPI at A4, exactly the pipeline target; sizes 5–16 KB each.
  No visible degradation.

## Facts re-checked against fresh sources (web, 2026-12-07)

- Dune – Parte Tre + Avengers: Doomsday both 18 Dec 2026 (US); Italy
  16 Dec, two days earlier. Confirmed (Polygon, ScreenRant, 3DVF, CBR).
  "Dunesday" coinage and Barbenheimer parallel confirmed.
- Sanremo 2027: 16–20 Feb 2027, Teatro Ariston, 77th edition, Stefano De
  Martino artistic director + host, Sarà Sanremo Fri 11 Dec 2026 21:30 Rai 1,
  23 Big + Giovani winner = 24, six Giovani finalists (Florinda, Petit,
  Santamarea, Lens, Nausica e l'Inganno, Primogenito) with matching song
  titles. Confirmed (AllMusicItalia, Culturera, Gazzetta di Pantelleria).
- Serie A MD14: all 8 scores confirmed (Bologna–Roma 1–0, Monza–Como 2–0,
  Frosinone–Inter 4–4, Napoli–Lecce 0–1, Genoa–Torino 2–2, Lazio–Atalanta
  2–2, Juventus–Udinese 4–0, Milan–Parma 1–0); scorers confirmed (Kessié
  pen 20', Krstović 27', Floriani Mussolini 35', Zaccagni 46'; Pio Esposito
  73' + 91', Luis Henrique 90'; Inter comeback from 4–1). Standings
  confirmed exactly: Lazio 36, Roma/Inter/Milan 33, Como 29, Frosinone/
  Juventus 24. Lazio the only unbeaten side (11W 3D = 36) — FRASI gloss
  "11 victorias y 3 empates" is arithmetically correct. Roma's 13-match
  unbeaten run ends (10W 3D before the loss). MD15 schedule confirmed
  (Udinese–Frosinone Fri 11 20:45; Lazio–Roma Sun 13 12:30; Inter–Torino
  Sun 13 15:00; Parma–Fiorentina Sun 13 18:00; Napoli–Milan Sun 13 20:45;
  Atalanta–Genoa Mon 14 18:30; Como–Bologna Sat 12 20:45).
- X Factor 2026: Alex Fontana won Thu 3 Dec, Unipol Forum Assago, 20th
  edition, Jake La Furia's team, 27, from Secondigliano, inedito «Vivian»,
  Warner contract, 7,500+ spectators; Mad-Dog 2nd, Patrizia Napolano 3rd,
  Giacomo Calò 4th; ten years of music. Confirmed (ANSA-derived outlets,
  Wikipedia, Sisal).
- Antonelli: 3rd at Abu Dhabi GP Sun 6 Dec 2026, world champion.
  Confirmed (formula1.com, Crash, Italian F1 press).
- Manovra: ~26 miliardi, 157 articoli, deficit 3.4% of GDP in 2027, Irpef
  33% to 55,000 euro (art. 9), forfettario 100,000, Fondo sanitario
  146.3 miliardi (+3.4), ~700 segnalati amendments, Aula 18 Dec.
  Confirmed (Osservatorio CPI / Riparte l'Italia, PMI.it, Treccani).
  "Condono edilizio" appears only as a topic of amendments ("I nodi?"),
  not as a claim about the government text — correct framing.
- Moretti box office, weekend 3–6 Dec (Cinetel, presenze criterion since
  1 Dec): «Succederà questa notte» 144,028 presenze / 1,061,425 euro,
  first by spectators; «La notte delle fragole» 142,325 / 1,062,022, first
  by takings. Confirmed exactly (Cinecittà News, ANSA, CineGuru).
- Ballando: first semifinal Sat 5 Dec, Safroncik/Lini won (107 points:
  47 + 60 tesoretto, all three tesoretti, 100-point bonus), first overall,
  final Sat 19 Dec, 21st edition, Milly Carlucci. Confirmed (Mistermovie,
  Tallkz, KissKiss).
- Dates (`date -d`, Europe/Rome): 2026-12-03 Thu, 04 Fri, 05 Sat, 06 Sun,
  07 Mon, 11 Fri, 13 Sun, 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri,
  19 Sat, 20 Sun; 2027-01-07 Thu, 2027-02-16 Tue, 2027-02-20 Sat.
  All weekday claims agree, including: Dunesday Wed 16 Dec / Fri 18 Dec
  (US); Özpetek Thu 17 Dec; Roma–Juventus Sat 19 Dec; derby Sun 13 Dec;
  Sanremo Tue–Sat 16–20 Feb 2027; Ballando final Sat 19 Dec; Sarà Sanremo
  Fri 11 Dec; X Factor final Thu 3 Dec; Ballando semifinal Sat 5 Dec;
  Abu Dhabi GP Sun 6 Dec; tregua until Thu 7 Jan 2027; Natale Fri 25 Dec;
  20 Dec = fourth Sunday of Advent; UCL MD6 Tue–Wed 8–9 Dec.
- Verification gap (tooling, not a product finding): two fresh-source
  searches — Caro Natale survey figures and the autotrasporto
  strike / tregua details — failed twice with a disk-quota spool error
  in the search tool, and were not re-run. Those claims sit in Italian
  text frozen byte-identical from the round-3 FINAL core (freeze diff
  proves no Italian article string changed), and round 1 verified them
  against fresh sources. No issue is asserted or implied.

## All 150 keys (read in full, text.md Answers section)

- Numbering 1–150 continuous; 138 EXERCISE lines + 12 match exercises
  (24 MATCH lines) = 150.
- Match mappings verified against the printed option order: 25–28 (b/d/a/c),
  52–55 (b/a/d/c), 141–144 (b/d/c/a). All correct.
- Arithmetic: ex 85 (36−33=3), ex 86 (33+33=66) correct.
- Error exercises: ex 137 (16 Dec 2026 is Wednesday, not Tuesday),
  ex 139 (strike Friday 18, not 19), ex 140 (Lazio 36, not 33) — correct.
- Grammar spot-checked: 16 spendiamo, 40 è uscito, 59 meglio, 63 sono
  arrivati, 77 ci saranno, 93 cambi, 94 voti, 95 trovi, 96 decida,
  100 scaglione, 101 andremo, 103 vincerà, 105 porti, 106 vinca, 107 sia,
  109 cambierebbero, 110 leggeremmo, 111 avessi, 112 resterei — all correct.
- Model text counted: 87 words. Key 150 prints the core ✓ form.
- P8 answers zone on the card: spot-checked printed keys 1, 25, 52, 73,
  85, 112, 113, 128, 150 against text.md — all agree.

## Language

- Spanish native layer: instructions, glosses, bridges and answer notes
  read correctly; no grammar errors found; "Relaciona las palabras",
  "Completa la frase", "Opción múltiple", "Forma frases",
  "Verdadero o falso", "Encuentra el error", "Escritura" used consistently.
- Italian frozen content: spot-checked article sentences against core-it
  text.md (Dunesday lead, Serie A lead, X Factor lead, manovra lead) —
  identical; freeze diff confirms no Italian article string changed
  (added strings are Spanish explanations/labels, removed strings are
  Italian explanations — full unique-added list reviewed, 263 strings).
- No residual wrong-language strings; no English words in the print text
  layer (word scan for the/and/with/for/from/this/that/week/page/exercise/
  answer/welcome: 0 hits).

## Visual inspection — all 8 cards (1950×2700 PNGs)

- P1: kicker, masthead, headline box, dune image + caption, quiz strip —
  clean. No overlap.
- P2: tregua box, E TU? box, match set 25–28, mercatino image — clean.
- P3: Sanremo article, TO-FILL box, Mina image, ex 46 wrap — clean.
- P4: classifica table, MD15 schedule (striped rows, aligned), match set
  52–55, stadio image — clean.
- P5: X Factor article, concerto image, Vero o falso — clean.
- P6: manovra article, classifica bar chart (bar lengths proportional:
  36 > 33 > 29 > 24), congiuntivo — clean.
- P7: three language columns, ERRORI TIPICI box, Manzoni image, FRASI
  DELLA SETTIMANA with correct page numbers, LA PROSSIMA SETTIMANA — clean.
- P8: all 150 keys present, last baseline inside guide, H model text +
  Vermeer image, answers zone ends above footer with clear space — clean.
- No overlaps, no orphans, no cut text, no fine-line-through-text on any
  card. Occlusion audit independently re-run: 0 flags (selftest OK).

## Reader-facing hygiene

- Red-line scan (print text layer): Ucraina / Russia / Putin / guerra: 0.
- Internal codes: `2026-w51`, `W51`, `core-it`, `fanout`, `SOP`,
  `proofread`, `lint`, `cover`: 0 each.
- Excerpt/title: the edition's headlines contain no masthead name; the
  `# La Lucerna · VOL.8` first line of text.md is the standard export
  header, identical in sibling it-en / it-fr text.md files (not an
  edition title). No language·country kickers beyond the bilingual
  section labels that are the paper's furniture.
- ABSTRACT.txt is Spanish, practice framing ("semanario italiano para
  aprender italiano … 150 ejercicios con respuestas") — never news framing.
- Cross-page references: P1→P3 (Moretti), P1→P4 (Roma–Juventus), P2→P4
  (Lazio results), P2→P6 (manovra, tredicesima), P3→P1 (Özpetek),
  P3→P5 (X Factor), P2 E TU?→VOL.9 p7 (Lettere), FRASI page numbers
  (P1, P2, P2, P3, P4, P5, P6, P6) — all point to the right pages.
  IN QUESTO NUMERO page list (P2–P8) matches the edition.

## Print vs web

- Print vs web text layers byte-identical (plain and layout, via pdftotext
  on individual files).
- Web PDF has a real text layer (7,885 words extracted).

## TO-FILL — all 5 items boxed and unfilled (8 markers)

- P3: 3 markers — Sanremo cast (23 Big + Giovani winner), in the
  "I 23 BIG (TO-FILL)" box.
- P4: 4 markers — Serie A MD14 Monday 7 Dec games (article + classifica
  footnote), UCL MD6 8–9 Dec, Serie A MD15 results 11–14 Dec.
- P6: 1 marker — manovra commission votes 16 Dec.
- Total 8 markers, all present, none filled.

## Gates re-run by me (tools/venv/bin/python only)

- `run.py` totals (run on a scratch copy, never in the edition dir):
  TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE; by level A2 46 / B1 71 /
  B2 33; by page 1:10, 2–6:18 each, 7:12, 8:38; by type Completa la frase
  62, Opción múltiple 61, Relaciona las palabras 12, Forma frases 7,
  Verdadero o falso 3, Encuentra el error 4, Escritura 1; model words 87.
- `head_check.py` on the full run log: PASS, 0 defects.
- `p8.py` extract: 150/150 noted. `p8.py` compare vs core-it P8: CLEAN —
  missing=[], extra_count=0, uncertain=[], keydiff=[].
- `occlusion_audit.py`: 0 flags (selftest OK, all 6 planted classes fired).
- `spill_sweep.py`: 0 SPILL (29 boxes, 72 candidates, 72 OBSERVE).
- `boxtitle_check.py`: 0 DEFECT, 0 OBSERVE, 0 marginal (24 titles,
  207 body lines).
- `freeze.py` baseline: 8/8 core SVGs byte-identical; core integrity
  confirmed unchanged.
- `freeze.py` diff: rc=0; added CJK 43 (all U+3000 furniture separators),
  added Latin 367; per-page totals match KIT; added strings adjudicated
  (Spanish explanation layer only).
- SVG SHAs re-checked against KIT: all 8 match (p1 `10e898a6…`,
  p2 `555d83cc…`, p3 `7983c226…`, p4 `a33a5556…`, p5 `fcda812a…`,
  p6 `09e6c5d2…`, p7 `b2a33073…`, p8 `4b859117…`).
- U+3000 separators: 117 total across pages (16/14/14/16/13/16/13/15).

## Issues found

None.

**Verdict: FINAL — 0 issues.**
