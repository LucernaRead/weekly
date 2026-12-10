**Verdict: FINAL — 0 issues.**

Independent proofread, round 3 (correction proofread), W51 Italian × Japanese edition
`2026-w51-it-ja`, build 7 (already published). Proofreader worked from scratch per
SOP §8 and did not treat the FIX2/FIX3 agents' reports as evidence; every result
below was produced by this round's own runs, reads, and visual checks.
Date: 2026-12-10. Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-it-ja-r3-dec09/`

## 1. Starting state verified (before any gate run)

| File | Size | SHA-256 | vs brief |
|---|---|---|---|
| `2026-w51-it-ja.text.md` | 53,088 B | `57b739d4f96f81a234248dcb24df200644ff10fb8cebfd4d8164d2e3cb12f43c` | match, unchanged |
| `La-Lucerna-VOL8-it-ja.pdf` (print) | 576,328 B | `d7cd3ed5905bef039fd4cb2bbee1507ff4aa70e239fa7fc7cb2f56d6ec36fafc` | match |
| `La-Lucerna-VOL8-it-ja.web.pdf` (web) | 747,221 B | `c90d93f64c74e6400aa68a6ce07eca5208a15d58fbb4803938f0fa3a2a997282` | match |
| `ABSTRACT.txt` | 361 B | `ac00789117662719a0d45a00410fd9ceec618a8d63e5dcbb1086048fcd05abbb` | match, unchanged |

SVG hashes recorded before the gate runs and re-checked after: byte-identical
(no write-through from any tool run).

## 2. FIX2 verification — SC → JP font index

* `pdffonts`: print PDF **4 CJKjp subsets, 0 CJKsc**; web PDF **21 CJKJP, 0 CJKSC**.
* JP glyph spot-check (`jp_spotcheck_itja.py`, own run): all three test glyphs favour
  the JP face — 語 card-vs-JP 0.20890 vs card-vs-SC 0.24947 (1.19×), 本 0.09944 vs
  0.10679 (1.07×), 週 0.22798 vs 0.24192 (1.06×).
* `verify-it-ja.py` font audit: `_IDX` all 0 (JP face); families Noto Serif/Sans CJK JP;
  no old-style hexes.
* Visual: no tofu, no SC-style glyphs seen on any of the 8 cards. **FIX2 confirmed landed.**

## 3. FIX3 verification — kinsoku pull-down in `wrap()` + P1 gloss 18.5 pt

* Kinsoku scan (`kinsoku_itja.py`, own run over my own line dump): **1,361 visual
  lines total (p1 154, p2 156, p3 162, p4 158, p5 134, p6 174, p7 131, p8 292);
  0 violations, 0 strict-notes.**
* Simplified-residue scan (`scan_simplified_itja.py`, OpenCC s2t-changing AND
  not-encodable-in-euc_jp): rendered SVGs + `.text.md` + ABSTRACT.txt **0 chars,
  0 occurrences**. Build sources: 1 hit only — `帯` U+5E26 in `svglib.py:96`, a
  pre-existing code comment, never rendered, not a defect.

### 3a. The 4 kinsoku spots — each confirmed fixed visually and from my own line dump

1. **P1 y=1841.17** — `日。イタリアは12月16日、アメリカは12月18日。` 。 now closes 日
   mid-line; the y=1864 row-B rule is clear.
2. **P7 y=690.02** — `「se」の後では条件法は決して使わない。` starts with 「se」;
   previous line y=660.3 ends `解説 — se + 接続法半過去 → 現在条件法。`
3. **P7 y=1574.82** — `る。` 。 closes 載る (previous line ends `…VOL.9に載`).
   Zoomed crop confirms the orphan 。 is gone; the 2-character final line `る。`
   is normal Japanese wrapping.
4. **P7 y=1217.36** — `入っていない。6ページを見なさい。` starts with 入, っ joined.

Crops in scratch: `crop-p1-gloss.png`, `crop-p7-se.png`, `crop-p7-ru.png`,
`crop-p7-iri.png`; contact board `kinsoku-spots-r3.png`.

### 3b. P1 Dunesday gloss paragraph at 18.5 pt (FIX3 `content12.py:112`)

* L1 y=1816.2 `「il Dunesday」：2本の映画が同日公開される`, L2 y=1841.17
  `日。イタリアは12月16日、アメリカは12月18日。` — cleanly **2 lines**; ink ends
  ~1843, well clear of the y=1864 row-B rule.
* Zoomed crop (`crop-p1-gloss.png`) shows the rule clearly below the text with
  clean clearance. The 18.5 pt size harmonizes with the surrounding glosses;
  nothing looks out of place. **Layout change verified good.**

## 4. Gates re-run by this round (all green)

* `verify-it-ja.py` rc=0. TOTAL **150** (A2 46 / B1 71 / B2 33; per page
  10/18/18/18/18/18/12/38; model essay 87 words). Numbering continuous 1–150.
  SOP 1.1 style audit True. P7 verbatim quotes 8/8 present. No stale/forbidden
  strings (Le Lucerna / The Lucerna / VOL.5–7 / TODO / 译注 / 意大利语周报 /
  版练习 / 范文 / Risposte in pagina 8). TO-FILL only on p3/p4/p6 (the 8
  carried-verbatim nodes). CJK on all 8 pages. P1 headline 45/56 chars. Footer +
  page line on all 8 pages. P8 min font 9.75 pt (at floor). Weekday checks all
  correct (16 Dec Wed=2, 18 Dec Fri=4, 11 Dec Fri=4, 19 Dec Sat=5, 13 Dec Sun=6,
  25 Dec Fri=4). Registry freeze vs core diff []. Registry types all 150 translated
  to Japanese; notes translated 146/150. Classifica check: Lazio 36 − Roma 33 = 3.
* `freeze.py baseline` (core-it rebuild): **8/8 SVGs byte-identical**, rc=0 —
  shipped core SVGs unchanged.
* `freeze.py diff`: rc=0; TOTAL added CJK **3,639**, added Latin **256** (per-page
  CJK 208/265/234/181/208/191/482/1870) — the Japanese explanation layer by design.
* `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean controls
  silent); real audit **0 flags**; core 0 flags; NEW vs core 0.
* `boxtitle_check.py`: 24 titles, 258 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**.
* `spill_sweep.py`: 29 boxes, **0 SPILL, 111 OBSERVE** (one fewer than FIX2's 112 —
  the P1 gloss reflow removed one candidate).
* `style_check.py`: rc=0; badges 141 total (A2 43 / B1 68 / B2 30), 0 mismatches,
  Latin-only; paper #fbfaf6 present.
* `pdf_edge_scan.py`: 8 pages, **0 TOUCH, 0 NEAR**.
* `d2_check.py`: **D2 PASS**, 73 junctions, min ink gap 0.604 pt; 4 junctions < 1.0 pt
  (all p8 '='→CJK, same bbox artifact as FIX2); 9 unmatched SVG junctions (8× footer
  masthead "刊→V" at y=2624, 1× p7 "LA PROSSIMA SETTIMANA 来週の予告 (VOL.9)" at
  y=2448 — not defects).
* `p8_baseline_itja.py`: P8 last baseline **1851.63 pt** (SVG 2468.84 units);
  clearances 95.37 pt to footer rule / 116.37 pt to footer text / 41.91 pt deepest
  ink to footer rule.
* `p8.py extract`: noted set 150/150. `p8.py compare` (core vs edition P8): **CLEAN**,
  missing=[] extra_count=0, keydiff=[150] (Q150, deliberate translated type/note).
* `three_way_itja.py`: rc=0. (a) registry keys vs core 150/150, diff=[]; (b) printed
  keys from P8 SVG 150/150, registry vs printed 150/150, missing=[]; Q150 key
  "(tema aperto, testo modello sotto)" matches; (c) key-in-article 150 checked,
  missing=[].
* `dump_reg_itja.py`: registry 150 entries; diff vs FIX2 registry
  (`registry-fix2.json`) **0 differing entries**; all 150 answer keys identical.
* `export_text_fanout_itja.py` (patched copy only — writes to scratch, never the
  edition dir): re-exported `.text.md` (53,088 B, 150 exercises) is **byte-identical**
  to the shipped file (diff 0 lines).
* `pdftotext -layout`: print vs web text layers **byte-identical** (106,497 B each).
  Web PDF images 7/7 DCTDecode (`pdfimages -list`).

## 5. Fresh full proofread from scratch (SOP §8)

### 5a. All 150 answers re-verified one by one

Read all 1,379 lines of the edition `.text.md`. Every answer checked against its
question, the article text, and the charts: **all 150 correct**. Spot checks:
arithmetic 36−33=3, 33+33=66; Lazio 36 = 11W+3D; comparatives più/meno/più
bella/meglio; passato prossimo è uscito/ha cambiato/hanno vinto/è stato/ha
pareggiato/ha perso/ha vinto/sono arrivati/abbiamo guardato; futuro
vedremo/ci saranno/canterà/durerà/andremo/vedrò; congiuntivo
porti/vinca/sia/cambi/voti/trovi/decida; periodo ipotetico
cambierebbero/leggeremmo/avessi/resterei; model essay counted 87 words by
whitespace split (matches the "87 語" label; "–" in "Dune – Parte Tre" counts as
a word in that split).

Italian spelling/accents/agreement checked throughout; Japanese glosses checked
against the text they explain (words cited really appear in the article; no facts
outside the core introduced).

### 5b. Italian core layer vs core-it

Per-page word-multiset diff (`core_worddiff.py`) and run-level diff
(`core_rundiff.py`), own scripts. Every core run absent from the edition is
explanation-layer text translated to Japanese by design, or furniture: `Nota — …`
boxes (P1 Dunesday, P2 tredicesima/IMU, P3 direttore artistico, P4 capolista, P5
vincitore, P6 emendamento/voti), exercise instructions (`Leggi la pagina N e scegli
la risposta giusta`, `Completa con…`, `Abbina le parole`, `Metti le parole
nell'ordine giusto`, `Guarda il grafico…`), P7 grammar Nota explanations +
error-clinic corrections + FRASI explanations + LETTERE intro, P8 answer notes (all
147 P8 runs — notes translated, keys intact), and furniture (`SETTIMANALE ITALIANO
VOL.8`, `TESTI IN ITALIANO`, `SPIEGAZIONI IN ITALIANO`, `Pagina N di 8`).
**No core article text is missing.**

FRASI DELLA SETTIMANA: the 8 Italian quotes are verbatim in both; the one-line
explanations under each quote are Italian in core, Japanese in the edition — all 8
translations verified accurate (e.g. "La capolista non ha mai perso: 11 vittorie e
3 pareggi." → "首位チームは一度も負けていない：11勝3分け。"). P7 header adds
"（本号の記事からそのまま引用）" — accurate.

### 5c. Japanese reader layer

Glosses, instructions, notes, and P8 answers read in full. Accurate, natural
Japanese; no mistranslation found. One nuance noted, **not flagged as an issue**:
Japanese glosses use singular "一番良い手紙/一番良い文" where Italian says plural
"le migliori" (P2 E TU box, P7 LETTERE box) — natural Japanese, meaning preserved.

### 5d. Dates, weekdays, internal consistency

All dates' weekdays verified: 16 Dec 2026 Wed, 17 Dec Thu, 18 Dec Fri, 19 Dec Sat,
13 Dec Sun, 11 Dec Fri, 25 Dec Fri, 7 Jan 2027 Thu; Dec 8 is Immacolata ("dopo il
ponte" for the 9 Dec resumption is correct). P1 contents list matches pages; 15th-round
programme (10 fixtures, 11–14 Dec) consistent across P1 day-list, P4 programme table,
P5 weekly plan; classifica identical on P4, P6 chart, and answers; TO-FILL items
correctly left open (23 Big names, Monday 7 Dec results, 15th-round results,
Champions League 6th round, 16 Dec vote results).

### 5e. Visual check — all 8 cards viewed

* **P1**: clean. Masthead, headline, Dunesday gloss, IN BREVE, QUIZ LAMPO all fine.
  Photo credit "Foto: Joe Mania — Wikimedia Commons, CC0" (dunes photo) — name as in
  core, not verified, not flagged.
* **P2**: clean. P2 spill into whitespace adjudicated (known, not a defect). Zajicek
  1908 Christmas market image with caption.
* **P3**: clean. "I 23 BIG (TO-FILL)" box visible with TO-FILL text (carried verbatim,
  disclosed). Mina 1960 photo.
* **P4**: clean. Classifica box and 15th-round programme table correct. One typographic
  quirk (core verbatim, not flagged): "— otto gol in una partita! —," — em-dash pair
  followed by a comma.
* **P5**: clean, but a large blank area in the middle-right (article is short; columns
  2–3 above the exercises are mostly empty) — layout looseness, not an error; not flagged.
* **P6**: clean. Bar chart proportional and correct (Lazio 36 longest; Roma/Inter/Milan
  33; Como 29; Frosinone/Juventus 24). "PROPOSTA ≠ LEGGE" box fine.
* **P7**: clean. B2 gloss starts with 「se」 (spot 2 confirmed visually); Manzoni
  portrait with Hayez credit; FRASI section with (Pagina N) references all correct;
  LA PROSSIMA SETTIMANA band fine.
* **P8**: dense but clean; all 150 answers legible; model essay box H and Vermeer image
  with caption fine; answers use "— N ページ —" separators.

No overflow, overlap, truncation, orphaned 。, wrong image, tofu, or footer intrusion
seen anywhere.

### 5f. ABSTRACT.txt

Read in full (361 B, SHA verified above): "La Lucerna イタリア語週刊誌 VOL.8
（2026年12月14日～20日）：映画のデューンズデイ、クリスマスの物価高、サンレモ2027
の出演者、セリエA第14節、Xファクター優勝のアレックス・フォンタナ、予算法案 —
8ページ、A2–B2レベル、今週の話題を素材にした150問の練習と解答。" Accurate summary
of the issue; dates, level range, and exercise count all correct.

## 6. Fact-checking against live sources (2026-12-10)

All major checkable claims verified; sources listed per claim.

* **Serie A 14th round (4–7 Dec 2026)**: all 8 played results match exactly,
  including scorers — Lazio–Atalanta 2–2 (Kessié pen 20', Krstović 27', Floriani
  Mussolini 35', Zaccagni 46'), Frosinone–Inter 4–4 (Esposito 73' + 90+1', Luis
  Henrique 90'), Bologna–Roma 1–0, Monza–Como 2–0, Napoli–Lecce 0–1,
  Genoa–Torino 2–2, Juventus–Udinese 4–0, Milan–Parma 1–0; Lazio 36 pts unbeaten,
  Roma/Inter/Milan on 33; Monday games Venezia–Sassuolo 2–1, Fiorentina–Cagliari
  3–1 (correctly left TO-FILL). Sources: williamhillnews.it, antoniogenna.com,
  tuttoatalanta.com, italiansoccerseriea.com, italian-football.org, bettingstats.org.
  (Initial suspicion that Kessié no longer plays for Atalanta was wrong — search
  confirms he scored for Atalanta.)
* **F1 Abu Dhabi, 6 Dec 2026**: Antonelli 3rd, already world champion ("il campione
  del mondo Kimi Antonelli ha chiuso al terzo posto" — Pirelli). Paper's sentence
  matches exactly.
* **X Factor 2026**: Alex Fontana won Thu 3 Dec 2026 at Unipol Forum di Assago,
  20th edition, Jake La Furia's team, inedito «Vivian», Warner contract, 27, from
  Secondigliano, Mad-Dog 2nd, Patrizia Napolano 3rd, Giacomo Calò 4th, 7,500+
  spectators — all match. (One outlier source, periodicodaily, says "venerdì 4
  dicembre" — the majority and the weekday say Thu 3 Dec; the paper is correct.)
* **Sanremo Giovani 2026**: all six finalists + songs match exactly (Florinda
  «Senza 'e te», Petit «Sei tu», Santamarea «Tutto questo mare dentro», Lens
  «Che scemo», Nausica e l'Inganno «Ancora», Primogenito «Ho già le mie battaglie»);
  De Martino artistic director; winner becomes 24th Campione; 23 Big announced the
  same evening Fri 11 Dec 21:30 on Rai 1 from Teatro del Casinò; 77th edition,
  16–20 Feb 2027 at Teatro Ariston. Jalisse won 1997, so "trent'anni dalla vittoria
  del 1997" is correct.
* **Cinetel**: from 1 Dec 2026 Cinetel ranks by presenze, not incassi; Moretti
  «Succederà questa notte» 144,028 presenze / €1,061,425, first by spectators;
  «La notte delle fragole» 142,325 / €1,062,022, first by money; weekend 3–6 Dec;
  cast Jasmine Trinca + Louis Garrel — all exact.
* **Ballando con le Stelle, first semifinal Sat 5 Dec 2026**: Anna Safroncik +
  Leonardo Lini won with all three tesoretti + 100-point bonus, now top of the
  general standings (604 vs Monica Guerritore 600); favorites Aurora Ramazzotti,
  Noemi Bocchi (with Giovanni Pernice), Monica Guerritore still in the race; final
  Sat 19 Dec — all match.
* **Meloni / Atreju**: Sat 5 Dec 2026, Atreju, announced a new ~€2.5 miliardi
  intervention against caro bollette — matches the paper exactly.
* **"Caro Natale" report (Facile.it + Consumerismo No Profit)**: 17.8 miliardi
  (+8.4%), regali 9.2 miliardi, 216 euro/person (+6%), 25% (one in four) with lower
  budget, cenoni 74 euro/head (+17%), patate +10.4%, carne bovina +5.7%, pesce
  +3.3%, agrumi +2.4%, panettone €5.49–13.99/kg, riscaldamento +26% (1,016 euro,
  646 smc) — all exact; food percentages confirmed by opening the Facile.it press
  page directly (crawled 2026-12-10 10:36 UTC).
* **Dunesday**: Dune – Parte Tre and Avengers: Doomsday both in Italian cinemas
  Wed 16 Dec 2026, two days before the US Fri 18 Dec debut; nicknamed "Dunesday",
  compared to Barbenheimer 2023 — matches the paper exactly.
* **Manovra 2027**: ~26 miliardi, deficit 3.4% of PIL in 2027, growth +0.8% in
  2027, art. 9 Irpef 33% bracket extended to €55,000 (from €50,000), cabinet
  approval 28 Oct, 157 articoli, 6,558 emendamenti deposited (one source counts
  6,559 total proposals; paper says "circa 6.558"), ~700 segnalati, votes 3–4 Dec
  resuming 9 Dec, relatori/governo amendments 10 Dec, committee close by 16 Dec,
  Aula 18 Dec, approval by 31 Dec else esercizio provvisorio — all confirmed
  against Senate dossier (A.C. 3174-bis), GIMBE, and press reporting. Fondo
  sanitario €146.3 miliardi, +€3.4 miliardi vs 2026 (GIMBE / Nurse Times) — exact.
  Tredicesime €57.4 miliardi netti — Confcommercio (Ufficio Studi, via Radiocor/
  ANSA, 5 Dec 2026), exact; Confesercenti's 54.6 and CGIA's 44.2 are different
  institutes' estimates by different methods, not contradictions. The paper's
  framing (proposal, not law; vote results not yet known; disclosure gloss on P6)
  is accurate.
* **Christmas strike truce**: bus/metro/taxi from 17 Dec, trains/flights/roads from
  18 Dec, all until 7 Jan 2027 inclusive, Legge 146/1990 — matches the paper
  exactly (CGSSE/ENAC-based reporting, verified 6–8 Dec 2026).

## 7. Carried-verbatim / adjudicated items (not issues)

* 8 TO-FILL nodes carried verbatim by design (23 Big names, Monday 7 Dec results,
  15th-round results, Champions League 6th round, 16 Dec vote results).
* P2 spill OBSERVE adjudicated (spill into whitespace, known, not a defect).
* 4 sub-1.0 pt D2 junctions on P8 ('='→CJK bbox artifact, same as FIX2).
* 9 unmatched D2 junctions (footer masthead "刊→V" lines + P7 header line) — not defects.
* P8 min font 9.75 pt, at floor.
* keydiff=[150] (Q150 deliberate translated type/note).
* Singular/plural nuance in Japanese glosses (§5c) — natural Japanese, not flagged.
* P4 em-dash/comma quirk "— otto gol in una partita! —," — core verbatim, not flagged.
* P5 middle-right blank area — layout looseness from a short article, not an error.
* Photo credit name "Joe Mania" (P1 dunes photo) — as in core, not independently
  verified, not flagged.

## 8. Unresolved items

None.
