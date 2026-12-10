**Verdict: FINAL — 0 issues.**

# W51 fr-zh-tw — independent proofread, round 2 (fresh full round)

Proofreader: independent of the builder. Fresh full round from scratch, not a delta check.
Date: 2026-12-10 (UTC). Edition: 2026-w51-fr-zh-tw, VOL.8, week of 14–20 December 2026.
Builder self-review: FINAL-candidate, 0 issues (proofread-round1.md line 82).

## 1. SHA re-verification (all four match the brief)

| File | Size | SHA-256 (prefix) | Match |
|---|---|---|---|
| `2026-w51-fr-zh-tw.text.md` | 50,942 B | `f920c3be…` | yes |
| `La-Lucerna-VOL8-fr-zh-tw.pdf` (print) | 16,234,721 B | `e4792438…` | yes |
| `La-Lucerna-VOL8-fr-zh-tw-web.pdf` (slim web) | 852,845 B | `5dcf4180…` | yes |
| `ABSTRACT.txt` | 266 B | `e35ff8f9…` | yes |

Note: the edition dir still contains the leftover `La-Lucerna-VOL8-fr-zh-tw-web.tmp.pdf`.
Per the brief I did NOT delete or move it; all proofreading used the real
`La-Lucerna-VOL8-fr-zh-tw-web.pdf`. The publish brief must move it to publish
scratch (it blocks `find_web_pdf`, which requires exactly one `*web*.pdf`).

## 2. Gates re-run (all green)

- **freeze**: exit 0. CJK +2,529 / Latin +262 added vs core. Every removed string
  inspected: all short French furniture / instructions / gloss labels; zero
  strings >60 chars removed on any page; no article text removed.
- **p8**: CLEAN 121/121, keydiff=[150] (item 150 is the open writing task, no key).
- **occlusion audit**: selftest OK (all 6 classes fired); real audit run
  (without `--selftest`, which alone runs only the selftest): **0 flags**.
- **checks.py**: PASS (PHRASE 2/3/4/4/2/4/4/2, BADGE 1, FOOTER 8, FORBIDDEN all 0,
  PAGELINE 8/8).
- **three-way** (print/web/text): PASS. Print/web extracted text byte-identical
  (51,149 B each with `-layout`). Slim web render diff vs fat render 0.000206
  (≤0.0005). P8 min font 10.50 pt.
- **Core comparison**: line-by-line diff of edition `.text.md` vs core-fr
  `.text.md` (1,104 lines each, 196 differ). Every differing line is a translated
  furniture/gloss line, except L3, the standard English header line
  ("Week of 14–20 December 2026 … Explanations in Traditional Chinese"),
  which is identical across all fr reader editions (fr-en / fr-zh-cn / fr-ja /
  fr-ko / fr-ru) — not a defect.

## 3. Fonts — independently re-verified (Traditional Chinese reader edition)

- **pdffonts, print PDF**: 24 CJK faces, all `NotoSerifCJKtc` / `NotoSansCJKtc`;
  0 JP, 0 KR, 0 SC faces.
- **pdffonts, web PDF**: 24 CJK faces, all `LucernaNotoSerifCJKTC` /
  `LucernaNotoSansCJKTC`; 0 JP, 0 KR, 0 SC faces.
- **Glyph spot-check (pdftotext + OpenCC s2twp over the full explanation layer)**:
  502 distinct Han characters in the edition text; **0 Simplified-form code
  points**. Probe pairs: 國/學/發/遊/燈/對/會 all present in Traditional form;
  国/学/发/游/灯/对/会 absent (説/说 neither occurs; 說 is used, also Traditional).
  The 7 characters flagged by the raw OpenCC pass were false positives: proper
  nouns 卡托維茲 / 布雷斯特 / 里昂 (里昂 uses 里 correctly) and correct
  Traditional usages 支持 / 比較級 / 最高級 / 中級.
- **Kinsoku sweep** (fresh script, edition's own `text_w` widths, 1,873 visual
  lines): **3 violations, 0 CJK-layer**. All three are `:` line-starts in frozen
  French article text (P2/P4/P6) and are present identically in core-fr's own
  sweep (5 violations incl. the same 3 lines) — renderer behaviour, not edition
  defects. (A rough-width sweep must NOT be used: it reports merge artifacts.)

## 4. Full-text read and answer-key check

- Read the full `.text.md` (1,103 lines).
- **All 150 answers verified against their stems**, including Q53 "moins vite",
  Q63 A (public vote), Q89 "plus long", Q119 C (jeudi 26), Q129 A, Q149
  "Bon prime!" (frozen core dialogue).
- **Model essay (MODÈLE, P8)**: 91 French words, inside the required 80–100
  (counted programmatically; the 範文 label excluded).
- **All 29 weekday/date pairs verified** with `date -d` (Europe/Paris).

## 5. Fact verification (externally checked against live sources)

- **Miss France 2027** (12 Dec, Arena Futuroscope, TF1 21h10, Foucault 32nd year,
  31 candidates, Dhéliat jury president, Thalmann marraine, Goudal 38 ans,
  Marie Villez 16,5/20 culture générale — best score, announced 21 Nov).
- **Star Academy S14** (Brieuc eliminated Sat 5 Dec, Félix/Kylian saved by public
  under the new rule, 9 remain, next prime Fri 11 Dec, Noémie Top 3 battle,
  Isabella 17,2/20, tour from 6 Mar 2027 Douai, 17 students at start).
- **Handball** France–Pologne 30-17 Sat 5 Dec Katowice, Euro 3–20 Dec.
- **Fête des Lumières** (5–8 Dec, 27 œuvres, 20 sites, 14 nationalities, hours,
  Paseo d'hiver until 3 Jan 2027).
- **Téléthon** 83 819 032 €, 40e édition, Fiori parrain, 30 h, night of 5–6 Dec
  1h47, 2025: 83 504 259 €, 36 37 until Fri 11 Dec.
- **Ligue 1 MD13** all 9 results + table (PSG 32, OM/PFC 24, Lyon/Monaco 23,
  21 goals). **MD14 fixtures** Dec 11–13 verified (Auxerre–Toulouse Fri 20h45,
  PSG–Paris FC Sat 17h15, Nice–Lens Sat 20h45, Lyon–Marseille Sun 20h45).
- **PSG Doha**: FIFA Intercontinental Cup final Wed 16 Dec 2026, 17h Paris,
  Ahmad bin Ali Stadium, Al-Rayyan; opponent = Challenger Cup winner
  (Palmeiras / Toluca / Mamelodi Sundowns), decided 12 Dec; PSG defending
  champions (beat Flamengo 2025).
- **Coupe de France 32es** (18–20 Dec): Milizac–PSG Sat 19 Dec 21h (Saint-Pierre
  de Milizac, N2, Bretagne, at Stade Francis-Le Blé, Brest); OM at Castanet
  (N2) Sun 20 Dec 14h45; Monaco vs Riviera FC Sun 17h30; Lyon vs Nancy Sun
  14h45; Lens vs Reippertwiller (R1) Sun 21h. (Note: at card resolution I first
  misread "Riviera" as "Riveira"; the SVG and web PDF both read "Riviera FC" —
  correct. No defect.)
- **Cinema**: « Le Chat chapeauté » and « Wildwood » released Wed 9 Dec 2026
  (Pathé / AlloCiné); « Avengers: Doomsday » and « Dune : troisième partie »
  both release Wed 16 Dec 2026 in France ("Dunesday"); « Le Père Noël est une
  ordure » restored version also 16 Dec; « Astérix : Le Royaume de Nubie »
  released 2 Dec.
- **Groland**: last show Sat 12 Dec 2026, 21h10, en clair on Canal+, "Groland,
  un dernier conseil", after 34 years.
- **Houellebecq / Flammarion**: publication of next novel (due Jan 2027)
  suspended, announced 3 Dec 2026 by Sophie de Closets, after the May 2025
  complaint (Thalasso, 2018).
- **Notre-Dame vitraux**: 6 vitraux unveiled 7 Dec 2026 by Macron + Mgr Ulrich;
  Claire Tabouret / Atelier Simon-Marq (Reims); Pentecost theme; six south-aisle
  chapels; replace 1864 grisailles undamaged by the 2019 fire; CNPA unanimous
  unfavourable opinion (11 Jul 2024); association appeals; 4 M€ Élysée figure,
  state-funded; old windows to be shown 4 at Château de Pierrefonds, 2 at the
  Cité de l'architecture et du patrimoine; cathedral entry still free.
- **Prime de Noël**: 152,45–442,11 €, from Tue 15 Dec 2026, ~2,3 M households,
  amounts unchanged vs 2025, decree pending.
- **Cofidis**: 62 % fear the economy will affect their celebrations; average
  planned spend 581 € (10th Cofidis/CSA barometer, 4 Nov 2026).
- **Grippe**: Santé publique France bulletin 2 Dec 2026 (week 48): Île-de-France
  + Hauts-de-France in epidemic phase, 8 other regions pre-epidemic;
  A(H1N1)pdm09 dominant; child ER visits +~1/3 in a week (Île-de-France
  under-15s +33,1 %); vaccination campaign until 31 Jan 2027.
- **Budget / CMP**: CMP on the PLFSS 2027 failed Thu 26 Nov 2026 (7 deputies +
  7 senators, no common text; pension-reform suspension the sticking point;
  50-day deadline expired 26 Nov at midnight; new reading at the Assembly).
  Calendar: Sénat adopted PLF recettes Sun 29 Nov 194–119; Council of Ministers
  authorised 49.3 on Wed 2 Dec; Sénat vote on the whole budget Wed 9 Dec;
  deadline Thu 17 Dec midnight (art. 47).
- **Polling**: Minute News 7 Dec average (Le Pen 32,5 %, Mélenchon 17,9 %,
  Lisnard 13,1 %, +5,8/month, 7 polls); Ipsos 26 Nov–3 Dec, 12 490 people
  (Lisnard 13,5–17 %); Ifop 27–30 Nov, 1 694 people (Lisnard sole right/centre
  candidate 22 %, ahead of Mélenchon 20 %, second round Le Pen 53–Lisnard 47).
  "Le Pen entre 31 et 36 %" matches the programmepresidentielle.fr average
  spread (31,3–35,9 %).
- **Météo-France**: 2026 hottest year on record, ~15 °C annual average,
  ~100 700 ha burned (ONF), announced Thu 3 Dec.
- **Présidentielle 2027**: first round Sun 18 Apr 2027, second round Sun 2 May
  2027 (announced 1 Jul 2026). Note (post-build development, not an edition
  error): on 9 Dec the government announced new consultations on these dates
  (alternative 11/25 Apr); the edition's dates are the officially announced
  ones and its calendar is explicitly labelled as provisional.
- **Grand Oral de la Jeunesse**: originally Mon 7 Dec at the Cité des sciences,
  La Villette; postponed to Fri 15 Jan 2027, 19h. "Plan Borloo pour la jeunesse"
  listed for week 51 in the Fondation Jean-Jaurès end-of-year calendar;
  Borloo confirms he has a youth plan.

## 6. Visual check — all 8 cards viewed at full resolution + 2× crops

Cards viewed: p1-une, p2-vie, p3-culture, p4-sport, p5-jeunesse, p6-politique,
p7-langue, p8-exercices (1950×2700 each). Layout clean on all pages: no
overflows, no struck-through or clipped text, no orphaned punctuation observed.
2× crops verified:
- **P1 mot_gloss fix spot** (LE MOT DE LA SEMAINE, « le 49.3 »): gloss line
  「像預算一樣，趕在聖誕節前。」 sits cleanly below the y=1844 rule with clear
  space — no strikethrough. Gap fix (10→16) works.
- **P3 n_lyon5 source sentence**: "gratuit, pour tout le monde : en 2025, plus
  de deux millions de visiteurs sont venus." — clean, correct.
- **P8 Q42 annotation**: "42. 2 (2025 年：遊客數量超過 200 萬)" — legible at 2×,
  correct text with 超過.
- **P8 RÉPONSES block**: heading + first rows legible at 2×; answers 1–17, 54–72
  all match the key (incl. 8. A Téléthon 8 380 萬歐元, 61. Milizac, 63. A,
  68. Brieuc, 70. 9, 71. Dune).

## 7. Fixes re-checked (builder r1→r2 + three pre-ported fixes)

- **n_lyon5 gloss**: the wrong r1 value "2025 年：遊客數量 200 萬" is gone.
  Source `expl.py:236` reads `"n_lyon5": "2025 年：遊客數量超過 200 萬"`;
  the P8 Q42 annotation renders exactly that; the P3 article sentence reads
  "plus de deux millions de visiteurs". Consistent with the article ("plus de
  deux millions"). ✓
- **P8 key 134 `)` orphan (n_d5 trim)**: in the final SVG the annotation closes
  on the same visual line — "134. Il est prévu que le Sénat vote le budget.
  (prévu que 從句用虛擬式 )" — no orphaned `)`. ✓
- **P1 mot_gloss gap (10→16)**: verified visually above. ✓
- **P3 head size (25→22 pt)**: "Lyon s'illumine, Notre-Dame se colore" fits
  cleanly on two lines, no overflow. ✓

## 8. Unresolved items

None. 0 issues found in this fresh full round.
