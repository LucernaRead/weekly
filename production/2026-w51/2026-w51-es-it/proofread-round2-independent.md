# Proofread round 2 — independent — 2026-w51-es-it (2026-12-08)

Spanish target, Italian explanations. Build 4. Full SOP §8 proofread from
scratch; the builder's claims were treated as unverified until re-measured
below. No git operations, no commits/pushes, no other edition/week/core
touched, no Discord. All scratch logs in
`hidden_files/w51/scratch-proof-es-it-r2-dec08/`.

## 0. Artifacts verified against disk (SHA-256)

| Artifact | Claimed | On disk |
|---|---|---|
| Print PDF `La-Lucerna-VOL8-es-it.pdf` (1,554,397 B) | `36418470cef84738b3d85f3697fb8eab2d3ec40babe279c580180eace6b31cde` | match |
| Web PDF `La-Lucerna-VOL8-es-it-web.pdf` (408,178 B) | `0e963db2c7c9b1e6dc7c4fe1dff86703219746502b5807c367201ce4157ffeb7` | match |
| Text `2026-w51-es-it.text.md` (53,334 B) | `5cac03c82cb7c0aa9524b6cf65d3046ec466f67e9fb83a325698e68991383c98` | match |
| `ABSTRACT.txt` (228 B) | `7aba9695c1d1a38ec2a30b6e914ba79293ebddfe3b1d13a621a03d044687b77c` | match |

Edition SVGs re-hashed against KIT §9: p1 `158f8ea8…`, p2 `77e020aa…`,
p3 `ce8fd571…`, p4 `9a96a057…`, p5 `43179bef…`, p6 `297e7333…`,
p7 `d9373fcd…`, p8 `8cbe271f…` — all 8 match. ABSTRACT.txt read directly:
single Italian line, no ASCII double quotes, content as in KIT §10.

## 1. Tools actually run (no `checks.py` exists)

There is **no file named `checks.py` in `tools/`** (verified: `ls
tools/checks.py` → No such file or directory). No "checks.py PASS" line
is claimed or repeated here. Every gate below was run by me with
`tools/venv/bin/python`:

| Tool / check | Result |
|---|---|
| `freeze.py baseline` (core-es) | **8/8 byte-identical**; core SVGs unchanged by the run |
| `freeze.py diff` core vs edition | Added CJK **13, all U+3000** full-width spaces; added Latin **447**; no Spanish target string added/removed (see §2) |
| `run.py` in a scratch copy (`scratch-proof-es-it-r2-dec08/run-copy`) | **TOTAL 150**, 0 FLOW OVERFLOW / HEAD TOO WIDE; by level A2 48 / B1 74 / B2 28; by page 10/18/18/18/18/18/12/38; MODELO 99 words; repro SVGs **8/8 identical** to shipped; edition SVGs re-hashed after — unchanged |
| `p8.py extract` | **150/150 noted** |
| `p8.py compare` core vs edition | **CLEAN**, missing=[], extra=0, keydiff=[137, 138] |
| `occlusion_audit.py` (selftest OK, all 6 classes fired) | **0 flags** |
| `spill_sweep.py` | **0 SPILL**, 78 OBSERVE |
| `boxtitle_check.py` | **0 DEFECT, 2 OBSERVE** (both inherited — see §6) |
| `style_check.py` (print PDF + svg/) | badges **138, no mismatches**; CJK in visible text **0**; P8 min font **10.12 pt** (≥ 9.75); paper `#fbfaf6` present; out-of-palette fills all also present in the core (P6 chart colours) |
| `pdf_edge_scan.py` (delivered print PDF, 200 dpi) | **0 TOUCH, 0 NEAR** on all 8 pages |
| `pdftotext` print vs web | **byte-identical, 115,951 bytes each** |
| `three_way_check.py` (builder's script, re-run) | (a) registry vs core **147/150**, diffs only 137/138/150; (b) printed keys **150/150**, registry vs printed **150/150**; (c) key-in-article **150 checked, 0 missing** |
| `gates.py` / `keycheck_ed.py` | **Not run — not applicable**: both are hard-coded to W47 (gates.py takes a W47 edition dir; keycheck_ed.py reads `2026-w47-en-<lang>/registry.json`). No W51 equivalent exists in tools/. |
| "D2 junction scan" | No tool by that name exists in `tools/`. Read as the KIT §8 **D2 geometry audit** (occlusion_audit.py, 0 flags above) plus the delivered-PDF edge scan (0 TOUCH/NEAR above) — both re-run and green. |

## 2. Spanish target content vs core — verified byte-identical

- Source diff `core-es/content*.py` vs edition `content*.py`: every changed
  line is a Chinese→Italian explanation-layer replacement, except the three
  documented items: `content12.py:144` BREVES rect height 416→432 (fix 4),
  `bslib4.py` Italian footer / "Nota — " box prefix, `render.py` output
  filenames. `svglib.py` and `run.py`: 0 changes. The P7 clinic items are
  in the same order in both (content7.py:71–74); the diff hunk alignment
  only looked like a reorder.
- Freeze-diff adjudication: removed non-CJK strings are re-segmented
  fragments of lines whose Italian gloss was appended (e.g. `125.000 —
  euros, el segundo premio` now continues `(il secondo premio: …)`),
  furniture (`LUCERNA SPANISH WEEKLY` → `SETTIMANALE SPAGNOLO`), and the
  core's Chinese answer notes (replaced by Italian notes on P8). No Spanish
  sentence is lost: all 8 golden sentences appear verbatim twice (article
  + P7), and the full-text read (§4) found no missing or altered Spanish.

## 3. The four fix areas — verified in the render, not just the source

Viewed all 8 cards (`cards/*.png`) end to end, plus SVG measurements:

1. **P7 col3 geometry**: LA PRÓXIMA SEMANA box rect at y=2482.89, height
   96 → bottom 2578.89; footer hline 2596 — **17 px clear**, visible gap
   on the card. Col-3 box bottom 1963.9 (= core). Corazonada note is 2
   lines (`corazonada = presentimento, intuizione: / la campagna si chiama
   «Corazonada».`); ldcn is 3 lines ending `La promessa passa al VOL.9!`.
   Fixed.
2. **P1 word-note occlusion**: note is a single line, baseline y=1830.2;
   row-B hline at y=1844 passes below it, clear. Text reads `décimo =
   biglietto della lotteria: 20 euro.` Fixed.
3. **P7 quote-6 gloss**: single line at y=2252.23 —
   `L'ultima giornata prima della pausa di Natale: 19–20 dicembre.
   (Página 4)` — no overlap with quote 7 on the card. Fixed.
4. **P1 BREVES spill**: box rect y=1874, height 432 → bottom 2306;
   `bajo la lluvia.` baseline y=2300.4, inside the box; next text at
   y=2348. Visually inside the box on the card. Fixed. (Core spill left
   untouched, as instructed.)

## 4. Full-text read (`.text.md`, 1383 lines, P1–P8 + Answers)

- **Numbering**: exercises 1–150 continuous, no gap or duplicate.
- **Answers re-verified against stems/articles**: all 150 keys correct.
  Spot-checked classes: fill-ins (dates/numbers/forms), MCQs (correct
  option letter matches the article), matching sets (letters a–d map to
  the right definitions), comparatives/superlatives (más importante,
  muchísimos, peor, mejor), pretérito perfecto (ha sumado/ha ganado/ha
  empezado/ha enfrentado/ha terminado), gerunds, vero/falso (82 correctly
  Falso — Eurovision winner still unknown), P8 cloze A/B sections.
- **Italian explanations**: correct Italian throughout — glosses, bridges,
  instructions (Completa/Costruisci/Riscrivi/Abbina/Traduci/Scrivi),
  box/band subtitles, footer, P8 header and answer notes. No Italian
  grammar error found; no residual Chinese (0 CJK chars in `.text.md`,
  0 in SVG visible text).
- **Spanish target text**: correct Spanish; accents, agreement, verb
  forms all sound (checked against the core, which is FINAL — no
  divergence found).
- **Golden sentences**: 8/8 Spanish verbatim vs P1–P6 articles, each with
  a correct Italian gloss + (Página N) with the right page number.
- **Model text**: 99 words by independent count (matches run.py and the
  "99 parole" label); the H section prints it in full on P8.
- **TO-FILL**: 19 occurrences, verbatim and unfilled — P1 RAE 1; P3 Goya +
  Forqué 2; P4 J16 + Champions 2 + Copa-table footer 1; P6 result box 10
  + pensions 1. Count matches KIT §6.
- **Dates/weekdays** re-checked with `date -d` (Europe/Rome): 14–22 Dec
  2026 Mon–Tue; 3 Dec Thu, 6 Dec Sun, 10 Dec Thu, 21 Dec Mon, 23 Dec Wed,
  31 Dec Thu; 15/20 Jan 2027 Fri/Wed; 26/28/30 Jan 2027 Tue/Thu/Sat;
  6 Feb 2027 Sat; 29 Nov 2026 Sun. All match the edition.
- **Arithmetic**: 2.870 = 2.772 + 98; 350 − 176 = 174; 29 Nov → 23 Dec =
  24 days; 29 Nov → 15–20 Jan = 47–52 days; 176 = absolute majority of
  350. All consistent across articles, boxes, exercises and notes.
- **Internal consistency**: 2.870/98, 205/100.000/1.807, 400.000/125.000/
  50.000/20, 104 casetas, 1786, 232 largometrajes, 896 canciones, 18
  canciones, 176/350/174, 8,6 %/4,1 %/3,5 %, 588.365/9,1 %/4.234/2,4 M —
  same figures everywhere they recur.

## 5. Keydiff 137/138 — legitimate, not a fan-out error

- **137**: stem `El martes es El Gordo.` → key `Martedì è il giorno
  dell'estrazione di El Gordo.` Correct, natural Italian; the A2 Traduci
  items are designed to have Italian keys (KIT §4), so the key is the
  translation itself. Legitimate.
- **138**: stem `El jueves suenan las canciones.` → key `Giovedì si
  ascoltano le canzoni.` Correct Italian (si-passive, plural agreement).
  Legitimate.
- 139/140 keep Spanish keys with Italian stems, per the same design
  (`Il paniere natalizio sale in media dell'8,6%.` → `La cesta de Navidad
  sube un 8,6 %.`; `Senza la maggioranza assoluta bisogna negoziare.` →
  `Sin la mayoría absoluta, hay que pactar.`). 150 prints as
  `✓ Vedi il testo modello nella sezione H (99 parole)` in both core and
  edition (no key in either) — hence keydiff is [137, 138] only.

## 6. Observations (accepted, no change — none is an issue)

- **O1** (round 1, agreed): P1 "Cinque chiavi" gloss drops the `: il
  risultato arriva nel VOL.9` clause; the same information stands in the
  band text directly above.
- **O2** (round 1, agreed): boxtitle 2 OBSERVE, both inherited from the
  core and visually benign — P2 `I mercatini di Natale` +204 px (core
  +112) and P5 `In cifre` +53.7 px (core +17.7); both overhang into empty
  column space, no overlap or clip (seen on the cards).
- **O3** (round 1, agreed): P1 citas box and P5 `BENIDORM O SERIES` box
  carry no Italian gloss — confirmed: the core has none for either.
- **O4** (round 1, agreed): registry keydiff [137, 138, 150] explained in
  §3/§5 above; p8 compare CLEAN.
- **O5** (round 1, agreed): P7 letter's full-width parens `（ejemplo,
  escrito por la redacción）` are core Spanish target content, kept
  verbatim.
- **O6** (new, mine): P1 top strip — the Italian strip ends at x≈1387.8
  and the date string starts at x=1393.5, a **~6 px gap**. Tight but no
  touch and no overlap (occlusion 0 flags); legible on the card.
- **O7** (new, mine): answers 45 and 135 label the copular complement
  `oggetto` (`Soggetto + verbo + oggetto [+ tempo]`). Grammatically it
  is a predicative complement, not a direct object — but the label is a
  faithful translation of the core's own `主语 + 动词 + 宾语`
  (content34.py:106, content8.py:65), i.e. inherited from the FINAL core,
  not a fan-out error. No change.
- **O8** (new, mine): answer 149 glosses `la administración` as `la
  lotteria` (`A che ora chiude la lotteria?`) — loose (the lottery
  office, not the lottery itself) but understandable in context.

## 7. P8 last baseline — MEASURED (not flow cursor)

PyMuPDF spans on print-PDF page 8: last answer-key span origin
**1913.5 pt** (`38. 15 — Le candidature ai Goya si annunciano il 15
dicembre`) = SVG y **2551.3**. Footer hline confirmed in the SVG
(`<line … y1="2596" …>`) and in the PDF (drawing at 1947.0 pt). Gap
**44.7 px**. The flow cursor 2564 (4 px past the 2560 bottom) prints
nothing — the last printed baseline is inside. No fix needed.

## 8. Facts fresh-checked against 2026-12-08 sources

Web-checked this session (see §8 list):
El Gordo 22 Dec, Teatro Real, 2.870 M (+98 M), 205 series, 100.000
numbers, 1.807 prizes, 20 €, 400.000/125.000/50.000, new balls,
«Corazonada» organ-donor campaign; Goya nominations Tue 15 Dec 11:00,
Irene Escolar + Ricardo Gómez, YouTube, 232 films, 41st edition, gala
Sat 6 Feb 2027 Navarra Arena Pamplona; «La bola negra» 10 Feroz
nominations; Forqué Sat 19 Dec, IFEMA, Gorka Otxoa + Rocío Muñoz, 32nd
edition, same 4 fiction + 4 series nominees, César Benítez Medalla de
Oro; Granada Capital 2031 announced Thu 3 Dec, Museo Arqueológico
Nacional, Tanja Mlaker, beat Cáceres/Las Palmas/Oviedo, 9 cities, shared
with Victoria (Gozo), motto «Una llave para Europa»; Benidorm Fest songs
Thu 17 Dec, 896 received, presented 14 Oct, semifinals Tue 26 / Thu 28
Jan 2027, final Sat 30 Jan, Palau d'Esports L'Illa, Eurovision
participation unconfirmed; Avengers: Doomsday in Spain Thu 17 Dec;
Dune: Parte tres Fri 18 Dec; Stranger Things vol. 1 Thu 26 Nov (4 eps),
vol. 2 Fri 25 Dec (eps 5–7: «Shock Jock», «Escape from Camazotz»,
«The Bridge»), finale Thu 31 Dec in US cinemas; Oxford WOTY «slopaganda»
announced Tue 1 Dec, usage +1,300%; Cambridge «human» 18 Nov, Collins
«mogging» 3 Nov, Dictionary.com «maxxing» 25 Oct, FundéuRAE 2025
«arancel» 17 Dec; general election Sun 29 Nov 2026, PP/Feijóo won,
Feijóo–Abascal negotiating, Cortes constitute Wed 23 Dec, PSOE gestora
of 22 chaired by Francina Armengol (approved 5 Dec); RAE second vote Thu
10 Dec (Fernández-Ordóñez vs Cebrián). **Every checked fact matches the
edition.** Not exhaustively re-checked (core facts, mostly figures and
fixtures): market/calendar dates (P2), tourist/economic figures (P2/P6:
90 M tourists, 127.524 M €, OCU 8,6 %, inflation 4,1 %, pensions 3,5 %,
retirement 67, Randstad 588.365/+9,1 %, paro −4.234/2,4 M), LaLiga /
Champions / Copa fixtures (P4), Real Academia Galega vote Wed 16 Dec —
all internally consistent and arithmetically sound as checked in §4.

## 9. Cards viewed

All 8 cards viewed end to end: p1-portada, p2-vida, p3-cultura,
p4-deporte, p5-juventud, p6-afondo, p7-lengua, p8-ejercicios. No
overflow, overlap, clipped text, struck-through line, or footer
intrusion seen on any page. The two boxtitle overhangs (O2) and the
tight P1 top strip (O6) are the only visual tight spots, both benign.

**Verdict: FINAL — 0 issues.**
