# WEEKLY-KIT — 2026-w53-de-it

German target, Italian reader explanations. Die Lucerna VOL.10,
week 28 December 2026–3 January 2027. Fan-out of FINAL core `core-de`
(independent proofread round 4, FINAL).

- Source core: `/home/hatch/workspace/weekly-git/production/2026-w53/core-de/`
  Core four SHA recomputed at start, all match core KIT §8:
  - text `4a2d001aa25a089023b79f84dbe7ff300118ce18c1c34dcfe34705ca25e76cea` 45,249 B
  - print `1fd0321b740509c5484196a0be937334e4f797861cdfb6c418ea6128c1834fcb` 642,022 B
  - web `bcec307289b085da0109e4fe798c421e0589bd4ccfac2b99dddf592f6e744c44` 328,233 B
  - ABSTRACT `f70b5c26f4d0eae1411c6328e20c1c2c03839838436d8902195c03f2586457e2` 314 B
- Reference editions: W53 `2026-w53-de-en` (explanation-layer scope,
  Build/Measurements; changed-line counts vs core identical per file),
  W52 `2026-w52-de-it` (Italian furniture, gloss prefix `Nota — `,
  type/instr labels, etvous formal Lei, PDF naming).
- This edition: 8 pages, 150 exercises (by page 10/18/18/18/18/18/12/38;
  A2 69 / B1 68 / B2 13), same numbering, keys and printed notes.
- Scratch/logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-de-it/`

## Translation conventions (explanation layer only)

Frozen byte-identical: German articles, exercise prompts/options/matching
words, keys AND notes, MUSTER text, captions, heads, box titles/items,
chart labels, table rows, P7 lesson paras/examples, clinic wrong/right
sentences, `label`/`invite`/reader letter, teaser, P8 writing prompt,
`— SEITE n —` separators, P8 keys header German part.

Translated (native Italian): bridges/glosses (German term kept,
explanation in Italian), vocab `words` lists, P7 `tb` explanations after
`=`, clinic notes, P7 intro at y=262, `defer` (TO-FILL 8 marker verbatim
inside), word-of-week explanation, phrases second elements,
masthead/tagline/top strip, "Continua a pagina 3", "Continua a pagina 2.",
BLITZQUIZ caption, "Risposte a pagina 8", "I dati della settimana",
etvous ("E Lei? … Scriva due frasi in tedesco!"), instr + type labels,
`Scelte:`.

- Type labels: Lückentext→Cloze, Multiple Choice→Scelta multipla,
  Richtig oder falsch→Vero o falso, Satzbau→Costruzione di frasi,
  Umschreiben→Riscrittura, Wortpaare→Abbinamento, Dialog→Dialogo,
  Schreiben→Scrittura.
- instr: Ergänzen→Completa, Rechnen→Calcola, Entscheiden→Decidi,
  Ordnen→Ordina, Ordnen Sie zu→Abbina, Umschreiben→Riscrivi.
- Furniture: footer `Die Lucerna　SETTIMANALE TEDESCO VOL.10　TESTI IN
  TEDESCO　SPIEGAZIONI IN ITALIANO` + `Pagina {n} di {total}`; gloss
  prefix `Nota — `; top strip `WÖCHENTLICH AUF DEUTSCH　OGNI SETTIMANA`;
  subtitle `SETTIMANALE TEDESCO　VOL.10　LE DONNE SUL TRAMPOLINO`;
  tagline `TESTI IN TEDESCO　SPIEGAZIONI IN ITALIANO — L’EDIZIONE PER I
  LETTORI ITALIANI`; P8 band `ÜBUNGEN & ANTWORTEN　Esercizi e risposte` /
  `SCHLUSSTEST　Test finale　Alle Antworten unten auf dieser Seite　Tutte
  le risposte in fondo a questa pagina`; MUSTER label `MUSTER　Testo
  modello (100 parole)`; ANTWORTEN header `ANTWORTEN　TUTTE LE RISPOSTE
  CON BREVI NOTE (PAGINE 1–8)`.

Applied via scratch `map.json` (99 literal rules, 297 replacements) +
`apply_map.py` (two-phase: every count verified sequentially on
in-memory copies, abort writing nothing on mismatch; applied cleanly
first run; two later self-proofread fixes folded back into the map so
it reproduces the final text). Build sources edited only via exec
Python scripts. One core string sharing wording with a phrase gloss
(P2 fact box "Geschäfte machen früher zu.") was protected by a
context-anchored rule and stays German.

## Build / reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-de-it
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # reg.json + 2026-w53-de-it.text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print PDF, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-fat> Die-Lucerna-VOL10-de-it.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> Die-Lucerna-VOL10-de-it.web.pdf
```

Render lock claimed atomically (mkdir + owner.txt `w53-de-it-builder`)
on first try both renders, memory available 1,630,792 kB / 1,686,840 kB
at claim (≥500 MB gate), released after verifying own marker; foreign
locks never touched. Stale core PDFs/text/proofreads copied with the
core were moved (not deleted) to scratch `stale-core/`.

## Measurements / gates (final build after round-3 fix, 2026-12-21; see FIX-round3.md)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  Flow ends: P1-headline 1713, P1-quiz 2486, P2-ex 2247, P3-ex 2141,
  P4-ex 2347, P5-ex 2132 (col 2/3), P6-ex 2220, P7 col3 1513.5,
  P8-battery 1260, P8-keys 2171 (bottom 2560).
- verify.py rc=0: TOTAL 150, numbering continuous, SVGs byte-identical
  on re-run, SOP 1.1 style audit True, P7 verbatim ≥2 each (phrase 1
  = 3 incl. MUSTER), forbidden terms none, no CJK, headline 30/56,
  Italian footer + `Pagina N di 8` 8/8, top band no overlap (751..1199),
  edition line width 1196.0 < 1774, MUSTER label + 100 words, P8 min
  font 13.0 units = 9.75 pt.
- Registry vs core: n/page/level/key/note identical 150/150,
  non-type diffs 0 (types differ legitimately by translated labels:
  Cloze 55 / Scelta multipla 52 / Costruzione di frasi 13 /
  Abbinamento 12 / Vero o falso 8 / Dialogo 5 / Riscrittura 4 /
  Scrittura 1).
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged.
- freeze.py diff core→edition: rc=0; added CJK = 6 chars, all U+3000
  fullwidth furniture separators, no CJK glyphs; 259 added Latin
  strings, all explanation-layer/furniture, removed strings all German
  explanations/furniture.
- p8.py compare: **CLEAN**, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], **keydiff=[]** (note-set equal to core).
  P8 answer min font 9.75 pt; last answer baseline y=2553.86 SVG units
  (1915.39 pt; footer 2624), same as core.
- occlusion_audit.py: selftest OK (6 planted classes fired), **0 flags**
  (first run 1 LINEX on P7 — Italian toolbox wrapped 2 lines taller and
  the word box crossed the rule; two toolbox glosses shortened to core
  line count, rebuilt, 0 flags).
- boxtitle_check.py: 28 titles, 229 body lines, 0 DEFECT / 0 OBSERVE.
  spill_sweep.py: 32 boxes, 0 SPILL / 89 OBSERVE (adjudicated non-spill).
- pdftotext print vs web: **byte-identical, 46,221 bytes each**
  (unchanged by JPEG passthrough; 10 TO-FILL markers).
  Both PDFs 8 pages, 1462.5×2025 pts.
- Print PDF flate_to_jpeg q80: 3,518,980 → 643,787 B, render
  mean-abs-diff worst page 0.000081, mean 0.000032 (≤0.0005 gate).
- Web PDF webpdf.py + flate_to_jpeg q80: 939,747 → 330,019 B, render
  mean-abs-diff worst page 0.000370, mean 0.000112 (≤0.0005).
  Text layer byte-identical to print.
- pdffonts web: Newsreader Regular/Bold/Italic + UnifrakturMaguntia +
  Noto Sans/Serif CJK SC subsets embedded (fullwidth separators only);
  reader layer Latin (Newsreader), no tofu seen on cards.
- 8 cards viewed in full (P2 re-viewed after the etvous fix): no
  overflow/overlap/footer intrusion; images and credits as core
  (P1 Berlin fireworks, P3 Sternsinger, P4 1907 ski jump, P7 reading
  room, P8 darts).
- Weekdays re-verified (`date -d`, Europe/Berlin): 28 Dec Mon,
  29 Dec Tue, 31 Dec Thu, 1 Jan Fri, 2 Jan Sat, 3 Jan Sun,
  5 Jan Tue, 6 Jan Wed, 8 Jan Fri — all as printed.

## Final files (SHA-256, lowercase; after round-3 fix, 2026-12-21)

- `2026-w53-de-it.text.md` — 45,135 B —
  `f03849db89f6448ea11ee149165261e7900b1139b879aeff18bdceea99313a39`
- `Die-Lucerna-VOL10-de-it.pdf` (print, q80) — 643,787 B —
  `09d3a973f3681f935963b9e864fa71eccf0b2a1575f3a7f5bef1a938067034cc`
- `Die-Lucerna-VOL10-de-it.web.pdf` (web, q80) — 330,019 B —
  `ef8e6c1feab2a7a96ab69184abaad7cef1c36726692e9886b6c9c3bd327cfae0`
- `ABSTRACT.txt` (Italian, one line, no ASCII double quotes) — 479 B —
  `62567451660f4a109dc8c3f5801f17add8ca6192cff428edf026f8addb8fe008`

## TO-FILL (10 literal markers, carried verbatim from the core, 1:1 with core KIT §5)

1. [TO-FILL 1 · fällig 28. Dezember bis 3. Januar] P4 — Vierschanzentournee results.
2. [TO-FILL 2 · fällig 29. Dezember] P3 — Sternsinger actual participation.
3. [TO-FILL 3 · fällig 31. Dezember] P1 — Berlin "Yeah 27!" attendance.
4. [TO-FILL 4 · fällig 27. Dezember] P4 — darts German round-3 results;
   [TO-FILL 4 · fällig 3. Januar] P4 — darts final result (two markers).
5. [TO-FILL 5 · fällig 3. Januar] P3 — NEINhorn opening audience.
6. [TO-FILL 6 · fällig 31. Dezember] P4 — Silvesterlauf results.
7. [TO-FILL 7 · fällig 31. Dezember] P3 — Dinner for One ratings.
8. [TO-FILL 8 · fällig vor VOL.11] P7 — real reader letters (marker inside
   the Italian defer line, verbatim).
9. [TO-FILL 9 · fällig 1. Januar] P6 — fireworks sales/PM values.

Grep-verified: text.md 10 (1,2,3,5,6,7,8,9 once each, 4 twice),
pdftotext 10. Nothing invented, no results pre-written.

## Proofread

proofread-round1.md: builder self-check (not FINAL).
proofread-round2-independent.md: fresh independent round, NOT FINAL —
5 Italian-layer items (P7 intro semantics, SÄTZE subtitle agreement,
ABSTRACT article, clinic subtitle gender, P3 Kreide gloss).
FIX-round3.md (2026-12-21): all 5 fixed, whole edition re-rendered,
all gates re-run green (freeze core→edition added Latin 259; before→after
only P3/P7 strings changed; p8 CLEAN keydiff=[]; occlusion 0 flags;
boxtitle 28 titles/229 body lines 0 DEFECT; spill 0 SPILL; style_check
rc=0; pdf_edge_scan 0 TOUCH/0 NEAR; pdftotext print/web byte-identical
46,221 B; TO-FILL 10 unchanged; reg.json byte-identical; 8 cards viewed).
Fresh full independent round still required before FINAL (SOP §8.4).
No insert/commit/push; index.json untouched.
