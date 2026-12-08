# Proofread round 4 — 2026-w51-it-fr (INDEPENDENT, 2026-12-07)

Independent proofread on the rendered product (build 4). I did not build
or fix this edition. All SHAs re-hashed from disk, all 8 cards visually
inspected, P8 last baseline re-measured from SVG `<text y>` and PyMuPDF
span origins, both PDF text layers re-extracted, all gates re-run with
`tools/venv/bin/python`, every one of the 150 answer keys checked against
its stem and the article text, and every weekday/date pairing verified
with `date -d` (Europe/Rome). No render was needed (no re-render done,
no render lock taken); `run.py` re-executed in place and left all SHAs
unchanged.

## 1. SHAs / sizes — match the build-4 claim exactly

| File | Size | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-it-fr.pdf` (print) | 290,767 B | `2cbe03fedce39de4aad27a7129680a79578d67858cc5c3237678676e7110fd1a` |
| `Lucerna-VOL8-it-fr.web.pdf` (web) | 961,360 B | `9d1ba203d53c482c9050679ea26750c4e8b9d63755729ee671ed42d88484ba58` |
| `2026-w51-it-fr.text.md` | 47,121 B | `c927a06ff26acff0c2469f1d8049a9d70756e9c71a7796e75d2e19e23748de0d` |
| `ABSTRACT.txt` | 229 B | `25b2b10c13c2e4c59faf5457f75e42650f69a2136b687001dcd7186497b1387c` |
| `svg/p8-valutazione.svg` | — | `b72240c3d08235257a4378a53902f07721418bc32b59cddd944e1be9d0e55cb5` |

Print PDF 290,767 B < 1 MB. ABSTRACT.txt unchanged.

## 2. The 2 round-2 fixes — verified on the RENDERED P8 card

Read verbatim off the P8 card image, the P8 SVG, both PDF text layers,
and text.md (identical in all four places):

- Key 50: `50. B — Le derby est dimanche 13 dicembre à 12 h 30` — `dicembre` ✓
- Key 91: `91. A — Le DPB a été envoyé à Bruxelles le 15 ottobre` — `ottobre` ✓
- Key 51 unchanged: `51. A — Roma–Juventus, c'est samedi 19 dicembre` ✓
- P1 IN BREVE unchanged: `Il derby est dimanche 13 dicembre ; Roma–Juventus samedi 19. (Pagina 4)` ✓

## 3. Residual French-month sweep — 0

Grepped SVG text (base64 stripped first), text.md, both PDF text layers,
and the `.py` sources for French month names attached to a day number
(`décembre`/`octobre`/`janvier`/`février`/`mars`/`avril`/`mai`/`juin`/
`juillet`/`août`/`septembre`/`novembre` + a day number): **0 hits**.
The only month+number hits are Italian strings — «dal 24 al 28
novembre», «il 23 novembre» (Italian exercise options; `novembre` is
spelled the same in both languages, the surrounding «dal … al» / «il»
is Italian). The two generic French-prose mentions with no day number
(key 4 «Les deux films sortent en décembre», P2 bridge «la mensualité
en plus qui arrive en décembre») are unchanged per the edition's
convention. (A naive grep over raw SVGs floods on base64 image data —
`mai` + digits inside base64; the sweep above used text-only extraction.)

## 4. Gates — all re-run on build 4, all green

- `run.py`: TOTAL **150** (by page 10/18/18/18/18/18/12/38), 0 FLOW
  OVERFLOW, 0 HEAD TOO WIDE. P8-keys flow ends y=2546 (bottom 2552).
- `tools/freeze.py baseline`: **8/8** byte-identical; shipped SVGs
  unchanged by the run.
- `tools/freeze.py diff` (core-it vs edition): added CJK **45** (all
  U+3000 furniture), added Latin **369** — identical to round 3.
- Freeze adjudication: **PASS** — edition content files reverse to
  core byte-for-byte (content12/34/56/7/8 + bslib4 + svglib) once the
  adjudicator's map is updated to the two fixed strings. Note: the
  builder's scratch copy of the map still holds the pre-fix strings
  («13 décembre», «15 octobre»), so the unpatched adjudicator reports
  FAIL on exactly those two lines and nothing else. That is stale
  tooling in the builder's scratch dir, not an edition defect — the
  edition itself reverses cleanly. (See §8.)
- `tools/p8.py extract --total 150`: noted set **150/150**.
- `tools/p8.py compare` (core P8): **CLEAN**, missing=[] extra=[],
  keydiff=[150] (key 150 is the free-writing prompt, informational
  only — same as round 3).
- `tools/occlusion_audit.py`: **0 flags** (core 0, NEW 0).
- `tools/boxtitle_check.py`: **0 DEFECT**, 24 titles, 210 body lines.
- `tools/spill_sweep.py`: **0 SPILL**, 29 boxes, 72 candidates
  (72 OBSERVE only).
- Print/web text layers: 8 pages each, PyMuPDF position-sorted
  identical; `pdftotext` plain **47,831 B each, byte-identical**;
  `pdftotext -layout` **104,839 B each, byte-identical**.
- P8 min font size (PyMuPDF): print and web **9.75pt**.
- `.text.md` answers: distinct **150**, missing [] extra [].

## 5. P8 last baseline — measured, inside the guide

- SVG `<text y>`: last content baseline **2536.40px** (key 37,
  «indiscrezioni — indiscrezioni = des rumeurs non officielles»);
  key 74 at 2534.08px. Only lower spans are the footer furniture at
  y=2624. **Inside the 2560 guide.**
- PyMuPDF span origins (print PDF): lowest answer-key span
  1902.30pt = **2536.40px** (key 37); key 150 baseline 1886.71pt =
  2515.62px; footer spans at 1968.00pt. Identical to round 3.

## 6. D2 junctions — re-measured on the rendered cards

119 junctions (98 paper PNG + 21 photo nominal), paper min gap
**13px**, photo min nominal gap **18.0px**, **0 zero-width gaps**.
The 13px minima are the footer separators (y=2624, every page) and
one P4 rule — furniture, inherited from the core pattern.

## 7. Cards — visual inspection, all 8 (1950×2700 PNGs)

- P1: masthead, Dunesday article, LA SETTIMANA box, IN QUESTO NUMERO,
  LA PAROLA, dune image, IL CINEMA DEL 17, IN BREVE (fix in place),
  QUIZ LAMPO 7–10. Clean.
- P2: Caro Natale article, LA FRASE PER RICORDARE, gloss, mercatino
  image, LO SAPEVI?, E TU?/ET TOI?, E LA SETTIMANA SCORSA?, LA TREGUA
  box, ESERCIZI 11–28. Clean.
- P3: Sanremo article, Mina image, IL PROGRAMMA, E TU?, ESERCIZI
  29–46. Clean. (TO-FILL box unfilled — see §8.)
- P4: Serie A article, stadio image, LA CLASSIFICA box, E TU?, 15ª
  GIORNATA table, ESERCIZI 47–64. Clean. Table weekdays match
  `date -d` (VEN 11 / SAB 12 / DOM 13 / LUN 14 dicembre).
- P5: Alex Fontana article, concerto image, IL PIANO DELLA SETTIMANA,
  I GIOVANI IN NUMERI, E TU?, ESERCIZI 65–82. Clean (mid-page white
  space is layout, not a defect).
- P6: manovra article, press-time Note in French, gloss, LA STRADA
  DELLA MANOVRA, LEGGERE I NUMERI, chart 36/33/33/33/29/24/24
  (matches the P4 classifica), I NUMERI DELLA MANOVRA, ESERCIZI
  83–100. Clean.
- P7: grammar clinics with French notes, ERRORI TIPICI/ERREURS with
  French corrections, LA PAROLA, LETTERE DEI LETTORI, Manzoni image,
  FRASI DELLA SETTIMANA (8 phrases + French glosses), LA PROSSIMA
  SETTIMANA band («Natale venerdì 25 dicembre» — 25 Dec 2026 is a
  Friday ✓). Clean.
- P8: exercises 113–150, RISPOSTE 1–150 in 4 columns (keys 50/91
  fixed as §2), 87-word model text, Vermeer image. Clean.
- No overflow, overlap, clipped text, orphan, wrong image, or text
  running off any card. Exercise ranges on cards are continuous
  1–150 with no gaps or duplicates (P1 1–10, P2 11–28, P3 29–46,
  P4 47–64, P5 65–82, P6 83–100, P7 101–112, P8 113–150).
- Pairing badge visible on every card: masthead «OGNI SETTIMANA IN
  ITALIANO · CHAQUE SEMAINE EN ITALIEN» and footer «TEXTE EN ITALIEN ·
  EXPLICATIONS EN FRANÇAIS».

## 8. Slim print-PDF images — A4/150 PPI check vs core print PDF

Embedded images are JPEG passthrough at placement size (P1 554×312,
P2 268×205, P3 165×251, P4 268×148, P5 315×210, P7 165×218,
P8 269×327) vs the core's fat originals (core print PDF 10,973,810 B
vs this edition 290,767 B). Image-region mean |diff| at A4 scale:
P1 0.69, P2 4.80, P3 4.15, P4 5.43, P5 1.52, P7 1.84, P8 9.44 —
JPEG q80 texture only. Side-by-side crops of the two highest (P8
Vermeer, P4 stadium) at 150 dpi show no visible degradation to the
naked eye; fine detail (faces, fabric, stands) is preserved. Clean.

## 9. Fresh fact check vs core-it

- **All 150 keys verified one by one** against their stems and the
  article text: letters, numbers, dates, verb forms, vocabulary
  matches and comparatives all correct. Spot-checks: 7 B (mercoledì
  16), 21 B (seconde case), 31 B (24º Campione), 47 B (36 punti),
  56 più / 57 meno (36>33, 24<29), 65 A (3 dicembre), 69 B (100
  punti bonus), 82 Falso (Anna is «in testa», not «ultima»),
  85 C (36−33=3), 86 B (33+33=66), 87 B (Como 29, 5th),
  88 A (chart = «dati reali»), 90 A (6.558), 92 B (2,5 miliardi),
  123 A (Moretti first by spectators, not takings), 125 B (30–31
  dicembre), 129 B (Giulia → Dune), 137 Mercoledì, 139 18 dicembre,
  140 36 punti, 141–144 b/d/c/a, 145–149 A/A/B/A/A.
- **Weekday/date pairings** verified with `date -d` (Europe/Rome):
  3 Dec Thu, 4 Fri, 5 Sat, 6 Sun, 7 Mon, 9 Wed, 10 Thu, 11 Fri,
  12 Sat, 13 Sun, 14 Mon, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun,
  25 Fri, 7 Jan 2027 Thu, 15 Oct 2026 Thu, 28 Oct Wed, 16–20 Feb
  2027 Tue–Sat. All pairings in the edition match, including the
  P1 week grid, the P4 15ª giornata table, the P5 piano, the P6
  manovra road map, and the P7 ERRORI TIPICI corrections
  («martedì 16» → «mercoledì 16»; «venerdì 19» → «venerdì 18»).
  «DOM 20 … quarta domenica di Avvento» is correct (Advent Sundays
  29 Nov, 6/13/20 Dec).
- **French layer**: all 12 Note/instruction lines read as correct
  French; the 31 apparent Italian tokens flagged by a mechanical
  scan are all false positives — Italian answers/grammar metalanguage
  being taught («è probabile che + subjonctif», «al futuro, noi:
  vedremo», «lui/lei: vincerà»), quoted Italian headwords, or French
  homographs («se termine»). No Italian leaks in French explanations.
- **Model text (key 150)**: identical Italian text in core and
  edition; the «87 mots» label is carried faithfully from the core's
  own «87 parole». Strict whitespace-token count excluding the
  standalone «–» in «Dune – Parte Tre» is 86; counting that token
  gives 87. The exercise asks for 80–100 words, met under either
  count — not a defect.
- **TO-FILL ×8** (P3 Sanremo Big, P4 results ×4, P6 vote results):
  present in the rendered cards and text.md, **identical to core-it**
  (8 occurrences in the core text.md too). Pre-print placeholders for
  results not yet known at build time; removing them from the fan-out
  alone would break the core adjudication (they reverse byte-for-byte
  to core). This is a core-level decision, out of scope for this
  edition's verdict — recorded here as an observation, not an issue.

## 10. Reader-facing surface

- 150 exercises; answers distinct 150 in text.md.
- ABSTRACT.txt: French, single line, 229 B.
- The text.md `# La Lucerna · VOL.8 — …` header and the
  «Edition `2026-w51-it-fr` — …» line are the standard export
  template, identical in pattern in it-en and it-de — not an
  edition-specific label.
- No week numbers, language codes, or process language on any card.
- Pairing badge visible (see §7). Explanations fully in French.

## Issues found (0)

None. Both round-2 issues are fixed at the source and verified in the
rendered P8 card, the SVG, both PDF text layers, and text.md, with
every gate re-run green, all 150 keys fact-checked, and no other
change anywhere.

**Verdict: FINAL — 0 issues.**
