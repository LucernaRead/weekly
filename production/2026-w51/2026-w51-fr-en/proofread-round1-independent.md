# Independent proofread — round 1 — 2026-w51-fr-en

- Edition: **2026-w51-fr-en** (French target text, English reader explanations), VOL.8, week 14–20 December 2026
- Proofreader: independent agent (fresh, skeptical view; did not build the edition)
- Date: 2026-12-07
- Scope: SOP §8 round 1 on the RENDERED product — print PDF, web PDF, text export, all 8 cards — not just the sources. Core `core-fr` (FINAL, round 4) used only as a comparison baseline; every fact below was re-checked against fresh 2026-12-07 sources, not copied from the builder's or the core proofreaders' checks.
- Builder's self-proofread (`proofread-round1.md`, claims FINAL, 0 issues after 1 fix) was read but nothing in it was taken on trust.

## 1. Product fingerprints (measured, not trusted)

| Product | Size | SHA-256 | Check |
|---|---|---|---|
| `La-Lucerna-VOL8-fr-en.pdf` (print) | 14,715,532 B | `cb7062c95fcab65082a9bd5a2260c72100f4fb96f7a21209c006ebd1c7aed178` | matches claim; 8 pages, 1462.5 × 2025 pts |
| `La-Lucerna-VOL8-fr-en.web.pdf` (web) | 1,320,178 B | `972a835a343f9dc367296f26ab61168c47ec2af77100463e616651216fb6734a` | matches claim; 8 pages, < 7 MB |
| `2026-w51-fr-en.text.md` | 50,996 B | `69b627d71b7054234951ce6f8ef64ac11fe324941605e98c1ab92e8f5121facd` | matches claim; 1103 lines |
| `ABSTRACT.txt` | 307 B | `5338bdcefceb5031404d50f7c82a94ce538cc3528912175b6a4a31e2eaeca5c3` | matches claim; English, practice-framed ("150 exercises based on this week's topics, A2–B2, 14–20 December 2026") |

## 2. Gates re-run by me (scratch copy only; edition sources never executed in place)

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-fr-en-dec07/`

- `run.py` in scratch copy: exit 0; 0 FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE. TOTAL 150 (A2 51 / B1 76 / B2 23; by page 10/15/18/18/17/18/12/42). Flow ends match KIT (P8-keys 2096/2560; P6-ex 2555/2560 tight; P2-ex 2540/2560). Log: `run2.log`.
- Edition SVG hashes verified UNCHANGED after the scratch run (all 8 OK against `svg-before.sha256`); scratch-built SVGs byte-identical to edition SVGs (8/8).
- `checks.py` in scratch build: PASS (8 golden sentences 2/3/4/4/2/4/4/2, badge ×1, footer VOL.8 ×8, forbidden TO-FILL / 2026-w51 / W51 / cover / TODO all 0, `Page N of 8` 1× each). Log: `checks.log`.
- `freeze.py baseline` (edition rebuild): 8/8 SVGs byte-identical, rc=0. `freeze.py diff` core vs edition: added CJK chars are ONLY U+3000 (ideographic space, 25 total — the `NOTE　` gloss-prefix separator); added Latin strings 472 = the translation layer, as expected (`--strict-latin` must never be used core-vs-edition). JSON: `freeze-diff.json`.
- `p8.py extract --total 150`: 121/150 (design value). `p8.py compare --core-dir core-fr --edition-dir fr-en --target fr --total 150`: **CLEAN**, missing=[], extra_count=0, keydiff=[150] (translated writing label only). Note: without `--total` the tool errors with usage text ("compare needs --total") — a tool quirk, not a gate failure.
- `occlusion_audit.py` on the edition dir: **0 flags**; selftest 6 classes all fired, clean controls silent. JSON: `occlusion.json`.
- Print vs web text: `pdftotext` byte-identical (51,144 B each); `-layout` byte-identical (107,395 B each).
- P8 min font (PyMuPDF): 11.25 pt print and web (SOP §1.1 target 11.25 pt); all-pages min 11.25 pt.
- Full print-text read-through (923 lines, P1–P8): all 150 answers spot-checked against their questions (numbering, keys, weekday/date pairings, grammar points) — no discrepancies. Answers 1–150 all present in P8 with "— Page N —" separators.
- Text export head/tail spot-checked: header/abstract/P1 content consistent with print; tail answers 109–150 complete, incl. `46. C (PSG have 32 points)`, `71. Dune (Avengers and Dune, the 16th)`, `150. Open question — points in the writing box, model text in the box opposite`, Atget caption.
- Target layer frozen: content34.py, content56.py, content7.py, content8.py, bslib4.py, run.py byte-identical to core (cmp). Only deliberate diffs: content12.py:127 size 23→21; svglib.py `_D5_READER` cjk→latin; render.py BASE path + print PDF name. expl.py: 309 keys, key set byte-identical to core (0 missing, 0 extra).

## 3. The 10 assigned verification items

### 3.1 FR core's two round-4 fixes — PRESENT
- (a) "Dix-sept élèves" ×1 in print text; "Dix élèves" ×0. P5 headline and body read "Dix-sept élèves, de 18 à 26 ans" and Q64 key B ("9 pupils left") is consistent (17 − 8 out = 9).
- (b) Grand oral postponed: print text reads "le lundi 7 décembre à La Villette, à Paris, a été reporté au vendredi 15 / janvier 2027." (split across lines in `-layout` output; confirmed on the rendered P5 card, col 1 bottom → col 2 top). L'Express Éducation, 3 Dec 2026, confirms the postponement to Friday 15 Jan 2027, 19h, Cité des sciences, La Villette.

### 3.2 P8 last baseline — measured, NOT the flow cursor
- Edition P8 last baseline: **2556.54** (last line: "44. A (Toulouse – PSG: 0-2) 45. B (Rennes – Brest: 4-3) 46."; "— Page 7 —" separator at 2553.02; footer baseline 2624). Guide: 2560. Inside.
- Core P8 last baseline: **2546.02**. Edition runs 10.5 px lower — the English answers are longer than the French — still inside the guide.
- The builder's "P8-keys flow ends 2096/2560" is the flow cursor, a different number; the last baseline is what is reported here.
- Observation, not an issue: the entry number "46." sits alone at the bottom of P8 column 1; its answer "C (PSG have 32 points)" wraps to the top of column 2 (SVG: x=538.5, y=1875.00), followed by "47. B (The derby is Saturday 12)". The flow is continuous and the reading order unambiguous; the same mechanism splits entries across lines/columns elsewhere in both core and edition (e.g. 55., 60., 137.; core 96. splits across lines). All 150 answers are present and keyed. Not counted as an issue.

### 3.3 P1 headline fix — verified at 2×
- content12.py:127 confirmed 21 pt. 2× crop of the rendered P1 card (`p1-headline-2x.png` in scratch): `THE BUDGET IN THREE SENTENCES` fits its box with clear margin on both sides; the underline ends at the column edge; no clipping, no overflow.

### 3.4 Full gates — see §2. All pass.

### 3.5 Weekday re-check (`date -d`, Europe/Paris) — all match
Mon 14 – Sun 20 Dec 2026; 18 Apr 2027 Sunday; 15 Jan 2027 Friday; 25 Dec 2026 Friday. Also verified: Thu 26 Nov, Fri 27 Nov, Sun 29 Nov, Mon 30 Nov, Wed 2 Dec, Thu 3 Dec, Sat 5 Dec, Wed 9 Dec, Fri 11 Dec, Sat 12 Dec, Wed 16 Dec 2026; Sat 10 Oct 2026; Sat 6 Mar 2027; Sat 2 / Sun 3 Jan 2027; Sun 31 Jan 2027; Fri 4 Dec 2026 — all match the edition.

### 3.6 TO-FILL ×9 — verified, none filled or invented
- Article pointers: `.text.md` count `seront dans ce numéro` ×4 / `sera dans ce numéro` ×3 in BOTH core and edition (3 article sentences + Q111 cloze quote for `seront`); SVG grep gives 2/3 in both (line-split undercount). Core round-4 §G's "seront ×4" matches the `.text.md` count, not the SVG grep — the builder's "identical counts to the core" conclusion is TRUE in both scopes. Counting method noted, not a discrepancy.
- `seront complétés` ×1 in core = "will be filled in." ×1 in edition (P6 chart note) ✓.
- No literal TO-FILL / W51 / 2026-w51 / cover / TODO in print text (grep 0 each) or `.text.md` (grep 0 each). No TO-FILL body is filled or invented.

### 3.7 Fresh fact-check (my own searches, 2026-12-07 — target facts, not just the translation layer)
All pass. Sources consulted in the searches: Téléthon/AFM, Ligue 1 results, Star Academy coverage (serie-news, programme-tv.net), Euro handball (fr.wikipedia, Surto Olímpico), L'Express Éducation, Miss France coverage, Public Sénat / France Bleu / Boursorama, Fête des Lumières (Ville de Lyon, Le Progrès, Lyon Mag), Notre-Dame (France Bleu, Le Parisien), Groland (Le Figaro, France Inter), prime de Noël (Service-Public, Capital), ADP (La Tribune, BFM, franceinfo), cinema (AlloCiné, Boxoffice Pro), Météo-France 3 Dec report, Cofidis/CSA (Les Échos Études), Coupe de France (FFF via actu-alt-plus, sport-pulse), Santé publique France 2 Dec bulletin (Boursorama/AFP, lejma.fr).

- Téléthon: 83,819,032 €, 40th edition, Fiori, counter stopped night 5–6 Dec 1h47, 30h live, 2025 same-stage 83,504,259 €, donations open to 11 Dec via 36 37 ✓
- Ligue 1 J13: all 9 scores, 21 goals, PSG 32 / OM 24 / Paris FC 24 ✓
- Star Academy: Noémie won the Top 3 battle on "Le monde est stone" (jury quasi-unanimous, only Lydia Bouchard for Maud — supports "quatre voix sur cinq" with 5 voters); Isabella 17.2/20 on Carmen/Stromae beating Leeloo's 16.1; six places at prime Friday 11 Dec; tour starts Sat 6 Mar 2027 Douai, 8 tour places; Brieuc out / Félix & Kylian saved / 9 left ✓
- Handball Euro 2026: winner qualifies for LA 2028 Olympics ✓
- Miss France 2027: Sat 12 Dec, Futuroscope Arena, 31 candidates, 21h10 TF1, Foucault 32nd consecutive, Dhéliat jury president (7 members, 50/50), Thalmann (Miss France 1998) godmother + jury, Devèze crowns successor, theme "Les Miss et la mode", Mandy Goudal 38 (oldest, two children, first mother), Marie Villez 16.5/20 general culture ✓
- Budget: art. 47, 70 days expiring 17 Dec midnight, Senate whole-text vote 9 Dec, revenues 29 Nov 194–119 + 32 abstentions, Council of Ministers 2 Dec authorised 49.3, deficit 5% PIB, LFI censure if 49.3, 725M agriculture plan not in the 1 Oct initial text. (One source notes the 70-day expiry could be counted as 10 or 17 Dec; Public Sénat + multiple sources say 17 Dec — the edition follows the consensus.) ✓
- Fête des Lumières 5–8 Dec, 27 works, 20 sites, 14 nationalities, hours Sat 19–23 / Sun 18–22 / Mon–Tue 19–23, Carnaval des Animaux Terreaux/Saint-Saëns, Level Up Jacobins Pac-Man 45 years, Twist & Shine Bellecour ~100 prisms, Paseo d'hiver until 3 Jan 2027, 2025 attendance >2M visitors, montée aux flambeaux 8 Dec Saint-Jean → Fourvière ✓
- Notre-Dame: 6 Tabouret windows inaugurated Mon 7 Dec by Macron, Simon-Marq Reims, Pentecost, south aisle, replacing 1864 grisailles that survived the 2019 fire, €4M state-funded, old windows to Pierrefonds + Cité de l'architecture, free entry ✓
- Groland: last show Sat 12 Dec on Canal+ after 34 years (1992–2026); edition says "après des décennies" (no number) ✓
- Prime de Noël: from Tue 15 Dec, RSA 152.45–442.11 € (amounts announced; decree pending at press time — the edition states the announced schedule, same as core) ✓
- ADP: strike notice CGT+FO, Thu 17 Dec 5h – Sun 20 Dec midnight, Roissy + Orly, +20% transport allowance, €1,000 fuel bonus, hiring; "un préavis n'est pas une grève" ✓
- Cinema Wed 16 Dec: Avengers: Doomsday + Dune: Troisième partie same day in France; Astérix 2 Dec ✓
- Météo-France 3 Dec report: 2026 mean 15.0 °C, hottest since 1900 (2022: 14.5 °C), +2.0 vs 1991–2020, >100,700 ha burned (ONF), "normal" in 2055 per ONF's Chantepy ✓
- Cofidis/CSA: 62% fear the economy affects celebrations, 581 € average, 1,009 people, 6–8 Oct, published 4 Nov ✓
- Coupe de France: draw 30 Nov Lens; Milizac (N2) vs PSG Sat 19 Dec 21h at Francis-Le Blé, Brest; Castanet (N2) vs OM Sun 20 Dec 14h45; Lyon vs Nancy Sun 20 Dec 14h45; Riviera FC (N2) vs Monaco Sun 17h30; Reipertswiller (R1) vs Lens Sun 21h; matches 18–20 Dec ✓
- Flu: SpF 2 Dec bulletin, week 48 (23–29 Nov), Île-de-France + Hauts-de-France epidemic, 8 regions pre-epidemic, A(H1N1)pdm09 predominant, children ER visits +~1/3 in a week ✓
- P5 "le jury a voté à quatre voix sur cinq pour elle": secondary sources conflict slightly (one blog says "trois voix"); the detailed source (serie-news) says quasi-unanimous with only Lydia Bouchard dissenting, which supports 4/5 with 5 voters. NOT flagged.
- Q20 (key B, "un préavis n'est pas une grève") and Q129 (key A, inference) — decided in core rounds 2–3, not reopened.

### 3.8 Ex. 71 key `Dune` unchanged — verified
Registry + printed P8 `71. Dune (Avengers and Dune, the 16th)` ✓; keydiff=[150] only ✓.

### 3.9 All 8 cards viewed by me — clean
Cards `p1-une.png` … `p8-exercices.png` (1950×2700 each) viewed in full, plus a 2× crop of the P1 headline box and a 2× crop of the P8 bottom. No overflow, overlap, truncation, orphaned headline, or misplaced fragment on any page. Details checked per page:
- P1: masthead, badge, headline fits, Palais Bourbon image + caption (Atget 1857–1927, public domain), quiz Q7–10, footer "Page 1 of 8".
- P2: no P2 weather box with temperatures (right rail is LE SAVIEZ-VOUS? / ET VOUS? boxes); "DIRE LA DATE" table weekdays match; exercises 11–25 present.
- P3: Fourvière image + caption, exercises 26–43, ZOOM / DATES / POUR OU CONTRE boxes.
- P4: headline "Ligue 1 : 21 buts, le PSG s'envole ; les Bleues visent la finale" (round-2 fix holds — no "en finale" assertion); 1924 Colombes image + caption; exercises 44–61.
- P5: "Dix-sept élèves" and the grand-oral postponement both visible in place; Lumière image + caption; exercises 62–78.
- P6: calendar 9 rows + footnote "The Senate vote of 9 December and the decision of 17 December will be filled in."; `15 °C` ×1, byte-identical to core; exercises 79–96.
- P7: Q105 `83 M€` on one line; VOL.9 teaser box white text only, no yellow duplicate; F-MAIL editor's example + disclosure carried over; Vaugelas portrait + caption; "BOÎTE À OUTILS" B2 sentence repeats the B2 grammar example sentence — by design per core round-4 §C, not an issue.
- P8: all 150 answers present and legible; model text "Mon Noël" 91 words whitespace-split (88 excluding standalone ":" tokens) — inside 80–100 either way; Atget image + caption; footer "Page 8 of 8".

### 3.10 Compliance — all confirmed
- No literal TO-FILL / W51 / 2026-w51 / `cover` in print text ✓
- No French furniture leftovers in print text (EXPLICATIONS EN FRANÇAIS 0, "Page 1 sur 8" 0; "NOTE —" ×3 is the ENGLISH all-caps rendering of the core's "Note —" in the same three bridge_* keys — deliberate translation, not a leftover; other glosses use the bare `NOTE　` prefix) ✓
- P2 weather box: none with temperatures; only temperature in print is P6 `15 °C` ×1, byte-identical to core ✓
- F-MAIL editor's example + disclosure carried over (English: "Editors' note: when we went to press, no reader text had arrived. So this text is an editors' example, marked as such — not a reader's letter.") ✓
- No international politics (all politics French domestic: budget, 2027 polls) ✓
- No internal labels on reader-facing pages ✓
- `Page N of 8` on all 8 pages ✓
- P8 min font 11.25 pt ✓

## 4. Observations (not issues — recorded, not counted)

- TO-FILL counting: `.text.md` gives seront ×4 / sera ×3, SVG grep gives 2/3 (line-split undercount); both identical to the core in both scopes. Core round-4 §G's "×4" is the `.text.md` count.
- `NOTE —` (all caps, 3×) in the edition vs `Note —` in the core: deliberate English rendering of the same three bridge_* expl.py keys; the builder's "`Note —` 0" claim is true only for the mixed-case form.
- P6-ex flow ends 2555/2560 (5 px margin) and P2-ex 2540/2560 — tight but green, same as core; do not add lines to these flows.
- P2 third-column whitespace after the NOTE box and P7 teaser dark-green box whitespace: same structure as the core.
- P8 answer 46's number is orphaned at the bottom of column 1 (see §3.2) — cosmetic flow behaviour, content complete.

## 5. Issues

None. 0 issues found.

**Verdict: FINAL — 0 issues.**
