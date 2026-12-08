# Proofread — Round 1 (self) — 2026-w51-it-pt

Scope: the rendered product (final build 2: print + web PDFs, all 8 cards,
`2026-w51-it-pt.text.md`). Skeptical fresh-eyes pass: facts re-checked against
new sources, dates verified with `date -d`, all 150 keys read against stems and
articles, all 8 cards visually inspected, red-line scan, internal-label scan,
Portuguese-layer consistency scan (dates, grammar terms, type names).

## What was checked

### Dates (`date -d`, Europe/Lisbon)

- 2026-12-03 Thursday, 2026-12-05 Saturday, 2026-12-06 Sunday,
  2026-12-07 Monday, 2026-12-11 Friday, 2026-12-13 Sunday, 2026-12-14 Monday,
  2026-12-16 Wednesday, 2026-12-17 Thursday, 2026-12-18 Friday,
  2026-12-19 Saturday, 2026-12-20 Sunday, 2027-01-07 Thursday,
  2027-02-16 Tuesday, 2027-02-20 Saturday.
- All weekday claims in the edition agree: Dunesday Wednesday 16 Dec / Friday 18 Dec
  (US); Özpetek Thursday 17 Dec; Roma–Juventus Saturday 19 Dec; derby Sunday 13 Dec;
  Sanremo 16–20 Feb 2027 (Tue–Sat); Ballando final Saturday 19 Dec; Sarà Sanremo
  Friday 11 Dec; X Factor final Thursday 3 Dec; Ballando semifinal Saturday 5 Dec;
  Abu Dhabi GP Sunday 6 Dec; tregua until Thursday 7 Jan 2027.

### Facts re-checked against fresh sources (web, 2026-12-08)

- Dune – Parte Tre + Avengers: Doomsday both open 18 Dec 2026 (US); Italy two days
  earlier, 16 Dec — Disney Italia confirmed the 16 Dec release. Confirmed
  (9to5marvel, Expertistan, blogness.org, popcorncrew.it).
- Sanremo 2027: 16–20 Feb 2027, Teatro Ariston, 77th edition, Stefano De Martino
  artistic director + host, Sarà Sanremo Fri 11 Dec 2026 Rai 1, 23 Big +
  Sanremo Giovani winner = 24 total, six Giovani finalists (Petit, Santamarea,
  Florinda, Nausica e l'Inganno, Primogenito, Lens). Confirmed (Wikipedia,
  Eurovisionfun, Holiday.it).
- X Factor 2026: Alex Fontana won Thu 3 Dec, Unipol Forum Assago, Jake La Furia's
  team, 27, from Secondigliano, inedito «Vivian», Warner contract, 20th edition,
  7,500+ spectators; Mad-Dog 2nd, Patrizia 3rd, Giacomo Calò 4th. Confirmed
  (Insider SM, NSS G-Club, GoNaples, ANSA via KioskNews).
- Remaining facts (Serie A MD14 results/standings, Antonelli Abu Dhabi, Caro Natale
  figures, Manovra numbers, Ballando semifinal, Moretti box office) are unchanged
  target-language content from the round-3 FINAL core (build 4, 2026-12-07) and were
  re-verified with fresh sources by the it-es sibling's round 1 the same day; no
  Portuguese explanation string restates any of them with a different value
  (checked: all 35 Portuguese date strings match the core facts — see §
  "Portuguese-layer consistency").

### All 150 keys (read in full, text.md Answers section)

- Numbering 1–150 continuous; 150 stem lines.
- Match mappings verified against the printed option order: 25–28 (b/d/a/c),
  52–55 (b/a/d/c), 141–144 (b/d/c/a). All correct.
- Arithmetic: ex 85 (36−33=3), ex 86 (33+33=66) correct.
- Error exercises: ex 137 (16 Dec 2026 is Wednesday, not Tuesday), ex 139
  (strike Friday 18, not 19), ex 140 (Lazio 36, not 33) — all correct.
- Grammar keys spot-checked: 16 spendiamo, 40 è uscito, 59 meglio, 63 sono arrivati,
  93 cambi, 96 decida, 100 scaglione, 101 andremo, 105 porti, 109 cambierebbero,
  111 avessi, 112 resterei — all correct.
- Model text counted: 87 words. Key 150 prints the core ✓ form
  (`150. ✓ Modelo no quadro H (87 palavras)`).
- Keys identical to the round-3 FINAL core except ex. 150's parenthetical
  (translated, never printed as a key); registry keydiff vs core [150] only.

### Visual inspection — all 8 cards (1950×2700 PNGs)

- P1: kicker `SEMANÁRIO ITALIANO VOL.8 CINEMA SANREMO NATAL`, masthead, cinema17
  box clear of quiz rule, dune image + caption, quiz strip — clean.
- P2: tregua box, E TU? box, match set 25–28, image + caption, header
  `ESERCIZI EXERCÍCIOS PÁGINA 2` — clean.
- P3: Sanremo article, TO-FILL box, Mina image, ex 46 wrap, header PÁGINA 3 — clean.
- P4: classifica table, MD15 schedule, match set 52–55, header PÁGINA 4 — clean.
- P5: X Factor article, concerto image, Verdadeiro ou falso, header PÁGINA 5 — clean.
- P6: manovra article, classifica chart bars, congiuntivo, header PÁGINA 6 — clean.
- P7: three language columns, ERRORI TIPICI box, Manzoni image, FRASI DELLA
  SETTIMANA, LA PROSSIMA SETTIMANA — clean.
- P8: all 150 keys present, last baseline inside guide, H model text + Vermeer
  image, answers zone ends above footer with clear space — clean.
- No overlaps, no orphans, no cut text, no fine-line-through-text on any card.

### Red-line and internal-label scans (print text layer)

- Ucraina / Russia / Putin / guerra: 0 matches.
- Internal codes on reader-facing pages: `2026-w51`, `W51`, `core-it`, `fanout`,
  `SOP`, `proofread`, `lint`: 0 each.
- TO-FILL: 8 markers — production markers by design (5 items, stay unfilled).

### Portuguese-layer consistency

- Type names uniform: Completa a frase 62, Escolha múltipla 61, Associa as
  palavras 12, Forma frases 7, Verdadeiro ou falso 3, Encontra o erro 4, Escrita 1.
- Grammar terms kept Italian per W50 it-pt precedent (congiuntivo, condizionale,
  futuro semplice, passato prossimo, imperfetto); sentence frames translated.
- All 35 Portuguese date strings checked against the core Italian facts — all
  match (see FIX-LOG.md §2 for the list; the zh-tw-fr cascade dates — Bocchi
  Nov 13 2026, Leslie Jan 4 2027, Hi-Life Dec 9 2026 — do not occur in this
  edition at all; the only `Bocchi` is the person Noemi Bocchi in target text).
- Footer `SEMANÁRIO ITALIANO VOL.8 TEXTOS EM ITALIANO EXPLICAÇÕES EM PORTUGUÊS`,
  page line `Página N de 8`, `— Página N —` separators — all Portuguese, all
  consistent with the W50 it-pt style.

### Cross-page references checked

- P1→P3 (Sanremo, Moretti), P1→P4 (Roma–Juventus), P2→P4 (Lazio results),
  P2→P6 (manovra, tredicesima), P3→P1 (Özpetek), P3→P5 (X Factor),
  P5→P7 (lettere via P2 E TU? VOL.9 p.7), P6→P2 (Natale numbers), P7→P1/P2/P3/P4/P5/P6
  (FRASI page numbers) — all point to the right pages.

## Issues found during this round

None. The one defect found during the build (P8 keys flow overflow, build 1 →
build 2) was found by the mechanical gate before this round and is recorded in
FIX-LOG.md §1; this round re-verified its fix (P8 card clean, last baseline
2536.40, inside guide).

**Verdict: FINAL — 0 issues.**
