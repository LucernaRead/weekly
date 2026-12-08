# Proofread — Round 1 (self, fan-out it-de) — 2026-12-07

Edition `2026-w51-it-de` (Italian target, German reader). Proofreader: the
fan-out builder, fresh-eyes pass on the RENDERED product (8 cards, both PDFs,
text.md), after all build gates passed. The Italian core is round-3 FINAL
(0 issues); this round re-verifies the facts against new live sources, the
dates with `date -d`, all 150 keys, and the German explanation layer for
language errors. Nothing in the Italian target content was changed; the only
edits made during this build were to the German explanation layer and to one
rendering condition (see FIX-LOG.md).

## Method

1. Dates: `date -d` in Europe/Rome for every date named in the edition.
2. Headline facts: fresh web searches, 2026-12-07, against official/press
   sources (Warner Bros., Marvel/Disney, Rai/Sanremo coverage, X Factor
   coverage, Ballando coverage, Serie A tables/results, Chamber of Deputies
   manovra dossier).
3. All 150 keys: edition registry (stub-dump, safe method) diffed against the
   core registry — n/page/level/key identical; type labels the intended
   German translations; notes German except the 29 intended Italian
   exceptions (conjugation meta-notes, "Soggetto + verbo" formula labels,
   arithmetic notes).
4. German layer: full re-read of every German string (heads, bridges,
   glosses, notes, P8 legend, model-text label) in text.md and on the cards.
5. Visual: all 8 cards inspected (done during the build; re-confirmed here).
6. TO-FILL: counted in SVGs and text.md; none filled.

## Date verification (`date -d`, Europe/Rome) — all correct

| Date | Weekday | Where used |
|---|---|---|
| 2026-12-14 | Monday | issue week start; MD15 Monday games |
| 2026-12-15 | Tuesday | Coppa Italia Bologna–Palermo |
| 2026-12-16 | Wednesday | Dunesday in Italy; IMU saldo |
| 2026-12-17 | Thursday | Özpetek film; tregua starts |
| 2026-12-18 | Friday | US release; freight strike; Lecce–Inter |
| 2026-12-19 | Saturday | Ballando final; Roma–Juventus 20.45 |
| 2026-12-20 | Sunday | Atalanta–Napoli; 4th Advent Sunday |
| 2026-12-11 | Friday | Sarà Sanremo (Big announcement) |
| 2026-12-13 | Sunday | Lazio–Roma derby |
| 2026-12-03 | Thursday | X Factor final |
| 2026-12-06 | Sunday | MD14 weekend |
| 2026-12-07 | Monday | MD14 Monday games (TO-FILL) |
| 2027-02-16 → 2027-02-20 | Tue → Sat | Sanremo 2027 |
| 2027-01-06 | Wednesday | Duomo market closes (Epiphany) |
| 2027-01-07 | Thursday | tregua ends |
| 2026-12-25 | Friday | Natale (P7 next-week box) |

Note Q137 ("Der 16. Dezember 2026 ist Mittwoch, nicht Dienstag") and Q139
("Der Streik ist Freitag, 18. Dezember, nicht am 19.") are correct as
written; the wrong options they correct (Tuesday 16th, strike on the 19th)
are the planted errors, not edition errors.

## Fact re-checks against live sources — all confirmed

- **Dune: Part Three** — North America Dec 18, 2026; international from
  Dec 16; Italy Dec 16 (Wednesday), Germany Dec 17 (Warner Bros. /
  Legendary). Edition: correct.
- **Avengers: Doomsday** — US Dec 18, 2026; Italy Dec 16 (Marvel/Disney).
  Edition: correct; the "Dunesday" same-day concept holds in Italy.
- **Sanremo 2027** — Feb 16–20, 2027, Teatro Ariston, 77th edition;
  Stefano De Martino conductor + artistic director; 24 artists (23 chosen
  + 1 Sanremo Giovani winner); Big announced Fri Dec 11, 2026 at Sarà
  Sanremo. Edition: correct; the 23 Big + Giovani winner is TO-FILL (1)
  because the announcement is Dec 11, after this build.
- **X Factor (Italy, 20th edition)** — Alex Fontana won the final Thu
  Dec 3, 2026, Unipol Forum, team Jake La Furia; inedito "Vivian";
  runner-up Mad-Dog, then Patrizia Napolano, then Giacomo Calò; "dieci
  anni di prove" (ten years of music, from Secondigliano). Edition: correct.
- **Ballando con le Stelle** — Anna Safroncik + Leonardo Lini won the
  first semifinal Sat Dec 5, 2026 (107 points, all three tesoretti, 100-point
  bonus; 604 points overall); second semifinal Dec 12; final Sat Dec 19.
  Edition: correct.
- **Serie A MD14 (after Dec 6)** — Lazio 36 (14 games, 32–12), Roma 33,
  Inter 33, Milan 33; "la Lazio resta l'unica squadra imbattuta". Results:
  Bologna–Roma 1-0 (Dec 4), Frosinone–Inter 4-4 (Dec 5), Lazio–Atalanta
  2-2, Milan–Parma 1-0, Juventus–Udinese 4-0 (Dec 6). Edition: correct.
- **MD15 fixtures** — Lazio–Roma Sun Dec 13, 12:30; Napoli–Milan Sun
  Dec 13, 20:45; Atalanta–Genoa Mon Dec 14, 18:30; Juventus–Monza Mon
  Dec 14, 20:45. Edition schedule: correct.
- **MD16** — Roma–Juventus Sat Dec 19, 20:45, Stadio Olimpico; Lecce–Inter
  Fri Dec 18, 20:45; Atalanta–Napoli Sun Dec 20, 20:45. Edition: correct.
- **Moretti film** — "Succederà questa notte", directed by Nanni Moretti,
  Venice premiere Sep 5, 2026, Italian cinemas Dec 3, 2026. Edition: correct.
- **Özpetek film** — "Nella gioia e nel dolore", in cinemas Dec 17, 2026
  (Vision Distribution). Edition: correct.
- **Manovra 2027** — ~€26bn in 2027; 6,558 amendment proposals presented
  (Chamber figure; one press source says 6,559 — the edition says "etwa
  6.558", covered); DPB due to Brussels by Oct 15; deficit 3.4% of GDP in
  2027 with the safeguard clause (2.8% without); commission votes from
  Dec 3, closure by Dec 16; final vote by Dec 30–31. Edition: correct;
  the commission-vote outcome is TO-FILL (5) because voting is in progress.

## 150 keys — verified

- Registry diff core vs edition: 150/150, n/page/level/key identical.
  Type counts identical (Completa 62 / Scegli 61 / Abbina 12 / Riordina 7 /
  Vero o falso 3 / Trova l'errore 4 / Scrittura 1 → German labels).
- The only key-level difference is Q150, the intended German translation
  of the writing-task key ("(offene Aufgabe, Mustertext unten)"), which
  matches the W50 it-de precedent.
- Notes identical to the core: 29, all intended Italian exceptions
  (conjugation meta-notes, "Soggetto + verbo" formula labels, arithmetic
  notes "36 − 33 = 3", "33 + 33 = 66").
- p8.py compare vs core: CLEAN, keydiff=[] (rendered lines).
- All 150 answer lines present in text.md (lines 1071–1371).

## German layer — re-read, no errors found

- Heads/appends, bridges, glosses, exercise instructions, P8 notes and
  legend, model-text label ("Mustertext:"), RISPOSTE lines: all correct
  German, consistent du-form address ("Lies", "Finde", "Schreib"),
  correct umlauts and ß, no typos found.
- Spot-checks: "Der Dunesday ist in Italien am 16. Dezember" (Q1/Q7/Q113);
  "Es gibt 23 Big bei Sanremo 2027" (Q30) vs "Der Sanremo-Giovani-Sieger
  wird der 24. Campione" (Q31) — the 23+1=24 arithmetic is consistent;
  "Lazio (36) hat mehr Punkte als Roma (33)" (Q56) vs "36 − 33 = 3"
  (Q85) — consistent; "se + Konjunktiv → Konditional" (Q109/Q110) and
  "nach «se» steht nie der Konditional" (P7 Hinweis) — correct Italian
  grammar.
- P6 Hinweis correctly frames the manovra votes as undecided at press
  time ("Bei Drucklegung sind die Abstimmungen noch nicht beendet…").

## Visual — 8 cards inspected

P1–P8 all clean: no overlaps, orphans, or cut text; images and captions
correct; P1 cinema17 dune image box correct; P2 tregua head bare Italian
(no collision with the right-aligned date); P8 band title/sub on separate
baselines, no overlap; Q150 last key line well above the footer rule
(SVG y=2500.8).

## TO-FILL — 8 markers, all boxed and unfilled

P3:3, P4:4, P6:1 (same as the core). Items: (1) Sanremo 2027 23 Big +
Giovani winner; (2) Serie A MD14 Mon 7 Dec games; (3) Champions League
MD6 8–9 Dec; (4) Serie A MD15 results 11–14 Dec; (5) Manovra commission
votes 16 Dec. None filled; no results invented.

## Issues found

None.

**Verdict: FINAL — 0 issues.**
