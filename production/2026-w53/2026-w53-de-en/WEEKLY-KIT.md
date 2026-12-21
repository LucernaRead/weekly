# WEEKLY-KIT — 2026-w53-de-en

German target, English reader explanations. Die Lucerna VOL.10,
week 28 December 2026–3 January 2027. Fan-out of FINAL core `core-de`
(independent proofread round 4, FINAL).

- Source core: `/home/hatch/workspace/weekly-git/production/2026-w53/core-de/`
  Core four SHA recomputed at start, all match core KIT §8:
  - text `4a2d001aa25a089023b79f84dbe7ff300118ce18c1c34dcfe34705ca25e76cea` 45,249 B
  - print `1fd0321b740509c5484196a0be937334e4f797861cdfb6c418ea6128c1834fcb` 642,022 B
  - web `bcec307289b085da0109e4fe798c421e0589bd4ccfac2b99dddf592f6e744c44` 328,233 B
  - ABSTRACT `f70b5c26f4d0eae1411c6328e20c1c2c03839838436d8902195c03f2586457e2` 314 B
- Reference edition: W52 `2026-w52-de-en` — furniture, badge, gloss
  prefix `Note — `, font layer (`_D5_READER = "latin"`, already latin
  in core svglib), PDF naming followed from it.
- This edition: 8 pages, 150 exercises (by page 10/18/18/18/18/18/12/38;
  A2 69 / B1 68 / B2 13), same numbering, keys and printed notes.
- Scratch/logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-de-en/`

## Translation conventions (explanation layer only)

Frozen byte-identical: German articles, exercise prompts/options/matching
words, keys AND notes, MUSTER text, captions, heads, box titles/items,
chart labels, table rows, P7 lesson paras/examples, clinic wrong/right
sentences, `label`/`invite`/reader letter, teaser, P8 writing prompt,
`— SEITE n —` separators, P8 keys header German part.

Translated (native English): bridges/glosses (German term kept,
explanation in English), vocab `words` lists (term kept, gloss in
English), P7 `tb` explanations after `=`, clinic notes, P7 intro at
y=262, `defer` (TO-FILL 8 marker verbatim inside), word-of-week
explanation, phrases second elements, masthead/tagline/top strip,
"More on page 3", "More on page 2.", BLITZQUIZ caption,
"Answers on page 8", "The data of the week", etvous ("And you? …
Write two sentences in German!"), instr + type labels, `Options:`.

- Type labels: Lückentext→Cloze, Multiple Choice→Multiple choice,
  Richtig oder falsch→True or false, Satzbau→Sentence building,
  Umschreiben→Rewrite, Wortpaare→Matching, Dialog→Dialogue,
  Schreiben→Writing.
- instr: Ergänzen→Fill in, Rechnen→Calculate, Entscheiden→Decide,
  Ordnen→Order, Ordnen Sie zu→Match them up, Umschreiben→Rewrite.
- Furniture: footer `Die Lucerna　GERMAN WEEKLY VOL.10　TEXT IN GERMAN
  EXPLANATIONS IN ENGLISH` + `Page {n} of {total}`; gloss prefix
  `Note — `; top strip `WÖCHENTLICH AUF DEUTSCH　ONE ISSUE A WEEK`;
  subtitle `GERMAN WEEKLY　VOL.10　WOMEN ON THE HILL`;
  tagline `TEXT IN GERMAN　EXPLANATIONS IN ENGLISH — THE EDITION FOR
  ENGLISH-SPEAKING READERS`; P8 band `ÜBUNGEN & ANTWORTEN　Exercises &
  answers` / `SCHLUSSTEST　Final test　Alle Antworten unten auf dieser
  Seite　All answers at the bottom of this page`; MUSTER label
  `MUSTER　Model text (100 words)`; ANTWORTEN header
  `ANTWORTEN　ALL ANSWERS WITH SHORT NOTES (PAGES 1–8)`.

Applied via scratch `map.json` (96 literal rules, 296 replacements) +
`apply_map.py` (two-phase: every count verified sequentially on
in-memory copies, abort writing nothing on mismatch; applied cleanly
first run). Build sources edited only via exec Python scripts.

## Build / reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-de-en
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # reg.json + 2026-w53-de-en.text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print PDF, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-fat> Die-Lucerna-VOL10-de-en.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> Die-Lucerna-VOL10-de-en.web.pdf
```

Render lock claimed atomically (mkdir + owner.txt `w53-de-en-builder`)
after contention retries, memory available 1,744,700 kB at claim
(≥500 MB gate), released after verifying own marker; foreign locks
never touched. Stale core PDFs/text copied with the core were moved
(not deleted) to scratch `stale-core/`.

## Measurements / gates (final build, 2026-12-21)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  Flow ends: P1-headline 1713, P1-quiz 2486, P2-ex 2278, P3-ex 2141,
  P4-ex 2347, P5-ex 2132 (col 2/3), P6-ex 2220, P7 col3 1543,
  P8-battery 1260, P8-keys 2171 (bottom 2560).
- verify.py rc=0: TOTAL 150, numbering continuous, SVGs byte-identical
  on re-run, SOP 1.1 style audit True, P7 verbatim ≥2 each (phrase 1
  = 3 incl. MUSTER), forbidden terms none, no CJK, headline 30/56,
  English footer + `Page N of 8` 8/8, top band no overlap, MUSTER
  label + 100 words, P8 min font 13.0 units = 9.75 pt.
- Registry vs core: n/page/level/key/note identical 150/150;
  **keydiff = []** (types differ legitimately by translated labels:
  Cloze 55 / Multiple choice 52 / Sentence building 13 / True or
  false 8 / Matching 12 / Dialogue 5 / Rewrite 4 / Writing 1).
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged.
- freeze.py diff core→edition: rc=0; added CJK = 6 chars, all U+3000
  fullwidth furniture separators, no CJK glyphs; 256 added Latin
  strings, all explanation-layer/furniture (bridges, glosses, instr
  labels, furniture), removed strings all German explanations/furniture.
- p8.py compare: **CLEAN**, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], **keydiff=[]** (note-set equal to core).
  P8 answer min font 9.75 pt; last answer baseline y=2553.86 SVG units
  (1915.39 pt; footer 2624), same as core.
- occlusion_audit.py: selftest OK (6 planted classes fired), **0 flags**.
- boxtitle_check.py: 28 titles, 228 body lines, 0 DEFECT / 0 OBSERVE.
  spill_sweep.py: 32 boxes, 0 SPILL / 88 OBSERVE (adjudicated non-spill).
- pdftotext print vs web: **byte-identical, 45,775 bytes each**
  (sha256 4734351d…; unchanged by JPEG passthrough; 10 TO-FILL markers).
  Both PDFs 8 pages, 1462.5×2025 pts.
- Print PDF flate_to_jpeg q80: 3,519,145 → 643,952 B, render
  mean-abs-diff worst page 0.000081, mean 0.000032 (≤0.0005 gate).
- Web PDF webpdf.py + flate_to_jpeg q80: 939,920 → 330,192 B, render
  mean-abs-diff worst page 0.000370, mean 0.000112 (≤0.0005).
  Text layer byte-identical to print.
- pdffonts web: Newsreader Regular/Bold/Italic + UnifrakturMaguntia +
  Noto Sans/Serif CJK SC subsets embedded (fullwidth separators only);
  reader layer Latin (Newsreader), no tofu seen on cards.
- 8 cards viewed in full: no overflow/overlap/footer intrusion;
  images and credits as core (P1 Berlin fireworks, P3 Sternsinger,
  P4 1907 ski jump, P7 reading room, P8 darts).
- Weekdays re-verified (`date -d`, Europe/Berlin): 28 Dec Mon,
  29 Dec Tue, 31 Dec Thu, 1 Jan Fri, 2 Jan Sat, 3 Jan Sun,
  5 Jan Tue, 6 Jan Wed, 8 Jan Fri — all as printed.

## Final files (SHA-256, lowercase)

- `2026-w53-de-en.text.md` — 44,688 B —
  `d7f1861212354a7b489b52089a6c5514974990166f611d4651aaeb5b2798da31`
- `Die-Lucerna-VOL10-de-en.pdf` (print, q80) — 643,952 B —
  `25f43afb8ae5a28ae57e61e2973759a7a858d40d67b8e3e4607eae92f3776223`
- `Die-Lucerna-VOL10-de-en.web.pdf` (web, q80) — 330,192 B —
  `afcc7273ac49fca89f1ab2e10c4ce297d633b493cd2ac1c02b14a26115c78b37`
- `ABSTRACT.txt` (English, one line, no ASCII double quotes) — 441 B —
  `7317d3be258aaf04ba9c0a86b53d2ca013ffd6fb3e8ace73fe95c16df1881589`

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
   the English defer line, verbatim).
9. [TO-FILL 9 · fällig 1. Januar] P6 — fireworks sales/PM values.

Grep-verified: text.md 10 (1,2,3,5,6,7,8,9 once each, 4 twice),
pdftotext 10. Nothing invented, no results pre-written.

## Proofread

proofread-round1.md: builder self-check (not FINAL). Fresh full
independent round still required before FINAL (SOP §8.4).
No insert/commit/push; index.json untouched.
