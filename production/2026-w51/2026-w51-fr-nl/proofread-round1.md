# Proofread round 1 — 2026-w51-fr-nl (builder self-review, 2026-12-10)

**Verdict: FINAL — 0 issues.**

Scope (full round on the rendered product, build r4):
- All 8 cards read at full resolution (1950×2700 each), every Dutch line read.
- P8 answer keys read at 2× (two crops covering keys 1–150), plus the programmatic three-way key check (registry vs core, registry vs printed P8 keys, key-in-article).
- All dates/weekdays verified with `date -d` (Europe/Paris): 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun Dec 2026; 5 Sat, 7 Mon, 8 Tue, 9 Wed, 12 Sat, 26 Thu Nov; 4 Mon Jan 2027; 15 Fri Jan 2027; 18 Sun Apr 2027.
- Fix sites re-verified visually after the r3→r4 heading fixes (P3 "DATES À RETENIR DATA", P4 "LES CHIFFRES DU SPORT CIJFERS" / "LES MOTS DU SPORT SPORT", P7 "BOÎTE À OUTILS").

Findings by page:
- **P1**: masthead, VOL.8, week 14–20 December 2026, badge, footer "Pagina 1 van 8" all correct. Lead "Budget 2027 : le 49.3 ou le vide", deadline Thu 17 December midnight, Téléthon 83 819 032 €, Ligue 1 J13 21 goals / PSG 32 points. Week programme (lun. 14 – dim. 20) matches `date -d`. Dutch glosses read naturally ("Uitleg — le 49.3 : een artikel van de Grondwet …"). Quiz 7–10 well-formed.
- **P2**: "Noël : la prime, les cadeaux, la grippe". Dates check: 15 Dec Tuesday (prime), 25 Dec Friday, 18 Dec Friday (first departures), 19 Dec Saturday (holidays), 4 Jan Monday, strike warning 17–20 Dec (a warning, not a strike). Day list "DIRE LA DATE / DE DATUM ZEGGEN" — all 7 weekday/date pairs correct. Exercises 11–25 well-formed; matching 22–25 maps correctly (a/b/c/d). Dutch glosses correct ("een kerstpremie, uitbetaald in december", "een waarschuwing vóór een staking").
- **P3**: "Lyon s'illumine, Notre-Dame se colore". Dates check: 5 Sat – 8 Tue Dec (Fête des Lumières), 12 Sat Dec (Miss France), 7 Mon Dec (vitraux). "LES MOTS DE LA FÊTE / FEEST" vocab correct Dutch. "DATES À RETENIR DATA" fits inside the page (fixed r3→r4). Exercises 26–43 well-formed.
- **P4**: "Ligue 1 : 21 buts, le PSG s'envole". All 9 J13 scores consistent with P1; J14 11–13 Dec; handball Euro 3–20 Dec, Bleues 30-17 Poland, final 20 Dec Katowice; PSG Doha final 16 Dec; Coupe de France 18–20 Dec. "LES CHIFFRES DU SPORT CIJFERS" and "LES MOTS DU SPORT SPORT" fit (fixed r3→r4). Exercises 44–61 well-formed; matching 49–52 maps correctly.
- **P5**: "Star Academy : Brieuc part, neuf élèves restent". Prime 5 Dec 21h10, special prime Fri 11 Dec, tour from 6 Mar 2027 Douai, grand oral postponed to Fri 15 Jan 2027, Groland last show Sat 12 Dec. Cinema 16 Dec double feature. `cine_note` written date-last from the start — "« Avengers : Doomsday » en « Dune : troisième partie », vanaf woensdag 16 december in de bioscoop." — no orphaned `».` (the fr-ko r5→r6 defect class, preempted). Exercises 62–78 well-formed.
- **P6**: "Budget 2027 : le compte à rebours de Noël". CMP failure Thu 26 Nov, Senate vote 9 Dec, polls (Ipsos 26 Nov–3 Dec, Ifop 27–30 Nov), climate 15 °C. Calendar "LE CALENDRIER / De begroting, dag na dag" — all 10 dates consistent with P1/P2; "18 avr. 2027 Premier tour de la présidentielle" (Sunday). "DE VERGELIJKENDE TRAP" fix in place. Exercises 79–96 well-formed; matching 85–88 maps correctly.
- **P7**: "LANGUE EN MAIN / DE TAAL". Grammar sections A2/B1/B2 correct; Vaugelas portrait captioned; "BOÎTE À OUTILS" (French only, fixed r3→r4) fits. Phrases of the week 97–104 with correct grammar points. "FOUTENKLINIEK" fix in place; error items 105–108 each carry exactly one error. Readers' letters box carries the editor's example + disclosure, fully in Dutch. VOL.9 teaser correct.
- **P8**: sections A–H present; battery 109–149 well-formed; writing 150 "« Mon Noël »" + model text. Answer keys 1–150 read at 2× and checked against the articles — all correct (see §2). Atget photo placed at y=2145.5 with caption "Paris, autrefois : une rue, des passants – la ville où l'on écrit. Eugène Atget (1857-1927), domaine public". Footer "Pagina 8 van 8".

## 1. Answer-key cross-check (keys 1–150, visual 2× + registry)

- P1 (1–10): 83 819 032 / 5 / 17 / 32 / 21 / 0-2 / B / A / B / C — all match the articles.
- P2 (11–25): mardi / jeudi / vendredi / samedi / "La prime de Noël va être versée." / "Nous allons fêter Noël." / "Tu vas prendre le train." / "Vous allez partir en vacances." / C / B / C / a / b / c / d.
- P3 (26–43): Vrai / Faux / Vrai / Faux / Vrai / 27 / 19 / 12 / 16 / "La fête ne commence jamais avant le 5 décembre." / "Le cinéma ne sort jamais de films le lundi." / "La Fête des Lumières n'est pas une fête d'été." / Lyon / 8 / 6 / gratuite / 2 / 38 ans.
- P4 (44–61): A / B / C / B / A / a / b / c / d / moins vite / plus grand / moins longue / 32 / 0-2 / 4-3 / Katowice / 14e / Milizac.
- P5 (62–78): B / A / B / A / C / samedi / Brieuc / Soprano / 9 / Dune / 2 / a / b / c / d / le prime / 21 h 10.
- P6 (79–96): B / B / B / C / B / C / a / b / c / d / plus long / moins simple / aussi important / a échoué / ont adopté / a autorisé / peut / 18 avril 2027.
- P7 (97–108): expire / a recueilli / est versée / s'est illuminée / la plus âgée / vote / était utilisé / a inauguré / "Le Téléthon a recueilli 83 M€." / "Les vacances commencent samedi." / "Si le 49.3 était utilisé, l'opposition déposerait une motion." / "Miss France a lieu le 12 décembre."
- P8 (109–150): mardi / Lyon / résultats / goûté / propose / aimé / jouent / écrit / A / B / C / B / A / B / A / B / A / A / A / A / "Le texte va revenir à l'Assemblée lundi." / "Si tu venais samedi, tu verrais les lumières." / "Elle a goûté le vin chaud à Lyon." / "Selon moi, la semaine est bien remplie." / "Il est prévu que le Sénat vote le budget." / "Regarder un match, c'est déjà apprendre le français." / "Il court plus vite que son frère." / "Nous suivons le budget depuis lundi." / "Ce soir, nous allons préparer nos affaires." / "On ne connaît pas encore les résultats." / a / b / c / d / e / quelle heure / 21 h 10 / un téléphone / devant la / prime / Open vraag (writing label, translated by design).

Programmatic three-way check: (a) registry keys vs core 149/150 (only #150 translated label); (b) printed keys 150/150 parsed, 149/150 exact (only #150 short label "Open vraag"); (c) key-in-article 28 checked, 0 missing. THREE_WAY PASS.

## 2. Dutch layer spot-checks (all read, no defects)

- No CJK characters in the explanation layer (freeze diff: 16 added CJK chars, all U+3000 fullwidth-space separators in heading strings; 0 Han/Kana).
- No literal `TO-FILL`, week codes, `cover`, or TODO in rendered text (checks.py PASS).
- No orphaned punctuation line-starts in the Dutch layer (P8 keys at 2× clean; the 20 P8-note shortenings were simulation-verified with the renderer's own `wrap()` before applying).
- Headings: all dual-language headings fit inside the page after the r3→r4 fixes; the occlusion audit is 0 flags.

## 3. Issues fixed during this round

None found in the round-1 review itself. Fixes applied before the round (build history, see WEEKLY-KIT.md §5):
- r2→r3: 20 P8-note shortenings (keys flow 2174.5 → 2135.5) + `head_outils` → "BOÎTE À OUTILS".
- r3→r4: 3 `[EDGE]` occlusion flags — Dutch heading second parts past the right page edge — shortened in-map (`head_dates3` → "DATES À RETENIR　DATA", `head_chiffres` → "LES CHIFFRES DU SPORT　CIJFERS", `head_mots_tennis` → "LES MOTS DU SPORT　SPORT").
