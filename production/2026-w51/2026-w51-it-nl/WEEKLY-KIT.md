# WEEKLY-KIT — 2026-w51-it-nl

Italian-target edition for DUTCH readers. VOL.8, issue 14–20 December 2026.
Fan-out of the Italian core (`core-it`, round-3 independent proofread FINAL,
0 issues). Target-language content (Italian articles, headlines, exercises)
is byte-identical to the core; the explanation layer (glosses, exercise
instructions, P8 answer notes) is fully in Dutch.

## 1. Files and hashes (final)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-it-nl.pdf` (print) | 332,161 | `1c4c8462756b040ddf1b4b85f86afb9a31a31ebef15926bddcf61312f8e80093` |
| `Lucerna-VOL8-it-nl.web.pdf` (web) | 959,625 | `20bbbb0043f8d4d58afea3ca7062ee26a4587291b4c0941ddcf52f0555862097` |
| `2026-w51-it-nl.text.md` | 49,769 | `cb1d7d55733617efd223d77b725f0406053fe5074cefad612532023efd68b079` |
| `ABSTRACT.txt` | 255 | `d91c45025325bd8cb2b7af0f4eef65c8996d507a69dc239b4544358080b72a07` |

Print PDF: JPEG passthrough + A4 × 150 PPI q80 (via `tools/run_build.py` /
`tools/jpeg_passthrough.py`); 332,161 B is 3.0% of the 10,978,197 B fat
render, well under the 1 MB target. Web PDF: via `tools/webpdf.py`, real
vector text layer (47,480 text bytes); `pdftotext` plain (47,480 B) and
`-layout` (101,523 B) are byte-identical between print and web PDFs.

Core reference: core print PDF `La-Lucerna-VOL8.pdf`, 10,973,810 B,
sha256 `a5f1560a6b6486067905c15860789840b0574a013431303209eda5140942132f`;
core web PDF 955,186 B, sha256
`f7389316fee6e4d7749f9614b22316178b7d2b1c1c3d21f4eb7686d7e2c12777`;
core text.md 45,580 B, sha256
`22e9312ea9b6a860ad9616190b16277dcde0783c004d23a7dff05a4f1e38f771`.

ABSTRACT.txt (Dutch, single line, practice framing, no ASCII double
quotes): "La Lucerna Italiaans weekblad VOL.8: Dunesday in de bioscoop,
een duur kerstfeest, Sanremo 2027, de Serie A, de X-Factor-zege van Alex
Fontana en de begrotingswet — 8 pagina's, niveau A2–B2, 150 oefeningen
bij de thema's van deze week met antwoorden."

## 2. Specification

- 8 pages, 1950×2700 px, 4 columns; VOL.8.
- 150 exercises: by page P1 10 / P2 18 / P3 18 / P4 18 / P5 18 / P6 18 /
  P7 12 / P8 38. By level A2 46 / B1 71 / B2 33. By type: Vul de zin aan
  62, Meerkeuze 61, Woorden koppelen 12, Zinnen vormen 7, Waar of niet
  waar 3, Vind de fout 4, Schrijven 1. Numbering sequential 1–150.
  Model text (P8, kader H) 87 words.
- P8 minimum answer font 9.75pt (same as core).
- P8 last key baseline: max key-line origin = 1902.30pt = **2536.40px**
  (key 37, "indiscrezioni — indiscrezioni = onofficiële geruchten over
  de namen", column 1 — the deepest key line; Q150's own line is at SVG
  y=2500.8), inside the 2560 guide. SVG and PDF span-origin agree
  exactly (2536.4px). Footer text at bbox-bottom 2628.51px (expected;
  bbox bottom overstates the baseline by ~3–4px and is not the
  acceptance measure).

## 3. Per-page contents

- **P1 PRIMA (A2, ex 1–10)** — Dunesday: Dune – Parte Tre + Avengers:
  Doomsday, same day (Italy Wed 16 Dec, US Fri 18 Dec); Özpetek's
  "Nella gioia e nel dolore" Thu 17 Dec; LA SETTIMANA GIORNO PER GIORNO;
  IN QUESTO NUMERO; QUIZ LAMPO (BLITSQUIZ).
- **P2 VITA (A2–B1, ex 11–28)** — Caro Natale: €17.8bn Christmas spending,
  €216/person gifts, €74/person dinners; tredicesima; IMU saldo Dec 16;
  tregua di Natale (Dec 17–Jan 7); Duomo market closes Jan 6; E TU? box.
- **P3 CULTURA (A2–B1, ex 29–46)** — Sanremo 2027 (Feb 16–20, Teatro
  Ariston, De Martino, 23 Big + Giovani winner); Moretti's "Succederà
  questa notte" (cinemas Dec 3); E TU? box.
- **P4 SPORT (B1, ex 47–64)** — Serie A MD14 (Lazio 36, Roma/Inter/Milan
  33); MD15 program Dec 11–14; classifica; Champions League MD6 Dec 8–9;
  E TU? box.
- **P5 GIOVANI (B1–B2, ex 65–82)** — Alex Fontana wins X Factor (final
  Thu Dec 3, team Jake La Furia, inedito "Vivian"); Ballando semifinal
  (Safroncik + Lini, 100 bonus points, Dec 5; final Dec 19); E TU? box.
- **P6 APPROFONDIMENTO (B2, ex 83–100)** — manovra: ~€26bn, 157 articles,
  ~6,558 amendments, Irpef 33% to €55,000, health fund €146.3bn (+€3.4bn
  vs 2026), deficit 3.4% of GDP 2027, DPB to Brussels by Oct 15; commission
  votes Dec 16 (TO-FILL).
- **P7 LINGUA (A2–B2, ex 101–112)** — grammar: futuro semplice (A2) /
  congiuntivo (B1) / periodo ipotetico (B2); ERRORI TIPICI; LA PAROLA;
  LETTERE DEI LETTORI; FRASI DELLA SETTIMANA; LA PROSSIMA SETTIMANA
  (VOL.9).
- **P8 VALUTAZIONE E RISPOSTE (ex 113–150)** — 38 exercises + answers;
  model text 87 words (kader H); RISPOSTE lines with Dutch legend
  ("Elk antwoord met een korte toelichting · ✓ = schrijfopdracht").

## 4. Translation pattern (fan-out)

- Type labels: Completa → "Vul de zin aan"; Scegli → "Meerkeuze";
  Abbina → "Woorden koppelen"; Riordina → "Zinnen vormen";
  Vero o falso → "Waar of niet waar"; Trova l'errore → "Vind de fout";
  Scrittura → "Schrijven".
- Instruction labels: Completa → "Invullen"; "Abbina le parole" →
  "Woorden koppelen"; Riordina → "Zinnen vormen"; Correggi →
  "Verbeter"; Scrivi → "Schrijven".
- Furniture: footer → "La Lucerna　ITALIAANS WEEKBLAD VOL.8
  Italiaanse tekst　Uitleg in het Nederlands"; page line → "Pagina {n}
  van {total}"; gloss prefix "Nota — " → "Opmerking — ".
- Bands: Dutch append (VITA　DAGELIJKS LEVEN, CULTURA　CULTUUR,
  SPORT　SPORT, GIOVANI　JONGEREN, APPROFONDIMENTO　VERDIEPING,
  LINGUA　TAAL, VALUTAZIONE E RISPOSTE　TOETS EN ANTWOORDEN); band subs
  translated.
- Top strip: middle → "OGNI SETTIMANA IN ITALIANO　ELKE WEEK IN HET
  ITALIAANS"; edition line → "ITALIAANSE WEEK　VOL.8　CINEMA　SANREMO
  KERST"; left "VOL. 8　OTTAVA EDIZIONE" and right date strip stay Italian.
- Section heads get a Dutch append (e.g. "LA NOTIZIA　HOOFDTHEMA",
  "ADESSO TU　NU JIJ", "IN BREVE　KORT NIEUWS", "QUIZ LAMPO　BLITSQUIZ",
  "E TU?　EN JIJ?", "ESERCIZI　OEFENINGEN PAGINA N"); exercise bridges
  and P8 notes are Dutch. Exceptions that stay Italian: conjugation
  meta-notes ("verb al <tense>, <person>: form"), "Soggetto + verbo …"
  formula labels, arithmetic notes ("36 − 33 = 3", "33 + 33 = 66").
- Stay Italian (width-forced bare box titles, W50 precedent): LA SETTIMANA
  IN CIFRE, LA FRASE PER RICORDARE, IN QUESTO NUMERO, IL PROGRAMMA, LA
  CLASSIFICA col-3 box, IL PIANO DELLA SETTIMANA, I GIOVANI IN NUMERI, LA
  STRADA DELLA MANOVRA, LEGGERE I NUMERI, I NUMERI DELLA MANOVRA,
  LO SAPEVI?, LA PAROLA, LETTERE DEI LETTORI, LA SETTIMANA, GIORNO PER
  GIORNO, LA PAROLA DELLA SETTIMANA, IL CINEMA DEL 17, I DUE FILM, P3
  heads, P7 grammar heads, P8 section heads, all captions, facts boxes,
  schedule table, chart inner text, article paragraphs, exercise bodies
  (cloze stems), keys, model text.
- LA TREGUA DI NATALE head stays Italian bare: the Dutch append would
  collide with the right-aligned date ("Dal 17–18 dicembre al 7
  gennaio") on the same baseline (same collision as it-de).
- LA SETTIMANA subtitle quirk (W50 precedent): "Cosa succede, giorno per
  giorno" → "Week　Cosa succede, giorno per giorno".
- P7 ERRORI TIPICI head: shortened to "ERRORI TIPICI　FOUTEN" (the full
  "ERRORI TIPICI　TYPISCHE FOUTEN" overflowed the cream box by +41.8px;
  see FIX-LOG.md).
- Q150 rendering: the core renders the writing exercise in the P8 keys
  flow as "150. ✓ <note>"; the edition condition accepts both
  "Scrittura" and "Schrijven", so it renders "150. ✓ Modeltekst in
  kader H (87 woorden)" at SVG y=2500.8. The registry key stays Dutch
  ("(open opdracht, modeltekst hieronder)").

## 5. Sources

- Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-it/`
  (round-3 independent proofread FINAL, 0 issues). No core file modified.
- Reference (layout/translation patterns only):
  `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-it-de/`
  (W51 KIT: p8 CLEAN keydiff=[]; Q150 rendered with key; P8 last key
  baseline 2551.02px; D2 min gap 2.15pt).
- Fact re-checks (round 1, 2026-12-07): all facts are inherited
  byte-identical from core-it FINAL round 3 (verified against fresh
  sources that day: Dune/Avengers dates, Sanremo Feb 16–20 2027,
  X Factor Fontana Dec 3, Ballando Safroncik Dec 5, Serie A tables,
  Moretti/Özpetek films, manovra dossier). This round re-verified
  every weekday with `date -d` (Europe/Rome) and cross-checked all 150
  keys against stems, passages, and the classifica; no new facts were
  introduced by the Dutch layer.

## 6. TO-FILL — 8 markers, 5 items (all boxed, unfilled)

| # | Item | Pages |
|---|---|---|
| 1 | Sanremo 2027 23 Big + Giovani winner (announced Dec 11) | P3 (3 markers) |
| 2 | Serie A MD14 Mon 7 Dec games | P4 |
| 3 | Champions League MD6 8–9 Dec | P4 |
| 4 | Serie A MD15 results 11–14 Dec | P4 |
| 5 | Manovra commission votes 16 Dec | P6 (1 marker) |

Count verified in SVGs (P3:3, P4:4, P6:1) and in text.md (8). Same as the
core. No results invented.

## 7. Gates — all pass

- `run.py`: TOTAL 150, **0 FLOW OVERFLOW / 0 HEAD TOO WIDE**. Flow ends:
  P8-keys 2516/2552 (build 3; build 1 had P8-keys FLOW OVERFLOW ×3,
  fixed by the P8 note shortenings — see FIX-LOG.md).
- `checks.py`: **PASS**. All 9 golden quotes at expected counts (incl.
  "il calendario è stretto" ×2); top strip ×1; footer "ITALIAANS
  WEEKBLAD" ×8; TO-FILL 8; forbidden strings 0 (incl. German-leak
  strings JEDE WOCHE / WOCHENZEITUNG / ERKLÄRUNGEN / Hinweis / ANTWORTEN
  / ÜBUNGEN / Schreiben / Mehrfachauswahl); "Pagina N van 8" ×1 each;
  CJK non-U+3000 = 0.
- `freeze.py baseline`: **8/8 SVGs byte-identical** (core rebuild reproduces
  shipped core SVGs; core integrity confirmed unchanged).
- `freeze.py diff` (core vs edition): P1 +27/−13, P2 +37/−28, P3 +36/−27,
  P4 +33/−23, P5 +33/−24, P6 +32/−22, P7 +51/−38, P8 +151/−147. Added
  CJK total 37, all U+3000 (layout separator in Dutch-appended strings).
  Added Latin total 363 — every added string reviewed; all are Dutch
  explanation-layer text (heads, bridges, glosses, instr labels, P8 notes,
  separators, footer/page lines); every removed string is the
  corresponding Italian explanation-layer string. No article text, key,
  body, caption, or model text changed. 0 unexplained added, 0
  unexplained removed.
- `p8.py extract`: **150/150** noted. `p8.py compare` vs core: **CLEAN**,
  missing=[] extra_count=0 **keydiff=[150]** (expected — Q150 open-task
  marker, same as W50 it-de's informational keydiff).
- `occlusion_audit.py`: **0 flags** (edition), 0 flags (core), 0 NEW vs
  core; selftest OK.
- `spill_sweep.py`: **0 SPILL**, 74 OBSERVE — all ABOVE/BELOW/SIDE
  neighbours, benign.
- `boxtitle_check.py`: **0 DEFECT, 0 OBSERVE, 0 marginal** (24 titles,
  211 body lines).
- `measure_p8.py` (print PDF): P8 spans 372, **min font 9.75pt** (= core
  minimum, ≥9.75 required), max 34.50pt. P8 last key baseline 2536.40px
  (true baseline via SVG `<text y>` and PDF span origin, agreeing
  exactly), inside the 2560 guide. P8 max text bbox-bottom 2628.51px
  (footer text, expected).
- D2 scan (`d2_scan_v2.py`, print PDF): space chars examined 6479,
  **min inter-ink gap across a space: 1.93pt**. DIFFERENT-FONT gap<1pt: 8
  — all 8 are byte-identical to the same scan run on the core print PDF
  (same pages, gaps, contexts): "→" arrow glyphs (CJK fallback font)
  abutting Newsreader ink in unchanged Italian content ("A2→B1",
  "A2→B2", "ampione→___", "resenze→", "rcoledì→___", "ale / ?→___").
  Inherited from the core, not fan-out defects; the true-ink occlusion
  audit is clean. DIFFERENT-FONT gap 1–2pt (marginal): 2 — same "→"
  phenomenon, both also present in the core (the core's 2 extra marginal
  "iuntivo→condiz" entries at 1.35/1.36pt are absent here because the
  Dutch "conjunctief → conditioneel" text renders with a wider gap).
  SAME-FONT gap<1pt: 28557 (kerning/quotes, e.g. UnifrakturMaguntia
  "La Lucerna", Newsreader "IL GIORNALE…" — adjudicated as kerning).
- `pdftotext`: print vs web **byte-identical** in plain mode (47,480 B)
  and `-layout` mode (101,523 B).
- Registry diff (core vs edition): 150/150, n/page/level/key identical;
  type counts identical; notes identical to core except the Dutch
  translations (695 frozen literals / 1244 total, 1:1).
- Cards: all 8 visually inspected + zooms (P1 quiz rule, P7 ERRORI box,
  P8 keys bottom) — clean, no overlaps, orphans, cut text.

## 8. Build log

- Translation applied 2026-12-07 (`apply_fanout_it_nl.py`, scratch):
  250 PAIRS, count-asserted replacements; `verify_fanout.py`
  **0 problems** (250 PAIRS; 695 frozen literals / 1244 total, 1:1).
- Build 1: TOTAL 150, P8-keys FLOW OVERFLOW ×3 (ends 2580 vs bottom
  2552). 13 wrapped keys; core baseline 161 key-zone lines with 3
  pre-existing wraps (Q46, Q60, Q133); nl had 168.
- P8 note shortening: 10 Dutch notes shortened to restore 1 line per key
  (see FIX-LOG.md). Build 2: TOTAL 150, 0 overflows, P8-keys ends y=2516
  (core 2531).
- Boxtitle fix: P7 "ERRORI TIPICI　TYPISCHE FOUTEN" overflowed the cream
  box by +41.8px → "ERRORI TIPICI　FOUTEN" (see FIX-LOG.md). Build 3:
  TOTAL 150, 0 overflows; only `p7-lingua.svg` changed (cmp-verified,
  copied alone into the edition svg/).
- Text export 2026-12-07: `2026-w51-it-nl.text.md` 49,769 B; registry
  keydiff vs core `[150]` only (expected). The export's runpy
  re-executed the build in the edition dir; all 8 SVGs verified
  byte-identical to build-copy afterwards (deterministic build).
- Render 2026-12-07 21:41:49–21:48:06Z under the render lock (claimed
  21:45:20 after 205s waiting; memory 1685 MB available). `render.py` →
  8 cards + fat print PDF 10,978,197 B; `jpeg_passthrough.py` (A4 150 PPI
  q80) → slim print PDF 332,161 B; `webpdf.py` → web PDF 959,625 B.
  Lock released 21:48:06Z.
- Incidental: at ~21:33 a `cp` of the 8 SVGs failed with EDQUOT (df
  showed 112G used, then 108.8G); retry minutes later succeeded — disk
  quota is transient, retry before concluding the disk is full.

## 9. Proofread

Round 1 (self, 2026-12-07): see `proofread-round1.md`.

**Verdict: FINAL — 0 issues.**
