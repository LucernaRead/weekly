# WEEKLY-KIT — 2026-w53-de-nl

German target, Dutch reader explanations. Die Lucerna VOL.10,
week 28 December 2026–3 January 2027. Fan-out of FINAL core `core-de`
(independent proofread round 4, FINAL).

- Source core: `/home/hatch/workspace/weekly-git/production/2026-w53/core-de/`
  Core four SHA recomputed at start, all match core KIT §8:
  - text `4a2d001aa25a089023b79f84dbe7ff300118ce18c1c34dcfe34705ca25e76cea` 45,249 B
  - print `1fd0321b740509c5484196a0be937334e4f797861cdfb6c418ea6128c1834fcb` 642,022 B
  - web `bcec307289b085da0109e4fe798c421e0589bd4ccfac2b99dddf592f6e744c44` 328,233 B
  - ABSTRACT `f70b5c26f4d0eae1411c6328e20c1c2c03839838436d8902195c03f2586457e2` 314 B
- Reference editions: W53 `2026-w53-de-en` (same German core, explanation-
  layer scope, build/gates layout) and W52 `2026-w52-de-nl` (Dutch
  furniture, gloss prefix `Uitleg — `, `Pagina N van 8`, type/instr labels).
  Furniture cross-checked with `tools/tables.py furniture nl --target de
  --week 2026-w53` (badge/footer/page_line/gloss_prefix match verbatim).
- This edition: 8 pages, 150 exercises (by page 10/18/18/18/18/18/12/38;
  A2 69 / B1 68 / B2 13), same numbering, keys and printed notes.
- Scratch/logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-de-nl/`
- Excerpt seed: de family already seeded by de-en first publication
  (publisher verifies verbatim against de-en.md, exercises=150); this
  builder does not publish.

## Translation conventions (explanation layer only)

Frozen byte-identical: German articles, exercise prompts/options/matching
words, keys AND notes, MUSTER text, captions, heads, box titles/items,
chart labels, table rows, P7 lesson paras/examples, clinic wrong/right
sentences, `label`/`invite`/reader letter, teaser, P8 writing prompt,
`— SEITE n —` separators, P8 keys header German part. No translation-
exercise key exception was needed (keydiff=[]).

Translated (native Dutch): bridges/glosses (German term kept,
explanation in Dutch), vocab `words` lists (term kept, gloss in Dutch),
P7 `tb` explanations after `=`, clinic notes, P7 intro at y=262,
`defer` (TO-FILL 8 marker verbatim inside), word-of-week explanation,
phrases second elements, masthead/tagline/top strip,
"Meer hierover op pagina 3", "Meer hierover op pagina 2.",
BLITZQUIZ caption, "Antwoorden op pagina 8", "De cijfers van de week",
etvous ("En u? … Schrijft u twee zinnen in het Duits!"),
instr + type labels, `Opties:`.

- Type labels: Lückentext→Invuloefening, Multiple Choice→Meerkeuze,
  Richtig oder falsch→Juist of onjuist, Satzbau→Zinnen bouwen,
  Umschreiben→Herschrijven, Wortpaare→Woorden koppelen,
  Dialog→Dialoog, Schreiben→Schrijven.
- instr: Ergänzen→Vul in, Rechnen→Bereken, Entscheiden→Beslis,
  Ordnen→Orden, Ordnen Sie zu→Koppel de woorden, Umschreiben→Herschrijf.
- Furniture: footer `Die Lucerna　DUITS WEEKBLAD VOL.10　TEKSTEN IN HET DUITS
  UITLEG IN HET NEDERLANDS` + `Pagina {n} van {total}`; gloss prefix
  `Uitleg — `; top strip `WÖCHENTLICH AUF DEUTSCH　ELKE WEEK EEN NUMMER`;
  subtitle `DUITS WEEKBLAD　VOL.10　VROUWEN OP DE SCHANS`;
  tagline/badge `TEKSTEN IN HET DUITS　UITLEG IN HET NEDERLANDS — DE EDITIE
  VOOR NEDERLANDSTALIGE LEZERS`; P8 band `ÜBUNGEN & ANTWORTEN　Oefeningen en
  antwoorden` / `SCHLUSSTEST　Eindtoets　Alle Antworten unten auf dieser
  Seite　Alle antwoorden onderaan deze pagina`; MUSTER label
  `MUSTER　Modeltekst (100 woorden)`; ANTWORTEN header
  `ANTWORTEN　ALLE ANTWOORDEN MET KORTE UITLEG (PAGINA'S 1–8)`.

Applied via scratch `map.json` (98 literal rules, 306 replacements) +
`apply_map.py` (two-phase: every count verified sequentially on
in-memory copies, abort writing nothing on mismatch; applied cleanly
first run). Build sources edited only via exec Python scripts.

## Build / reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-de-nl
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # reg.json + 2026-w53-de-nl.text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print PDF, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-fat> Die-Lucerna-VOL10-de-nl.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> Die-Lucerna-VOL10-de-nl.web.pdf
```

Render lock claimed atomically (mkdir + owner.txt `w53-de-nl-builder`,
first try), memory available 785,880 kB at claim (≥500 MB gate),
released after verifying own marker; foreign locks never touched.
Stale core PDFs/text copied with the core were moved (not deleted)
to scratch `stale-core/`.

## Measurements / gates (final build, 2026-12-21)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  Flow ends: P1-headline 1713, P1-quiz 2486, P2-feature 1404,
  P2-ex 2278, P3-ex 2141, P4-ex 2347, P5-ex 2132 (col 2/3),
  P6-ex 2220, P7 col3 1543, P8-battery 1260, P8-keys 2171 (bottom 2560).
- verify.py rc=0: TOTAL 150, by page 10/18/18/18/18/18/12/38, levels
  A2 69 / B1 68 / B2 13, types Invuloefening 55 / Meerkeuze 52 /
  Zinnen bouwen 13 / Juist of onjuist 8 / Woorden koppelen 12 /
  Dialoog 5 / Herschrijven 4 / Schrijven 1, numbering continuous,
  SVGs byte-identical on re-run, SOP 1.1 style audit True, P7 verbatim
  ≥2 each (phrase 1 = 3 incl. MUSTER), forbidden terms none, no CJK,
  headline 30/56, Dutch footer + `Pagina N van 8` 8/8, top band no
  overlap, MUSTER label + 100 words, P8 min font 13.0 units = 9.75 pt,
  chart bars 385/308/287 and 556/584, arithmetic lines as core.
- Registry vs core: n/page/level/key/note identical 150/150;
  **keydiff = []** (types differ legitimately by translated labels).
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged.
- freeze.py diff core→edition: rc=0; added CJK = 6 chars, all U+3000
  fullwidth furniture separators, no CJK glyphs; 261 added Latin
  strings, all explanation-layer/furniture (bridges, glosses, instr
  labels, furniture), removed strings all German explanations/furniture.
- p8.py compare: **CLEAN**, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], **keydiff=[]** (note-set equal to core).
  P8 answer min font 9.75 pt; last answer baseline y=2553.86 SVG units
  (footer 2624), same as core.
- occlusion_audit.py: selftest OK (6 planted classes fired), **0 flags**.
- boxtitle_check.py: 28 titles, 231 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. spill_sweep.py: 32 boxes, 0 SPILL / 87 OBSERVE
  (adjudicated non-spill).
- style_check.py rc=0: 8 pages, P8 min font 9.75 pt, paper #fbfaf6,
  badges 141 (A2 66 / B1 62 / B2 13), no badge mismatches, no CJK;
  fills outside palette are the inherited core moth/chart colours.
- pdf_edge_scan.py rc=0: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web: **byte-identical, 46,114 bytes each**
  (sha256 fbbf57af…; unchanged by JPEG passthrough; 10 TO-FILL markers).
  Both PDFs 8 pages, 1462.5×2025 pts.
- Print PDF flate_to_jpeg q80: 3,517,356 → 642,163 B, render
  mean-abs-diff worst page 0.000087, mean 0.000019 (≤0.0005 gate).
- Web PDF webpdf.py + flate_to_jpeg q80: 938,147 → 328,419 B, render
  mean-abs-diff worst page 0.000370, mean 0.000112 (≤0.0005).
  Text layer byte-identical to print.
- pdffonts print+web: all embedded/subset/unicode; Newsreader
  Regular/Bold/Italic + UnifrakturMaguntia + Noto Sans/Serif CJK SC
  subsets (fullwidth separators only); reader layer Latin (Newsreader),
  no tofu seen on cards.
- 8 cards viewed in full: no overflow/overlap/footer intrusion;
  images and credits as core (P1 Berlin fireworks, P3 Sternsinger,
  P4 1907 ski jump, P7 reading room, P8 darts); captions match images.
- Weekdays re-verified (`date -d`, Europe/Berlin): 28 Dec Mon,
  29 Dec Tue, 31 Dec Thu, 1 Jan Fri, 2 Jan Sat, 3 Jan Sun,
  5 Jan Tue, 6 Jan Wed, 8 Jan Fri — all as printed.

## Final files (SHA-256, lowercase)

- `2026-w53-de-nl.text.md` — 45,023 B —
  `55d5361142ffac8faf9ded2f9318b13e5bd7c384c5c97f3c3acb9b957a6465f1`
- `Die-Lucerna-VOL10-de-nl.pdf` (print, q80) — 642,163 B —
  `ee454fe9a4ba584dfe6d16c800e2615619e7180ef57a8f0932cd3b52ccfbe370`
- `Die-Lucerna-VOL10-de-nl.web.pdf` (web, q80) — 328,419 B —
  `2501b026dd471673da716280e7a6cc733eb4ac36c4134d645de2a56309ee40da`
- `ABSTRACT.txt` (Dutch, one line, no ASCII double quotes) — 465 B —
  `d1dc4448eb52b5ea521b72e222a108b06dd9705bdeb5d2a2d233342781f9c5d4`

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
   the Dutch defer line, verbatim).
9. [TO-FILL 9 · fällig 1. Januar] P6 — fireworks sales/PM values.

Grep-verified: text.md 10 (1,2,3,5,6,7,8,9 once each, 4 twice),
pdftotext 10. Nothing invented, no results pre-written.

## Proofread

proofread-round1.md: builder self-check (not FINAL). Fresh full
independent round still required before FINAL (SOP §8.4).
No insert/commit/push; index.json untouched.
