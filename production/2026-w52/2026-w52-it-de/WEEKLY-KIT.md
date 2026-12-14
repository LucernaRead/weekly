# WEEKLY-KIT — 2026-w52-it-de

Italian-target edition for GERMAN readers. VOL.9, issue
2026-12-21–2026-12-27. Fan-out of the Italian core (`core-it`,
proofread-round3-independent FINAL, zero findings). Target-language
content (Italian articles, headlines, exercises, keys, captions) is
byte-identical to the core; the explanation layer (glosses, exercise
instructions, P8 answer notes, furniture, F-MAIL disclosure) is fully
in German, following the W51 it-de pattern. Built 2026-12-14,
self-proofread round 1 done; awaiting independent proofread.
NOT published (no insert/commit/push; index.json untouched).

## 1. Files and hashes (final)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL9-it-de.pdf` (print) | 436,427 | `9745460b63a208a81ba69c0a62e564b179293edd2c7d99a118b9357ccbb045dd` |
| `Lucerna-VOL9-it-de.web.pdf` (web) | 366,372 | `70f1555edd717a405cf85916532729d51f91ba6cac55ce9c341e849f53564d30` |
| `2026-w52-it-de.text.md` | 48,167 | `2c792af050c0db21dbecb25d2aac3a1c7e3892a8cb150b972de92f27696de6cb` |
| `ABSTRACT.txt` | 275 | `c09afc46c7caa26a1cb5900c9e74db633d410054a3f90e0460353be2998cf183` |

Print PDF: CairoSVG render 1,387,053 B, then tools/flate_to_jpeg.py
--quality 80 → 436,427 B (< 1 MB). Web PDF: tools/webpdf.py
1,069,037 B, then flate_to_jpeg q80 → 366,372 B, real vector text
layer. pdftotext plain (49,300 B) and -layout (105,276 B) are
byte-identical between print and web, and byte-identical pre/post
JPEG re-encode on both. Render mean-abs-diff fat vs slim, worst page:
print 0.000044, web 0.000311 (gate ≤ 0.0005). Both PDFs 8 pages,
1462.5×2025 pt.

Core reference (re-verified at start, matched dispatch exactly):
text 47,151 B `ea4a36942ae634ad2b442d0d15a8a26e2c95fb589307e03daf3531b82a97332b`;
print 428,296 B `83c8c4cae54be971976a5b1046be33df8517908ad6e1e517acbc2e14ff1440c4`;
web 358,207 B `59f8a14f653346fd7db5ae845ee3247192fb099557a2f8818fde989a9be2d32f`;
ABSTRACT 263 B `1e8f85c09390575be82e24333fce366715d6af0dec6cf3f1f0833a2de79aed07`.

ABSTRACT.txt (German, single line, no ASCII double quotes):
"La Lucerna italienische Wochenzeitung VOL.9: Supercoppa
Inter–Lazio in San Siro, Panettone oder Pandoro, Weihnachten und
Stephanstag, Kino am 25. Dezember, Nachtslalom und
Haushaltsgesetz — 8 Seiten, Niveau A2–B2, 150 Übungen zu den
Themen dieser Woche mit Lösungen."

## 2. Specification

- 8 pages, 1950×2700 px, 4 columns; VOL.9.
- 150 exercises: by page P1 10 / P2 18 / P3 18 / P4 18 / P5 18 /
  P6 18 / P7 12 / P8 38. By level A2 46 / B1 71 / B2 33. By type:
  Vervollständige den Satz 62, Mehrfachauswahl 61, Wörter zuordnen
  12, Sätze bilden 7, Richtig oder falsch 3, Finde den Fehler 4,
  Schreiben 1. Numbering sequential 1–150. P8 model text 95 words.
- P8 minimum answer font 9.75 pt (PyMuPDF spans, 371 spans, max
  34.5 pt), same as core.
- P8 deepest key-line baseline 1902.30 pt = 2536.40 px (Q37, column
  1), inside the 2560 guide and above the footer line; Q150 line
  baseline 1875.60 pt = 2500.80 px. Keys flow ends y=2516/2552.
- Weekdays verified with date -d (Europe/Rome): 21 Mon, 22 Tue,
  23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun Dec 2026; 28 Mon, 31 Thu
  Dec; 1 Fri, 2 Sat, 6 Wed, 7 Thu, 8 Fri Jan 2027.

## 3. Per-page contents (core content unchanged)

- **P1 PRIMA (A2, ex 1–10)** — Supercoppa Inter–Lazio Tue 22 Dec
  21:00 San Siro, single-match final; week calendar; contents;
  word «la finale secca»; Christmas cinema; IN BREVE; QUIZ LAMPO
  (BLITZQUIZ).
- **P2 VITA/ALLTAG (A2, ex 11–28)** — panettone 42,0 % vs pandoro
  38,8 %, spending €181,60, school holidays, travel/strike ban,
  Vigilia/avanzi, markets, winter solstice box.
- **P3 CULTURA/KULTUR (A2→B1, ex 29–46)** — three films Fri 25 Dec,
  Dunesday bilancio TO-FILL, Sanremo 25 Campioni, living
  nativities Greccio/Matera, Vatican schedule, Gubbio tree.
- **P4 SPORT (B1, ex 47–64)** — Lazio 39 top, derby 2–1, MD15/MD16,
  Champions MD6, Alta Badia + 3Tre night slaloms, Santo Stefano
  volleyball/basketball, standings box, week schedule table.
- **P5 GIOVANI/JUGEND (B1, ex 65–82)** — Google «Un anno di
  ricerche» («Cosa vuol dire six seven», growth-not-volume),
  Sinner, Christmas books, Sanremo Giovani, Ballando TO-FILL,
  X Factor.
- **P6 APPROFONDIMENTO/VERTIEFUNG (B2, ex 83–100)** — manovra 2027
  (~€26bn, 157 articles, ~6.558 amendments, deadline 31 Dec),
  real-data standings chart, Christmas numbers box.
- **P7 LINGUA/SPRACHE (A2–B2, ex 101–112)** — futuro semplice /
  congiuntivo / periodo ipotetico; ERRORI TIPICI (FEHLER); LA
  PAROLA; LETTERE DEI LETTORI (editor example + German disclosure);
  FRASI DELLA SETTIMANA (SÄTZE DER WOCHE); VOL.10 preview.
- **P8 VALUTAZIONE E RISPOSTE / TEST UND ANTWORTEN (ex 113–150)**
  — 38 exercises + all answers with German notes, SEITE separators;
  Q150 renders "150. ✓ Mustertext in Kasten H (95 Wörter)".

## 4. Translation pattern (fan-out)

- Count-asserted literal map (scratch map.json, 236 entries) applied
  by apply_map.py after verifying every count on in-memory copies;
  no edition .py source was hand-edited.
- Type labels: Completa → "Vervollständige den Satz"; Scegli →
  "Mehrfachauswahl"; Abbina → "Wörter zuordnen"; Riordina → "Sätze
  bilden"; Vero o falso → "Richtig oder falsch"; Trova l'errore →
  "Finde den Fehler"; Scrittura → "Schreiben". Instruction labels:
  Einsetzen / Sätze bilden / Korrigiere / Schreiben / Richtig oder
  falsch / Wörter zuordnen.
- Furniture: footer "La Lucerna　ITALIENISCHE WOCHENZEITUNG　VOL.9
  TEXT AUF ITALIENISCH　ERKLÄRUNGEN AUF DEUTSCH"; page line "Seite
  {n} von 8"; gloss prefix "Hinweis — "; edition line "ITALIEN-
  WOCHE　VOL.9　SUPERCOPPA　NATALE　CINEMA"; top strip append "JEDE
  WOCHE AUF ITALIENISCH".
- Bands get a German append (VITA　ALLTAG, CULTURA　KULTUR, SPORT
  SPORT, GIOVANI　JUGEND, APPROFONDIMENTO　VERTIEFUNG, LINGUA
  SPRACHE, VALUTAZIONE E RISPOSTE　TEST UND ANTWORTEN); band subs
  append the German translation. Section heads get a German append
  where width allows (LA NOTIZIA　TITELTHEMA, CHI VINCE?　WER
  GEWINNT?, ADESSO TU　ÜBE JETZT, IN BREVE　KURZ GEMELDET, QUIZ
  LAMPO　BLITZQUIZ, E TU?　UND DU?, ESERCIZI　ÜBUNGEN SEITE n,
  ERRORI TIPICI　FEHLER, FRASI DELLA SETTIMANA　SÄTZE DER WOCHE,
  LA PROSSIMA SETTIMANA　NÄCHSTE WOCHE, solstice/programme/chart
  heads).
- Stay Italian (core / width-forced, W51 precedent): article text,
  headlines, exercise stems and options, keys, captions and credits,
  facts boxes, schedule table and chart inner text, model text,
  bylines, contents box, bare box titles (LA SETTIMANA IN CIFRE, LA
  FRASE PER RICORDARE, IN QUESTO NUMERO, IL PROGRAMMA, classifica
  box, IL PIANO DELLA SETTIMANA, I GIOVANI IN NUMERI, LA STRADA
  DELLA MANOVRA, LEGGERE I NUMERI, I NUMERI DEL NATALE, LO SAPEVI?,
  LA PAROLA, LETTERE DEI LETTORI, LA SETTIMANA GIORNO PER GIORNO,
  LA PAROLA DELLA SETTIMANA, IL CINEMA DI NATALE, P3/P7/P8 section
  heads, exercise section heads), golden quotes themselves (their
  explanations are German; "(Pagina n)" retained), E TU? Italian
  question (instruction German), reader-letter example (disclosure
  German), LA PAROLA definition (reference German).
- Answer notes: 121 of 150 German; 29 identical to core, all
  intended exceptions (conjugation meta-notes "verb al <tense>,
  <person>: form" and Italian example clauses, "Soggetto + verbo
  …" formula labels, arithmetic "39 − 34 = 5" / "34 + 34 = 68") —
  same adjudicated set as W51 it-de. Registry n/page/level/key
  identical to core except Q150 key (German).
- Fonts: svglib _D5_READER "latin" (German reader). pdffonts:
  Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC subsets
  (U+3000 separators and arrows only; no CJK text).

## 5. Sources

- Core: /home/hatch/workspace/weekly-git/production/2026-w52/core-it/
  (round-3 independent proofread FINAL, zero findings; trend and
  fact sources in core WEEKLY-KIT §4 and trend-it.md). No core file
  modified (freeze baseline re-hashed core SVGs unchanged).
- Reference pattern: 2026-w51/2026-w51-it-de WEEKLY-KIT.
- Dates/weekdays re-verified with date -d (Europe/Rome), see §2.
  No new facts introduced by the fan-out; German notes restate core
  facts only.

## 6. TO-FILL — 11 markers (all retained, unfilled)

| # | Item | Pages |
|---|---|---|
| 1 | Supercoppa result/scorers/winner (22 Dec) | P1 |
| 2 | Dunesday bilancio, presenze/incassi | P1, P3 (3 markers) |
| 3 | Serie A MD15 Monday 14 Dec + standings note | P4 |
| 4 | Serie A MD16 results 18–20 Dec | P4 |
| 5 | Alta Badia 21 Dec + 3Tre 23 Dec slalom results | P4 |
| 6 | Ballando con le Stelle winner (19 Dec) | P5 |
| 7 | Manovra committee/Camera votes, Senate schedule | P6 |

Marker count verified: SVGs P1:2, P3:3, P4:4, P5:1, P6:1 = 11;
text.md 11. Identical to core. No results invented.

## 7. Gates — all pass

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE.
  Flow ends: P1-quiz 2491/2540, P2-ex 2371/2580, P6-ex 2492/2580,
  P8-keys 2516/2552.
- freeze.py baseline: 8/8 SVGs byte-identical (core rebuild
  reproduces shipped core SVGs; core integrity re-hashed).
- freeze.py diff (core vs edition): P1 +29/−11, P2 +41/−27,
  P3 +38/−27, P4 +34/−21, P5 +36/−26, P6 +35/−23, P7 +54/−39,
  P8 +162/−151. Added CJK total 47, all U+3000. Every added string
  reviewed: all German explanation layer; every removed string is
  the corresponding Italian explanation-layer string. No article
  text, key, stem, caption or model text changed.
- p8.py extract: 150/150 noted. p8.py compare vs core: CLEAN,
  missing=[] extra_count=0 uncertain=[] keydiff=[].
- occlusion_audit.py: 0 flags edition, 0 core, 0 NEW vs core;
  selftest planted classes fired, clean controls silent.
- boxtitle_check.py: 24 titles, 204 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal.
- spill_sweep.py: 29 boxes, 80 candidates, 0 SPILL, 80 OBSERVE
  (neighbouring heads/boxes, benign).
- pdftotext print vs web byte-identical plain (49,300 B) and
  -layout (105,276 B); flate_to_jpeg text byte-identical pre/post
  both PDFs; render diff worst print 0.000044, web 0.000311.
- Registry diff vs core: 150/150; only Q150 key differs; 29 notes
  identical (intended exceptions, §4).
- Forbidden strings in text.md: no Nota —, Pagina n di 8, Italian
  type labels, W52/VOL.8/TODO/SOP/KIT (Vero o falso remains only
  inside Italian exercise stems, as in core).
- All 8 cards visually inspected: clean, no overlaps, orphans,
  clipped or struck-through text; German appends fit their bands
  and heads; P8 answers complete with Q150 ✓ line.

## 8. Build / reproduce

    cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-it-de
    /home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
    /home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
      # registry.json to scratch-fanout-it-de + 2026-w52-it-de.text.md
    # render under tools/render.lock.d + memory gate (available >= 500 MB;
    # this build waited 460 s for the lock, 1013 MB available at acquire)
    /home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
    /home/hatch/workspace/weekly-git/tools/venv/bin/python \
      /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL9-it-de.web.pdf
    /home/hatch/workspace/weekly-git/tools/venv/bin/python \
      /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 \
      <fat-print> Lucerna-VOL9-it-de.pdf   # and likewise the web PDF

Translation map and gate logs: scratch-fanout-it-de/ (map.json,
make_map.py, apply_map.py, build1.log, freeze-*.log/json,
p8-*.log/json, occlusion/boxtitle/spill logs, render.log,
registry.json). Copied core deliverables were moved to
scratch-fanout-it-de/core-copies/ (not deleted).

## 9. Proofread

Round 1 (self, 2026-12-14): see proofread-round1.md. Builder
self-check only — not FINAL; independent proofread still required.
