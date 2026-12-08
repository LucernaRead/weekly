# Independent proofread — round 1 — 2026-w51-fr-es

**Edition:** 2026-w51-fr-es (French target text, Spanish reader explanations), Lucerna Weekly VOL.8, week 14–20 December 2026.
**Proofreader:** independent agent (fresh, skeptical view). **Date:** 2026-12-07.
**Scope:** the RENDERED product — cards, PDFs, text export — not just the sources. Core for comparison: `production/2026-w51/core-fr/` (FINAL, round 4, 0 issues).
**Method:** every gate re-run by me from scratch; every SHA measured by me; all 8 cards viewed; junctions measured geometrically on the rendered cards (PIL ink boxes) and visually checked at 100%; target facts fresh-checked against 2026-12-07 sources (not the builder's or core proofreaders' checks). The builder's `proofread-round1.md` (`Verdict: FINAL — 0 issues.`) is a self-proofread only and does not count per SOP §8.

## 1. Products — SHAs measured by me (all match the claimed values)

| Product | Size | SHA-256 |
|---|---|---|
| `La-Lucerna-VOL8-fr-es.pdf` (print) | 14,716,406 B | `cbfe7c8d5d91ea1b8f20de00db0a63958865395b1f3c83f5cdb409f4f1131656` |
| `La-Lucerna-VOL8-fr-es.web.pdf` (web) | 1,321,055 B | `8c4f325fc7448c5be41307bfff6a97058cfd317fc0f3d06c6a6b57bbab40b320` |
| `2026-w51-fr-es.text.md` | 51,952 B | `cf6deef57d1bb50d0cd30a9766537fb3c5e9e6508915e6c3621a74e0d03fd9be` |
| `ABSTRACT.txt` | 345 B | `304ad1d80d3a55ecbb34936183d5d17ad746a7d809e6aa072650c1893befbfed` |

Both PDFs: 8 pages, 1462.5 × 2025 pts. SVG hashes match WEEKLY-KIT.md §5 exactly (all 8, verified before and after all scratch runs).

## 2. Gates — all re-run independently

| Gate | Result |
|---|---|
| `run.py` (scratch copy) | exit 0; zero `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`; TOTAL 150 (A2 51 / B1 76 / B2 23; by page 10/15/18/18/17/18/12/42). Flow ends match KIT: P2-ex 2540/2560, P6-ex 2555/2560, P8-keys 2155/2560 |
| `freeze.py` baseline | 8/8 SVGs byte-identical |
| Freeze-diff adjudication | PASS — 470 literals, 431 pure-content, 0 count mismatches; digit runs core 1274 vs edition 1275, only diff +1 `2` (the `PÁGINA 2` furniture heading); added CJK only U+3000 ×18 |
| `p8.py extract` | 121/150 noted (design value) |
| `p8.py compare` vs core (`--total 150`) | CLEAN — `missing=[]`, `extra_count=0`, `keydiff=[150]` (#150 is the translated writing label) |
| `occlusion_audit.py` | 0 flags; selftest 6 classes all fired, clean controls silent |
| `boxtitle_check.py` | **39 titles, 281 body lines, 3 DEFECT, 0 OBSERVE, 0 marginal** — see §7 |
| `spill_sweep.py` | 32 boxes, 118 candidates, **0 SPILL**, 118 OBSERVE (informational only) |
| `checks.py` (scratch build copy) | PASS — 8 golden sentences with core-identical counts 2/3/4/4/2/4/4/2, badge ×1, footer VOL.8 ×8, no TO-FILL/week codes/`cover`/TODO, `Página N de 8` on all 8 pages |
| Print vs web text layer | byte-identical in both `pdftotext -raw` (51,409 B each) and default mode (52,191 B each). (The builder's quoted 108,558 B was not reproduced — likely a sum of the two modes; both modes are byte-identical, so the substance holds. Not a defect.) |
| Three-way key check | PASS — (a) registry keys vs core 149/150, only #150 differs (translated writing label); ex. 71 key `Dune` in both; (b) registry vs printed P8 keys 150/150 exact, `missing=[]`; (c) key-in-article 150 checked, `missing=[]` |
| File identity vs core | `content34/56/7/8.py`, `bslib4.py`, `run.py` cmp-identical to core; `content12.py` differs only by the documented pre-patch (`content12.py:127` `head_budget3` 23 → 22 pt); `expl.py`: 309 keys, key set byte-identical to core (0 missing, 0 extra) |

Note: the builder's KIT §4 gate list does not include boxtitle/spill and its scratch has no boxtitle log — the builder appears not to have run it. The occlusion audit (0 flags) is blind to the §7 defects: the text spills onto plain paper, not under any opaque element.

## 3. P8 last baseline and P6-ex (task items 1)

- **P8 last baseline, measured by me on the rendered P8 card:** motto `Regarder un match, c'est déjà apprendre le français.` at **y = 2546.02** SVG units (builder said 2546.0 — confirmed). Footer baseline 2624; last ink row above the footer band y = 2549 on card pixels (builder said 2548 — immaterial 1 px difference). Inside the 2560 guide. Core's own motto sits at y = 2526.52 — the edition sits 19.5 units lower (longer Spanish notes), still inside the guide. P8 min font 11.25 pt in both PDFs (PyMuPDF).
- **P6-ex 2555/2560 is NOT an overflow:** last non-footer P6 text baseline y = 2508.9; last ink row above y = 2600 is 2513. The 2555 figure is the flow cursor, not ink. Tight (core design, 5 px margin) but green.

## 4. Builder fixes verified on the rendered cards (task item 2)

- **F1 — P7 `CAJA DE HERRAMIENTAS`:** fits its column (`qc/p7-f1.png`). PASS.
- **F2 — P5 `MOTS DE LA TÉLÉ　TELE`:** fits inside its box (`qc/p5-f2.png`). PASS.
- **Pre-patch `content12.py:127` `head_budget3` 23 → 22 pt:** present in source; the P2 band renders without overflow. PASS.

## 5. Junctions — D2 watch (task item 4)

Measured by me with PIL ink boxes on the rendered cards (`junctions_proof.py` → `junctions-proof.json`): **313 same-line French↔Spanish junctions, 0 touching / 0-gap, min gap 14.45 px, median 17.1 px.** 14 further U+3000 occurrences are line-wrap boundaries (glue at a line break, e.g. P4 options `B. 2-0` / `C. 1-1` on different lines) — no horizontal gap exists to measure; not defects. Tightest junction visually checked at 100% (`qc/p8-tight.png`: answers 15/16 and 62–64) — clear gaps.

The builder reported 314 junctions, min 9.12 px. Explained: the builder's geometric file (`junctions-geom2.json`, `vis_gap_px`) used unkerned fontTools advance sums; my kerned PIL measurement matches the actual layout (e.g. P8 glue x = 454.5 equals PIL kerned advance 366.45 + x 88.0; the builder's 9.12 px for that junction is the conservative unkerned figure). No defect either way.

## 6. Core round-4 fixes intact (task item 6)

- **Star Academy `Dix-sept élèves` (17, not 10):** present on the rendered P5 card (`qc/p5-star2.png`). PASS.
- **Grand oral postponed to Fri 15 Jan 2027:** present on the rendered P5 card, spanning the column break — col 1 bottom y = 2534.6 `Le « grand oral de la jeunesse », prévu` (`qc/p5-grandoral3.png`) continuing col 2 top y = 224–297 `le lundi 7 décembre à La Villette, à Paris, a été reporté au vendredi 15 / janvier 2027` (`qc/p5-grandoral4.png`). PASS.

## 7. Issues — 3 boxtitle defects

`boxtitle_check.py` (run by me on the edition dir): **39 titles, 281 body lines, 3 DEFECT.** All three spill past the right edge of the cream box onto white paper; all three confirmed visually at 100%.

### Issue 1 — P3 [BODY], word list `LES MOTS DE LA FÊTE`

- **File:line:** `expl.py:153` (word-list entry; the same gloss also appears at `expl.py:51` in the `g3` note).
- **Evidence:** line `un blockbuster — una película de gran éxito`, fs 21.5, at x = 1461.5, y = 987.1. Box: x = 1439.5, y = 572.1, w = 422.5 → right edge 1862.0. PIL-measured ink end 1888.5 → **+26.5 px over** (core −22.0 px). Visually confirmed at 100% (`scratch-proof-fr-es-dec07/qc/p3-blockbuster.png`): `éxito` spills past the cream box edge onto white paper.
- **Fix suggestion:** shorten the Spanish gloss, e.g. `una película de éxito` or `un gran éxito de cine`, or reduce the line's font size. No W50 same-pair precedent: W50-fr-es has no `blockbuster` line.

### Issue 2 — P4 [TITLE], `LES CHIFFRES DU SPORT　CIFRAS`

- **File:line:** `expl.py:70` (`head_chiffres`).
- **Evidence:** title y = 663.4, fs 23 bold; `CIFRAS` x = 1794.7. Box: x = 1439.5, y = 623.45, w = 422.5 → right edge 1862.0. `CIFRAS` ink end → **+24.7 px over** (core −22.0 px). Visually confirmed at 100% (`scratch-proof-fr-es-dec07/qc/p4-cifras.png`): `CIFRAS` spills past the box edge onto white paper.
- **Fix suggestion:** reduce the title to **21 pt** — the W50 same-pair edition sets this exact title at 21 pt (`2026-w50-fr-es/svg/p4-sport.svg`: `LES CHIFFRES DU SPORT` x = 1461.5, `CIFRAS` x = 1765.7, fs 21) and it fits inside the same box. Alternatively shorten or drop the gloss.

### Issue 3 — P4 [TITLE], `LES MOTS DU SPORT　DEPORTE`

- **File:line:** `expl.py:71` (`head_mots_tennis`).
- **Evidence:** title y = 989.4, fs 23; `DEPORTE` x = 1743.5. Box: y = 949.45, right edge 1862.0. `DEPORTE` ink end → **+2.5 px over** (core −22.0 px). Visually confirmed at 100% (`scratch-proof-fr-es-dec07/qc/p4-deporte.png`): the final `E` straddles the box edge.
- **Fix suggestion:** reduce to 21 pt (same treatment as the `CIFRAS` title, which is 21 pt in W50), or trim the French head. W50 has no direct precedent: its equivalent box is `LES MOTS DU FOOT　FÚTBOL` at 23 pt (shorter French head).

## 8. Fresh fact-check (task item 5) — all target facts confirmed against 2026-12-07 sources

- **Téléthon:** 83,819,032 €, 40e édition, 4–5 Dec, 30 h direct, counter stopped night 5–6 Dec at 1h47, parrain Patrick Fiori, 2025: 83,504,259 €, donations open until 11 Dec, 36 37.
- **Ligue 1 J13:** all 9 scores exact (Toulouse–PSG 0-2; Lille–Auxerre 1-1; Lens–Le Havre 0-1; Monaco–Angers 2-1; Paris FC–Le Mans 0-0; Strasbourg–Lorient 0-2; Troyes–Lyon 1-2; Rennes–Brest 4-3; Marseille–Nice 1-0); 21 goals; PSG 32 pts, 8 ahead of Marseille and Paris FC (24). Troyes and Le Mans ARE in Ligue 1 2026-27. **J14 fixtures** (11–13 Dec) exact: Auxerre–Toulouse Fri 20:45; PSG–Paris FC Sat 17:15; Angers–Strasbourg, Brest–Troyes, Le Havre–Le Mans, Nice–Lens Sat 20:45; Lorient–Lille Sun 15:00; Rennes–Monaco Sun 17:15; Lyon–Marseille Sun 20:45.
- **Handball Euro women 2026:** France–Poland 30-17, Sat 5 Dec, Spodek Katowice; 3–20 Dec; 5 host countries; final Sun 20 Dec Katowice.
- **Miss France 2027:** Sat 12 Dec 2026, 21h10, TF1, Arena Futuroscope, 31 candidates, jury president Évelyne Dhéliat, godmother Sophie Thalmann (Miss France 1998), Hinaupoko Devèze crowns successor, Mandy Goudal 38, two children, oldest candidate, theme `Les Miss et la mode`, jury/public 50/50. Foucault "32e année": reasoned correct (1996→2027 = 32 ceremonies). Culture générale: Marie Villez (Picardie) 16.5/20, best score, test 19 Nov at Saint-Martin.
- **Star Academy S14:** Brieuc eliminated 5 Dec; Félix + Kylian saved by public; new rule (public saves 2, classmates no longer vote); musical-comedy theme; guests Angèle, Soprano, Pomme, Camille Yembe; Brieuc 18, Court-Saint-Étienne, `À corps perdu` (Lemarchal); Félix `Dancing on My Own` (Calum Scott); Kylian `When I Was Your Man` (Bruno Mars); 9 remain; next prime Fri 11 Dec 21h10 for the 6 last tour places; Noémie + Isabella first two tour tickets — Noémie won the Top 3 battle on `Le monde est stone` (Starmania), jury 4 votes out of 5 (only Lydia Bouchard voted Maud); Isabella 17.2/20 on `Carmen` (Stromae), beating Leeloo's 16.1; tour starts 6 Mar 2027 at Douai.
- **Fête des Lumières:** 27 works, 20 sites, 14 nationalities, 5–8 Dec; hours Sat 19–23h, Sun 18–22h, Mon/Tue 19–23h; montée aux flambeaux 8 Dec; Carnaval des Animaux (Terreaux, Saint-Saëns); Level Up (Jacobins, Pac-Man); Twist & Shine (Bellecour, ~100 prisms); Paseo d'hiver until 3 Jan 2027; free; 2025 >2M visitors.
- **Notre-Dame windows:** 7 Dec inauguration by Macron; Claire Tabouret; Atelier Simon-Marq, Reims; Pentecost theme; six chapels, south aisle; replacing 1864 grisailles (Viollet-le-Duc); unanimous negative commission opinion; appeals filed; **€4M state-funded commission confirmed** (Élysée briefing / ARTnews; the ~€7M figure is the total operation including installation/exhibition); old windows being restored in Marseille, **four to Château de Pierrefonds, two to the Cité de l'architecture et du patrimoine** — confirmed by the Élysée's 7 Dec 2026 communiqué, resolving my one open question; future musée de l'œuvre de Notre-Dame opens 2031.
- **Budget / CMP:** CMP Sécu failed 26 Nov (7 deputies + 7 senators); PLFSS rejected by Assembly in Oct, adopted by Senate 18 Nov; new reading at the Assembly from 7/8 Dec; 50-day deadline expired 26 Nov midnight; pension-reform suspension as blocking point; Senate votes whole state budget 9 Dec; 70-day deadline expires 17 Dec midnight; deficit target 5% of GDP; Conseil des ministres 2 Dec deliberated the 49.3. **Recettes 29 Nov:** Senate adopted the revenue part 194–119 (scrutin public n° 209) — ex. 93 (`les sénateurs ont adopté`) is correct. **Farm plan:** 725 M€ relance agricole presented 12 Nov 2026, at the heart of Lecornu's 23 Nov compromise letter; pension abatement: Senate rejected total suppression 24 Nov, kept the abatement capped at €1,000 (Husson/Canévet amendment, 175–161).
- **Polls:** Ipsos bva-CESI 26 Nov–3 Dec, 12,490 people, Lisnard 13.5–17%, Le Pen 29.5–34%; Ifop-Fiducial 27–30 Nov, 1,694, Lisnard as sole right/centre candidate 22% first round vs Mélenchon 20%, loses runoff 47–53 vs Le Pen; Minute News average (7 polls): Le Pen 32.5, Mélenchon 17.9, Lisnard 13.1 (+5.8 in a month). All match the edition.
- **Cinema 16 Dec:** Avengers: Doomsday (Russo brothers, Robert Downey Jr. as Docteur Fatalis), Dune: Troisième partie (Villeneuve), Carmen, l'oiseau rebelle (Laudenbach, Camélia Jordana), La Bola Negra, Léo, le chant des océans, Classe Libre, Rédemptions (Luc Picard), Père Noël est une ordure restored. **Astérix: Le Royaume de Nubie** 2 Dec, plot exact (elixir of youth in the potion → village turned into children → Nubia antidote). **Le Chat chapeauté + Wildwood** 9 Dec. **Groland:** last show 12 Dec 2026, Canal+, after 34 years.
- **Houellebecq/Flammarion:** publication suspended 3 Dec 2026, novel due Jan 2027, complaint May 2025, Thalasso 2018, Cabourg.
- **Prime de Noël:** 152.45 € single person → 442.11 € couple + 4 children, paid from Tue 15 Dec 2026, ~2.3M households, RSA/ASS/AER, automatic.
- **Flu:** Santé publique France bulletin 2 Dec 2026, week 48 (23–29 Nov), Île-de-France + Hauts-de-France epidemic, 8 regions pre-epidemic, A(H1N1)pdm09 dominant, children mainly affected, ER visits +~1/3 in children in a week.
- **Cofidis:** 10th barometer (CSA Research, 6–8 Oct 2026, 1,009 people): 62% fear the economy will affect celebrations (48% in 2025), average budget 581 € (+90 € vs 491 € in 2025).
- **Strasbourg Christmas market:** 27 Nov–24 Dec, 11h30–21h (14h opening day, 18h on 24 Dec), Grand Sapin 30 m, illuminations until 3 Jan 2027, Christkindelsmärik 1570, 300+ chalets.
- **PSG:** Intercontinental Cup final Wed 16 Dec 17h Paris time, Ahmad-ben-Ali stadium Al-Rayyan, vs Challenger Cup winner (Palmeiras/Toluca/Mamelodi Sundowns, designated 12 Dec), PSG defending champions (beat Flamengo in 2025). Coupe de France round of 32: PSG at Milizac Sat 19 Dec 21h, Francis-Le Blé, Brest; OM at Castanet Sun 20 Dec 14h45; Lens–Reipertswiller Sun 20 Dec evening slot. PSG–Paris FC derby Sat 12 Dec 17h15.
- **Climate:** Météo-France 3 Dec 2026, annual average 15.0 °C, hottest year since 1900 (+2.0 vs 1991–2020, +3.3 vs preindustrial, ~1.9 °C attributable), >100,700 ha burned (30,000 in 2025), 78,400 ha forest, 6× 20-year average, three heatwaves, ~8,000 excess deaths; ONF: a year like 2026 will be "normal" in 2055, ordinary at +4 °C by 2100.
- **Presidential 2027:** first round Sun 18 Apr 2027, second round Sun 2 May 2027 (service-public.gouv.fr, announced 1 Jul 2026).
- **Grand oral + plan Borloo:** Grand Oral de la Jeunesse postponed from Mon 7 Dec to Fri 15 Jan 2027, 19h, Cité des sciences, La Villette, 8 candidates, because all candidates could not be gathered on 7 Dec; plan Borloo for youth expected in week 51.
- **Weekdays re-checked with `date -d`, Europe/Paris:** all match — 14–20 Dec 2026 Mon–Sun; 7/8/9/11/12 Dec 2026 Mon/Tue/Wed/Fri/Sat; 6 Dec 2026 Sun; 4 Jan 2027 Mon; 15 Jan 2027 Fri; 18 Apr 2027 Sun; 25 Dec 2026 Fri; 26 Nov 2026 Thu; 16/18 Nov 2026 Mon/Wed; 2 Dec 2026 Wed; 5 Dec 2026 Sat.

Minor observations, NOT flagged as issues: the edition's Le Pen first-round range "31–36 %" vs Minute News's "29.5–35 %" across the same 7 polls — both endpoints are attested in real polls (Toluna 31; Ifop scenarios up to 36), so the range is a defensible summary, not a fabrication. The stated margin of error "1,5 à 3,1 points" is a generic pedagogical figure (institute margins run ±0.2–2.4). Gloss looseness `une bougie — una llamita` and `la couronne — el premio` are understandable learner glosses.

## 9. Carry-over and identity items (task item 7) — all confirmed

- **TO-FILL ×9 verbatim from core** (KIT §9 list: Senate 9 Dec vote; Ligue 1 J14 results; Miss France winner; Star Academy 11 Dec prime; handball semi-finals/final; PSG Doha final; budget decision 17 Dec; Coupe de France round of 32; Fête des Lumières 2026 attendance). All nine are future-tense prose pointers (`Les résultats seront dans ce numéro.` / `La gagnante sera dans ce numéro.`), matched verbatim against core; no literal `TO-FILL` appears in any SVG or in `.text.md` (checks.py enforces this). No invented results.
- **P2 date table verbatim:** the 14–20 Dec day/date entries match core's French wording; only the Spanish explanations differ (as designed). There is no separate temperature/weather box in this edition.
- **Ex. 71 key `Dune` unchanged** (three-way check).
- **F-MAIL:** editor's example + disclosure carried over; P7 bottom viewed.
- **Spanish footer + `Página N de 8` on all 8 pages** (checks.py PASS + card views).
- **No CJK in the edition except U+3000 separators:** SVG text contains only U+3000 (327×); `.text.md` contains no CJK beyond U+3000 (351× U+3000).
- **ABSTRACT.txt:** Spanish, single line, practice framing, 150 exercises, A2–B2, 14–20 Dec 2026.
- **All 150 keys present** in the answers section (three-way check 150/150).

## 10. Visual check — all 8 cards viewed

Overviews at 780 px + 100% crops of headline band, both fix areas, Star Academy article, P8 bottom, P6 bottom, P2 date table, P7 bottom/F-MAIL, and the three boxtitle defect areas. No overflow, overlap, truncation, or orphan lines seen except the 3 boxtitle defects in §7. P1 badge, footers `Página N de 8`, F-MAIL editor's example + disclosure, VOL.9 teaser all present.

Scratch artifacts: `hidden_files/w51/scratch-proof-fr-es-dec07/` (`run-proof.log`, `freeze-proof.log`, `freeze-diff-proof.json`, `adjudicate-proof.log`, `p8-extract-proof.json/.log`, `p8-compare-proof.json/.log`, `occlusion-proof.log/.json`, `checks-proof.log`, `boxtitle-proof.log`, `spill-proof.log`, `junctions_proof.py`, `junctions-proof.json`, `three_way_check.py`, `three-way-proof.log`, `build-copy/`, `core-copy/`, `qc/`).

**Verdict: NOT FINAL — 3 issues.**
