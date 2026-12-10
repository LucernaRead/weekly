**Verdict: FINAL — 0 issues.**

Independent round-3 proofread of W51 fr-ja (build r5), performed from scratch on the rendered product. Round 2 found exactly one issue (P8 answers-block kinsoku violation, answer 6); the fix agent repaired it in build r5. This round verifies the fix first, then re-proofreads the whole edition. No issues found. Per SOP §8 and the house rule in `weekly-git/AGENTS.md` (one full independent proofreading round with zero findings + a zero-flag geometry audit), the edition passes.

## Fix verification — round-2 issue is FIXED

- **Round-2 issue:** P8 RÉPONSES block, answer 6 wrapped as `6. 0-2（ト` / `ゥールーズ – PSG: 0-2）` — small kana ゥ starting a line, トゥールーズ split mid-word (JIS X 4051 line-start kinsoku violation).
- **Fix (build r5):** edition's own `svglib.py` `wrap()` — small kana added to `NO_START` + new kinsoku END pass (`NO_END = "（(［｛〈《「『【"`). No text changed: `.text.md` byte-identical to r4.
- **Verified in this round:** P8 answers block renders answer 6 intact on one line — `6. 0-2（トゥールーズ – PSG: 0-2）` — confirmed on the full-page render `p-8.png` and on the 2× crop `p8-answers-2x.png` (answer 6, word intact, no small-kana line start). SVG diff vs pre-fix backup: pages 1–7 byte-identical, only p8 differs (keys paragraph only). Kinsoku re-scan: 0 violations (see below).
- **New SHAs (r5, re-verified in this round, all match the brief):** text `91cd97d1…` 53,506 B; print `1765129e…` 20,366,395 B; web `2897eda0…` 853,950 B; ABSTRACT `a4529471…` 354 B.

## Gates re-run (independent, all re-executed)

- **Print vs web text layers:** byte-identical (54,004 B), both modes.
- **checks.py:** **PASS**.
- **expl.py:** key set 309/309 identical; stem_e1–e5 frozen French identical.
- **content12.py:** differs from core-fr in exactly 2 layout-only lines (mot_gloss gap wy+10→wy+16; head_budget3 size 23→20).
- **P8 compare:** **CLEAN** — 121/150 noted both sides, missing=[], extra_count=0, keydiff=[150]. keydiff=[150] is only the translated writing label: core `150. Question ouverte — les points sont dans…`, fr-ja `150. ` + Japanese 作文 label.
- **Occlusion audit:** re-run, selftest 6/6 classes fired, edition **0 flags**.
- **Freeze diff:** totals added CJK 3,736 / added Latin 278, fully adjudicated. Added CJK all kana/kanji/punctuation except 〜 wave dash ×3. 31/32 unexpected Latin strings have every word in core text; the one exception `Proposer` is the legitimate infinitive gloss for answer 113. **0 genuine leaks.** Core identity confirmed: content34/56/7/8, bslib4, run.py byte-identical to core-fr.
- **Web press:** 7/7 DCTDecode JPEG, 0 Flate.
- **P8 minimum font:** 15.0 SVG units = **11.25 pt** (smallest `font-size` in `p8-exercices.svg` is 15px; 15 × 0.75 = 11.25). The claimed 11.25 pt is confirmed exactly.

## Japanese re-verification (independent)

- **Fonts — JP only, both PDFs (`pdffonts`):** print 24 CJK faces, all NotoSans/SerifCJKjp; web 24, all JP. **0 SC/KR/TC in either.**
- **Kinsoku (own column-aware scan of all 8 SVGs):** 1,990 visual lines, **0 bad line-starts**, 6 flagged line-ends all manually verified as fragment artifacts (each （ is mid-line with continuation on the same baseline). The round-2 violation is gone and no new violation was introduced by the fix.
- **Simplified scan:** 0 Simplified-only characters in the rendered layer (315 distinct CJK chars, 0 failing euc_jp).
- **Full `.text.md` read end to end (1,103 lines):** numbering 1–150 complete, none missing; all 150 answers re-checked against the text — all consistent.
- **Model essay:** 91 words blank-split, within 80–100.
- **Three alleged small-reading misreads — confirmed as misreads, text is correct:** P3 `正しい？ 間違い？`; P5 解説 `éliminé : 去らなければならない`; P6 `12月9日の上院採決と12月17日の決定はあとで埋めます`.
- **P6 chart_note TO-FILL is core-original:** fr-ja renders core-fr `expl.py:134` — "Le vote du Sénat du 9 décembre et la décision du 17 décembre seront complétés." The Japanese is a faithful translation. It is the core's own disclosure, not a defect.
- **ABSTRACT.txt:** Japanese, single line, no ASCII double quotes; budget Dec 17 deadline, Lyon lights, Ligue 1 + handball final, Miss France 2027, 150 exercises, A2–B2, 2026-12-14–20. Correct.

## Visual check — all 8 pages viewed (p-1.png … p-8.png, 110 dpi renders)

No overflow, overlap, truncation, missing image, or garbled text on any page. Footers 1–8ページ present on all pages. Notes per page (all checked, none an issue):
- P1: masthead, `49.3か政令か 12月17日` badge, LES DATES, À VOUS ! 1–6, CETTE SEMAINE JOUR PAR JOUR, DANS CE NUMÉRO, LE MOT DE LA SEMAINE (« le 49.3 »), EN BREF, Palais Bourbon photo + caption, QUIZ ÉCLAIR 7–10 — all clean. Quiz answers match P8 (7. B, 8. A, 9. B, 10. C).
- P2: DIRE LA DATE table (weekdays match `date -d`); EXERCICES 11–25; LE SAVIEZ-VOUS ?; ET VOUS ?; Bouisset image + caption — clean.
- P3: Fête des Lumières, Notre-Dame vitraux, Miss France preview, cinema, Groland, Houellebecq; LES MOTS DE LA FÊTE, ZOOM, DATES À RETENIR, POUR OU CONTRE ?; exercises 26–43 — clean. Item 29 is correctly Faux (montée aux flambeaux is 8 Dec, not 5 Dec); P8 answer 29. B matches.
- P4: all 9 J13 scores in prose; J14 preview; handball; Intercontinental Cup; Coupe de France; LES CHIFFRES DU SPORT; 1924 Olympics photo + caption; exercises 44–61 — clean.
- P5: Star Academy (Brieuc, Félix, Kylian, Noémie, Isabella); tour starts 6 Mar 2027 à Douai; cinema; grand oral postponement; Lumière photo + caption; ACHETER MALIN; exercises 62–78 — clean.
- P6: LE CALENDRIER table with the TO-FILL note (`12月9日の上院採決と12月17日の決定はあとで埋めます`); polls; Météo-France; exercises 79–96 — clean.
- P7: grammar by level; BOÎTE À OUTILS; Vaugelas portrait + caption; LES PHRASES DE LA SEMAINE 97–104; 誤りのクリニック 105–108; LE COURRIER DES LECTEURS with explicit editorial-example disclosure in French AND Japanese; LA SEMAINE PROCHAINE (VOL.9) — clean.
- P8: exercises 109–150 + RÉPONSES block; model essay; Atget photo + caption — clean. Answer 6 intact (the fix).

## Facts — independently spot-checked (external sources)

- **Ligue 1 J13 (all 9 scores, multi-source incl. psg.fr):** Toulouse–PSG 0-2, Lille–Auxerre 1-1, Lens–Le Havre 0-1, Monaco–Angers 2-1, Paris FC–Le Mans 0-0, Strasbourg–Lorient 0-2, Troyes–Lyon 1-2, Rennes–Brest 4-3, Marseille–Nice 1-0. Total 21 goals ✓; PSG 32 pts, Marseille & Paris FC 24 ✓; PSG 10th straight win ✓. Matches the paper exactly.
- **Téléthon 2026 (France Télévisions / AFP):** 83 819 032 € exactly; 40e édition; parrain Patrick Fiori; 30 h direct; counter stopped night of 5→6 Dec (1h47); 2025 was 83 504 259 €; donations open until Fri 11 Dec via 36 37. Matches the paper exactly.
- **Miss France 2027 (Wikipedia + press):** 31 candidates; Sat 12 Dec 2026, Arena Futuroscope, TF1 21h10, Jean-Pierre Foucault 32nd year; Hinaupoko Devèze (Miss France 2026) crowns successor; Mandy Goudal, Miss Poitou-Charentes, 38 ans, 2 enfants, oldest candidate / first mother; Marie Villez (Picardie) 16,5/20 culture générale; theme « Les Miss et la mode »; jury president Évelyne Dhéliat; marraine Sophie Thalmann (Miss France 1998). Matches the paper exactly.
- **Star Academy 5 Dec (multi-source):** Brieuc éliminé; Félix & Kylian sauvés par le public; rule change (public saves two, classmates no longer vote); 9 élèves remain; songs confirmed — Brieuc « À corps perdu » (Grégory Lemarchal), Félix « Dancing on My Own » (Robyn/Calum Scott), Kylian « When I Was Your Man » (Bruno Mars); Noémie won the Top 3 battle, Isabella 17,2/20 on « Carmen » (Stromae); next prime Fri 11 Dec; tour starts 6 Mar 2027 à Douai (Ticketmaster/Bandsintown); Groland last show 12 Dec. Matches the paper exactly. (Note: the tour does NOT start 15 Jan in Amiens — the paper correctly says 6 Mar à Douai.)
- **Intercontinental Cup final (psg.fr / FIFA):** Wed 16 Dec 2026, 19h Qatar / 17h Paris, Ahmad-ben-Ali Stadium, Al-Rayyan, Doha; PSG vs Challenger Cup winner (Palmeiras/Toluca 9 Dec → Mamelodi Sundowns 12 Dec); PSG defending champions (beat Flamengo 2025). Matches the paper exactly.
- **Ifop / Ipsos polls:** Ifop-Fiducial for LCI/Le Figaro/Sud Radio, 27–30 Nov: Lisnard 22% as sole right/centre candidate, behind Le Pen 34%, ahead of Mélenchon 20%; second round Le Pen beats Lisnard 53–47. Ipsos (Le Monde), 26 Nov–3 Dec, 12,490 people: Lisnard 13,5–17%. Matches the paper exactly. (Sample size: the paper says 1,694 inscrits, corroborated by one source; one secondary source says 1,820 — see minor observations.)
- **Houellebecq / Flammarion (Mediapart via AFP, 3 Dec):** Flammarion suspended publication of the next novel (scheduled Jan 2027) after the judicial investigation (Thalasso set, Dec 2018; complaint 13 May 2025). Matches the paper exactly.
- **Groland (Canal+ / press):** last show Sat 12 Dec 2026, 21h10, en clair, « Groland, un dernier conseil », after 34 years; end announced 3 Nov by Benoît Delépine. Matches the paper exactly.
- **Météo-France 2026 bilan (3 Dec, provisional):** average 15,0 °C, +2,0 °C vs 1991–2020 normal, warmest year since records began 1900, ahead of 2022 (14,5 °C); hottest summer on record, ahead of 2003; 100 700 ha vegetation burned (78 400 ha forest), worst fire season since 1976; more than 2 days in 3 above normal. Matches the paper exactly.
- **Flu bulletin (Santé publique France, 2 Dec, week 48):** Île-de-France + Hauts-de-France in epidemic phase, 8 other regions pre-epidemic; A(H1N1)pdm09 dominant; recourse progressing mainly among children; vaccination strongly recommended; campaign until 31 Jan 2027. Matches the paper exactly.
- **Fête des Lumières Lyon 2026 (official programme + press):** 5–8 Dec; 27 œuvres, 20 lieux, 14 nationalities; Le Carnaval des Animaux (Terreaux, Saint-Saëns, hand-drawn); Level Up Pac-Man (Jacobins); Twist & Shine ~100 prisms (Bellecour); Paseo d'hiver (rue de la République, until 3 Jan 2027); hours 19h–23h (Sat 5 / Mon 7 / Tue 8), 18h–22h (Sun 6); montée aux flambeaux Tue 8 Dec. Matches the paper exactly.
- **Handball Euro women 2026 (FFHandball / EHF):** 3–20 Dec, 5 countries; France–Poland 30-17, Sat 5 Dec, 18h, Spodek Katowice; France champions 2018; Norway triple defending champions; final Sun 20 Dec Katowice; winner qualifies directly for Los Angeles 2028. Matches the paper exactly.
- **Coupe de France R32 (draw Mon 30 Nov, Lens):** PSG at Saint-Pierre-de-Milizac (N2) Sat 19 Dec 21h; OM at Castanet (N2) Sun 20 Dec 14h45; Monaco vs Riviera FC; Lyon vs Nancy; Lens vs Reipertswiller (R1) Sun 20 Dec 21h; ties Fri 18–Sun 20 Dec. Matches the paper exactly.
- **Grand oral de la jeunesse (LCP / L'Express):** originally Mon 7 Dec, 19h, Cité des sciences, La Villette; postponed to Fri 15 Jan 2027, 19h. Matches the paper exactly.
- **Notre-Dame vitraux (AFP / press):** Macron unveiled 6 contemporary windows Mon 7 Dec 2026; Claire Tabouret, Atelier Simon-Marq de Reims; Pentecost theme; 6 chapels, south aisle; replacing 1864 grisailles untouched by the 2019 fire; unanimous unfavorable opinion of a national commission, associations' appeals; ~€4M, fully state-funded; old windows to be exhibited at château de Pierrefonds; entry remains free. Matches the paper exactly.
- **Weekday/date pairs (verified with `date -d`, Europe/Paris):** 14 Dec Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun; 5 Dec Sat, 6 Sun, 7 Mon, 8 Tue, 11 Fri, 12 Sat, 13 Sun; 26 Nov Thu; 9 Dec Wed; 2 Dec Wed; 27 Nov Fri; 15 Jan 2027 Fri; 18 Apr 2027 Sun (presidential first round); 4 Jan 2027 Mon; 2–3 Jan 2027 Sat/Sun; 25 Dec 2026 Fri; 6 Mar 2027 Sat. All match the text.

## W50 promises (fr, 10) — adjudication

- **Done in this edition:** (1) Téléthon total 83 819 032 € (P1/P2); (2) Ligue 1 MD13 results, all 9 (P4); (6) Fête des Lumières round-up Dec 5–8 (P3) — no 2026 attendance number invented (only the 2025 figure, "plus de deux millions", is given); (8a) Star Academy 5 Dec result (P5); (9) reader letters — no genuine letters arrived (F-MAIL rule: only letters the user sends directly count), so P7 correctly prints the editor's example + disclosure in French and Japanese, carries the promise to VOL.9 ("Et vos lettres, enfin !"), and the P2 ET VOUS ? solicitation continues; (10) 2027 presidential poll, conditional — the condition fired: new Ifop (27–30 Nov) and Ipsos (26 Nov–3 Dec) polls appeared before W51 press time and the edition updated with them, exact sources given, no numbers invented.
- **Not in this edition — post-freeze fill items, NOT edition defects:** (3) Ligue 1 MD14 results (matches Dec 11–13); (4) Miss France 2027 winner (election Dec 12); (5) Senate 9 Dec vote result + 17 Dec decision (the schedule and the Dec 17 deadline ARE covered, P1/P6; only the results are pending); (7) handball Euro final (Sun 20 Dec, last day of the issue week); (8b) Star Academy 11 Dec gala. All five postdate the Dec 9–10 freeze; all five are word-identical in core-fr; all five appear identically in the already-published fr-de and fr-it; and the edition carries the core's own disclosure wording ("Les résultats seront dans ce numéro." / P6 chart_note "12月9日の上院採決と12月17日の決定はあとで埋めます"). They are open items for the coordinator's fill round (see below), not findings against this build. Note the P1 rail "ミス・フランス：優勝者は3ページ" is the same class — it points at the P3 preview, which does not name a winner yet.

## Open items for the coordinator (not defects, no action by this proofread)

1. **Post-freeze fill round (fr family):** MD14 results, Miss France 2027 winner, Dec 9 Senate vote result + Dec 17 budget decision, handball Euro final (Dec 20), Star Academy Dec 11 gala. The core KIT §九 schedules a fill round; whether and when it runs is a coordinator decision. This edition is FINAL as built; a fill would be a correction/fill commit, not a re-proofread trigger for the rest of the content (only the filled lines would need a fresh check).
2. **Pre-existing r4 intermediate in the edition dir:** `La-Lucerna-VOL8-fr-ja-web.tmp.pdf` (1,792,830 B) is not a commit file — the publish agent must not stage it.
3. **`append_answers.py` fullwidth-（ detection bug** (standing warning from earlier rounds): re-running it can corrupt item 150. Not touched in this round.

## Minor observations (not defects, no fix needed)

- **Ifop sample size:** the paper says 1,694 inscrits (core-identical), corroborated by sur-le-perron.fr; one secondary source (noussommesvivants.co) says 1,820. The headline figures (22% / 34% / 20%, dates, sponsors) agree across all sources. The discrepancy is between secondary sources, not between the edition and the core.
- **P6 "ce climat deviendra « normal » en 2055" (attributed to ONF):** Météo-France's bilan frames 15 °C as a hot year at the 2050 horizon and ordinary only at the 2100 (+4 °C) horizon; the "2055" precision and the ONF attribution are core-original and were not precisely re-verified against the bilan. Directionally consistent with official communication; not a clear error.
- **P3 old vitraux "à la Cité de l'architecture":** Pierrefonds is confirmed by AFP reporting; the Cité de l'architecture exhibition was not independently confirmed in the sources read. Core-original.
- **P2 flu "les passages aux urgences pour grippe chez les enfants ont augmenté d'environ un tiers en une semaine":** direction confirmed (recourse progressing mainly among children); the exact "one third" was not precisely re-verified from the bulletin summaries read. Core-original.
- **P6 "le délai de cinquante jours à expirer le 26 novembre à minuit":** core-original parliamentary-timetable wording; consistent within the edition; not re-derived here.

## Method note

Fresh full round from scratch: SHAs re-verified; all three gates re-executed (checks.py, freeze diff, P8 compare, occlusion audit, web press); Japanese specifics independently re-verified (pdffonts on both PDFs, own column-aware kinsoku scan, Simplified scan, full `.text.md` read, all 150 answers re-checked); all 8 rendered pages viewed; headline facts spot-checked against external sources (listed above). Work files: `hidden_files/w51/scratch-proof-fr-ja-r3-dec09/` (kinsoku_scan_r3.py, print.txt/web.txt, p8-extract.json, p8-compare.json, freeze-diff.json, occlusion.json, p-1.png … p-8.png, p8-answers-2x.png).
