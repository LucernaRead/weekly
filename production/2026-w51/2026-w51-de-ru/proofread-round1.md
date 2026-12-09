# Proofread round 1 — 2026-w51-de-ru (self-proofread)

Date: 2026-12-09. Reader: build agent (self-proofread round 1).
Scope: all 8 rendered cards (`cards/p1-front.png` … `cards/p8-uebungen.png`)
viewed in full, plus the P8 ANTWORTEN keys region at native resolution
(2 crops: left/right halves). Print PDF spot-checked via the cards (same
render). Verdict: **FINAL candidate — 0 issues**.

## Per-page notes

- **P1 (front).** Masthead, Russian subtitle + tagline, lead band, headline,
  article, gloss box (`Прим. — …`), DIE WOCHE IN ZAHLEN, JETZT ÜBEN 1–6,
  FRAGEN DER WOCHE, IN DIESER AUSGABE, DAS WORT DER WOCHE, KURZ & GUT,
  BLITZQUIZ 7–10, footer `Страница 1 из 8`. All clean. The spill-sweep
  P1 SPILL (`Mittwoch, 2. Dezember. (Seite 5)`, +10.40 px) was checked at
  full resolution: the line sits INSIDE the KURZ & GUT box fill with
  margin — pre-existing in core-de and de-en (identical), benign.
- **P2 (LEBEN).** Article, gloss box, RECHNEN (2 Meter Nordmanntanne /
  Blaufichte / Kerzen), side boxes, exercises 11–28, footer. Clean.
- **P3 (KULTUR).** Article, FESTWÖRTER with Russian glosses, gloss box,
  1930 Weihnachtsmarkt image + caption, exercises 29–46. Clean.
- **P4 (SPORT).** Article, DIE ERGEBNISSE table (MD12 + DFB-Pokal),
  gloss box, Kopfball image + caption, exercises 47–64. Clean.
- **P5 (JUGEND).** Article, Bitcoin chart (58.900 / 40.800 / 48.500 bars),
  JUGENDWÖRTER with Russian glosses, gloss box, exercises 65–82. Clean.
- **P6 (VERTIEFUNG).** Article, Entlastungsbetrag comparison + chart
  (131 / 393 € bars), DIE ZAHLEN, gloss box, exercises 83–100. Clean.
- **P7 (SPRACHE).** Three lesson columns (WORTFELD / KOMPOSITA / PASSIV),
  BEISPIELE boxes, exercises 101–112, LESERBRIEFE, NOCH EIN WORT,
  SÄTZE DER WOCHE (8 quotes with Russian glosses), FEHLERKLINIK,
  IN DER NÄCHSTEN AUSGABE band. The NOCH EIN WORT box shows the
  shortened 3-line gloss fitting inside the fill — the SPILL fix verified
  visually. Clean.
- **P8 (ÜBUNGEN & ANTWORTEN).** Battery A–H (113–150), MUSTER (100 слов),
  ANTWORTEN keys in 3 columns with Russian notes, Fussball 1905 image.
  Keys checked at native resolution: all 150 answers present and legible,
  no overlaps or clipping; last baseline y=2552.0, 8 px above the 2560
  content bottom. Spot checks: 1. vierte (20. Dezember); 4. 42 (42 голоса);
  45. Am 21. Dezember ist die Wintersonnenwende. (глагол на втором месте);
  82. Richtig (31 процент за три дня); 150. offene Aufgabe
  (оценивается свободно). Clean.

## Checks that back this round (mechanical gates, all green)

- `verify.py` (edition dir): rc=0, TOTAL 150, numbering 1–150 continuous,
  SVGs byte-identical after re-run, MUSTER 100 words, no CJK, no forbidden
  terms, footer + `Страница N из 8` on all 8 pages, P8 min font 9.75 pt.
- `freeze.py diff`: added CJK 6 (U+3000 only), added Latin 199 adjudicated.
- `p8.py compare`: CLEAN (150/150, keydiff=[]).
- `occlusion_audit.py`: 0 flags. `boxtitle_check.py`: 0 DEFECT.
- `spill_sweep.py`: only the pre-existing P1 item (see above).
- `pdftotext` print vs slim web: byte-identical (109,906 B).

## Issues found: 0. No round 2 needed on this evidence.

(Fixes made BEFORE this round, not counted here: P7 NOCH EIN WORT gloss
shortened to 3 lines; see WEEKLY-KIT.md §6.)
