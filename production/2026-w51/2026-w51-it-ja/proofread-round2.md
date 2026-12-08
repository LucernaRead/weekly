# Round-2 Proofread — 2026-w51-it-ja (Italian target, Japanese native)

Independent round-2 proofread. Proofreader did NOT build this edition.
Date: 2026-12-07. Product checked: rendered cards, print PDF, web PDF, text export, SVGs.
SHAs re-verified before work (all matched the task's stated values):
print `d972ffd4b520068c92df593124d6e998ffdd56ab37b436b68a1a427da0ad7c93` (576,653 B);
web `c3c4415547af3098f62dd9273cb7c18cd29918b4d32f9e2ba1b1aaf066656a9d` (1,397,167 B);
text `57b739d4f96f81a234248dcb24df200644ff10fb8cebfd4d8164d2e3cb12f43c` (53,088 B);
ABSTRACT `ac00789117662719a0d45a00410fd9ceec618a8d63e5dcbb1086048fcd05abbb` (361 B).

## Correction to round 1's P8 claim (product still passes)

Round 1 reported "P8 last baseline 2468.8 (key 150)". That is key 150's
baseline only, NOT the last baseline on the card. The answers flow is
4 columns ending at different heights, measured independently from the
SVG `<text y>` values and confirmed in the shipped print PDF via
PyMuPDF span origins (PDF 1462.5×2025 pt, scale 0.75):

- Col 1 (x=88): keys 33–37, ends y=2536.4 (key 37, "indiscrezioni").
- Col 2 (x=538.5): keys 71–75, ends y=2532.8 (key 75).
- Col 3 (x=989): keys 109–112 + "— 8 ページ —" separator at y=2533.8.
- Col 4 (x=1439.5): keys 148–150, ends y=2468.8 (key 150).
- Footer text at SVG y=2624.0.

**True last baseline on the rendered card: SVG y=2536.4 (key 37).**
Guide is 2560 → inside with 23.6 px spare; ~59.6 px gap to the footer
hline. The P8 rule passes, but round 1's number understates the true
lowest baseline by 67.6 px. The builder's checks.py measures key 150
specifically, not the max baseline across keys; the flow cursor end
(2484) also does not reflect the rendered lowest text. Verified visually
at full scale (bottom crop of the card): key 37 fully legible, clean gap
above the footer rule, no clipping. Minimum font size on P8: 9.75 pt
(confirmed across all 8 pages).

## D2 re-measurement (own script, written from scratch)

`scratch-proofread-it-ja-r2-dec07/d2_r2.py` — no edition/core content
module imported; widths from fontTools (Newsreader) + 1em per CJK glyph.
Two independent variants, spaced junctions only:

- Variant A (PDF-only, no SVG): 45 spaced junctions, min gap 1.589 pt.
- Variant B (SVG ground truth + PDF alignment): 73 spaced junctions,
  min gap 0.604 pt — exact reproduction of the builder's count and min.
- 0 zero-width gaps in either variant. Smallest gaps (all P8):
  0.60 pt 日→( , 0.62 pt =→決, 0.65 pt =→競, 0.88 pt =→ク.
- Unspaced adjacent cross-script pairs with negative bbox gaps (e.g.
  。→i, は→1) are the known false-positive class: no space intended,
  CJK punctuation/particles abutting Latin; not defects per the D2 rule.
- 9 unmatched SVG junctions in variant B are footer/P7 alignment misses
  (footer split across spans); variant A covers the PDF independently
  and found no zero gaps.

**D2: PASS.**

## Gates re-run (tools/venv/bin/python only)

- `run.py`: TOTAL 150; A2 46 / B1 71 / B2 33; by page 10/18/18/18/18/18/12/38;
  by type 完成 62 / 選択 61 / 組み合わせ 12 / 文を作り 7 / 正誤 3 /
  誤りを見つけ 4 / 作文 1; model words 87 (recounted by hand: 87);
  0 FLOW OVERFLOW / 0 HEAD TOO WIDE; P8-keys flow end 2484/2552.
  NOTE: run.py regenerates the SVGs; output is deterministic — the
  regenerated SVGs produce measurements identical to the shipped PDF
  (P8 baselines, D2 junctions, freeze totals).
- `freeze.py diff` core-it vs edition: rc=0; TOTAL added CJK 3639 chars,
  added Latin strings 256 — exactly the KIT's numbers. Added Latin
  strings eyeballed in full: only P8 answer keys, model text, gloss
  vocabulary fragments, exercise stems, "VOL.8", "(Pagina N)",
  "LA PROSSIMA SETTIMANA", "RISPOSTE". No Italian body text changed.
- `p8.py extract`: noted set 150/150.
- `p8.py compare`: CLEAN, missing=[], extra_count=0, keydiff=[150].
- `occlusion_audit.py svg/`: selftest OK (all 6 planted classes fired), 0 flags.
- `boxtitle_check.py`: 24 titles, 258 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal.
- `three_way_check.py` (re-run; runs in its own SIM dir, not the edition):
  (a) registry keys vs core 150/150; (b) printed keys in P8 answers
  region 150/150; (c) key-in-article 150 checked, missing=[].
- pdftotext print vs web, per page (never a glob): plain + layout
  byte-identical on all 8 pages. Web PDF has a real text layer.

## Facts re-checked against fresh sources (2026-12-07)

- Dunesday: Dune – Parte Tre + Avengers: Doomsday same day; Italy Wed
  16 Dec 2026, US Fri 18 Dec 2026. All weekdays verified with
  `date -d` (Europe/Rome): 11 Dec Fri, 13 Dec Sun, 16 Dec Wed,
  17 Dec Thu, 18 Dec Fri, 19 Dec Sat, 3 Dec Thu, 6 Jan 2027 Wed,
  7 Jan 2027 Thu, 16–20 Feb 2027 Tue–Sat, 25 Dec Fri, 30–31 Dec Wed–Thu.
- X Factor 2026: Alex Fontana won Thu 3 Dec, Unipol Forum Assago, 27,
  Secondigliano, team Jake La Furia, inedito «Vivian», Warner contract,
  >7,500 spectators; 2nd Mad-Dog, 3rd Patrizia Napolano, 4th Giacomo Calò.
- Serie A MD14 (4–6 Dec): Bologna–Roma 1–0; Monza–Como 2–0;
  Frosinone–Inter 4–4 (Pio Esposito 73', 91'; Luis Henrique 90');
  Napoli–Lecce 0–1; Genoa–Torino 2–2; Lazio–Atalanta 2–2
  (Kessié pen 20', Krstović 27', Floriani Mussolini 35', Zaccagni 46');
  Juventus–Udinese 4–0; Milan–Parma 1–0. Standings after 14: Lazio 36
  (11W 3D, only unbeaten), Roma 33, Inter 33, Milan 33, Como 29,
  Frosinone 24, Juventus 24. Roma's 13-match unbeaten run ended.
  MD15 programme 11–14 Dec confirmed (derby Lazio–Roma Sun 13 Dec
  12:30; Roma–Juventus Sat 19 Dec 20:45; Atalanta–Napoli Sun 20 Dec
  20:45). Coppa Italia: Bologna–Palermo Tue 15 Dec 21:00,
  Napoli–Fiorentina Wed 16 Dec 21:00, single-leg, straight to penalties.
- F1 Abu Dhabi GP Sun 6 Dec 2026: Verstappen won, Piastri 2nd,
  Antonelli 3rd; Antonelli IS the 2026 World Champion (won by 99 pts
  over Verstappen, 10 wins) — "è campione del mondo" is correct.
- Sanremo 2027: 16–20 Feb 2027, Teatro Ariston, 77ª edizione,
  Stefano De Martino host + artistic director; «Sarà Sanremo» Fri 11 Dec
  2026 21:30 Rai 1 announces 23 Big; Giovani winner takes 24th Campioni
  place; six finalists confirmed with songs (Florinda «Senza 'e te»,
  Petit «Sei tu», Santamarea «Tutto questo mare dentro»,
  Lens «Che scemo», Nausica e l'Inganno «Ancora»,
  Primogenito «Ho già le mie battaglie»).
- Moretti «Succederà questa notte»: out 3 Dec; weekend 3–6 Dec:
  144,028 presenze / €1,061,425 (1st by presenze);
  «La notte delle fragole» 142,325 / €1,062,022 (1st by incassi);
  Cinetel ranks by presenze from 1 Dec 2026.
- Ballando con le Stelle: final Sat 19 Dec 2026; first semifinal Sat 5 Dec:
  Anna Safroncik + Leonardo Lini won with 107 pts (47 judges + 60
  tesoretto), 100-pt bonus, all three tesoretti, now 1st overall (604 pts).
- Caro Natale (Facile.it + Consumerismo No Profit): total 17.8 miliardi
  (+8.4% vs 2025); gifts 9.2 miliardi, 216 euro/persona (+6%); cenoni
  74 euro/persona (+17%); panettone 5.49–13.99 €/kg; heating +26%;
  tredicesime net 57.4 miliardi (Confcommercio).
- Manovra 2027: DPB sent to Brussels 15 Oct 2026; CdM approved 28 Oct;
  ~26 miliardi; deficit 3.4% PIL 2027; growth +0.8% 2027; 157 articoli;
  6,558 emendamenti, ~700 segnalati; art. 9 Irpef 33% bracket extended
  to €55,000 (from €50,000); forfettario to €100,000; Fondo sanitario
  €146.3 miliardi, +€3.4 miliardi vs 2026; Meloni at Atreju Sat 5 Dec
  announced ~€2.5 miliardi new energy-bill intervention; approval
  deadline 31 Dec 2026.
- Özpetek «Nella gioia e nel dolore»: out Thu 17 Dec 2026, Adriana Parigi
  diva, Vision Distribution.
- Mercatino in Duomo Milano: 78 casette, daily 9–21, until 6 Jan 2027.
- Tregua: passenger-transport strikes banned 17 Dec (bus/metro/taxi) /
  18 Dec (trains/planes/roads) to 7 Jan 2027 inclusive, law 146/1990;
  saldo IMU 16 Dec 2026.
- No international politics in the edition.
- NOT independently re-verified: "blocco delle prestazioni
  straordinarie 15–19 dicembre" (core-frozen, obscure scheduled item).

## Language

- Full text export (53,088 B) read in full: all 8 pages + Answers 1–150.
- All 150 answer keys checked against stems/options/articles
  (three-way check above + spot-checks of every key's note against its
  stem meaning; e.g. 56 più / 57 meno / 58 più bella / 59 meglio;
  85 "36 − 33 = 3"; 86 "33 + 33 = 66"; 137–140 error-find answers;
  141–144 matching b/d/c/a; 150 open theme with model text).
- Shortened P8 notes (build 2, 10 strings, 11 occurrences): each verified
  against its key's meaning — all preserve meaning. Examples:
  key 2 "デューンとアベンジャーズの対決がデューンズデイ。" (was
  "…と呼ばれる"); keys 65/80 "フォンタナは12月3日木曜日、
  Xファクターで優勝した。"; key 130 "マルコは12月17日木曜日、
  オズペテク監督作を見に行く。" All correct Japanese; "Xファクター"
  renders as its own run (round-1 false alarm confirmed false).
- Japanese grammar/gloss layer correct throughout (futuro, congiuntivo,
  periodo ipotetico; ERRORI TIPICI 4; LA PAROLA tredicesima; FRASI 8
  glosses match their articles; LETTERE editor's example disclosed,
  real letters promised VOL.9).
- No residual wrong-language strings; Italian instruction labels
  ("Vero o falso?", "ESERCIZI", "RISPOSTE") are frozen stems / bilingual
  furniture, same as core.

## Layout / geometry (all 8 cards viewed at full size)

- P1: clean; dune photo, headline box, exercises 1–10, quiz 7–10.
- P2: clean; Caro Natale, E TU? box fits, tregua strip, exercises 11–28.
- P3: clean; TO-FILL box + text present, Mina photo, exercises 29–46.
- P4: clean; E TU? box ends clear of the 15ª giornata table title;
  classifica chart bars correct; TO-FILLs present; exercises 47–64.
- P5: clean; X Factor / Ballando, exercises 65–82. (Large empty middle
  area is the frozen core layout, not a defect.)
- P6: clean; manovra chart bars correct (Lazio 36 longest), TO-FILL
  present, exercises 83–100.
- P7: clean; grammar columns, ERRORI TIPICI, LA PAROLA, LETTERE,
  FRASI (8 glosses, incl. "Xファクター"), LA PROSSIMA SETTIMANA (VOL.9).
- P8: clean; exercises A–H (113–150), model text 87 words, Vermeer
  image + caption, RISPOSTE 1–150 in 4 columns; bottom verified at full
  scale (see P8 section above).
- No overlap, spill, cut glyphs, widows, or occlusion on any page.
- Print slimming (18,433,962 → 576,653 B): PDF images are JPEG at
  ~150 PPI effective at A4; the P1 dune photo rendered from the slimmed
  PDF at 150 dpi is slightly softer than the card render but shows no
  blockiness, banding, or visible JPEG artifacts. Acceptable.
- TO-FILL: 8 nodes, all boxed and unfilled (P3 ×3, P4 ×4, P6 ×1),
  confirmed in SVGs and on cards.

## Reader-facing hygiene

- Title "Mercoledì 16 dicembre: due film, un solo giorno!" — no masthead name.
- ABSTRACT.txt: Japanese, single line, practice framing ("150問の練習と解答"),
  no ASCII double quotes, dates 2026年12月14日～20日.
- Excerpt/title pattern matches core; the `.text.md` export header
  ("Edition `2026-w51-it-ja`… content12.py… registry") is the standard
  fan-out format present in every W51 edition's text export, not an
  it-ja defect.
- No internal labels/codes/week numbers/"cover"/language·country kickers
  in the rendered pages.

## Issues

None. 0 issues found.

**Verdict: FINAL — 0 issues.**
