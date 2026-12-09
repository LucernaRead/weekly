# Proofread round 5 (independent) — W51 pt-fr fan-out, 2026-12-08/09

Independent proofread (SOP §8, full round) of edition `2026-w51-pt-fr`
(target pt, reader fr, VOL.8, 2026-12-14–2026-12-20). The round-4 fix
(P4 day-strip dates, FIX4) was re-verified from scratch; nothing below is
taken from the builder's or the fix agent's logs on trust. New in this
round: **all seven P4 strip rows were checked against the web
independently** (fresh searches, new sources), plus the P1 headline film
dates, the Portugal women's World Cup elimination, and the Fuvest
second-phase facts.

## 0. SHA verification (all four match the dispatch)

| file | bytes | sha256 | dispatch | result |
|---|---|---|---|---|
| `2026-w51-pt-fr.text.md` | 51,650 | `7610a5a248598c621f474e3e8381a59d0e837ebaaeb1c985621fe296c43ae2d7` | same | MATCH |
| `Lucerna-VOL8.pdf` (print) | 9,429,135 | `53c46df0c14319b41081846f1c0a45f4e95aac4befa1c4993ee2f25381ad0328` | same | MATCH |
| `Lucerna-VOL8.web.pdf` | 936,688 | `1dcfdc529d2ceb8738eee231ceef7ea32ad7d86b197e637bde07506a9ea83e6c` | same | MATCH |
| `ABSTRACT.txt` | 488 | `26d03af1d97935e5d0dbeb64208c80ea5f2c93085d4957f521ea05b11266e5d4` | same | MATCH |

## 1. P4 day strip — independently verified, all 7 rows correct

Strip "O FIM DA TEMPORADA, DIA A DIA", verified in text.md (:449–471),
P4 SVG (rows by y-coordinate), and both PDFs. Chronological, 7 rows,
one match per row. Weekdays confirmed with `date -d`.

| row | strip | web verification (my own searches, new sources) |
|---|---|---|
| 1 | Sáb 21.11 — Palmeiras 1 × 1 Flamengo | Sat 21 Nov 2026, round 36, Nubank Parque; title decided (OneFootball, Global Sports Archive, BeSoccer). ✓ |
| 2 | Qua 02.12 — Flamengo 0 × 0 Chapecoense | Wed 2 Dec 2026, round 38, Maracanã, trophy lifted (Sportradar, OneFootball, FIFA match centre, Stadiro). ✓ |
| 3 | Qua 02.12 — Grêmio 1 × 0 Mirassol | **Wed 2 Dec 2026**, round 38, Arena do Grêmio, Gustavo Martins 67'/68' (Sportradar "Matchday 38 on Wednesday, 2 December 2026 … Winner: Gremio 1-0"; OneFootball; Flashscore 02.12.2026 19:30; pitchlabstats). ✓ FIXED |
| 4 | Sáb 05.12 — Braga vence; Porto 2 × 2 Santa Clara | Sat 5 Dec 2026, matchday 13: Braga 3–2 Arouca, Santa Clara 2–2 Porto (cornerflick, Predicted Edge, Global Sports Archive, whoscored). ✓ |
| 5 | Sáb 05.12 — Benfica 4 × 0 Nacional | **Sat 5 Dec 2026**, 15:30 Lisbon, Estádio da Madeira, matchday 13, Pavlidis 3'/53'/84', Prestianni 21' (Sky Sports live commentary 05.12.2026; LiveScore 2026-12-05T15:30:00Z; Stadiro; OneFootball, published 2026-12-05; pitchlabstats). ✓ FIXED |
| 6 | Dom 06.12 — Palmeiras 2 × 1 Grêmio (Copa final) | Sun 6 Dec 2026, Mané Garrincha, first single-match final, ~67,000 fans; Flaco López (pen. 26') + Arias (40'), Wallace 79' (Sportradar; Brazil Minute; Curva Global). ✓ |
| 7 | Dom 24.01 — Supercopa 2027, Flamengo × Palmeiras | Sun 24 Jan 2027 per the CBF 2027 calendar (OneFootball); fixture confirmed after the Copa final (sportscalendar.io). ✓ |

- P4 SVG strip rows by y: 1165 Sáb 21.11 / 1209 Qua 02.12 / 1253 Qua 02.12 /
  1297 Sáb 05.12 / 1341 Sáb 05.12 / 1385 Dom 06.12 / 1429 Dom 24.01.
  The only remaining `Dom 06.12` in either PDF is the Copa-final row
  (print.txt:1017). `Sáb 05.12` ×2 and `Qua 02.12` ×2 in each PDF.
- The strip note ("…os jogos de novembro e de 2 de dezembro já tinham
  acontecido…") is still true. The article text's "fim de semana de 5 e 6
  de dezembro" window is consistent with the corrected rows.
- **Round-4 issues 1 and 2 are FIXED.** No new strip issue.

## 2. Round-3 fix re-verified (Q98) — FIXED, no regression

- `2026-w51-pt-fr.text.md:1229` reads
  `98. [B2] Complétez la phrase — internações (internações = l'hospitalisation)`;
  print PDF P8: `98. internações — internações = l'hospitalisation`
  (print.txt:2611); web PDF identical. ✓
- Stem `As ___ por covid-19 estão crescendo em dez estados.` requires the
  plural (plural verb `estão`); the P6 article uses `as internações …
  estão crescendo` (:661). Word-bank citation forms stay singular
  (`internação`, :669/:773) by design. ✓
- `p8.py compare`: CLEAN, keydiff=[98] only — the documented deliberate
  deviation, accepted. Noted set 150/150 both sides. ✓

## 3. Q150 — no regression; word count checked

- `2026-w51-pt-fr.text.md:1333` reads
  `150. ✓ Texte modèle ci-dessous (100 mots)`; print PDF P8
  (print.txt:2634) byte-identical; web PDF identical. ✓
- Model text counted from the file: 101 whitespace tokens; **100 tokens
  containing a letter/digit** (the score separator `×` counts as a word
  token, the standalone em-dash `—` does not); 99 under a strict `\w+`
  count. The "(100 mots)" label holds under the standard token
  convention and the text is core-inherited verbatim — not a defect,
  recorded here only so the count is on file.

## 4. Gates re-run (independent, this round)

Scratch (all logs/scripts/cards):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-pt-fr-r5-dec08/`

- **`freeze.py baseline`** (core-pt rebuild): **8/8 byte-identical**,
  rc=0; core integrity re-verified unchanged by the run.
- **`freeze.py diff`** (core-pt/svg vs edition svg): **rc=0.** Added CJK =
  1 × U+3000 only (P1, French masthead-strip furniture separator);
  per-page added/removed: p1 +29/−27, p2 +30/−30, p3 +38/−38,
  p4 **+32/−32** (was +30/−30 in R4: +2/−2 = the two corrected date
  strings), p5 +35/−34, p6 +22/−23, p7 +40/−40, p8 +187/−200.
  Added Latin strings 412, all French explanation layer.
- **`p8.py extract`** (edition P8 SVG, total 150): **noted set = 150 of 150**;
  core P8 SVG also 150 of 150.
- **`p8.py compare`**: **CLEAN** — missing=[] extra_count=0 uncertain=[]
  **keydiff=[98]** (deliberate Q98 deviation, accepted).
- **`occlusion_audit.py`** (real run; selftest first: OK, all 6 planted
  classes fired, clean controls silent): **0 flags** on the edition SVGs.
- **`boxtitle_check.py`**: **0 DEFECT, 0 OBSERVE, 0 marginal**
  (20 titles, 228 body lines).
- **`spill_sweep.py`**: **0 SPILL, 69 OBSERVE** (same below-threshold
  class as the core's; none is a spill).
- **Print vs web `pdftotext`**: plain diff **0** (48,937 bytes each),
  `-layout` diff **0**. Text layer present. Both PDFs **8 pages**.
- **Answers cross-check** (my own script, `answers_compare_r5.py`):
  text.md Answers 1–149 vs print-PDF P8 answers — **149 vs 149, 0 key
  mismatches**, no missing/extra numbers. Q150 present at both levels
  (see §3). Q98 matches at both levels.
- **Key-in-article** (my own token-aware script, `keycheck_r5.py`):
  149 answers parsed (+Q150 model-text item skipped, 3 Vrai/Faux
  boolean skipped); **8 misses, all conjugated verb forms whose
  infinitives are in the body** (Q16 compara, Q18 recebemos,
  Q40 anunciaram, Q76/Q77 sairá, Q78 sairão, Q79/Q140 começará) —
  each verified absent from the core body too
  (`keycheck_core_identity.py`): **0 edition-only misses**.
- **P8 true last content baseline** (my own measure, `p8_baseline_r5.py`,
  PDF span origins, footer spans excluded): **1912.9 pt = 2550.6 SVG px**,
  last line `118. A — 4e bougie (violette) le dim. 20.` — **29.4 px clear**
  of the 2580 px footer band (identical to R4's independent measure).
  Footer spans are exactly the expected furniture at 1968 pt.
  P8 min font **10.125 pt**, whole-doc min **10.125 pt** — above the
  SOP §1.1 floor of 9.75 pt.
- **D2 (CJK↔Latin boundaries)**: the only added CJK is the standalone
  P1 furniture U+3000 (edition P1 13 vs core P1 12; all other pages
  equal); PDF text shows proper gaps at every boundary (the U+3000 is
  normalized to a space in extraction; the P1 card shows
  "VOL. 8  HUITIÈME ÉDITION" with a clear gap). **PASS.**
- **Dates/weekdays** (`date -d`): P1 strip 14 Mon–20 Sun Dec; P3 Advent
  Sundays 29 Nov / 6 / 13 / 20 Dec; P5 Fuvest 6 Sun / 7 Mon, Unesp
  13 Sun / 14 Mon, Enem 15 Tue / 16 Wed, results 26 Jan 2027 Tue /
  27 Jan Wed / 18 Jan Mon; Multishow 9 Dec Wed; P4 strip per §1;
  P8 Rafael strip 6 Sun / 7 Mon / 16 Wed / 18 Fri / 20 Sun. **All match.**
- **Facts spot-checked (web, this round):**
  - Vingadores Brazil premiere Wed 16 Dec 2026 (Disney Brazil's updated
    announcement, Nov 23 trailer; some older pages still show Dec 17 as
    official with Dec 16 previews — the edition follows the newer date).
    Duna: Parte Três Thu 17 Dec 2026, previews 15–16 Dec (Warner Brazil). ✓
  - Portugal women eliminated from the 2027 World Cup after losing to
    Iceland 3–1 (2nd leg, Sat 5 Dec) / 2–1 (1st leg), 5–2 aggregate
    (Juventus, Sportradar, OneFootball, RTP via Portugal Daily News). ✓
  - Fuvest 2nd phase Sun 6 – Mon 7 Dec 2026, 31,682 candidates ("cerca
    de 31,7 mil"), 10 Portuguese questions + essay day 1, 12 subject
    questions day 2, gates 12h–13h, 4 hours, 6.5% day-1 absenteeism,
    first call 26 Jan 2027, 8,147 vagas; essay themes "O ser humano é
    mortal, mas suas criações, nem sempre" + 1st-person narrative on
    G.H. (Clarice Lispector, undescribed in the novel) (Particle News,
    Global Happenings, Ground News/UOL). ✓
  - Supercopa "já se enfrentaram duas vezes … uma vitória para cada
    lado": 2021 Flamengo (pens) and 2023 Palmeiras — one win each. ✓
  - Slayer 40 years of Reign in Blood (1986→2026); Sócrates died
    4 Dec 2011, 15 years. ✓
  - Internal-consistency figures re-read and still consistent (82/75 pts,
    50.4%+49.6%=100%, 8,193 deaths, 65,706/5,850, 8,147 vagas, R$ 691,
    363k queue, Multishow counts, Sandy & Junior 6+6 dates, 20 years
    after 2007, 8 years after 2019).
- **TO-FILL**: exactly **×1** (P3 Prêmio Multishow 2026 winners, ceremony
  9 Dec, after press time), carried verbatim from the core; no winners
  invented.
- **ABSTRACT.txt**: French, single line, no ASCII double quotes, names
  real topics + 150 exercices + A2–B2. **OK.**
- **Full text read**: all 1,333 lines of text.md read in full this round;
  all 150 answers re-checked against their stems. No content, spelling,
  agreement, numbering, level-badge, or cross-reference defect found.
  P7 FRASES quotes all verbatim from this edition's articles with
  correct page attributions.
- **Visual — all 8 cards viewed** (rendered from the print PDF at 110 dpi,
  `scratch-proof-pt-fr-r5-dec08/cards/p-1.png` … `p-8.png`): P1 masthead /
  headline / Washoe photo + French caption / quiz; P2 article / boxes /
  E VOCÊ? / gloss note / money strip; P3 Roberto Carlos photo + French
  caption / Advent box / TO-FILL placeholder; P4 sports article / numbers
  box / **corrected day strip (Sáb 21.11 / Qua 02.12 / Qua 02.12 /
  Sáb 05.12 / Sáb 05.12 / Dom 06.12 / Dom 24.01, 7 rows, chronological)**
  / exercises; P5 Fuvest article / library photo + French caption / plan
  box; P6 chart (50.4/49.6 bars, correct proportions) / timeline /
  gloss note; P7 three level columns / error clinic / readers' corner +
  disclosure / Thomas Nast photo + French caption / VOL.9 preview;
  P8 assessment A–H / RÉPONSES 1–150 with Q98 `internações` / Q150 ✓ /
  Copacabana photo + French caption.
  **No overflow, overlap, truncation, orphan, wrong image, or footer
  intrusion on any page.**
- **Not re-run:** `run.py` (would rewrite the shipped SVGs; the rendered
  artifacts were verified directly instead). No git operations, no publish,
  no edits to the edition or the core — only this report was written into
  the edition directory.

## 5. Non-defects noted (carried from the core, by design)

- P4 closing note `Nota: esta edição fechou em 7 de dezembro…` stays in
  Portuguese (press-time note; pt-de did the same).
- P8 page separators translated (`— Page {pg} —`); E VOCÊ? prompts fully
  translated including the question; match instruction shortened to
  `Associez les mots` — deliberate W51 deviations, per KIT.
- Q56–59 comparatives compare goals to points (number-only practice, as in the core).
- P7 A2 column repeats the `em`-with-date point (deliberate recapitulation, noted in core round 3).
- Q16 note glosses `você` as `(tu)` — standard French pedagogical rendering of Brazilian `você`; the answer form `compara` is correct. Not a defect.
- P5 exercise A has two stems starting `A reaplicação do Enem é...` (Q68 dates, Q69 eligibility) — distinct options, core design. Not a defect.
- Word-bank citation forms stay singular (`internação`, text.md:669/:773) while the Q98 key is plural — by design, per dispatch; NOT a defect.
- `p8.py compare` keydiff=[98] — deliberate in-map correction, accepted; NOT a defect.
- Q150 "(100 mots)": count is 100 under the token convention that treats the score separator `×` as a word token (99 strict `\w+`, 101 raw whitespace); core-inherited, not a regression. NOT a defect.
- Vingadores premiere date: Disney Brazil moved the official date from Dec 17 to Dec 16 during the press cycle; the edition follows the newer date. NOT a defect.

## 6. Note for the coordinator (not an edition issue)

The two strip dates fixed here in-map are still wrong in **core-pt**
(`content34.py:156,158` — `Dom 06.12` for both rows), so every other pt
fan-out inherits them. This edition is correct as shipped; whether to fix
the core + re-export all pt editions, or fix each edition in-map as was
done here (and for Q98), is a parent/coordinator decision — pending
(per FIX4-LOG).

## Verdict

**Verdict: FINAL — 0 issues.**

(Round-4 issues 1–2 fixed and independently re-verified against the web;
Q98 and Q150 verified unregressed; all gates re-run clean; full text read;
8 cards viewed.)
