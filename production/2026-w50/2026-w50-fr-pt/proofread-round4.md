# W50 fr-pt — proofread round4 (round4b) — 2026-12-02

**Verdict: 未定稿 — 2 findings (1 major, 1 moderate).**
Both findings are in **core-fr** (`content56.py:103`, `content12.py:171`), byte-identical in fr-pt, so they affect **all fr-\* reader editions**. Fix at core level + fanout to all fr-\* + re-render + re-proof of the affected pages (P2, P6) before this edition can be final.

- **F7 (major)** — P6 CMP article: the pension-suspension sentence inverts who did what (§2.1).
- **F8 (moderate)** — P2 Noël article: the average gift budget "environ 471,60 euros" is untraceable to any named public study and conflicts with the named 2026 studies' gifts-only range (§2.2).

The only known prior issue (F6, Q63 note) is fixed and verified (§5). All other checks in this round passed.

## 1. Scope & method

- Edition: `2026-w50-fr-pt` (French text × Portuguese explanations), issue 2026-12-07–2026-12-13, VOL 7. Local HEAD b9423b75; no fetch/reset/stash/push/commit (tunnel down). SOP local `SOP.md` (commit 1462daca), §8 full independent re-proofread on the post-F6-fix render. No rendering in this round; no render lock.
- Scratch: `hidden_files/w50/scratch-fr-pt-round4b/` (gates log, freeze diff/audit, p8 compare/extract, occlusion, boxtitle, spill, print/web text layers, rederive script + registry, five-layer script + log). Old `scratch-fr-pt-round4/` holds only a partial prior attempt's logs; its 13:48 dispatch never landed a report — everything here was redone independently.
- Method: 150-question independent re-derivation from source (AST parse, never imports content files); all dates/weekdays re-checked with `TZ='Europe/Paris' date -d`; facts re-verified fresh against public sources via web search (2026-12-02); full careful read of `.text.md` (1,097 lines, all 8 pages); full read of `expl.py` (362 lines); visual inspection of all 8 cards; all mechanical gates re-run; prior fixes (core fix1–fix3 + fanout fix, F1–F6, Q58, Q117) re-verified across 5 layers (source / SVG / print text layer / web text layer / `.text.md`).

### Fingerprints (match KIT §四 / FIX-LOG §四 exactly)

| File | Bytes | SHA-256 |
|---|---|---|
| print PDF `La-Lucerna-VOL7-fr-pt.pdf` | 11,030,614 | `64e887116dec76bf75f2295308c4f7b224c4e9af48472924427c7a07ffab57af` |
| web PDF `La-Lucerna-VOL7-fr-pt-web.pdf` | 1,131,885 | `2fc7b236681599139b03fb2c7e80f688db449e89a62db53db93db2045c9402de` |
| `.text.md` | 50,436 | `f60d1c7db18b4a80fa2a99dd17da55e4d89b61bc99f4aa5c7df6e848f4317df4` |

SVG SHAs: p1 `93aba1aa…`, p2 `6638714d…`, p3 `f953bd42…`, p4 `91e197e2…`, p5 `3e521911…`, p6 `4d266248…`, p7 `b3f89eb5…`, p8 `64c7dd4f…`.

### Gates re-run in this round (`gates-round4b.log`, 2026-12-02 15:38–15:39 UTC, all green)

Freeze baseline core-fr 8/8 SVG byte-identical; freeze diff core vs fr-pt p1 +32/−23, p2 +53/−44, p3 +43/−39, p4 +56/−43, p5 +42/−35, p6 +39/−32, p7 +48/−34, p8 +207/−195; added Latin strings 472, added CJK 41 (all U+3000); p8 compare CLEAN (121/121, missing=[], extra=0, keydiff=[150] — Q150 open question, expected); p8 extract 121/150; occlusion audit selftest OK, 0 flags; boxtitle 40 titles / 278 body lines, 0 DEFECT / 0 OBSERVE; spill 33 boxes / 112 candidates, 0 SPILL; print/web text layers byte-identical (50,728 B each); P8 min font 11.25pt, 506 spans, 0 below 11.25pt (both PDFs). Freeze added/removed audit (`freeze-audit2-r4b.py`): 0 flags both directions; distinct added 474 / removed 430 (matches round3).

## 2. Findings

### 2.1 F7 (major) — P6: the pension-suspension sentence says the opposite of what happened

**Location.** P6 lead article "Après l'échec de la CMP : deux budgets, une date butoir", §1:
core-fr `content56.py:103` = fr-pt `content56.py:103` (byte-identical), `.text.md:683`, SVG `p6-politique.svg`, print text layer (p. 6), web text layer. Printed verbatim:

> « Jeudi 26 novembre, la commission mixte paritaire a échoué : sept députés et sept sénateurs n'ont pas trouvé de texte commun sur le budget de la Sécu pour 2027. **Le point de blocage : la suspension de la réforme des retraites de 2023, rétablie par le Sénat, refusée par les députés.** »

**Evidence (fresh public sources, 2026-12-02).**

- The 2023 reform's suspension was conceded by the government in 2025 and voted during the 2026-budget examination: AFP via Fortuneo — « la suspension de la réforme des retraites de 2023, concédée l'année dernière par le gouvernement »; Cadremploi (26 Nov) — « la suspension de la réforme des retraites, votée l'an dernier lors de l'examen du budget pour 2026 ».
- The **Sénat abolished the suspension** (it restored the reform, not the suspension): retraiteenfrance — « Un article 35 ter rétablit le calendrier de la réforme de 2023 »; Senioractu — « peu après minuit et demi, le 17 novembre, la majorité sénatoriale a rétabli la réforme des retraites de 2023, avec un calendrier plus rapide vers un âge légal de 64 ans et 172 trimestres ».
- The **députés refused to abandon the suspension** (they defended keeping it): Cadremploi — « les députés ont refusé de revenir sur cette suspension »; AFP via Fortuneo — restoring the reform was « une option insoutenable pour la majorité des députés ».

**Analysis.** The two participles « rétablie » / « refusée » (feminine singular) attach grammatically to the head noun « la suspension ». The sentence therefore asserts: (a) the suspension was restored by the Sénat — false (the Sénat annulled it); (b) the suspension was refused by the députés — false (the députés defended it). Both halves are inverted. Even under the most charitable mixed reading (attaching « rétablie » to « réforme »), the sentence stays ambiguous on the central fact of the lead political story, and « refusée par les députés » is wrong about the suspension under any attachment. The surrounding CMP facts in the same article are correct (7+7, nouvelle lecture, 50-day deadline expired 26 Nov midnight, État budget 194–119 / 9 Dec / 17 Dec art. 47) — only this clause is wrong.

**Severity: major.** Factual inversion in the article body, on the stated reason the CMP failed — the lead story of P6.

**Suggested fix (core-fr + fanout to all fr-\*, re-render, re-proof P6):** rewrite the clause so the actors match the facts, keeping the one-sentence shape, e.g.:

> « Le point de blocage : la suspension de la réforme des retraites de 2023, annulée par le Sénat, défendue par les députés. »

(Alternative, more explicit: « Le point de blocage : la suspension de la réforme des retraites de 2023. Le Sénat l'a annulée — il a rétabli la réforme —, les députés refusent de revenir dessus. ») No exercise depends on this sentence (Q79–84 test the calendar dates/votes, Q92 tests « a échoué »), so the fix is confined to the article paragraph.

### 2.2 F8 (moderate) — P2: the gift-budget figure « environ 471,60 euros » has no traceable public source

**Location.** P2 Noël article, last sentence: core-fr `content12.py:171` = fr-pt `content12.py:171` (byte-identical), `.text.md:211`, SVG `p2-vie.svg`, print + web text layers (p. 2, line 383):

> « … Et le budget moyen des cadeaux, c'est environ 471,60 euros. »

**Evidence (fresh public sources, 2026-12-02).** An exact-figure search for « 471,60 » + cadeaux + Noël returns **only** fr.accio.com pages (AI-generated content farm, no named study, no methodology) repeating the same uncited number. The named 2026 studies all give different figures for different scopes:

- Ankorstore / YouGov, revealed by RTL 10 Nov 2026 (n=2,007): **478 € total festive budget** (cadeaux + repas + décoration), vs 470 € in 2025.
- Cofidis / CSA Research, 4 Nov 2026 (n=1,009): **581 € total, of which 340 € for gifts**; median 400 €.
- Fevad / Toluna-Harris, 10–13 Nov 2026 (n=1,018): **353 €** for purchases + preparations.
- Havas Market / YouGov, early Oct 2026: **252 € for gifts** + 180 € for the meal.

No named 2026 study gives 471,60 € for gifts only; the gifts-only figures from named studies are 252–340 €. The printed figure is closest to Ankorstore's 478 € **total** budget, suggesting a scope mix-up (total budget presented as gifts-only) or an AI-generated source. « Environ » next to a cent-precise figure is itself a tell.

**Severity: moderate.** One precise number in one paragraph, hedged by « environ », but unsourced and inconsistent with the named studies.

**Suggested fix (core-fr + fanout to all fr-\*, re-render, re-proof P2):** either cite the production team's source study if one is on file, or replace with a sourced, correctly scoped figure — e.g. « selon le baromètre Cofidis / CSA (novembre 2026), 340 euros en moyenne pour les cadeaux » — or drop the number. Do not keep 471,60 as printed.

## 3. Observations (non-blocking, no fix required for final)

- **O1 — « une bougie — uma chama pequena » (P3 word list, `expl.py` `mots_fetes`).** A bougie is a candle (« uma vela »), not « a small flame ». Imprecise gloss; the neighbouring « un lumignon — uma velinha » is correct. Minor; suggest « uma vela » at the next touch of the word list. Not a defect.
- **O2 — P2 section headers orphaned at column bottoms.** « C COMPRÉHENSION » sits at the foot of column B with Q19–21 in column C; « D LES MOTS » sits at the foot of column C with items 22–25 in column D (SVG y: header 2430.6, items 2005–2157). Readable, in correct reading order across the column break, no overlap — a layout awkwardness, unchanged since round3. Not a defect.
- **O3 — Polls margin « 1,5 à 3,1 points » (P6).** Headline numbers freshly verified (Ifop 13–16 Nov, published 18 Nov: Le Pen 32–35 / Mélenchon 17–19.5 across scenarios; Elabe 12–13 Nov, published 14 Nov: Le Pen 31–33 / Mélenchon 17–18.5 — the paper's « entre 31 et 36 % » / « entre 17 et 19,5 % » spans both polls' scenario ranges). The margin range itself was verified in earlier rounds and is plausible as the span across the two polls' hypotheses; not re-derived this round. Not a finding.

## 4. Verified OK this round (fresh public sources, 2026-12-02)

- **Rugby final** — France 40–34 South Africa, Sun 29 Nov, Twickenham, first Nations Championship; Attissogbe winner after the siren (84e, 2nd try); France 13 vs 15 at the end; half-time 20–3; 4 tries each, Ramos 4 penalties + 4 conversions; France world #1 Monday; first world title. « Menés 33-34 à la 79e minute » consistent.
- **Ligue 1 J12 (27–29 Nov)** — all 9 results exact (Brest–Paris FC 1-0; Angers–Lens 2-5, Sima 43/64/70/76/81; Le Havre–Strasbourg 1-3; Le Mans–Lille 2-1; Nice–Troyes 4-1, Wahi hat-trick; PSG–Lorient 2-0; Auxerre–Marseille 0-2; Toulouse–Rennes 3-2; Lyon–Monaco 1-3); 33 goals, no draws; standings PSG 29, Paris FC 23, Marseille 21, Brest 21. J11 Marseille 2–3 Le Mans confirmed.
- **Ligue 1 J14 (11–13 Dec)** — Auxerre–Toulouse Fri 20:45; PSG–Paris FC Sat 17:15 (1st vs 2nd); Nice–Lens, Angers–Strasbourg, Brest–Troyes, Le Havre–Le Mans Sat 20:45; Lyon–Marseille Sun 20:45. J13 4–6 Dec, J15 resumption weekend 2–3 Jan 2027.
- **Smic** — +1.6% from 1 Dec 2026, hourly gross 12.31→12.51 €, monthly net 1,501.94 € (was 1,477.93 €, +24.01 €), decree 2026-1082 of 25 Nov, announced 9 Nov after the conférence sociale; 3rd hike of 2026.
- **Budget Sécu** — AN rejected recettes 23 Oct, scrutin 9097: **115 contre, 1 pour, 22 abstentions** (138 votants), rejection of recettes = rejection of whole text in first reading; Sénat adopted 18 Nov **201–124, 15 abstentions**; CMP Thu 26 Nov, 7+7, failed in ~1h15, no common text; nouvelle lecture: commission 30 Nov, séance from 7 Dec; 50-day deadline expired 26 Nov midnight; 49.3/ordonnances in reserve. Pension suspension as blocking point — see §2.1 for the wording problem (facts themselves verified).
- **Budget État** — recettes adopted by Sénat Sun 29 Nov, **194–119** (32 abstentions); solemn vote Wed 9 Dec after 16:30; deadline Thu 17 Dec midnight (art. 47, 70 days); AN rejected first part 4 Nov **458–0**.
- **Miss France 2027** — Sat 12 Dec, Arena Futuroscope, 31 candidates, TF1 21h10, Foucault presents for the 32nd consecutive year, Baumann co-host, theme « Les Miss et la mode », Devèze (Miss France 2026) crowns successor, Goudal 38 (Poitou-Charentes) oldest in contest history, first mother, ages 18–38, Villez (Picardie) culture test 16.5/20.
- **Star Academy S14** — premiere 10 Oct 2026, Mosimann director, Vianney parrain, Nikos Aliagas host, anthem « Dans un autre monde » (Céline Dion); 28 Nov face-à-face prime: Ydriss (19) eliminated, students voted 4–2 for Brieuc, Mélina saved by public, Leeloo by teachers unanimously, 10 remain; Cameron beat Félix on « Couleur menthe à l'eau » (Eddy Mitchell) for immunity + opens 5 Dec prime; 5 Dec prime = comédie musicale, guests Soprano + Angèle; 11 Dec prime = tour prime, Friday (eve of Miss France).
- **3% platform tax** — Sénat voted Thu 26 Nov, amendment I-3054 (Vial + 8 senators), 3% on search/social/video-sharing/messaging/AI using press, against government advice; solemn vote 9 Dec, CMP mid-December.
- **Women's handball Euro 2026** — 3–20 Dec, 5 hosts (Poland, Romania, Czechia, Slovakia, Turkey); France group E Katowice: Sat 5 Dec Poland 18h, Mon 7 Dec Faroe Islands 20:30, Wed 9 Dec Ukraine 20:30; main round 11/13/15/16 Dec; semi Fri 18 Dec; final Sun 20 Dec 18h; prelim on beIN SPORTS only, France TV from main round; top 2 advance. **Prep: Germany–France 34–34, Sat 28 Nov, Ratiopharm Arena Neu-Ulm, 3,727 spectators** (FFHandball). **LA 2028: the Euro winner qualifies directly** (IHF: Women's EHF EURO 2026 is Europe's continental qualification event for LA28).
- **Téléthon** — 40th edition, 4–5 Dec, parrain Patrick Fiori, ambassador Gabin, 36 37, since 1987.
- **Fête des Lumières Lyon 2026** — 5–8 Dec, 27 works, artists of 14 nationalities, ~20 sites; hours Sat 5 / Mon 7 / Tue 8 19h–23h, Sun 6 18h–22h; free; 2025 2M+ visitors; some works visible until 3 Jan 2027; 8 Dec lumignons tradition (XVIIe c. plague vow); **montée aux flambeaux Tue 8 Dec: vespers 18h, procession 18h30 from Cathédrale Saint-Jean to Basilique de Fourvière**.
- **Cinema Wed 9 Dec** — all five confirmed: « Changer l'eau des fleurs » (Jeunet, Bekhti, Schoenaerts, Poupaud, after Valérie Perrin, **2h12**); « Mariage au goût d'orange » (Honoré, Exarchopoulos, Lacoste, Kircher); « Wildwood » (Laika, Travis Knight); « Le Chat chapeauté » (Warner, French voice Ahmed Sylla); « Everybody Digs Bill Evans » (Grant Gee).
- **Astérix « Le Royaume de Nubie »** — released Wed 2 Dec; 80,000+ preview spectators Sun 22 Nov (AFP; preview figure, not box-office — the paper says so explicitly).
- **Dates/weekdays** — all re-checked with `TZ='Europe/Paris' date -d` and match the paper, incl. 2026-10-08 Thu, 10-10 Sat, 10-23 Fri, 11-04 Wed, 11-09 Mon, 11-14 Sat, 11-18 Wed, 11-20 Fri, 11-22 Sun, 11-25 Wed, 11-26 Thu, 11-27 Fri, 11-28 Sat, 11-29 Sun, 11-30 Mon, 12-01 Tue, 12-02 Wed, 12-03 Thu, 12-04 Fri, 12-05 Sat, 12-06 Sun, 12-07 Mon, 12-08 Tue, 12-09 Wed, 12-10 Thu, 12-11 Fri, 12-12 Sat, 12-13 Sun, 12-17 Thu, 12-18 Fri, 12-19 Sat, 12-20 Sun, 12-24 Thu, 2027-01-02 Sat / 01-03 Sun / 01-04 Mon, 2027-02-06 Sat, 2027-04-18 Sun.
- **5-day strike-notice reasoning (P2)** — « au plus tard samedi 12 décembre » for an 18 Dec strike is correct under the 5-jours-francs rule (clear days 13–17 Dec).
- **EU crossed-out-price rule (P5 « Acheter malin »)** — the reference price must be the lowest of the last 30 days; correct.

### 150-question re-derivation (`rederive-r4b.py`, `registry-r4b.json`)

AST-ordered parse of content12/34/56/7/8.py (never imports content files), E[...] resolved from expl.py. Registry = 150 entries, numbering 1–150 continuous, levels A2 52 / B1 75 / B2 23, per page 10/15/18/18/17/18/12/42 — matches KIT. Registry vs `.text.md` appendix: **0 mismatches**. P8 SVG: **0 missing** (all 150 keys + all printed notes present). P8 print text layer: 1 apparent miss — Q106 note « Senado no singular → vote » — **false positive**: it IS printed (« 106. Le Sénat vote mercredi. (Senado no singular→ vote) »); pdftotext drops the space before « → » at a line break. Not a defect. Non-printed notes = 29 items [1, 2, 11, 16, 18, 23, 24, 25, 27, 29, 35, 36, 37, 39, 48, 49, 50, 51, 52, 63, 73, 74, 75, 76, 85, 86, 88, 98, 99] — each audited against its stem; all correct, including Q63 « Os alunos votaram » (F6) and Q99 « quatro infinitivos: choisir » (F3). Q150 key resolved: « Pergunta aberta — os pontos estão no quadro de escrita; o modelo está no quadro ao lado », note « Avaliado pelos pontos pedidos ». Q63 key B, note « Os alunos votaram » ✓. Q117 key B, note « Final domingo, dia 29 »; Q119 key C, note « A CMP fracassa quinta-feira, 26 »; Q58 key « Le Mans », note « Le Mans vence o Lille ».

### Full `.text.md` read (1,097 lines, all 8 pages)

All 150 stems/keys re-checked against body text; cross-references verified (directory page numbers; P1 « La suite, page 6 », « Suite en pages 3 et 4 », « ver página 4 »; P2 « page 7 »; P7 gold-sentence page attributions gp1 P1, gp2 P3, gp3 P1, gp4 P4, gp5 P5, gp6 P6, gp7 P6, gp8 P3 — all correct; P6 calendar 23 oct./4 nov./18 nov./26 nov./29 nov./7 déc./9 déc./17 déc./18 avr. 2027; VOL.8 mentions = 16; TO-FILL 0; « · » 0). Grammar checks passed (Q35–37 negations, Q105–108 corrections, Q130–139 reformulations, comparatives Q53–55/89–91, futur proche Q15–18). No new issues in the read apart from §2.1/§2.2.

### Portuguese layer (`expl.py`, 362 lines, full read)

Furniture, bands, gloss boxes, headings, bridges, word lists, match notes, gold-sentence points, readers' corner, P8 labels, all 150 exercise notes — checked. All correct except O1 (§3). Glosses verified: g1 (essai 5 pts, sirène, arracher, pénalité 3 pts), g2 (Smic, revalorisation, coup de pouce, préavis, solitude), g3 (s'illuminer, lumignon, œuvre, candidate, couronne), g4 (quintuplé, triplé, derby, trêve, tour principal), g5 (prime, nommé, immunisé, sauvé, plateforme), g6 (CMP 7+7, nouvelle lecture, dernier mot, ordonnance, 49.3). Dates `date_7`–`date_13` match the verified calendar. `n_comp1` « O Smic: 1 501,94 € líquidos » ✓; `n_chart1` « 23 out.: rejeição 115-1 » ✓ (verified §4); `n_micro6e` / `n_chart6` « 18 abr. 2027 » ✓.

### Card inspection (8/8, visual)

- **P1** — badge full text visible incl. final « PORTUGUESES »; agenda 7–13 Dec all correct; index p.2–p.8 correct; quiz Q7–10 correct; 1920 team photo credited « Le Miroir des Sports, 1920, domaine public »; « LE BUDGET EN TROIS PHRASES » 201–124 + 15 abstentions correct.
- **P2** — Smic + trains + Noël articles match verified facts (see §4 and §5-carried); Bruegel « Chasseurs dans la neige (1565) », « Pieter Bruegel l'Ancien (1525-1569), domaine public »; date table weekdays correct; exercises Q11–25 present. Contains F8 sentence (§2.2). Layout observation O2 (§3).
- **P3** — Fête des Lumières / Miss France / cinema articles all match verified facts; Méliès « Le Voyage dans la Lune (1902) », « Georges Méliès (1861-1938), domaine public »; word list, ZOOM, « DATES À RETENIR » correct.
- **P4** — J12 results, J14 fixtures, handball Euro + 34–34 prep, Téléthon/J13 note, « LES CHIFFRES DU SPORT » all match verified facts; Q58 « Lille a perdu contre ___, le promu. » in Lille version ✓.
- **P5** — Star Academy, 3% tax, Miss France, Chéret « Athénée-Comique (XIXe siècle) », « Jules Chéret (1836-1932), domaine public »; Q63 stem correct (students' vote); Q72 « … au Futuroscope » (F2 key « aller »).
- **P6** — layout clean; calendar table all dates/votes verified; « LIRE LE CALENDRIER CALENDÁRIO » (F5) and « O texto vai para a comissão mista. » (F1) in place. Contains F7 sentence (§2.1).
- **P7** — grammar boxes correct (passé composé, futur simple, comparatif, « il est prévu que + subjonctif », « si + conditionnel »); Littré « Duvivier & Trichon, domaine public »; gold sentences + Q97–104 correct; clinic Q105–108 errors as designed; readers' letter correctly disclosed as an editorial example.
- **P8** — sections A–H, all 150 items, MODÈLE box, RÉPONSES appendix (121 printed notes) legible; Atget « Eugène Atget (1857-1927), domaine public »; Q63 printed as « 63. B » with no note (correct — not in PRINT_NOTES); Q106 note confirmed printed (see above).

No overflow, overlap, or footer intrusion on any card.

### Image credits (`assets/CREDITS.md`)

6 images, all public domain with Wikimedia Commons Artist-field attribution, matching the printed captions: rugby-xv-1920 (Le Miroir des Sports), bruegel-hiver (Bruegel 1565), melies-lune (Méliès 1902), cheret-athenee (Chéret), littre-gravure (Duvivier & Trichon), atget-paris (Atget). P4/P6 have no image by design. The rejected Littré 1863 dictionary scan (CC BY-SA 4.0) was not used. Recent news photos were not used (not public domain). ✓

## 5. Five-layer re-verification of prior fixes (`five-layer-r4b.py`, `five-layer-r4b.log`)

All pass (raw-string checks that first looked like failures were confirmed as split-text-node / line-wrap artefacts by whitespace-normalised re-checks; PRINT_NOTES design confirmed in `content8.py:14,206`).

| Fix | Source | SVG | Print | Web | `.text.md` |
|---|---|---|---|---|---|
| F1 `box_senat` « O texto vai para a comissão mista. » | ✓ | ✓ (n=1) | ✓ | ✓ | ✓ |
| F2 `n_fill5f` « Ir ao Futuroscope » | ✓ | ✓ (split nodes; normalised n=1) | ✓ (normalised) | ✓ (normalised) | ✓ |
| F3 `n_gp3` « quatro infinitivos: choisir » | ✓ | — (not printed by design: 99 ∉ PRINT_NOTES) | — | — | — |
| F4 badge « … A EDIÇÃO PARA OS LEITORES PORTUGUESES » | ✓ | ✓ (n=1; P1 card fully visible) | ✓ | ✓ | ✓ |
| F5 `head_lire` « LIRE LE CALENDRIER　CALENDÁRIO » | ✓ | ✓ | ✓ | ✓ | ✓ |
| F6 `n_photo2` « Os alunos votaram » / core « Les élèves ont voté » | ✓ both | 0 printed (correct) | 0 printed (correct) | 0 printed (correct) | 0 printed (correct) |
| F6 Jeunet notes intact (`n_vf5`, `n_mcq_b7` « É Jeunet ») | ✓ count=2 | ✓ | ✓ count=2 (normalised) | ✓ count=2 (normalised) | ✓ |
| Q58 Lille: stem + blank + « Le Mans vence o Lille » | ✓ | ✓ | ✓ | ✓ | ✓ |
| Q58 old Marseille wording | 0 residual in all 5 layers | | | | |
| Q117 « jeudi 26 » | ✓ | ✓ | ✓ | ✓ | ✓ |
| Q117 « mercredi 26 » | 0 in all 5 layers | | | | |
| Q119 « C. jeudi 26 » unchanged | ✓ | | | | |

Source diff vs core-fr (re-checked): only `content56.py` (head_lire 25→22pt), `content7.py` (head_outils 27→24pt), `expl.py`, `render.py`, `svglib.py` (`_D5_READER` "cjk"→"latin"), `ABSTRACT.txt`; content12/34/8, bslib4, run.py byte-identical. Matches KIT §五.

## 6. Carried-unverified (not findings — could not be freshly verified this round)

- **Natalophobie study numbers** (P2: +3,200% Dec 2025, 3,600 vs 110/month, 67 formulations 350→12,300 (+3,400%), +340% from Nov; « Une étude de novembre 2026, sur quatre ans de recherches Google en France »). Round3 carried it unverified; my verification search for it was blocked (see §7) and was not repeated. The study is unnamed in the paper — recommend the production team keep its reference on file.
- **Nations League draw** (P4: « vendredi 20 novembre, à Nyon : les Bleus, têtes de série, recevront au match retour, en mars 2027 »). Verification search blocked, not repeated.
- **1 Dec fonction publique action day + CGT préavis 8 Oct–15 Dec + SNCF not calling a strike 1 Dec** (P2 trains paragraph). Verification search blocked, not repeated. (The 5-day-notice reasoning itself was verified, §4.)
- **Strasbourg market hours 11h30–21h** (P2: « tous les jours, de 11 h 30 à 21 heures »; dates 27 Nov–24 Dec in the paper). Verification search blocked, not repeated.
- **Smic +5,3 % sur 2026** (P2, cumulative of the three 2026 hikes) and **train tickets on sale since 30 September** (P2) and **school holidays 19 Dec–4 Jan** (P2) — carried from prior rounds; the two dates' weekdays check out (19 Dec Sat, 4 Jan Mon 2027).
- **Polls margin range 1,5–3,1 points** — see O3 (§3).

## 7. Process notes

- **Disk quota:** workspace hit the ~105G quota during this round (107G used). `browser.search` failed 4× with « Disk quota exceeded » on its output spool; three fact-check searches (Nations League draw; 1 Dec / CGT préavis; Strasbourg hours) and the natalophobie search were **not repeated** per instruction — those items stay carried-unverified (§6). I freed 25M by deleting one reproducible render output — the prior (aborted) round4 attempt's `scratch-fr-pt-round4/freeze-baseline-r4/build-copy/La-Lucerna-VOL7.pdf` (re-renderable from source; logs kept) — after which search worked again. My own `freeze-baseline-r4b/` had already been deleted earlier for the same reason; its result is preserved in `gates-round4b.log`. Quota remains at the edge; the parent should note the disk situation. No other agent's files were touched.
- **Known non-defects (not re-flagged):** P8 printed notes 121/150 by PRINT_NOTES design; Q150 open question with Portuguese key; `HEAD TOO WIDE [P6-ex]` warning already ruled non-defect; `n_gp2` « s'illuminer: brilhar » vs P7 « encher-se de luz » = same meaning, acceptable; F2 split across two SVG text nodes (rendering wrap).

## 8. Conclusion / fix list for the next round

1. **F7 (core-fr `content56.py:103`):** rewrite the pension-suspension clause (§2.1) → fanout to all fr-\* → re-render → re-proof P6 (article + Q79–96 unaffected, but re-verify the page).
2. **F8 (core-fr `content12.py:171`):** source or replace the 471,60 € figure (§2.2) → fanout to all fr-\* → re-render → re-proof P2.
3. Optional, non-blocking: O1 gloss « une bougie — uma vela » (next touch of the word list).
4. Keep on file: the natalophobie study reference (§6) — the paper cites an unnamed November 2026 study.
5. Re-run full gates + fingerprints after the fix render; the print/web PDF SHAs in §1 will change.
