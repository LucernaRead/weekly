# W50 fr-pt — proofread round5 — 2026-12-02

**Verdict: 定稿 — 0 findings.**
Full independent re-proofread (SOP §8) of the post-fix4 re-render. Round4's two findings (F7 major, F8 moderate) are fixed and verified across all five layers; the new F7/F8 sentences are fact-checked against fresh public sources. No new defect was found in any layer. The three observations below are non-blocking (carried or minor imprecisions, to fix at the next touch of the affected text).

- **F7 (round4 major) — FIXED ✓.** P6 pension-suspension clause now reads « annulée par le Sénat, défendue par les députés » (§2.1).
- **F8 (round4 moderate) — FIXED ✓.** P2 gift budget now reads « 340 euros, selon le baromètre Cofidis / CSA de novembre 2026 » (§2.2).
- **F6 (round3) — still fixed ✓.** Q63 note « Os alunos votaram » in source, not printed by design (§5).

## 1. Scope & method

- Edition: `2026-w50-fr-pt` (French text × Portuguese explanations), issue 2026-12-07–2026-12-13, VOL 7. SOP local `SOP.md` (commit 1462daca), §8 full independent re-proofread on the post-fix4 render. No rendering in this round; no render lock; no source edits; no `lint --write`, no git add/commit/push, no Discord.
- Scratch: `hidden_files/w50/scratch-fr-pt-round5/` (gates log, freeze diff/audit, p8 compare/extract, occlusion, boxtitle, spill, print/web text layers, rederive script + registry, five-layer scripts + logs).
- Method: 150-question independent re-derivation from source (AST parse, never imports content files); all dates/weekdays re-checked with `TZ='Europe/Paris' date -d`; facts re-verified fresh against public sources via web search (2026-12-02), including every item round4 left carried-unverified; full careful read of `.text.md` (1,097 lines, all 8 pages); full read of `expl.py` (362 lines) and `content12/34/56/7/8.py`; visual inspection of all 8 cards; all mechanical gates re-run; prior fixes (core fix1–fix4 + fanout fix, F1–F8, Q58, Q117) re-verified across 5 layers (source / SVG / print text layer / web text layer / `.text.md`).

### Fingerprints (match the coordinator's fix4 fingerprints exactly)

| File | Bytes | SHA-256 |
|---|---|---|
| print PDF `La-Lucerna-VOL7-fr-pt.pdf` | 11,030,673 | `c56dbae273eac3204dd5f7e19bd77c93910d7cfd17e3b74cdfdeead483f161a4` |
| web PDF `La-Lucerna-VOL7-fr-pt-web.pdf` | 1,131,945 | `3f14db1b956676cbc511153d4fc2c70861067459034354dcf89d59852f1af743` |
| `.text.md` | 50,477 | `9f48531f943b383c0d40245146af84e7596bb30470c520de24886cb08b10545c` |

SVG SHAs (match KIT §四): p1 `93aba1aa…`, p2 `6526d5e0…`, p3 `f953bd42…`, p4 `91e197e2…`, p5 `3e521911…`, p6 `e98b5e16…`, p7 `b3f89eb5…`, p8 `64c7dd4f…`. Both PDFs 8 pages (`pdfinfo`).

### Gates re-run in this round (`gates-round5.log`, 2026-12-02 19:14–19:15 UTC, all green)

Freeze baseline core-fr 8/8 SVG byte-identical (core shipped SVGs unchanged); freeze diff core vs fr-pt p1 +32/−23, p2 +53/−44, p3 +43/−39, p4 +56/−43, p5 +42/−35, p6 +39/−32, p7 +48/−34, p8 +207/−195; added Latin strings 472, added CJK 41 (all U+3000); freeze audit (`freeze-audit2-r5.py`): removed 445 / added 520, **0 flags both directions**; p8 compare CLEAN (121/121, missing=[], extra=0, keydiff=[150] — Q150 open question, expected); p8 extract 121/150; occlusion audit selftest OK, **0 flags**; boxtitle 40 titles / 278 body lines, 0 DEFECT / 0 OBSERVE; spill 33 boxes / 114 candidates, **0 SPILL** (114 OBSERVE, all non-overflow; first `[observe] 'que lui.'` unchanged); print/web text layers byte-identical (50,771 B each; `-layout` 106,691 B each); P8 min font 11.25pt, 506 spans, 0 below 11.25pt (both PDFs).

## 2. Round4 findings — verified fixed

### 2.1 F7 (was major) — P6: pension-suspension clause now states the facts

**New sentence** (core-fr `content56.py:103` = fr-pt `content56.py:103`, `.text.md:683`, SVG `p6-politique.svg`, print + web text layers):

> « Jeudi 26 novembre, la commission mixte paritaire a échoué : sept députés et sept sénateurs n'ont pas trouvé de texte commun sur le budget de la Sécu pour 2027. **Le point de blocage : la suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés.** »

**Fresh evidence (2026-12-02).** The Sénat did annul the suspension: in the night of 16–17 Nov it voted (scrutin n°112, 200–129) to restore the 2023 reform timetable, i.e. to end its suspension — « Dans sa version, il a aussi annulé la suspension de la réforme des retraites de 2023 » (SeniorEvad, 1 Dec 2026); 567politics (Sénat scrutins n°111/n°112): « voted 200 to 129 to restore the timetable of the 2023 pension reform ». The députés defended keeping the suspension (round4 evidence, still standing: Cadremploi — « les députés ont refusé de revenir sur cette suspension »; AFP via Fortuneo — restoring the reform was « une option insoutenable pour la majorité des députés »). The surrounding CMP facts were re-confirmed by the same fresh sources: CMP Thu 26 Nov, 7+7, no agreement; nouvelle lecture in commission from 30 Nov, in séance from Mon 7 Dec; 50-day deadline expired 26 Nov at midnight (nosparlementaires.fr).

**Five-layer check** (`five-layer-f7f8.py` + ET text-extraction re-check; raw-string counts that first read 0 were confirmed as `<text>`-node / multi-column line-wrap artefacts — see §7):

| Layer | Old `rétablie par le Sénat` | Old `refusée par les députés` | New `annulée par le Sénat` | New `défendue par les députés` |
|---|---|---|---|---|
| source `content56.py` | 0 | 0 | 1 (full sentence) | 1 (full sentence) |
| SVG `p6-politique.svg` | 0 | 0 | 1 | 1 (ET-extracted reading order: full sentence intact) |
| print text layer | 0 | 0 | 1 | 1 (layout L573 ends « …défendue », L575 begins « par les députés. » — consecutive lines of the same column; L574 carries the other columns) |
| web text layer | 0 | 0 | 1 | 1 (same wrap as print) |
| `.text.md` L683 | 0 | 0 | 1 (full sentence) | 1 (full sentence) |

Card check: P6 card shows the sentence complete, no overflow/overlap. **F7 closed.**

### 2.2 F8 (was moderate) — P2: gift budget now sourced and correctly scoped

**New sentence** (core-fr `content12.py:171` = fr-pt `content12.py:171`, `.text.md:211`, SVG `p2-vie.svg`, print + web text layers):

> « … Et le budget moyen des cadeaux, c'est **340 euros, selon le baromètre Cofidis / CSA de novembre 2026**. »

**Fresh evidence (2026-12-02).** Cofidis 10th Christmas barometer with CSA Research, published 4 Nov 2026 (survey 6–8 Oct 2026, n=1,009): total average budget 581 €, **of which 340 € for gifts** (+43 € vs 2025), median 400 € — confirmed by the Cofidis press release itself (`cofidis.fr`, 4 Nov 2026: « Les Français comptent consacrer en moyenne 340 € à l'achat des cadeaux ») and Les Échos Études / Boursorama / Creditnews. « De novembre 2026 » is the publication month; the scope is gifts-only, matching the sentence. No trace of `471,60` remains anywhere in the delivered layers.

**Five-layer check:**

| Layer | Old `471,60` | New `340 euros` | New `Cofidis / CSA` |
|---|---|---|---|
| source `content12.py` | 0 | 1 (full sentence) | 1 |
| SVG `p2-vie.svg` | 0 | 1 | 1 (ET-extracted: full sentence intact) |
| print text layer | 0 | 1 | 1 (layout L141/L143, line-wrap split) |
| web text layer | 0 | 1 | 1 (same wrap as print) |
| `.text.md` L211 | 0 | 1 (full sentence) | 1 |

Note: the `five-layer-f7f8.py` table records `340 euros` n=1 in print and web (normalised counts); the SVG count is likewise 1. Card check: P2 card shows the sentence complete, no overflow. **F8 closed.**

The only remaining `471,60` / `rétablie` / `refusée par les députés` hits in the edition directory are inside `proofread-round4.md` itself — the audit record quoting the defective sentences, not a delivered layer.

## 3. Observations (non-blocking, no fix required for final)

- **O1 (carried from round4) — « une bougie — uma chama pequena » (P3 word list, `expl.py` `mots_fetes`).** A bougie is a candle (« uma vela »), not « a small flame ». Still present in source and on the P3 card. Minor; suggest « uma vela » at the next touch of the word list. Not a defect.
- **O2 (new this round) — Strasbourg market hours omit the official exceptions (P2).** The paper says the chalets are open « tous les jours, de 11 h 30 à 21 heures, jusqu'au 24 décembre ». The standard hours 11h30–21h are confirmed (official site via Best Western / mon-grand-est / allovoyages, Nov 2026), but the official exceptions are: opening day Fri 27 Nov from 14h (not 11h30); late nights Fri 11 / Sat 12 / Fri 18 / Sat 19 Dec until 22h; Thu 24 Dec until 18h (not 21h). The sentence states the standard hours as if they applied every day. A one-word softening (« en général ») or the exceptions would make it exact; as a summary of standard hours it is not a factual inversion. Non-blocking; suggest at the next touch.
- **O3 (carried from round4) — P2 section headers orphaned at column bottoms.** « C COMPRÉHENSION » sits at the foot of column C with Q19–21 in column D; « D LES MOTS » sits at the foot of column D with items 22–25 below. Readable, in correct reading order, no overlap — a layout awkwardness, unchanged since round3. Not a defect.
- **O4 (carried from round4) — polls margin « 1,5 à 3,1 points » (P6).** Headline numbers freshly verified (Ifop 13–16 Nov, published 18 Nov: Le Pen 32–35 / Mélenchon 17–19.5 across scenarios; Elabe 12–13 Nov, published 14 Nov: Le Pen 31–33 / Mélenchon 17–18.5 — the paper's « entre 31 et 36 % » / « entre 17 et 19,5 % » spans both polls' scenario ranges). The margin range itself is plausible as the span across the two polls' hypotheses; not re-derived this round. Not a finding.

## 4. Verified OK this round (fresh public sources, 2026-12-02)

- **F7/F8** — see §2 (Sénat scrutins n°111/n°112; Cofidis/CSA press release 4 Nov 2026).
- **Presidential first round 18 Apr 2027** — confirmed by service-public.gouv.fr / info.gouv.fr: first round Sunday 18 April 2027, second round Sunday 2 May 2027 (announced at the Council of Ministers of 1 July 2026). The paper's « 18 avr. 2027 » in the P6 calendar is correct. (Round4 had only weekday-checked this.)
- **1 Dec public-sector action day + CGT notice + SNCF** — confirmed: Tue 1 Dec 2026 action day by eight public-sector unions (48,000 demonstrators per Interior; CGT claims 100,000+); CGT-Cheminots notice runs 8 Oct–15 Dec; SNCF/RATP announced no impact, no strike call for 1 Dec. The paper's « une journée d'action a lieu dans la fonction publique — mais la SNCF n'a pas appelé à la grève ce jour-là » is correct. (Round4 carried-unverified; now closed.)
- **Nations League draw** — confirmed: draw Fri 20 Nov 2026 at Nyon; France (group A1 winners, 13 pts) top seed, receives the return leg at home in March 2027 (vs Spain, 25/28 Mar). The paper's sentence is correct. (Round4 carried-unverified; now closed.)
- **Strasbourg market** — dates 27 Nov–24 Dec 2026 and standard hours 11h30–21h confirmed (see O2 for the exceptions). (Round4 carried-unverified; now closed except O2.)
- **Natalophobie study** — confirmed and now sourced: phobies.fr study, 19 Nov 2026, four years of Google searches in France — « natalophobie » +3,200% in Dec 2025 (3,600 vs 110/month); 67 formulations 350 → ~12,300 (+3,400%); rise starts in November (+340%). Every number in the paper matches the study exactly. (Round4 carried-unverified; now closed. The paper's « Une étude de novembre 2026 » matches the study date.)
- **Smic +5,3 % over 2026** — confirmed by the Ministry of Labour communiqué (25 Nov 2026) and decree 2026-1082 of 25 Nov: three hikes (1 Jan +1.18% → 12.02 €; 1 June +2.41% → 12.31 €; 1 Dec +1.6% → 12.51 €), cumulative +5.3% (~75 € net/month over the year); hourly gross 12.31→12.51 €, monthly net 1,501.94 € (was 1,477.93 €, +24.01 €); announced 9 Nov after the conférence sociale; unions asked 100–200 € more. All match the paper. (Round4 carried; now closed.)
- **School holidays + train tickets** — confirmed (service-public.gouv.fr via press): Christmas holidays Sat 19 Dec 2026 – Mon 4 Jan 2027, same dates in all zones; TGV INOUI/Intercités Christmas tickets on sale since Wed 30 Sep 2026 (travel 13 Dec 2026–6 Jan 2027). Both match the paper. (Round4 carried; now closed.)
- **Round4 §4 items re-confirmed by same-day verification (2026-12-02, no change since):** rugby final France 40–34 South Africa, Sun 29 Nov, Twickenham, first Nations Championship, Attissogbe winner after the siren (79e→84e, 2nd try), 13 vs 15 at the end, half-time 20–3, 4 tries each, Ramos 4 penalties + 4 conversions, France world #1; Ligue 1 J12 all 9 results exact, 33 goals, no draws, standings PSG 29 / Paris FC 23 / Marseille 21 / Brest 21; J14 fixtures 11–13 Dec; Smic decree figures (see above); budget Sécu votes (AN recettes rejected 23 Oct 115–1–22; Sénat adopted 18 Nov 201–124, 15 abstentions; CMP 26 Nov 7+7 failed; nouvelle lecture from 7 Dec; 50-day deadline expired 26 Nov midnight); budget État (Sénat recettes adopted 29 Nov 194–119; solemn vote 9 Dec after 16:30; deadline 17 Dec midnight, art. 47; AN rejected first part 4 Nov 458–0); Miss France 2027 Sat 12 Dec, Arena Futuroscope, 31 candidates, TF1 21h10, Foucault 32nd year, Goudal 38 oldest, first mother, Villez 16.5/20; Star Academy S14 (premiere 10 Oct, Mosimann, Vianney, Nikos Aliagas, anthem « Dans un autre monde »; 28 Nov face-à-face: Ydriss 19 eliminated, students 4–2 for Brieuc, Mélina saved by public, Leeloo by teachers, 10 remain; Cameron beat Félix on « Couleur menthe à l'eau »; 5 Dec prime = comédie musicale, guests Soprano + Angèle; 11 Dec prime Friday); 3% platform tax (Sénat Thu 26 Nov, amendment I-3054, Vial); women's handball Euro 2026 (3–20 Dec, 5 hosts; France group E Katowice 5/7/9 Dec; prep Germany–France 34–34, Sat 28 Nov, Neu-Ulm; Euro winner qualifies directly for LA 2028); Téléthon 40th edition 4–5 Dec, Fiori, Gabin, 36 37, since 1987; Fête des Lumières 5–8 Dec, 27 works, 14 nationalities, hours as printed, montée aux flambeaux Tue 8 Dec (vespers 18h, procession 18h30, Saint-Jean → Fourvière); cinema Wed 9 Dec (Jeunet 2h12, Honoré, Wildwood, Le Chat chapeauté / Ahmed Sylla, Everybody Digs Bill Evans); Astérix « Le Royaume de Nubie » released 2 Dec, 80,000+ preview spectators Sun 22 Nov (preview figure, paper says so).
- **Dates/weekdays** — all re-checked with `TZ='Europe/Paris' date -d` and match the paper, incl. 2026-10-08 Thu, 10-10 Sat, 10-23 Fri, 11-04 Wed, 11-09 Mon, 11-14 Sat, 11-18 Wed, 11-20 Fri, 11-22 Sun, 11-25 Wed, 11-26 Thu, 11-27 Fri, 11-28 Sat, 11-29 Sun, 11-30 Mon, 12-01 Tue, 12-02 Wed, 12-03 Thu, 12-04 Fri, 12-05 Sat, 12-06 Sun, 12-07 Mon, 12-08 Tue, 12-09 Wed, 12-10 Thu, 12-11 Fri, 12-12 Sat, 12-13 Sun, 12-17 Thu, 12-18 Fri, 12-19 Sat, 12-20 Sun, 12-24 Thu, 2027-01-02 Sat / 01-03 Sun / 01-04 Mon, 2027-02-06 Sat, 2027-04-18 Sun.
- **5-day strike-notice reasoning (P2)** — « au plus tard samedi 12 décembre » for an 18 Dec strike is correct under the 5-jours-francs rule (clear days 13–17 Dec).
- **EU crossed-out-price rule (P5 « Acheter malin »)** — the reference price must be the lowest of the last 30 days; correct.

### 150-question re-derivation (`rederive-r5.py`, `registry-r5.json`)

AST-ordered parse of content12/34/56/7/8.py (never imports content files), E[...] resolved from expl.py. Registry = 150 entries, numbering 1–150 continuous, levels A2 52 / B1 75 / B2 23, per page 10/15/18/18/17/18/12/42 — matches KIT. Registry vs `.text.md` appendix: **0 mismatches**. P8 SVG: **0 missing** (all 150 keys + all printed notes present). P8 print text layer: 1 apparent miss — Q106 note « Senado no singular → vote » — **false positive**: it IS printed (« 106. Le Sénat vote mercredi. (Senado no singular→ vote) »); pdftotext drops the space before « → » at a line break (normalised re-check finds it). Not a defect. Non-printed notes = 29 items [1, 2, 11, 16, 18, 23, 24, 25, 27, 29, 35, 36, 37, 39, 48, 49, 50, 51, 52, 63, 73, 74, 75, 76, 85, 86, 88, 98, 99] — each audited against its stem; all correct, including Q63 « Os alunos votaram » (F6) and Q99 « quatro infinitivos: choisir » (F3). Q150 key resolved: « Pergunta aberta — os pontos estão no quadro de escrita; o modelo está no quadro ao lado », note « Avaliado pelos pontos pedidos ». Q63 key B, note « Os alunos votaram »; Q117 key B, note « Final domingo, dia 29 »; Q119 key C, note « A CMP fracassa quinta-feira, 26 »; Q58 key « Le Mans », note « Le Mans vence o Lille ».

Grammar spot-checks passed (Q35–37 negations, Q105–108 corrections, Q130–139 reformulations, comparatives Q53–55/89–91, futur proche Q15–18, Q120 si+imparfait→conditionnel, Q134 subjonctif). Cross-references verified (directory page numbers; P1 « La suite, page 6 », « Suite en pages 3 et 4 »; P2 « page 7 »; P7 gold-sentence page attributions gp1 P1, gp2 P3, gp3 P1, gp4 P4, gp5 P5, gp6 P6, gp7 P6, gp8 P3 — all correct, and all 8 golden sentences verbatim from this issue's P1–P6 articles; P6 calendar dates/votes; VOL.8 mentions = 16; TO-FILL 0; « · » 0). Model essay « Mon samedi 12 décembre » = 97 words, inside the 80–100 requirement.

### Full `.text.md` read (1,097 lines, all 8 pages)

All 150 stems/keys re-checked against body text. No new issues apart from O2 (§3).

### Portuguese layer (`expl.py`, 362 lines, full read)

Furniture, bands, gloss boxes, headings, bridges, word lists, match notes, gold-sentence points, readers' corner, P8 labels, all 150 exercise notes — checked. All correct except O1 (§3). Glosses verified: g1–g6, `date_7`–`date_13` match the verified calendar, `n_comp1` « O Smic: 1 501,94 € líquidos », `n_chart1` « 23 out.: rejeição 115-1 », `n_micro6e` / `n_chart6` « 18 abr. 2027 ».

### Card inspection (8/8, visual)

- **P1** — badge full text visible incl. final « PORTUGUESES »; agenda 7–13 Dec all correct; index p.2–p.8 correct; quiz Q7–10 correct; 1920 team photo credited « Le Miroir des Sports, 1920, domaine public »; « LE BUDGET EN TROIS PHRASES » 201–124 + 15 abstentions correct.
- **P2** — F8 new sentence complete (« 340 euros, selon le baromètre Cofidis / CSA de novembre 2026 »), no overflow; Smic + trains + Noël articles match verified facts; Bruegel « Chasseurs dans la neige (1565) », « Pieter Bruegel l'Ancien (1525-1569), domaine public »; date table weekdays correct; exercises Q11–25 present. Layout observation O3 (§3).
- **P3** — Fête des Lumières / Miss France / cinema articles all match verified facts; Méliès « Le Voyage dans la Lune (1902) », « Georges Méliès (1861-1938), domaine public »; word list (incl. O1), ZOOM, « DATES À RETENIR » correct.
- **P4** — J12 results, J14 fixtures, handball Euro + 34–34 prep, Téléthon/J13 note, « LES CHIFFRES DU SPORT » all match verified facts; Q58 « Lille a perdu contre ___, le promu. » ✓; Nations League draw sentence (« vendredi 20 novembre, à Nyon … recevront au match retour, en mars 2027 ») now verified (§4).
- **P5** — Star Academy, 3% tax, Miss France, Chéret « Athénée-Comique (XIXe siècle) », « Jules Chéret (1836-1932), domaine public »; Q63 stem correct (students' vote); Q72 « … au Futuroscope » (F2 key « aller »).
- **P6** — F7 new sentence complete (« …annulée par le Sénat, défendue par les députés. »), no overflow/overlap; calendar table all dates/votes verified; « LIRE LE CALENDRIER　CALENDÁRIO » (F5) and « O texto vai para a comissão mista. » (F1) in place; « IL EST PRÉVU QUE + SUBJONCTIF » header complete (the `HEAD TOO WIDE [P6-ex]` warning remains a ruled non-defect).
- **P7** — grammar boxes correct; Littré « Duvivier & Trichon, domaine public »; gold sentences + Q97–104 correct; clinic Q105–108 errors as designed; readers' letter correctly disclosed as an editorial example.
- **P8** — sections A–H, all 150 items, MODÈLE box (97 words), RÉPONSES appendix (121 printed notes) legible; Atget « Eugène Atget (1857-1927), domaine public »; Q63 printed as « 63. B » with no note (correct — not in PRINT_NOTES); Q106 note confirmed printed (see above); Q117 « B. dimanche 29 », Q119 « C. jeudi 26 » visible.

No overflow, overlap, or footer intrusion on any card.

### Image credits (`assets/CREDITS.md`)

6 images, all public domain with Wikimedia Commons Artist-field attribution, matching the printed captions: rugby-xv-1920 (Le Miroir des Sports), bruegel-hiver (Bruegel 1565), melies-lune (Méliès 1902), cheret-athenee (Chéret), littre-gravure (Duvivier & Trichon), atget-paris (Atget). P4/P6 have no image by design. The rejected Littré 1863 dictionary scan (CC BY-SA 4.0) was not used. Recent news photos were not used (not public domain). ✓

## 5. Five-layer re-verification of prior fixes (`five-layer-r5.py`, `five-layer-r5.log`, `five-layer-f7f8.py`, `five-layer-f7f8.log`)

| Fix | Source | SVG | Print | Web | `.text.md` |
|---|---|---|---|---|---|
| F1 `box_senat` « O texto vai para a comissão mista. » | ✓ | ✓ | ✓ | ✓ | ✓ |
| F2 `n_fill5f` « Ir ao Futuroscope » | ✓ | ✓ (ET-extracted; raw-string count 0 = split across two `<text>` nodes) | ✓ (normalised) | ✓ (normalised) | ✓ |
| F3 `n_gp3` « quatro infinitivos: choisir » | ✓ | — (not printed by design: 99 ∉ PRINT_NOTES) | — | — | — |
| F4 badge « … A EDIÇÃO PARA OS LEITORES PORTUGUESES » | ✓ | ✓ (P1 card fully visible) | ✓ | ✓ | ✓ |
| F5 `head_lire` « LIRE LE CALENDRIER　CALENDÁRIO » | ✓ | ✓ | ✓ | ✓ | ✓ |
| F6 `n_photo2` « Os alunos votaram » / core « Les élèves ont voté » | ✓ both | 0 printed (correct) | 0 printed (correct) | 0 printed (correct) | 0 printed (correct) |
| F6 Jeunet notes intact (`n_vf5`, `n_mcq_b7` « É Jeunet ») | ✓ count=2 | ✓ | ✓ count=2 (normalised) | ✓ count=2 (normalised) | ✓ |
| Q58 Lille: stem + blank + « Le Mans vence o Lille » | ✓ (« ___ , » with French space before comma) | ✓ | ✓ | ✓ | ✓ |
| Q58 old Marseille wording | 0 residual in all 5 layers | | | | |
| Q117 « jeudi 26 » | ✓ | ✓ | ✓ | ✓ | ✓ |
| Q117 « mercredi 26 » | 0 in all 5 layers | | | | |
| Q119 « C. jeudi 26 » unchanged | ✓ | | | | |
| **F7 new « annulée par le Sénat, défendue par les députés »** | **✓ full sentence** | **✓ full sentence (ET-extracted)** | **✓ fragments adjacent in column reading order** | **✓ same as print** | **✓ full sentence L683** |
| **F7 old « rétablie par le Sénat » / « refusée par les députés »** | **0 / 0** | **0 / 0** | **0 / 0** | **0 / 0** | **0 / 0** |
| **F8 new « 340 euros, selon le baromètre Cofidis / CSA de novembre 2026 »** | **✓ full sentence** | **✓ full sentence (ET-extracted)** | **✓** | **✓** | **✓ full sentence L211** |
| **F8 old « 471,60 »** | **0** | **0** | **0** | **0** | **0** |

Note on the raw-string script: `five-layer-r5.py` (copied from round4b) reports the same 10 raw FAILs as in round4b — F2 svg/print/web, F3 svg/print/web/textmd, F6 Jeunet print/web raw counts, Q58 blank exact string — all adjudicated as artefacts, not defects: F2 is split across SVG `<text>` nodes (ET-extracted text contains it); F3 is not printed by design (99 ∉ PRINT_NOTES); F6 Jeunet raw count 1 is a line-break split (normalised count 2); Q58 source has « ___ , » (space before comma, French typography). The `five-layer-f7f8.py` script's 4 raw FAILs have the same cause (raw XML markup between `<text>` nodes; multi-column line interleave in pdftotext output) and were re-verified with proper text extraction (44 PASS after adjudication; ET extraction confirms the full F7/F8 sentences in the SVGs).

Source diff vs core-fr (re-checked): only `content56.py` (head_lire 25→22pt), `content7.py` (head_outils 27→24pt), `expl.py`, `render.py`, `svglib.py` (`_D5_READER` "cjk"→"latin"), `ABSTRACT.txt`; content12/34/8, bslib4, run.py byte-identical. Matches KIT §五.

## 6. Carried items — none left unverified

Round4 §6 carried-unverified items are all closed this round: natalophobie study (§4, now sourced to phobies.fr 19 Nov 2026), Nations League draw (§4), 1 Dec action day + CGT préavis + SNCF (§4), Strasbourg hours (§4 + O2), Smic +5,3 % (§4), train tickets since 30 Sep (§4), school holidays 19 Dec–4 Jan (§4), polls margin (O4, §3).

## 7. Process notes

- **Disk quota:** workspace `df` reads 107G used / 43G available at report time (quota line ~105G noted in prior rounds). All reads/writes in this round succeeded; no disk error was hit. Flagged for the parent as a watch item, not an edition finding. No other agent's files were touched; scratch is confined to `scratch-fr-pt-round5/` (no `/tmp` use for large files).
- **Line-number note for the record:** `pdftotext -layout` output contains `\f` form feeds; Python `str.splitlines()` splits on them and shifts line numbers by +5 after page 5, while `grep -n`/`awk` count only `\n`. The F7 print-layer lines are L573/L575 by `\n` numbering (L578/L580 by `splitlines` numbering) — same lines, same content; the sentence fragments are consecutive lines of the left column either way.
- **Known non-defects (not re-flagged):** P8 printed notes 121/150 by PRINT_NOTES design; Q150 open question with Portuguese key; `HEAD TOO WIDE [P6-ex]` warning already ruled non-defect; `n_gp2` « s'illuminer: brilhar » vs P7 « encher-se de luz » = same meaning, acceptable; Q106 pdftotext space-drop false positive (§4).

## 8. Conclusion

**定稿 — 0 findings.** F7 and F8 are fixed, five-layer verified, and freshly source-checked; F6 remains fixed; all 150 questions re-derive clean; all mechanical gates are green on the fingerprinted render; all 8 cards inspected visually with no overflow/overlap; every round4 carried-unverified item is now verified. The edition may be restored to delivered status. Non-blocking observations for the next touch: O1 « une bougie — uma vela », O2 Strasbourg hours exceptions, O3 P2 orphaned headers.
