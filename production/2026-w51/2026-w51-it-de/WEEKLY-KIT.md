# WEEKLY-KIT — 2026-w51-it-de

Italian-target edition for GERMAN readers. VOL.8, issue 14–20 December 2026.
Fan-out of the Italian core (`core-it`, round-3 independent proofread FINAL,
0 issues). Target-language content (Italian articles, headlines, exercises)
is byte-identical to the core; the explanation layer (glosses, exercise
instructions, P8 answer notes, F-MAIL) is fully in German.

## 1. Files and hashes (final)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-it-de.pdf` (print) | 335,063 | `d5d2c2578d5cf0102c083d0df88cac3baeecf453ec8e61b03c9355ea0509ef3a` |
| `Lucerna-VOL8-it-de.web.pdf` (web) | 962,529 | `0ad9631d7f546a1a3a3faa001d8bdc080b0f6238c1e4800924a0805a090452d0` |
| `2026-w51-it-de.text.md` | 51,071 | `58e5ffa916fcd06cad07c630bb2a7e0eb2bc068a9b7138e9c0b1fdf554685f63` |
| `ABSTRACT.txt` | 247 | `c1e516c237daaca96f36cf07806ed8895b796b9ced216960b69e16a576bbf6a1` |

Print PDF: JPEG passthrough + A4 × 150 PPI q80 (via `tools/run_build.py` /
`tools/jpeg_passthrough.py`); 335,063 B is 3.1% of the 10,981,099 B fat
render, well under the 1 MB target. Web PDF: via `tools/webpdf.py`, real
vector text layer (47,838 text bytes); `pdftotext` plain (47,838 B) and
`-layout` (105,397 B) are byte-identical between print and web PDFs.

Core reference: core print PDF `La-Lucerna-VOL8.pdf`, 10,973,810 B,
sha256 `a5f1560a6b6486067905c15860789840b0574a013431303209eda5140942132f`;
core text.md 45,580 B, sha256
`22e9312ea9b6a860ad9616190b16277dcde0783c004d23a7dff05a4f1e38f771`.

ABSTRACT.txt (German, single line, practice framing, no ASCII double
quotes): "La Lucerna italienische Wochenzeitung VOL.8: Dunesday im Kino,
teures Weihnachten, Sanremo 2027, die Serie A, Alex Fontanas X-Factor-Sieg
und das Haushaltsgesetz — 8 Seiten, Niveau A2–B2, 150 Übungen zu den Themen
dieser Woche mit Lösungen."

## 2. Specification

- 8 pages, 1950×2700 px, 4 columns; VOL.8.
- 150 exercises: by page P1 10 / P2 18 / P3 18 / P4 18 / P5 18 / P6 18 /
  P7 12 / P8 38. By level A2 46 / B1 71 / B2 33. By type: Vervollständige
  den Satz 62, Mehrfachauswahl 61, Wörter zuordnen 12, Sätze bilden 7,
  Richtig oder falsch 3, Finde den Fehler 4, Schreiben 1. Numbering
  sequential 1–150. Model text (P8, Kasten H) 87 words.
- P8 minimum answer font 9.75pt (same as core).
- P8 last key baseline: max key-line y1 = 1913.27pt = **2551.02px**
  (key 112, column 3 — the deepest key line; Q150's own line is at SVG
  y=2500.8), inside the 2560 guide. Footer text at y=2624 (expected).

## 3. Per-page contents

- **P1 PRIMA (A2, ex 1–10)** — Dunesday: Dune – Parte Tre + Avengers:
  Doomsday, same day (Italy Wed 16 Dec, US Fri 18 Dec); Özpetek's
  "Nella gioia e nel dolore" Thu 17 Dec; LA SETTIMANA GIORNO PER GIORNO;
  IN QUESTO NUMERO; QUIZ LAMPO (BLITZQUIZ).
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
  model text 87 words (Kasten H); RISPOSTE lines with German legend.

## 4. Translation pattern (fan-out)

- Type labels: Completa → "Vervollständige den Satz"; Scegli →
  "Mehrfachauswahl"; Abbina → "Wörter zuordnen"; Riordina → "Sätze
  bilden"; Vero o falso → "Richtig oder falsch"; Trova l'errore → "Finde
  den Fehler"; Scrittura → "Schreiben".
- Furniture: footer → "La Lucerna　ITALIENISCHE WOCHENZEITUNG　VOL.8
  TEXT AUF ITALIENISCH　ERKLÄRUNGEN AUF DEUTSCH"; page line → "Seite {n}
  von {total}"; gloss prefix "Nota — " → "Hinweis — ".
- Bands: German append (VITA　ALLTAG, CULTURA　KULTUR, SPORT　SPORT,
  GIOVANI　JUGEND, APPROFONDIMENTO　VERTIEFUNG, LINGUA　SPRACHE,
  VALUTAZIONE E RISPOSTE　TEST UND ANTWORTEN); band subs translated.
- Top strip: middle → "OGNI SETTIMANA IN ITALIANO　JEDE WOCHE AUF
  ITALIENISCH"; edition line → "ITALIEN-WOCHE　VOL.8　CINEMA　SANREMO
  NATALE"; left "VOL. 8　OTTAVA EDIZIONE" and right date strip stay Italian.
- Section heads get a German append; exercise bridges and P8 notes are
  German. Exceptions that stay Italian: conjugation meta-notes ("verb al
  <tense>, <person>: form"), "Soggetto + verbo …" formula labels,
  arithmetic notes ("36 − 33 = 3", "33 + 33 = 66").
- Stay Italian (width-forced bare box titles, W50 precedent): LA SETTIMANA
  IN CIFRE, LA FRASE PER RICORDARE, IN QUESTO NUMERO, IL PROGRAMMA, LA
  CLASSIFICA col-3 box, IL PIANO DELLA SETTIMANA, I GIOVANI IN NUMERI, LA
  STRADA DELLA MANOVRA, LEGGERE I NUMERI, I NUMERI DELLA MANOVRA,
  LO SAPEVI?, LA PAROLA, LETTERE DEI LETTORI, LA SETTIMANA, GIORNO PER
  GIORNO, LA PAROLA DELLA SETTIMANA, IL CINEMA DEL 17, I DUE FILM, P3
  heads, P7 grammar heads, P8 section heads, all captions, facts boxes,
  schedule table, chart inner text, article paragraphs, exercise bodies
  (cloze stems), keys, model text.
- LA TREGUA DI NATALE head stays Italian bare: the German append measures
  1819.5px at 28pt bold and would collide with the right-aligned date
  ("Dal 17–18 dicembre al 7 gennaio", 302.6px) on the same baseline.
- LA SETTIMANA subtitle quirk (W50 precedent): "Cosa succede, giorno per
  giorno" → "Woche　Cosa succede, giorno per giorno".
- Q150 rendering: the core renders the writing exercise in the P8 keys
  flow as "150. ✓ <note>"; the edition condition accepts both
  "Scrittura" and "Schreiben", so it renders "150. ✓ Mustertext in
  Kasten H (87 Wörter)" at SVG y=2500.8. The registry key stays German
  ("(offene Aufgabe, Mustertext unten)") — same as W50 it-de's text.md.

## 5. Sources

- Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-it/`
  (round-3 independent proofread FINAL, 0 issues). No core file modified.
- Reference (layout/translation patterns only):
  `/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-it-de/`
  (W50 KIT: p8 CLEAN keydiff=[150] adjudicated informational; Q150
  rendered with key, not ✓).
- Fact re-checks (round 1, 2026-12-07): Warner Bros./Legendary (Dune
  dates), Marvel/Disney (Avengers dates), Rai/Sanremo coverage (Feb 16–20,
  2027; De Martino; 23 Big + 1 Giovani winner; announcement Dec 11),
  X Factor coverage (Fontana, Dec 3, Jake La Furia, "Vivian"), Ballando
  coverage (Safroncik + Lini, Dec 5, 100 bonus points, final Dec 19),
  Serie A tables/results (Lazio 36, Roma/Inter/Milan 33; Bologna–Roma 1-0,
  Frosinone–Inter 4-4, Lazio–Atalanta 2-2, Milan–Parma 1-0,
  Juventus–Udinese 4-0; MD15/MD16 fixtures), Moretti film (Venice Sep 5,
  2026; cinemas Dec 3), Özpetek film (Dec 17), Chamber manovra dossier
  (6,558 amendments; ~€26bn; DPB by Oct 15; deficit 3.4% 2027; commission
  votes from Dec 3, closure by Dec 16). All dates verified with
  `date -d` (Europe/Rome).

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
  P1-quiz 2521/2540, P5-ex 2547/2580, P8-keys 2516/2552.
- `checks.py`: **PASS**. All 9 golden quotes at expected counts (incl.
  "il calendario è stretto" ×2 — the core's 3rd occurrence is the P7
  FRASI explanation, legitimately German in the fan-out); top strip ×1;
  footer "ITALIENISCHE WOCHENZEITUNG" ×8; TO-FILL 8; forbidden strings 0
  ("2026-w51", "W51", "cover", "TODO", "VOL.7", "SOP", "KIT");
  "Seite N von 8" ×1 each; CJK non-U+3000 = 0.
- `freeze.py baseline`: **8/8 SVGs byte-identical** (core rebuild reproduces
  shipped core SVGs; core integrity confirmed unchanged).
- `freeze.py diff` (core vs edition): P1 +28/−12, P2 +40/−28, P3 +38/−27,
  P4 +34/−22, P5 +35/−24, P6 +34/−23, P7 +55/−39, P8 +163/−155. Added
  CJK total 45, all U+3000 (layout separator in German-appended strings).
  Added Latin total 382 — every added string reviewed; all are German
  explanation-layer text (heads, bridges, glosses, instr labels, P8 notes,
  separators, footer/page lines); every removed string is the corresponding
  Italian explanation-layer string. No article text, key, body, caption,
  or model text changed.
- `p8.py extract`: **150/150** noted. `p8.py compare` vs core: **CLEAN**,
  missing=[] extra_count=0 uncertain=[] **keydiff=[]**.
- `occlusion_audit.py`: **0 flags** (edition), 0 flags (core), 0 NEW vs
  core; selftest OK.
- `spill_sweep.py`: **0 SPILL**, 71 OBSERVE — all ABOVE/BELOW/SIDE
  neighbours, benign.
- `boxtitle_check.py`: **0 DEFECT, 0 OBSERVE, 0 marginal** (24 titles,
  211 body lines).
- `measure_p8.py` (print PDF): P8 spans 375, **min font 9.75pt** (= core
  minimum, ≥9.75 required), max 34.50pt. P8 last key baseline 2551.02px,
  inside the 2560 guide. P8 max text y = 2628.51px (footer text, expected).
- D2 scan (`d2_scan_v2.py`, print PDF): space chars examined 6384,
  **min inter-ink gap across a space: 2.15pt**. DIFFERENT-FONT gap<1pt: 8
  — all 8 are byte-identical to the same scan run on the core print PDF
  (same pages, gaps, contexts): "→" arrow glyphs (CJK fallback font)
  abutting Newsreader ink in unchanged Italian content ("A2→B1",
  "A2→B2", "ampione→___", "resenze→", "rcoledì→___", "ale / ?→___").
  Inherited from the core, not fan-out defects; the true-ink occlusion
  audit is clean. DIFFERENT-FONT gap 1–2pt (marginal): 6 — same "→"
  phenomenon (4 as in the core, 2 new German-text arrows + the P8 legend
  "· ✓ ="), all positive gaps, visually verified on the cards.
  SAME-FONT gap<1pt: 29016 (kerning/quotes, e.g. UnifrakturMaguntia
  "La Lucerna", Newsreader "IL GIORNALE…" — adjudicated as kerning).
- `pdftotext`: print vs web **byte-identical** in plain mode (47,838 B)
  and `-layout` mode (105,397 B).
- Registry diff (core vs edition, stub-dump): 150/150, n/page/level/key
  identical; type counts identical; notes identical to core: 29, all
  intended Italian exceptions.
- Cards: all 8 visually inspected — clean, no overlaps, orphans, cut text.

## 8. Build log

- Translation applied 2026-12-07 (`apply_fanout_it_de.py`, scratch):
  count-asserted replacements; AST-level audit (removed == added string
  counts per file; level/key/body/match identical core vs edition except
  the single Q150 key).
- P8 note shortening: 15 German notes wrapped to 2 lines (first build:
  P8-keys FLOW OVERFLOW ×7, flow ending y=2595 vs bottom 2552); shortened
  to restore 1 line per key (see FIX-LOG.md). Rebuild: 0 overflow,
  P8-keys ends y=2531 (= core).
- Q150 ✓ fix: rendering condition extended to accept "Schreiben"
  (see FIX-LOG.md). Rebuild: only `p8-valutazione.svg` changed;
  P8-keys ends y=2516; Q150 line "150. ✓ Mustertext in Kasten H
  (87 Wörter)" at SVG y=2500.8.
- Render 2026-12-07 21:03:48–21:05:54Z under the render lock (claimed
  after 265s waiting; memory 2305 MB available). `render.py` → 8 cards +
  fat print PDF 10,981,099 B; `jpeg_passthrough.py` (A4 150 PPI q80) →
  slim print PDF 335,063 B; `webpdf.py` → web PDF 962,529 B. Lock
  released 21:05:54Z.
- Incidental: at ~21:09 a registry-dump attempt imported the edition
  content modules directly, which re-executed `run.py` in the edition
  dir and rewrote the 8 SVGs. Verified byte-identical to the build-copy
  (build3) SVGs (cmp, all 8 IDENTICAL) — the build is deterministic and
  no artifact changed. The registry comparison was then redone with the
  safe stub/runpy method in a scratch copy (see §7).

## 9. Proofread

Round 1 (self, 2026-12-07): see `proofread-round1.md`.

**Verdict: FINAL — 0 issues.**
