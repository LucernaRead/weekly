**Verdict: FINAL — 0 issues.**

# Proofread round 2 — 2026-w51-fr-nl (independent, fresh full round, 2026-12-10)

Build r4. This round was done from scratch, not as a delta check: the full
`.text.md` was read end to end (1,103 lines), all 8 cards were viewed at full
resolution, all 150 answer keys were checked against their stems, all
date/weekday pairs were verified with `date -d` (Europe/Paris), the three
gates were re-run independently, and the fact-carrying claims were spot-checked
against external sources.

## 0. Files verified (SHAs re-checked personally)

- text `49de79b0766cbb03d47750408b3f42cc78de37280bd4ded860decb404b0df2b8` (51,555 B)
- print `fa3008b38ac9e8f07e8391a5c05f91afd2ae6d8429e579b5a6bfd1a5a357a5dd` (14,716,161 B)
- web `ff8f0e7571284e8eb95a5efd8ab30113b2ac1f959c88411518eb5257f0c399d5` (381,906 B)
- ABSTRACT `52dab932fe961b711be8d6cfb0c59627562db542c4731707c6efc636cfead1f2` (328 B)

## 1. Gates re-run independently — all green

- `p8.py compare`: CLEAN — 121/121 noted both sides, missing=[], keydiff=[150]
  (the #150 difference is only the translated writing label, by design).
- `freeze.py diff` vs core-fr: TOTAL added CJK 16 (all U+3000 fullwidth-space
  separators) / added Latin 500 (the Dutch explanation layer). No other drift.
- `occlusion_audit.py`: selftest OK (6 classes fired, clean controls silent);
  real audit **0 flags**.
- `checks.py`: PASS.
- Print/web `pdftotext` byte-identical (51,794 B plain, 107,691 B with
  `-layout`). Web PDF 7/7 JPEG, 0 Flate. P8 min font 11.25 pt in both PDFs.

## 2. Core integrity — my own diff analysis of the two `.text.md` files

Both files are 1,103 lines; 197 changed line pairs, all 1:1 substitutions.
All 218 French article-body lines are present verbatim in the edition. The
142 changed lines are all explanation-layer/furniture: headings with Dutch
second parts, calendar guide lines, instruction tags (`[Complétez]`→
`[Vul in]`), gloss notes, word lists, P7 grammar headers, readers'-letters
editorial notes. All 150 answer keys are identical to core after stripping
parenthetical notes (only apparent diffs were the page-marker translations
`— Page N —`→`— Pagina N —` and #150's translated label). Exercise stems
131/131 identical after stripping instruction tags. Fact-carrying translated
lines re-checked: ZOOM Lyon 27/20/14, DATES note (Sat 5, 19h, fakkeltocht Tue
8), "Avant d'acheter" consumer line, P6 calendar note, Senate-vote note,
readers'-letters disclosure — all numbers/dates preserved.

## 3. Findings by page (all 8 cards viewed at full resolution)

- **P1**: masthead, VOL.8, week 14–20 December 2026, badge pairing visible,
  footer "Pagina 1 van 8". Lead "Budget 2027 : le 49.3 ou le vide", deadline
  Thu 17 December midnight, Téléthon 83 819 032 €, Ligue 1 J13 21 goals /
  PSG 32 points. Week programme (lun. 14 – dim. 20) matches `date -d`.
  Dutch glosses read naturally. Quiz 7–10 well-formed.
- **P2**: "Noël : la prime, les cadeaux, la grippe". Dates check: 15 Dec
  Tuesday (prime), 25 Dec Friday, 18 Dec Friday (first departures), 19 Dec
  Saturday (holidays), 4 Jan Monday, strike warning 17–20 Dec (a warning,
  not a strike). "DIRE LA DATE / DE DATUM ZEGGEN" — all 7 weekday/date
  pairs correct. Exercises 11–25 well-formed; matching 22–25 maps correctly.
- **P3**: "Lyon s'illumine, Notre-Dame se colore". Dates check: 5 Sat – 8 Tue
  Dec (Fête des Lumières), 12 Sat Dec (Miss France), 7 Mon Dec (vitraux).
  "LES MOTS DE LA FÊTE / FEEST" vocab correct Dutch. **"DATES À RETENIR
  DATA" verified visually inside the page edge** (r3→r4 [EDGE] fix
  re-verified). Exercises 26–43 well-formed.
- **P4**: "Ligue 1 : 21 buts, le PSG s'envole". All 9 J13 scores consistent
  with P1; J14 11–13 Dec; handball Euro 3–20 Dec, Bleues 30-17 Poland, final
  20 Dec Katowice; PSG Doha final 16 Dec; Coupe de France 18–20 Dec.
  **"LES CHIFFRES DU SPORT CIJFERS" (436.0 px) and "LES MOTS DU SPORT
  SPORT" verified visually inside the page edge** (r3→r4 [EDGE] fixes
  re-verified). Exercises 44–61 well-formed; matching 49–52 maps correctly.
- **P5**: "Star Academy : Brieuc part, neuf élèves restent". Prime 5 Dec
  21h10, special prime Fri 11 Dec, tour from 6 Mar 2027 Douai, grand oral
  postponed to Fri 15 Jan 2027, Groland last show Sat 12 Dec. Cinema 16 Dec
  double feature. `cine_note` written date-last from the first draft — no
  orphaned `».` (the fr-ko defect class, preempted). Exercises 62–78
  well-formed.
- **P6**: "Budget 2027 : le compte à rebours de Noël". CMP failure Thu 26
  Nov, Senate vote 9 Dec, polls (Ipsos 26 Nov–3 Dec, Ifop 27–30 Nov),
  climate 15 °C. Calendar "LE CALENDRIER / De begroting, dag na dag" — all
  10 dates consistent with P1/P2; "18 avr. 2027 Premier tour de la
  présidentielle" (Sunday). Exercises 79–96 well-formed; matching 85–88
  maps correctly.
- **P7**: "LANGUE EN MAIN / DE TAAL". Grammar sections A2/B1/B2 correct;
  Vaugelas portrait captioned; "BOÎTE À OUTILS" (French only, deliberate —
  see §5) fits. Phrases of the week 97–104 with correct grammar points.
  Error items 105–108 each carry exactly one error. Readers' letters box
  carries the editor's example + disclosure, fully in Dutch. VOL.9 teaser
  correct.
- **P8**: sections A–H present; battery 109–149 well-formed; writing 150
  "« Mon Noël »" + model text (counted 88 words, within 80–100). **Tail
  notes fit** (r3→r4 shortenings verified visually). Answer keys 1–150 read
  and checked against the articles — all correct (see §4). Atget photo
  placed with caption. Footer "Pagina 8 van 8".

No overflow, overlap, truncation, missing image, or garbled text on any card.

## 4. Answer-key cross-check (keys 1–150, checked against stems and articles)

- P1 (1–10): 83 819 032 / 5 / 17 / 32 / 21 / 0-2 / B / A / B / C — all match.
- P2 (11–25): mardi / jeudi / vendredi / samedi / "La prime de Noël va être
  versée." / "Nous allons fêter Noël." / "Tu vas prendre le train." /
  "Vous allez partir en vacances." / C / B / C / a / b / c / d.
- P3 (26–43): Vrai / Faux / Vrai / Faux / Vrai / 27 / 19 / 12 / 16 / "La fête
  ne commence jamais avant le 5 décembre." / "Le cinéma ne sort jamais de
  films le lundi." / "La Fête des Lumières n'est pas une fête d'été." /
  Lyon / 8 / 6 / gratuite / 2 / 38 ans.
- P4 (44–61): A / B / C / B / A / a / b / c / d / moins vite / plus grand /
  moins longue / 32 / 0-2 / 4-3 / Katowice / 14e / Milizac.
- P5 (62–78): B / A / B / A / C / samedi / Brieuc / Soprano / 9 / Dune / 2 /
  a / b / c / d / le prime / 21 h 10.
- P6 (79–96): B / B / B / C / B / C / a / b / c / d / plus long / moins
  simple / aussi important / a échoué / ont adopté / a autorisé / peut /
  18 avril 2027.
- P7 (97–108): expire / a recueilli / est versée / s'est illuminée / la plus
  âgée / vote / était utilisé / a inauguré / "Le Téléthon a recueilli
  83 M€." / "Les vacances commencent samedi." / "Si le 49.3 était utilisé,
  l'opposition déposerait une motion." / "Miss France a lieu le 12
  décembre."
- P8 (109–150): mardi / Lyon / résultats / goûté / propose / aimé / jouent /
  écrit / A / B / C / B / A / B / A / B / A / A / A / A / "Le texte va
  revenir à l'Assemblée lundi." / "Si tu venais samedi, tu verrais les
  lumières." / "Elle a goûté le vin chaud à Lyon." / "Selon moi, la semaine
  est bien remplie." / "Il est prévu que le Sénat vote le budget." /
  "Regarder un match, c'est déjà apprendre le français." / "Il court plus
  vite que son frère." / "Nous suivons le budget depuis lundi." / "Ce soir,
  nous allons préparer nos affaires." / "On ne connaît pas encore les
  résultats." / a / b / c / d / e / quelle heure / 21 h 10 / un téléphone /
  devant la / prime / Open vraag (writing label, translated by design).

## 5. Dates/weekdays — all 23 pairs verified with `date -d` (Europe/Paris)

Dec 5 Sat, Dec 6 Sun, Dec 7 Mon, Dec 8 Tue, Dec 9 Wed, Dec 11 Fri, Dec 12
Sat, Dec 13 Sun, Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri,
Dec 19 Sat, Dec 20 Sun, Dec 25 Fri, Nov 26 Thu, Nov 29 Sun, Dec 2 Wed, Dec
3 Thu, Jan 4 2027 Mon, Jan 15 2027 Fri, Apr 18 2027 Sun — all match the
edition.

## 6. External fact spot-checks (web search, this round)

- **Téléthon 2026**: 83 819 032 €, 40e édition, parrain Patrick Fiori,
  counter stopped night of Sat 5–Sun 6 Dec at 1h47 after 30h live, 2025
  total 83 504 259 €, donations open until Fri 11 Dec via 3637 —
  confirmed (francetelevisions.fr, Wikipedia, multiple sources). Matches.
- **Cofidis Christmas 2026**: 62% fear the economy will affect celebrations,
  average budget 581 €, sample 1,009 people Oct 6–8 2026, 10e édition —
  confirmed (cofidis.fr press release). Matches.
- **Miss France 2027**: Sat 12 Dec 2026 21h10, TF1, Arena Futuroscope, 31
  candidates, Jean-Pierre Foucault presenting for the 32e année
  consécutive (he started Dec 1995 with Miss France 1996), jury president
  Évelyne Dhéliat, marraine Sophie Thalmann (Miss France 1998), theme
  « Les Miss et la mode », Hinaupoko Devèze crowns her successor the night
  of 12–13 Dec, Mandy Goudal 38 ans (oldest, first mother), Marie Villez
  16.5/20 general culture — confirmed (Wikipedia, tv-direct.fr, mradio.fr,
  actuanews.fr). Matches.
- **Ligue 1 J13**: all 9 scores confirmed exactly — Toulouse 0–2 PSG,
  Lille 1–1 Auxerre, Lens 0–1 Le Havre, Monaco 2–1 Angers, Paris FC 0–0 Le
  Mans, Strasbourg 0–2 Lorient, Troyes 1–2 Lyon, Rennes 4–3 Brest,
  Marseille 1–0 Nice; 21 goals; PSG 32 pts (psg.fr, multiple roundups).
  Matches.

## 7. Carried observations (non-blocking; core-original or deliberate)

- Miss France age: one aggregator (apexnews-sea) says Mandy Goudal is 39;
  multiple sources say 38 ans. The edition says 38 ans — matches the
  majority and the fr-ja/fr-ko rounds' verification.
- Ifop sample 1,694 vs one secondary source 1,820; ONF "2055"
  climate-normal precision not precisely re-verified; old vitraux "à la
  Cité de l'architecture" not independently confirmed (Pierrefonds
  confirmed); P2 flu "environ un tiers" direction confirmed, exact figure
  not precisely re-verified — all carried from the fr-ja round 3, all
  core-original.
- `BOÎTE À OUTILS` heading is French-only (no Dutch second part):
  builder's deliberate width fix (487.1 px vs 422.5 px column at 27 pt
  bold; no shorter Dutch word exists). The donor fr-en has `BOÎTE À OUTILS
  TOOLBOX` and W50 fr-nl had `BOÎTE À OUTILS GEREEDSCHAP`, but the P7
  grammar-column headings are French-only by design and the Dutch intro
  follows — not a defect, noted only.
- P6 `LES PHRASES DES JOURNAUX`: first Dutch gloss ends with a period, the
  other two don't — core-original punctuation, faithfully translated, not a
  defect.
- Print PDF embeds Noto CJK SC faces only because the 16 U+3000
  fullwidth-space separators need them; no CJK text in the edition (Latin
  reader, `svglib.py` byte-identical to the fr-en donor).

## 8. Issues found

None. 0 issues. No fix round needed.
