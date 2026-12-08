# Proofread round 1 — 2026-w51-it-ko (Italian target × Korean reader)

Self-proofread of the rendered product (cards + print/web PDFs), 2026-12-07.
Italian target text is byte-identical to FINAL core-it (freeze-diff adjudication
in WEEKLY-KIT.md §5); this round re-checked the facts against fresh sources
and reviewed the whole Korean explanation layer line by line.

## 1. Facts re-checked against fresh sources (2026-12-07)

| Fact in the edition | Fresh-source check | Result |
|---|---|---|
| Dunesday: Dune – Parte Tre + Avengers: Doomsday both in Italy Wed 16 Dec, US Fri 18 Dec; "Dunesday" nickname; Barbenheimer parallel | ilcineocchio.it, europesays.com, culturera.com, wonderchannel.it — all confirm Italy 16 Dec, US 18 Dec, "Dunesday" | OK |
| Caro Natale: €17.8bn, +8.4%; gifts €9.2bn, €216/person +6%; meals €74/person +17%; heating +26% (Facile.it + Consumerismo No Profit) | facile.it / consumerismo.it press release — all numbers exact | OK |
| Sanremo 2027: Sarà Sanremo Fri 11 Dec 21:30 Rai 1, De Martino + Mariasole Pollio; 23 Big announced; 6 Giovani finalists (Florinda, Santamarea, Petit, Primogenito, Nausica e l'Inganno, Lens) for the 24th spot; festival 16–20 Feb 2027, Teatro Ariston, 77th edition | allmusicitalia.it, culturera.com, gazzettadipantelleria.it — all confirm | OK |
| Serie A MD14 (4–7 Dec): Bologna–Roma 1-0, Monza–Como 2-0, Frosinone–Inter 4-4, Napoli–Lecce 0-1, Genoa–Torino 2-2, Lazio–Atalanta 2-2 (Kessié pen 20', Krstović 27', Floriani Mussolini 35', Zaccagni 46'), Juventus–Udinese 4-0, Milan–Parma 1-0; table Lazio 36, Roma/Inter/Milan 33, Como 29, Frosinone/Juventus 24; Roma's 13-match unbeaten run ended, Lazio only unbeaten; Mon 7 Dec Venezia–Sassuolo 18:30, Fiorentina–Cagliari 20:45 still to play | tuttoatalanta.com, italiansoccerseriea.com, bloooog.it, ilmionapoli.it — all results + table exact | OK |
| X Factor: Alex Fontana wins, 27, Secondigliano, team Jake La Furia, «Vivian», final Thu 3 Dec Unipol Forum Assago, 7,500+ spectators, Warner contract; Mad-Dog 2nd, Patrizia Napolano 3rd, Giacomo Calò 4th; 20th edition | sisal.it, euroborsa.it, ecampania.it, metrotoday.it, radioglobo.it, cineblog.it — all confirm | OK |
| Ballando: first semifinal Sat 5 Dec, Anna Safroncik + Leonardo Lini won with 100-point bonus + all three tesoretti, top of overall table; final Sat 19 Dec | corrieredipalermo.it, fattitaliani.it, kisskiss.it — all confirm | OK |
| Manovra: ~€26bn, 157 articles, Council of Ministers 28 Oct, Irpef 33% to €55,000 (art. 9), health fund €146.3bn +€3.4bn, forfettario to €100,000, Parliament must pass by 31 Dec | theitalydesk.substack.com, studiopizzano.it, treccani.it, metrotoday.it, studiopiccione.it — all confirm | OK |
| Manovra amendments "circa 6.558, circa 700 segnalati" | Carried from core-it FINAL (round 3 verified); no fresh source contradicted it in this round's searches | OK (carried) |
| Moretti «Succederà questa notte»: out Thu 3 Dec, first for presenze (144,028) | Carried from core-it FINAL (round 3 verified) | OK (carried) |

## 2. Weekdays verified with `date -d` (Europe/Rome)

1 Dec Tue, 3 Dec Thu, 5 Dec Sat, 6 Dec Sun, 7 Dec Mon, 11 Dec Fri, 14 Dec Mon,
15 Dec Tue, 16 Dec Wed, 17 Dec Thu, 18 Dec Fri, 19 Dec Sat, 20 Dec Sun,
25 Dec Fri — all match the edition's usage (16 Dec 수요일, 18 Dec 금요일,
11 Dec 금요일, 13 Dec 일요일, 19 Dec 토요일, 3 Dec 목요일, 17 Dec 목요일,
7 Dec 월요일, 5 Dec 토요일, 6 Dec 일요일).

## 3. Korean layer review (all 296 Korean-bearing lines in .text.md)

- Numbers/dates/weekdays in every Korean gloss, bridge, instruction and key
  note checked against the Italian source and §1: 17,8 → 178억, €2.5bn → 25억,
  11승 3무 = 36점, 6,558 emendamenti, 87-word model text — all correct.
- All 150 key notes reviewed: answers match the Italian facts (e.g. Q7 B
  mercoledì, Q10 A 19 Dec Sat 20:45, Q21 B seconde case, Q23 B 6 gennaio,
  Q47 B 36 punti, Q69 B 100 punti bonus, Q80 Vero / Q81 Falso / Q82 Falso,
  Q104 B vedrò / Q108 B vinca / Q112 B resterei, ERRORI TIPICI keys 137–140).
- Match-set rights are shuffled by design (25–28, 52–55, 141–144); the keys
  confirm the correct pairings.
- LETTERE disclosure is faithful to core ("editor's example, no real letters
  arrived"): 편집부 예시: 마감 때까지 진짜 편지가 오지 않았어요…
- E TU? VOL.9 p. 7 claim is faithful to core
  ("le migliori escono nel VOL.9 (pagina 7, «Lettere dei lettori»)").
- No leftover English explanation literals (inventory check: none);
  checks.py forbidden strings (2026-w51 / W51 / TODO / standalone "cover")
  all 0.

## 4. Visual inspection (all 8 cards + dense zooms)

- P1: masthead, Dunesday article, quiz — clean; footer + page line correct.
- P2: Caro Natale article, mercatino image, LO SAPEVI? / E TU? boxes — clean.
- P3: Sanremo article, TO-FILL markers, Mina photo, exercises — clean.
- P4: Serie A article, classifica box, 15ª giornata table, exercises — clean.
- P5: Fontana article, photo, IL PIANO / I GIOVANI boxes, exercises — clean.
- P6: Manovra article, LA STRADA timeline, bar chart (Lazio 36 longest),
  I NUMERI box, exercises — clean.
- P7: three grammar columns, Manzoni photo, ERRORI TIPICI / LA PAROLA /
  LETTERE boxes (LETTERE ends 1559.5, clear of the FRASI rule), FRASI quotes,
  LA PROSSIMA SETTIMANA band — clean.
- P8: exercises A–H, model text (87 words), Vermeer image, RISPOSTE keys
  in 4 columns with — 제 N 면 — separators; last key baseline 2483.66,
  max text 2536.40, footer rule 2596 — clean.
- Deduped print PDF p. 1 rendered and viewed: all Korean glyphs correct,
  no blank/wrong CJK (font_dedup pitfall check).
- Band-head zooms (P2 VITA, P6 APPROFONDIMENTO): Latin–Korean gap clear.

## 5. TO-FILL items (8 markers, 5 items — unchanged from core, fill round pending)

1. Sanremo 2027: 23 Big + Giovani winner (P3; announced Fri 11 Dec, Rai 1).
2. Serie A MD14 Mon 7 Dec games, Venezia–Sassuolo 18:30, Fiorentina–Cagliari 20:45 (P4).
3. Champions League MD6, 8–9 Dec (P4).
4. Serie A MD15 results, 11–14 Dec (P4).
5. Manovra commission votes, 16 Dec (P6).

Fill round must run after each event; no results invented.

**Verdict: FINAL — 0 issues.**
