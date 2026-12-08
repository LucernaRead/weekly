# Proofread round 1 — 2026-w51-it-fr (self, 2026-12-07)

Skeptical fresh-eyes round on the rendered product (build 3, final).
Method: facts re-checked against the core (round-3 FINAL) and against
`date -d` for every weekday/date pairing; all 195 French map values read
one by one (`french_review.txt`); all 150 keys verified via p8 compare +
text.md answers; all 8 cards visually inspected; P8 last baseline and D2
junctions measured on the rendered product (not the flow cursor).

## 1. Dates (all verified with `date -d`, Europe/Rome)

| Claim in the edition | `date -d` | Verdict |
|---|---|---|
| giovedì 3 dicembre (X Factor final) | 2026-12-03 Thursday | ✓ |
| sabato 5 dicembre (Ballando semifinal) | 2026-12-05 Saturday | ✓ |
| lunedì 7 dicembre (Serie A MD14 Monday games) | 2026-12-07 Monday | ✓ |
| mercoledì 9 dicembre (commission resumes) | 2026-12-09 Wednesday | ✓ |
| giovedì 10 dicembre (amendment deadline) | 2026-12-10 Thursday | ✓ |
| venerdì 11 dicembre (Sarà Sanremo) | 2026-12-11 Friday | ✓ |
| domenica 13 dicembre (derby Lazio–Roma) | 2026-12-13 Sunday | ✓ |
| lunedì 14 dicembre (issue start) | 2026-12-14 Monday | ✓ |
| martedì 15 dicembre (Coppa Italia) | 2026-12-15 Tuesday | ✓ |
| mercoledì 16 dicembre (Dunesday in Italy) | 2026-12-16 Wednesday | ✓ |
| giovedì 17 dicembre (Özpetek film) | 2026-12-17 Thursday | ✓ |
| venerdì 18 dicembre (US Dunesday; truck strike) | 2026-12-18 Friday | ✓ |
| sabato 19 dicembre (Ballando final; Roma–Juventus) | 2026-12-19 Saturday | ✓ |
| domenica 20 dicembre (Atalanta–Napoli) | 2026-12-20 Sunday | ✓ |
| venerdì 25 dicembre (Natale) | 2026-12-25 Friday | ✓ |
| sabato 26 dicembre (Santo Stefano) | 2026-12-26 Saturday | ✓ |
| 6 gennaio (Mercatino closes; Epifania) | 2027-01-06 Wednesday | ✓ |
| 7 gennaio (truce ends) | 2027-01-07 Thursday | ✓ |
| 16–20 febbraio 2027 (Sanremo) | 2027-02-16 Tue – 2027-02-20 Sat | ✓ |
| 15 ottobre (DPB sent to Brussels) | 2026-10-15 Thursday | ✓ |
| 28 ottobre (Council of Ministers approves) | 2026-10-28 Wednesday | ✓ |

The "LA SETTIMANA / GIORNO PER GIORNO" box (LUN 14 – DOM 20) and the
"IL PROGRAMMA DELLA 15ª GIORNATA" table (VEN 11.12 – LUN 14.12) are
consistent with the same calendar.

## 2. Facts restated in the French layer

Every French note that restates a fact was checked against the Italian
article text (the core): Dunesday dates (16 IT / 18 US), €17.8bn Christmas
spending, 216 €/person gifts, 74 €/person dinners, IMU saldo 16 dicembre,
truck strike 18 dicembre, truce to 7 gennaio, Mercatino closes 6 gennaio,
+26% heating, 23 Big, 24º Campione, Moretti first by spectators,
Lazio 36 / Roma–Inter–Milan 33 / Como 29 / Frosinone–Juventus 24,
Bologna–Roma 1–0, Frosinone–Inter 4–4, derby 13 dicembre 12.30,
Roma–Juventus 19 dicembre 20.45, Alex Fontana (Secondigliano, Napoli;
«Vivian»; Jake La Furia's team), Anna Safroncik 100 punti bonus,
Ballando final 19 dicembre, ~6,558 amendments, DPB 15 ottobre,
€2.5bn energy intervention, deficit 3.4% of GDP, Irpef 33% to €55,000
(art. 9), manovra vote by 30–31 dicembre. All match the core; no French
note invents or changes a number, date, or name.

## 3. All 150 keys

- `p8.py compare` vs core P8: CLEAN, missing=[], extra=[], keydiff=[150]
  (informational only: the Scrittura key is the explanation layer).
- `.text.md` answers appendix: 150 distinct, missing=[], extra=[].
- Registry counts identical to core (pages, levels, types, model 87 words).

## 4. French layer — full read of all 195 map values

Read every French value against its Italian source. Grammar, agreement,
and terminology checked (subjonctif/conditionnel/futuro semplice terms,
"la manovra est la loi de finances", "la tranche s'élargit (art. 9)",
"le solde de l'IMU", "les résidences secondaires", "un match nul",
"une remontée", "les quatre dimanches avant Noël"). Two terse glosses
were examined and kept deliberately: "finalisti = finalistes (pluriel)"
and "vincitore = vainqueur" — the French equivalent itself carries the
meaning, and the fuller facts (six finalists; who wins the final) stand
in the article and in the sibling notes ("Campione = celui qui remporte
le Festival"). Not issues.

### Issue found (1) — fixed in build 3

- **IN BREVE, SERIE A item, P1**: the French sentence kept Italian
  weekdays — "Il derby est domenica 13 dicembre ; Roma–Juventus sabato 19."
  — while the same box's SANREMO item ("«Sarà Sanremo» est vendredi 11
  dicembre") and the P8 keys for the same facts (50: "Le derby est
  dimanche 13 décembre à 12 h 30"; 51: "Roma–Juventus, c'est samedi 19
  dicembre") use French weekdays, per the W50 IN BREVE pattern
  (verb + weekday in French, Italian nouns/dates kept).
  Fixed to "Il derby est dimanche 13 dicembre ; Roma–Juventus samedi 19.
  (Pagina 4)" — same character lengths (dimanche/domenica 8, samedi/sabato
  6), no reflow; re-rendered (build 3) and re-gated (all green);
  P1 card re-inspected.

## 5. Cards — visual inspection, all 8

- P1: masthead, Dunesday article, LA SETTIMANA IN CIFRE, ADESSO TU 1–6,
  LA SETTIMANA box, IN QUESTO NUMERO, LA PAROLA, dune image, IL CINEMA
  DEL 17, IN BREVE (3 items, fix verified), QUIZ LAMPO 7–10. No overlap,
  no truncation, no orphan.
- P2: Caro Natale article, LA FRASE PER RICORDARE, gloss, mercatino
  image, LO SAPEVI?, E TU?/ET TOI ?, E LA SETTIMANA SCORSA?, LA TREGUA
  box, ESERCIZI 11–28 (match-set instr at 16.5pt clears the right
  column). Clean.
- P3: Sanremo article, TO-FILL boxes present and unfilled, Mina image,
  IL PROGRAMMA, E TU?, ESERCIZI 29–46. Clean.
- P4: Serie A article, stadio image, LA CLASSIFICA box, E TU?,
  15ª GIORNATA table, ESERCIZI 47–64 (match-set instr fits). Clean.
- P5: Alex Fontana article, concerto image, IL PIANO DELLA SETTIMANA,
  I GIOVANI IN NUMERI, E TU?, ESERCIZI 65–82 (Vrai ou faux). Clean.
- P6: manovra article, press-time Note, gloss, LA STRADA DELLA MANOVRA,
  LEGGERE I NUMERI, chart (36/33/33/33/29/24/24), I NUMERI DELLA
  MANOVRA, ESERCIZI 83–100. Clean.
- P7: grammar clinics (futuro / congiuntivo / periodo ipotetico) with
  French notes, ERRORI TIPICI/ERREURS with French corrections,
  LA PAROLA, LETTERE DEI LETTORI, Manzoni image, FRASI DELLA SETTIMANA
  (8 phrases + French), LA PROSSIMA SETTIMANA band. Clean.
- P8: exercises 113–150, RISPOSTE/RÉPONSES 1–150 in 4 columns, model
  text, Vermeer image. Last key baseline 1902.30pt = 2536.40px, inside
  the 2560 guide, clear space to the footer. Clean.

## 6. Reader-facing surface

No internal labels, language codes, week numbers, or process language on
any card. "VOL.8" is the printed volume (reader-facing, as in the core).
TO-FILL markers stay boxed and unfilled (8), as in the core.

## 7. Build defect found before round 1 (see FIX-LOG.md)

Build 1 P8-keys flow overflowed (ends y=2595 vs bottom 2552): 5 French
answer notes wrapped to 2 lines where the Italian took 1. All 5 shortened
to one line each ("Le duel Dune–Avengers s'appelle Dunesday",
"En moyenne, 216 euros par personne pour les cadeaux",
"indiscrezioni = des rumeurs non officielles",
"Anna Safroncik a gagné la demi-finale avec 100 points bonus",
"La loi de finances doit être votée d'ici les 30–31 dicembre").
Build 2: flow ends y=2546, 0 overflow; wrap analysis 152 = 152 lines.

**Verdict: FINAL — 0 issues.**
