# Round-2 Independent Proofread — 2026-w51-it-ko (Italian × Korean)

- **Edition:** `2026-w51-it-ko` — Italian target, Korean native (VOL.8, 14–20 December 2026)
- **Date:** 2026-12-07
- **Proofreader:** independent round 2 (did not build this edition). Verified against the rendered product (cards, SVGs, PDFs, `.text.md`), not against the builder's claims. No re-render of the edition; copies rendered to scratch only.
- **Verified SHAs (matched):** print `21a325bec7eb2fe61154e06e6883734d4a4e2ea77b413a3218578d20d8c4462e` (385,151 B); web `d4d8939da53a6993737b981c98ad087eec647077efd083efd17b222d8d5d14eb` (1,318,222 B); text `0f9a46bb1f8bdc1c4ff61e8599cadf270a0708bee62b6a60f347dcc63934025e` (47,973 B); ABSTRACT `2fed491d22fb28953ef8a59aae3b87e16e32c10f4dff77e981ccbd8304beca20` (373 B).

## Issue

### 1. P8 answer keys 105, 106, 107, 109, 110 carry untranslated English grammar terms in the Korean explanation layer

**Page:** p. 8 (VALUTAZIONE E RISPOSTE, RISPOSTE answer-key block, "– 제 5 면 –" column).

**Exact text in the product** (visible on the rendered P8 card `cards/p8-valutazione.png`, in `svg/p8-valutazione.svg`, in `2026-w51-it-ko.text.md`, and in both PDFs' text layers):

- 105. `porti — è bello che + subjunctive: porti`
- 106. `vinca — pensare che + subjunctive: vinca`
- 107. `sia — spero che + subjunctive: sia`
- 109. `cambierebbero — se + subjunctive → conditional`
- 110. `leggeremmo — se + subjunctive → conditional: leggeremmo`

**Evidence:**
- 7 occurrences of the English words in the P8 SVG: `subjunctive` ×5, `conditional` ×2. No other occurrence of either word anywhere else in the edition.
- The it-en sibling (`2026-w51-it-en`, text.md lines 1235–1245) has these exact strings verbatim, so they were copied from the English layer without translation.
- The same concepts are rendered in Korean elsewhere in this very edition, proving the intended Korean forms: key 108 `«pensare che» 뒤에는 접속법을 써요: vinca`, key 112 `«se» + 접속법 뒤에는 조건법을 써요: resterei`, keys 93–96 use Italian `congiuntivo` (`è probabile che + congiuntivo → cambi`), key 111 uses `congiuntivo imperfetto`, and the P7 B1/B2 해설 use `현재 접속법`, `미완료 접속법`, `현재 조건법`.
- The builder's KIT claim "leftover EN literals: none" is therefore incorrect. Scope rule violated: no residual wrong-language strings. The defect is present in all shipped artifacts (cards, print PDF, web PDF — confirmed visually on the deduped-print render `print-p78-8.png` and on the P8 card).

**Fix (suggested, matching the edition's own established terms):**
- 105. `porti — è bello che + 접속법: porti`
- 106. `vinca — pensare che + 접속법: vinca`
- 107. `sia — spero che + 접속법: sia`
- 109. `cambierebbero — se + 접속법 → 조건법`
- 110. `leggeremmo — se + 접속법 → 조건법: leggeremmo`

## Facts — re-checked against fresh sources (2026-12-07), all confirmed

- **Dunesday:** Italy Wed 16 Dec, US Fri 18 Dec; "Dunesday" nickname; Barbenheimer parallel (culturera.com, kisskiss.it).
- **Caro Natale:** €17.8bn, +8.4%; gifts €9.2bn, €216/person +6%; meals €74/person +17%; heating +26%; 1 in 4 budget lower; food prices patate +10.4%, carne bovina +5.7%, pesce +3.3%, agrumi +2.4%; panettone €5.49–13.99/kg (facile.it / consumerismo.it).
- **Tredicesime:** €57.4bn net (Confcommercio, via euroborsa.it / borsaitaliana.it).
- **Sanremo 2027:** Sarà Sanremo Fri 11 Dec 21:30 Rai 1, De Martino + Mariasole Pollio; 6 Giovani finalists (Florinda «Senza 'e te», Petit «Sei tu», Santamarea «Tutto questo mare dentro», Lens «Che scemo», Nausica e l'Inganno «Ancora», Primogenito «Ho già le mie battaglie»); 23 Big; festival 16–20 Feb 2027, Teatro Ariston, 77th edition.
- **Serie A MD14 (4–7 Dec):** all 8 results confirmed — Bologna–Roma 1-0, Monza–Como 2-0, Frosinone–Inter 4-4, Napoli–Lecce 0-1, Genoa–Torino 2-2, Lazio–Atalanta 2-2, Juventus–Udinese 4-0, Milan–Parma 1-0. Scorers Kessié pen 20', Krstović 27', Floriani Mussolini 35', Zaccagni 46'; Inter comeback from 4–1 (Pio Esposito 4–2 and 4–4, Luis Henrique 4–3). Table: Lazio 36, Roma/Inter/Milan 33, Como 29, Frosinone/Juventus 24; Roma's 13-match unbeaten run ended, Lazio only unbeaten. MD15 programme (11–14 Dec, all 10 fixtures) confirmed.
- **Serie A MD16:** Roma–Juventus Sat 19 Dec 20:45; Atalanta–Napoli Sun 20 Dec 20:45; full 10-fixture programme confirmed (tuttofantacalcio.it / tuttomercatoweb.com).
- **X Factor:** Alex Fontana wins, 27, Secondigliano, team Jake La Furia, «Vivian», final Thu 3 Dec Unipol Forum Assago, 7,500+ spectators, Warner contract; Mad-Dog 2nd, Patrizia Napolano 3rd, Giacomo Calò 4th; 20th edition.
- **Ballando:** first semifinal Sat 5 Dec, Anna Safroncik + Leonardo Lini won with 100-point bonus + all three tesoretti, top of overall table (604); final Sat 19 Dec; 21st edition.
- **Manovra:** ~€26bn, 157 articles, CdM 28 Oct, Irpef 33% to €55,000 (art. 9), health fund €146.3bn +€3.4bn, forfettario €100,000, ~700 segnalati; DPB growth +0.8% / deficit 3.4% for 2027 (Camera documents), sent to Brussels 15 Oct; Aula 18 Dec; Meloni at Atreju (Sat 5 Dec) announced ~€2.5bn energy intervention.
- **Manovra calendar:** votes started Thu 3 Dec in Commissione Bilancio (26 opposition amendments rejected; government deposited first package of 20 amendments), resume Wed 9 Dec, rapporteur/government amendment deadline Thu 10 Dec, votes Sat 12–Sun 13 Dec, commission closes 16 Dec, Aula 18 Dec, final approval 30–31 Dec (quotidianocontribuenti.com, pillar.it, sanita33.it, nomoscsp.com).
- **Moretti «Succederà questa notte»:** out Thu 3 Dec, 144,028 presenze / €1,061,425, first for presenze; «La notte delle fragole» 142,325 / €1,062,022; Cinetel ranks by presenze from 1 Dec.
- **Antonelli:** 3rd at Abu Dhabi Sun 6 Dec, world champion.
- **Coppa Italia:** Bologna–Palermo Tue 15 Dec 21:00, Napoli–Fiorentina Wed 16 Dec 21:00; single-leg, straight to penalties.
- **IMU saldo:** Wed 16 Dec 2026, second installment; main home exempt.
- **Mercatino in Duomo:** 78 baite, 1 Dec–6 Jan, daily 9:00–21:00 (Milano Post; hours also confirmed by christmaswanders.com / milancitybreaks.com).
- **Christmas transport tregua:** Law 146/1990; strikes banned 17 Dec (buses, metros, taxis) / 18 Dec (trains, flights, roads) through Thu 7 Jan 2027 inclusive; 24h freight strike Fri 18 Dec; "blocco delle prestazioni straordinarie" 15–19 Dec (pixidia.com, webrobur.com, milanofashionworld.com, citing CGSSE/ENAC/MIT).
- **Weekdays** verified with `date -d` (Europe/Rome): 1 Dec Tue, 3 Dec Thu, 5 Dec Sat, 6 Dec Sun, 7 Dec Mon, 11 Dec Fri, 14 Dec Mon, 15 Dec Tue, 16 Dec Wed, 17 Dec Thu, 18 Dec Fri, 19 Dec Sat, 20 Dec Sun, 25 Dec Fri — all match edition usage. 20 Dec 2026 is the fourth Sunday of Advent.
- **No international politics:** all content is domestic Italian (manovra is target-country domestic politics, allowed); the DPB's "mandato a Bruxelles" mention is procedural only.
- **Captions / carried-from-core facts not re-verified fresh:** Mina Sanremo 1960, Zajicek 1908 Am Hof, Manzoni/Hayez, Vermeer, Jalisse 1997 win / 30 years — carried from core-it FINAL round 3; no fresh source contradicted any of them.

## Korean layer

- Read the full `.text.md` (~1,329 lines, all 150 keys, pp. 1–8). All 150 key answers spot-checked against stems/options/articles; answers match (e.g. Q47 B 36, Q69 B 100 punti bonus, Q80 Vero / Q81–82 Falso, Q104 B vedrò, Q108 B vinca, Q112 B resterei, ERRORI TIPICI 137–140, Q145–149 dialogue).
- Match-set keys consistent (P2 25–28, P4 52–55, P8 141–144: letters a–d map to the shuffled gloss order; keys correct).
- Korean grammar/glosses correct throughout the sampled 296 Korean-bearing lines: numbers (€17.8bn → 178억, €2.5bn → 25억), dates, and explanations are accurate; P6 해설 correctly frames the manovra as procedure/dates/numbers only, no vote outcomes.
- No other residual English: scanned all SVG text for English words (subjunctive, conditional, future, present, past, plural, singular, verb, noun, adjective, adverb, pronoun, preposition, article, exercise, answer, correct, wrong, choose, fill, match, write, read, listen, page, number, example, note, hint, remember, watch, false, true) — only hits were `subjunctive` (5) and `conditional` (2) in the P8 keys above, `match` inside Italian "big match", and `fill` inside TO-FILL markers.
- Model text (P8 H): 87 words, verified by counting.

## Layout / geometry — all 8 cards viewed

- All 8 rendered cards (`cards/p1-prima.png` … `cards/p8-valutazione.png`) viewed: no overlaps, spill, cut glyphs, or occlusion observed.
- **P8 last baseline (re-measured independently):** key 150 at y=2483.66 (SVG `<text y>`, matches builder claim); max non-footer text baseline 2536.40; footer baseline 2624; guide 2560, footer rule 2596. PASS.
- **P8 min answer font:** 9.75 pt in both print and web PDFs (PyMuPDF span sizes on p. 8), matches builder claim.
- **D2 junctions (re-measured with own script `measure_junctions_r2.py`):** 211 junctions (50 U+3000 + 161 regular space), 0 at ≤1 px; min U+3000 gap 4 px, min regular-space gap 2 px. Smallest-gap spots visually checked via 2× crops — gaps visibly clear, no swallowed spaces. (Builder claimed min U+3000 7 px / min space 3 px — different methodology, same pass conclusion.)
- **P7 LETTERE box:** spill sweep confirms box bottom 1559.5; viewed on the P7 card — visually clear of the FRASI rule.
- **Gates re-run** (with `/home/hatch/workspace/weekly-git/tools/venv/bin/python`):
  - `run.py`: TOTAL 150 (by page 10/18/18/18/18/18/12/38; A2 46 / B1 71 / B2 33; model words 87). 0 overflows.
  - `checks.py`: PASS (8 golden FRASI quotes at expected counts [1,2,1,1,1,1,1,1]; FOOTER 8; TO-FILL 8; forbidden 2026-w51/W51/TODO/cover all 0; PAGELINE 1 each).
  - `p8.py extract`: 150/150 noted. `p8.py compare` vs core-it P8: CLEAN, missing=[], keydiff=[].
  - `occlusion_audit.py`: 0 flags (selftest OK).
  - `boxtitle_check.py`: 32 titles, 336 body lines, 0 DEFECT, 0 OBSERVE.
  - `spill_sweep.py`: 29 boxes, 0 SPILL, 135 OBSERVE.
  - `freeze.py diff` core-it vs edition: added CJK 3,148 chars, added Latin 269 strings — matches KIT §5 exactly. Verified independently: **no Han ideographs added**; removed strings total 338 (includes English-layer removals shared with it-en), longest 79 chars, none >100 chars, none article text (longest are key notes / quiz bridges / FRASI glosses).

## Print vs web / font dedup

- Print PDF has 24 distinct fonts with CJK merged to 4 faces (NotoSansCJKsc-Regular/Bold ×1 each, NotoSerifCJKsc-Regular/Bold ×1 each) — dedup confirmed.
- Web PDF has 44 distinct fonts with per-page CJK subsets — **NOT deduped**, as required. Web text layer intact (39,254 chars, same as print).
- Print vs web text: `pdftotext` plain and `-layout` outputs byte-identical, 48,808 B each.
- Deduped print render: rendered print p1, p7, p8 to scratch with `pdftoppm` (110 dpi) and viewed p1, p7, p8 — all Korean glyphs correct, no tofu/blank glyphs; matches cards exactly.

## Reader-facing hygiene

- ABSTRACT.txt is Korean, practice framing, no masthead name, no ASCII double quotes.
- No internal labels/week codes/"cover" in SVG text (checks.py). No language·country kickers.
- The `.text.md` H1 `# La Lucerna · VOL.8 — 14–20 dicembre 2026` contains the masthead name but is the established export format — identical H1 in sibling `2026-w51-it-en` text.md; the frontmatter title is written at insert time, so not counted as a defect.
- Excerpt (Italian, shared across natives) is an insert-time frontmatter property; no excerpt exists at production stage.

## TO-FILL

8 markers in SVGs (P3 ×3, P4 ×4, P6 ×1) covering all 5 items, all boxed and unfilled: Sanremo 23 Big + Giovani winner; Serie A MD14 Mon 7 Dec games; Champions League MD6 8–9 Dec; Serie A MD15 results 11–14 Dec; manovra commission votes 16 Dec. None filled with invented results.

**Verdict: NOT FINAL — 1 issue.**
