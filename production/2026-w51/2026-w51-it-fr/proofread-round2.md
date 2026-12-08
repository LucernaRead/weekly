# Proofread round 2 — 2026-w51-it-fr (independent, 2026-12-07)

Independent round-2 proofread on the rendered product (build 3, final).
The builder's claims were verified, not trusted: all 4 SHAs/sizes re-hashed
from disk, P8 last baseline re-measured with PyMuPDF span origins, D2
junctions re-measured with the builder's script, all 8 cards visually
inspected, the full text.md read against the core (round-3 FINAL), every
weekday/date pairing re-checked with `date -d` (Europe/Rome), and the
print/web PDFs compared page by page with `pdftotext`.

## 1. SHAs / sizes — all match the claim

| File | Size | SHA-256 | Claim |
|---|---|---|---|
| `Lucerna-VOL8-it-fr.pdf` (print) | 290,771 B | `a8b319917418b45e76c68b14a44d59cc694d081ebcf4c86c689cf65bcc7f5f91` | ✓ match |
| `Lucerna-VOL8-it-fr.web.pdf` (web) | 961,359 B | `484a92f3e8f7e938b5a227e595d7cf2ec72755f60e12a22dbf793bdcfb43f4b4` | ✓ match |
| `2026-w51-it-fr.text.md` | 47,122 B | `95674d848d53cb399f243df567b9a40aa3b207b65b31c35abb62e72a74da44db` | ✓ match |
| `ABSTRACT.txt` | 229 B | `25b2b10c13c2e4c59faf5457f75e42650f69a2136b687001dcd7186497b1387c` | ✓ match |

Print PDF 290,771 B < 1 MB. (Note: the web PDF's file name is
`Lucerna-VOL8-it-fr.web.pdf`, not `2026-w51-it-fr.web.pdf`.)

## 2. Dates — all verified with `date -d` (Europe/Rome)

3 Dec 2026 Thu, 5 Dec Sat, 6 Dec Sun, 7 Dec Mon, 9 Dec Wed, 10 Dec Thu,
11 Dec Fri, 13 Dec Sun, 14 Dec Mon, 15 Dec Tue, 16 Dec Wed, 17 Dec Thu,
18 Dec Fri, 19 Dec Sat, 20 Dec Sun, 25 Dec Fri, 26 Dec Sat,
6 Jan 2027 Wed, 7 Jan 2027 Thu, 16 Feb 2027 Tue, 20 Feb 2027 Sat,
15 Oct 2026 Thu, 28 Oct 2026 Wed. Every weekday/date pairing in the
edition matches. LA SETTIMANA box (LUN 14 – DOM 20) and the MD15 table
(VEN 11.12 – LUN 14.12) are mutually consistent.

## 3. Build-3 weekday fix — landed

P1 IN BREVE, SERIE A item reads on the rendered card:
« Il derby est dimanche 13 dicembre ; Roma–Juventus samedi 19. (Pagina 4) »
— `dimanche`/`samedi`, no `domenica`/`sabato` in the French sentence.
The only `domenica`/`sabato` occurrences left in the text.md are Italian
article text (target language), which is correct.

## 4. Facts restated in the French layer — checked against the core

Spot-verified against core-it: Dunesday 16 IT / 18 US, €17.8bn / +8.4%,
216 €/person gifts, 74 €/person dinners, IMU saldo 16 dicembre, truck
strike 18 dicembre, truce to 7 gennaio, Mercatino closes 6 gennaio,
+26% heating, 23 Big, 24º Campione, Lazio 36 / Roma–Inter–Milan 33 /
Como 29 / Frosinone–Juventus 24, Bologna–Roma 1–0, Frosinone–Inter 4–4,
derby 13 dicembre 12.30, Roma–Juventus 19 dicembre 20.45, Alex Fontana
(Secondigliano, Napoli; «Vivian»; Jake La Furia's team), Anna Safroncik
100 points bonus, Ballando final 19 dicembre, ~6,558 amendments, DPB
15 ottobre, €2.5bn energy intervention, deficit 3.4% of GDP, Irpef 33%
to €55,000 (art. 9), manovra vote by 30–31 dicembre, 11 vittorie e
3 pareggi (36 points, 14 games). All match the core; no French note
invents or changes a number, date, or name. Italian lines inherited
from the core (e.g. «Lecce–Inter, ore 20.45» P1/P5, «11 vittorie e
3 pareggi») verified present in core-it text.md.

## 5. Exercises and answers — 150/150

- Answer keys in `.text.md`: 150, keys 1–150, none missing, none extra.
- Answer strings: 145 distinct — the 5 repeats are legitimate (the same
  correct answer to different exercises: Mercatino closes 6 gennaio
  ex. 23/124; Sanremo 16–20 febbraio ex. 32/122; vincitore gloss
  ex. 36/70; Ballando final Saturday ex. 68/131; vedremo ex. 76/102).
  The core has exactly the same 5 repeats (145 distinct strings), so
  this is inherited, not a defect.
- All 150 keys checked against their exercises: match-set mappings
  (25–28, 52–55, 141–144) verified against the shuffled definitions;
  MC answers, verb forms (passato prossimo/futuro/congiuntivo/
  condizionale), and the 87-word model text all correct.
- TO-FILL: 8, boxed and unfilled, as in the core.

## 6. P8 last baseline — measured on the rendered PDF

PyMuPDF span origins, P8: lowest answer-key span is key 37,
1902.30pt = **2536.40px**, inside the 2560 guide. (The only lower
spans are the footer furniture at 1968.00pt.) Min font size on P8:
9.75pt. Matches the builder's claim exactly.

## 7. D2 gaps — re-measured

Re-ran `d2_junctions.py` on the rendered cards: 119 junctions
(98 paper PNG + 21 photo nominal), paper min gap **13px**, photo min
nominal gap **18.0px**, **0 zero-width gaps**. Matches the claim. The
13px minima are the footer separators (y=2624, every page) — furniture,
inherited from the core pattern.

## 8. Slim images — A4/150 PPI check vs core print PDF

Embedded images in the print PDF are JPEG passthrough at A4 × 150 PPI
(P1 554×312, P2 268×205). Rendered both print PDFs at A4 scale
(61 dpi ≈ A4 150 PPI) and at design scale (150 dpi), and compared the
image regions numerically plus by eye:
- P1 dune image: mean |diff| 0.69 (A4) / 0.76 (design) — essentially
  identical to the core.
- P2 mercatino image: mean |diff| 4.78 (A4) / 10.74 (design), 21.9% of
  pixels >10 at A4 — JPEG q80 texture only. Side-by-side crops at A4
  scale show no visible degradation to the naked eye; fine detail
  (statue, building edges) is preserved. At design scale the P2 image
  is softer than the core's 1200px source, but design scale is never
  the output size — A4 is, and at A4 it is clean.

## 9. Cards — visual inspection, all 8

- P1: masthead, Dunesday article, LA SETTIMANA box, IN QUESTO NUMERO,
  LA PAROLA, dune image, IL CINEMA DEL 17, IN BREVE (fix in place),
  QUIZ LAMPO 7–10. Clean.
- P2: Caro Natale article, LA FRASE PER RICORDARE, gloss, mercatino
  image, LO SAPEVI?, E TU?/ET TOI?, E LA SETTIMANA SCORSA?, LA TREGUA
  box, ESERCIZI 11–28 (match-set instruction fits on one line). Clean.
- P3: Sanremo article, TO-FILL box unfilled, Mina image, IL PROGRAMMA,
  E TU?, ESERCIZI 29–46. Clean.
- P4: Serie A article, stadio image, LA CLASSIFICA box, E TU?, 15ª
  GIORNATA table, ESERCIZI 47–64 (match-set instruction fits). Clean.
- P5: Alex Fontana article, concerto image, IL PIANO DELLA SETTIMANA,
  I GIOVANI IN NUMERI, E TU?, ESERCIZI 65–82. Clean (mid-page white
  space is layout, not a defect).
- P6: manovra article, press-time Note in French, gloss, LA STRADA
  DELLA MANOVRA, LEGGERE I NUMERI, chart 36/33/33/33/29/24/24,
  I NUMERI DELLA MANOVRA, ESERCIZI 83–100. Clean.
- P7: grammar clinics with French notes, ERRORI TIPICI/ERREURS with
  French corrections, LA PAROLA, LETTERE DEI LETTORI, Manzoni image,
  FRASI DELLA SETTIMANA (8 phrases + French), LA PROSSIMA SETTIMANA
  band. Clean.
- P8: exercises 113–150, RISPOSTE 1–150 in 4 columns, model text,
  Vermeer image. Last key baseline 2536.40px, clear space to footer.
  Clean.
- No overlap, truncation, orphan, wrong image, or text running off any
  card. Pairing badge visible on every page (footer: «TEXTE EN ITALIEN
  EXPLICATIONS EN FRANÇAIS»; P1 masthead: «OGNI SETTIMANA IN ITALIANO
  CHAQUE SEMAINE EN ITALIEN»). Explanations fully in French (Italian
  words in the French layer are only glossed terms, proper nouns, and
  dates, per design).

## 10. Reader-facing surface

- No week numbers, language codes, or process language on any card.
  The only `2026-w51`/`it-fr` string in the text.md is the export
  header line (line 3), which is not rendered.
- ABSTRACT.txt: French, single line, 229 B — content matches the
  edition (Dunesday, cher Noël, Sanremo cast, Serie A, Alex Fontana,
  loi de finances, 8 pages, A2–B2, 150 exercices).
- No `issues/` frontmatter file exists yet for this edition, so the
  frontmatter-excerpt/title check is not applicable at this stage;
  the ABSTRACT (the excerpt source) is verified above.
- Print/web text layers: `pdftotext` per page, all 8 pages byte-
  identical between print and web (47,832 B total each).

## Issues found (2)

### 1. P8 key 50 uses the French month «décembre» for a specific date, breaking the edition's own date convention

- **Where**: P8 RISPOSTE, key 50: «50. B — Le derby est dimanche
  13 décembre à 12 h 30».
- **Problem**: the edition's convention — stated in round 1 and in
  FIX-LOG fix 2 as «verb + weekday in French, Italian nouns/dates
  kept» — is French weekday + **Italian** month for specific dates:
  «samedi 19 dicembre» (key 51, the very next line), «jeudi
  17 dicembre» (key 9), «vendredi 11 dicembre» (key 29),
  «jeudi 3 dicembre» (key 65), «30–31 dicembre» (key 125), etc.
  (25+ instances). Key 50 is the outlier, and it renders the *same*
  date the build-3 IN BREVE fix rendered as «dimanche 13 dicembre»
  on P1 — so the same fact appears two ways in one edition.
- **Fix**: «Le derby est dimanche 13 dicembre à 12 h 30» —
  same length (décembre/dicembre, 8 chars), no reflow.

### 2. P8 key 91 uses the French month «octobre» for a specific date

- **Where**: P8 RISPOSTE, key 91: «91. A — Le DPB a été envoyé à
  Bruxelles le 15 octobre».
- **Problem**: same defect class as issue 1. The Italian source is
  «il 15 ottobre»; every other specific date in the French layer keeps
  the Italian month. This is the only October date in the edition, so
  there is no adjacent contradiction, but it breaks the same
  edition-wide convention.
- **Fix**: «Le DPB a été envoyé à Bruxelles le 15 ottobre» —
  same length (octobre/ottobre, 7 chars), no reflow.

Both fixes are length-neutral map-value changes; no layout impact
expected, but the edition must be rebuilt and re-gated after the fix.

**Verdict: NOT FINAL — 2 issues.**
