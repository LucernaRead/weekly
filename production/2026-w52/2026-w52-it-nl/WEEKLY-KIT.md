# WEEKLY-KIT — 2026-w52-it-nl

Italian-target edition for DUTCH readers. VOL.9, issue 21–27 December
2026. Fan-out of the Italian core (`core-it`, round-3 independent
proofread FINAL, zero findings). Target-language content (Italian
articles, headlines, exercises) is byte-identical to the core; the
explanation layer (glosses, exercise instructions, P8 answer notes)
is fully in Dutch. Built 2026-12-14; not published (no
insert/commit/push).

## 1. Files and hashes (final)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL9-it-nl.pdf` (print) | 433,386 | `6e6c0c943b4d47e5f4a7a574edb62fa6cd8d689b6cf4e5b2808be62de24c68d0` |
| `Lucerna-VOL9-it-nl.web.pdf` (web) | 363,317 | `51800324ad654f6a3e84c4a6b9996e0927a46a66f1c074cbdc6d996a95987e1b` |
| `2026-w52-it-nl.text.md` | 48,063 | `86fb6499ac3afff71feae125a02272cc173cc195a72db8d7785bad2fe32f6f5f` |
| `ABSTRACT.txt` | 287 | `e58f30ab54a713dff53c50732f7dc6eb2a9a5324ab13deaee68299bfe258c809` |

Print/web PDFs: `render.py` / `tools/webpdf.py`, then
`tools/flate_to_jpeg.py --quality 80` (print 1,384,012 → 433,386 B;
web 1,065,982 → 363,317 B; re-rendered 2026-12-14 fix takeover,
see FIX-LOG.md). Text layer byte-identical pre/post
compression; render mean-abs-diff vs fat PDF worst page print
0.000044, web 0.000311 (gate ≤0.0005, q80 kept). `pdftotext` print vs web
byte-identical plain (49,192 B) and `-layout` (106,995 B). Both
8 pages, 1462.5×2025 pt.

Core reference (re-verified at start, all match dispatch):
text 47,151 B `ea4a36942ae634ad2b442d0d15a8a26e2c95fb589307e03daf3531b82a97332b`;
print 428,296 B `83c8c4cae54be971976a5b1046be33df8517908ad6e1e517acbc2e14ff1440c4`;
web 358,207 B `59f8a14f653346fd7db5ae845ee3247192fb099557a2f8818fde989a9be2d32f`;
ABSTRACT 263 B `1e8f85c09390575be82e24333fce366715d6af0dec6cf3f1f0833a2de79aed07`.

ABSTRACT.txt (Dutch, single line, no ASCII double quotes): "La
Lucerna Italiaans weekblad VOL.9: de Supercoppa Inter–Lazio in San
Siro, panettone of pandoro, Kerstmis en Santo Stefano, de bioscoop
van 25 december, skiën in de avond en de begrotingswet — 8
pagina's, niveau A2–B2, 150 oefeningen bij de thema's van deze week
met antwoorden."

## 2. Specification

- 8 pages, 1950×2700 px, 4 columns; VOL.9.
- 150 exercises: by page P1 10 / P2 18 / P3 18 / P4 18 / P5 18 /
  P6 18 / P7 12 / P8 38. By level A2 46 / B1 71 / B2 33. By type:
  Vul de zin aan 62, Meerkeuze 61, Woorden koppelen 12, Zinnen
  vormen 7, Waar of niet waar 3, Vind de fout 4, Schrijven 1.
  Numbering sequential 1–150. Model text (P8, kader H) 95 words.
- P8 minimum answer font 9.75 pt (PyMuPDF spans, = core minimum).
- P8 last key baseline: max key-line origin 1902.30 pt =
  **2536.40 px** (key 37, column 1), inside the 2560 guide; keys
  flow ends y=2531 (bottom 2552).

## 3. Per-page contents

Same as core-it (see core WEEKLY-KIT §2): P1 Supercoppa Inter–Lazio
Tue 22 Dec 21:00 San Siro; P2 panettone/pandoro, schools, travel,
solstice; P3 three films 25 Dec, Sanremo 25 Campioni, presepi,
Vatican; P4 Serie A MD15, Champions MD6, ski nights 21/23 Dec,
Santo Stefano volleyball/basketball; P5 Google searches, books,
Ballando/X Factor; P6 manovra 2027 + standings chart; P7 futuro /
congiuntivo / periodo ipotetico, errori tipici, frasi, VOL.10
preview; P8 assessment 113–150 + all answers with Dutch notes.

## 4. Translation pattern (fan-out)

W51 it-nl conventions followed. Type labels: Completa → "Vul de zin
aan"; Scegli → "Meerkeuze"; Abbina → "Woorden koppelen"; Riordina →
"Zinnen vormen"; Vero o falso → "Waar of niet waar"; Trova l'errore
→ "Vind de fout"; Scrittura → "Schrijven" (P8 ✓-line condition
updated). Instr labels: Completa → "Invullen"; Abbina le parole →
"Woorden koppelen"; Riordina → "Zinnen vormen"; Correggi →
"Verbeter"; Scrivi → "Schrijven". Furniture: footer "La Lucerna
ITALIAANS WEEKBLAD VOL.9 Italiaanse tekst Uitleg in het
Nederlands"; page line "Pagina {n} van 8"; gloss prefix "Opmerking
— ". Bands get Dutch appends (VITA DAGELIJKS LEVEN, CULTURA
CULTUUR, SPORT SPORT, GIOVANI JONGEREN, APPROFONDIMENTO VERDIEPING,
LINGUA TAAL, VALUTAZIONE E RISPOSTE TOETS EN ANTWOORDEN); band subs
Italian + Dutch. ESERCIZI OEFENINGEN PAGINA N heads; bridges,
bylines, E TU? instructions, P7 quote glosses/error notes, P8 notes
Dutch. Stay Italian (W51 precedent): article/exercise bodies,
captions, facts boxes, schedule/chart inner text, P7 grammar
teaching paragraphs, exercise section heads, width-forced bare box
titles (LA SETTIMANA IN CIFRE, IN QUESTO NUMERO, IL PROGRAMMA, LA
CLASSIFICA…, IL PIANO DELLA SETTIMANA, I GIOVANI IN NUMERI, LA
STRADA DELLA MANOVRA, LEGGERE I NUMERI, I NUMERI DEL NATALE, LO
SAPEVI?, LA PAROLA, LETTERE DEI LETTORI, LA SETTIMANA/GIORNO PER
GIORNO, LA PAROLA DELLA SETTIMANA, LA FRASE PER RICORDARE),
formula notes "Soggetto + verbo…" and arithmetic notes.

## 5. Sources

Core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-it/`
(FINAL round 3). Trend: `hidden_files/w52/trend-it.md`. Reference:
W51 `2026-w51-it-nl` KIT (layout/translation patterns, furniture).
No core file modified; no new facts in the Dutch layer. Weekdays
re-verified `date -d` Europe/Rome.

## 6. TO-FILL — 11 markers, 7 items (all unfilled, same as core)

1. Supercoppa result/scorers/winner — P1 (after 22 Dec).
2. Dunesday bilancio — P1 + P3 ×2 (after 16 Dec data).
3. Serie A MD15 Monday results — P4 main + classifica note (14 Dec).
4. Serie A MD16 results 18–20 Dec — P4.
5. Alta Badia 21 Dec + 3Tre 23 Dec slalom results — P4.
6. Manovra committee/Camera votes, Senate schedule — P6.
7. Ballando winner (final 19 Dec) — P5.

Count verified: 11 in text.md and 11 in SVGs, same as core.

## 7. Gates — all pass

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE.
- `freeze.py baseline`: 8/8 core SVGs byte-identical; core
  integrity re-hash clean.
- `freeze.py diff` (rerun 2026-12-14 fix takeover): P1 +31/−17,
  P2 +41/−30, P3 +38/−29, P4 +36/−23, P5 +36/−28, P6 +34/−27,
  P7 +55/−42, P8 +172/−165 (strings,
  wrap-split). Added CJK total 37, all U+3000 separators. Every
  added/removed string adjudicated: Dutch explanation layer only;
  no article text, key, body, caption, or model text changed.
- `p8.py extract`: 150/150 noted. `p8.py compare`: CLEAN,
  missing=[] extra_count=0 keydiff=[].
- `occlusion_audit.py`: 0 flags, 0 NEW vs core (selftest fired).
- `boxtitle_check.py`: 24 titles, 205 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal.
- `spill_sweep.py`: 29 boxes, 78 candidates, 0 SPILL, 78 OBSERVE
  (benign neighbours).
- Registry diff vs core: 150/150, page/level identical, keydiff
  [150] only (translated open-task marker); notes changed 143/150
  (unchanged: formula ×5, arithmetic ×2).
- `pdftotext` print vs web byte-identical (plain + layout);
  flate text pre/post identical; render diff ≤0.0005 (see §1).
- Cards: all 8 visually inspected — clean after FIX-LOG fixes.
- Render under `render.lock.d` + memory gate (acquired 14:00Z
  avail 1236 MB; re-render 14:09Z avail 3138 MB; fix-takeover
  re-render acquired 20:07:34Z avail 981 MB, own lock only).

## 8. Reproduce

    cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-it-nl
    /home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
    /home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
    # render under render.lock.d + memory gate (available >= 500 MB)
    /home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
    /home/hatch/workspace/weekly-git/tools/venv/bin/python \
      /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL9-it-nl.web.pdf
    /home/hatch/workspace/weekly-git/tools/venv/bin/python \
      /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 \
      Lucerna-VOL9-it-nl.pdf <out>   # and likewise the web PDF

Translation map + apply script + gate logs:
`hidden_files/w52/scratch-fanout-it-nl/` (map.json, apply_map.py).

## 9. Proofread

Round 1 (builder self-check, 2026-12-14): see
`proofread-round1.md`. Three findings, all fixed (FIX-LOG.md).
Round 2 (independent, 2026-12-14): `proofread-round2-independent.md`,
NOT FINAL, 2 findings — P8 notes 89/125 Dutch deadline "vóór
31 december" for "entro il 31 dicembre", and stale §7 freeze
counts. Both fixed in the fix takeover (FIX-LOG.md): notes now
"uiterlijk op 31 december" (deadline sweep clean), §7 counts from
the takeover rerun, full gates rerun, re-rendered. Ready for a
fresh full independent proofread round; not FINAL.
