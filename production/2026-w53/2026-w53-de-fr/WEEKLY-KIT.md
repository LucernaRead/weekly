# WEEKLY-KIT — 2026-w53-de-fr

German target, French reader explanations. Die Lucerna VOL.10,
week 28 December 2026–3 January 2027. Fan-out of FINAL core `core-de`
(independent proofread round 4, FINAL).

- Source core: `/home/hatch/workspace/weekly-git/production/2026-w53/core-de/`
  Core four SHA recomputed at start, all match core KIT §8:
  - text `4a2d001aa25a089023b79f84dbe7ff300118ce18c1c34dcfe34705ca25e76cea` 45,249 B
  - print `1fd0321b740509c5484196a0be937334e4f797861cdfb6c418ea6128c1834fcb` 642,022 B
  - web `bcec307289b085da0109e4fe798c421e0589bd4ccfac2b99dddf592f6e744c44` 328,233 B
  - ABSTRACT `f70b5c26f4d0eae1411c6328e20c1c2c03839838436d8902195c03f2586457e2` 314 B
- Reference editions: W53 `2026-w53-de-en` (same family, frozen-layer
  boundary), W52 `2026-w52-de-fr` + W53 `2026-w53-ja-fr` (French
  furniture: HEBDO ALLEMAND, TEXTES EN ALLEMAND / EXPLICATIONS EN
  FRANÇAIS, Page N sur 8, Note — prefix).
- This edition: 8 pages, 150 exercises (by page 10/18/18/18/18/18/12/38;
  A2 69 / B1 68 / B2 13), same numbering, keys and printed notes.
- Scratch/logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-de-fr/`

## Translation conventions (explanation layer only)

Frozen byte-identical: German articles, exercise prompts/options/matching
words, keys AND notes, MUSTER text, captions, heads, box titles/items,
chart labels, table rows, P7 lesson paras/examples, clinic wrong/right
sentences, reader letter + invite, teaser, P8 writing prompt,
`— SEITE n —` separators, P8 keys header German part, TO-FILL markers.

Translated (native French): bridges/glosses (German term kept,
explanation in French), vocab word lists, P7 toolbox `=` explanations,
clinic notes, P7 intro, defer (TO-FILL 8 marker verbatim inside),
word-of-week explanation, phrases second elements, masthead/tagline/top
strip, "Plus à la page 3/2", BLITZQUIZ caption, "Réponses à la page 8",
"Les données de la semaine", et-vous boxes, instr + type labels,
`Choix :`.

- Type labels: Lückentext→Texte à trous, Multiple Choice→Choix
  multiple, Richtig oder falsch→Vrai ou faux, Satzbau→Construction de
  phrases, Umschreiben→Réécriture (type) / Reformulez (instr, split by
  context), Wortpaare→Appariement, Dialog→Dialogue, Schreiben→Rédaction.
- Instr: Ergänzen→Complétez, Rechnen→Calculez, Entscheiden→Décidez,
  Ordnen→Ordonnez, Ordnen Sie zu→Associez.
- Furniture: footer `Die Lucerna　HEBDO ALLEMAND VOL.10　TEXTES EN
  ALLEMAND　EXPLICATIONS EN FRANÇAIS` + `Page {n} sur {total}`; gloss
  prefix `Note — `; top strip `WÖCHENTLICH AUF DEUTSCH　CHAQUE SEMAINE`;
  subtitle `HEBDO ALLEMAND　VOL.10　LES FEMMES SUR LE TREMPLIN`;
  tagline `TEXTES EN ALLEMAND　EXPLICATIONS EN FRANÇAIS — L'ÉDITION
  POUR LES LECTEURS FRANCOPHONES`; P8 band `ÜBUNGEN & ANTWORTEN
  Exercices & réponses` / `SCHLUSSTEST　Test final　Alle Antworten
  unten auf dieser Seite　Toutes les réponses au bas de cette page`;
  MUSTER label `MUSTER　Texte modèle (100 mots)`; ANTWORTEN header
  `ANTWORTEN　TOUTES LES RÉPONSES AVEC DE COURTES EXPLICATIONS
  (PAGES 1–8)`.

Applied via scratch `map.json` (133 file-scoped literal rules, 298
replacements; counts derived from the AST literal diff core-de vs
de-en, every count verified sequentially on in-memory copies before
writing) + `apply_map.py` two-phase. Build sources edited only via
exec Python scripts (map + fix1–fix4: P7 defer/word lines shortened
after a LINEX flag; P3 gloss shortened to avoid a mid-word split of
Glücksbringer). Reader layer Latin (Newsreader), no CJK layer.

## Build / reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-de-fr
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # reg.json + 2026-w53-de-fr.text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print PDF, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-fat> Die-Lucerna-VOL10-de-fr.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> Die-Lucerna-VOL10-de-fr.web.pdf
```

Render lock claimed atomically (mkdir + owner.txt
`w53-de-fr-builder`), MemAvailable 1,267,756 kB at final claim
(≥500 MB gate), released after verifying own marker; foreign locks
never touched. Stale core PDFs/text/KIT/proofreads/gates moved (not
deleted) to scratch `stale-core/`.

## Measurements / gates (final build, 2026-12-21)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
- verify.py rc=0: TOTAL 150, numbering continuous, SVGs byte-identical
  on re-run, SOP 1.1 style audit True, P7 verbatim ≥2 each (phrase 1
  = 3 incl. MUSTER), forbidden terms none, no real CJK, headline 30/56,
  French footer + `Page N sur 8` 8/8, top band no overlap, edition line
  width 1147.5 / 1774, MUSTER label + 100 words, P8 min font 13.0
  units = 9.75 pt.
- Registry vs core: n/page/level/key/note identical 150/150
  (types differ legitimately by translated labels: Texte à trous 55 /
  Choix multiple 52 / Construction de phrases 13 / Appariement 12 /
  Vrai ou faux 8 / Dialogue 5 / Réécriture 4 / Rédaction 1).
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged.
- freeze.py diff core→edition: rc=0; added CJK = 6 chars, all U+3000
  fullwidth furniture separators, no CJK glyphs; 266 added Latin
  strings, all explanation-layer/furniture, removed strings all
  German explanations/furniture.
- p8.py compare: **CLEAN**, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], **keydiff=[]** (note-set equal to core).
  P8 answer min font 9.75 pt; last answer baseline y=2553.86 SVG units
  (footer 2624), same as core.
- occlusion_audit.py: selftest OK (6 planted classes fired), **0 flags**
  (after fix1/fix2 cleared 1 P7 LINEX).
- boxtitle_check.py: 28 titles, 235 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. spill_sweep.py: 32 boxes, 0 SPILL / 92 OBSERVE
  (adjudicated non-spill).
- pdftotext print vs web: **byte-identical, 46,650 bytes each**
  (unchanged by JPEG passthrough; 10 TO-FILL markers). Both PDFs
  8 pages, 1462.5×2025 pts.
- Print PDF flate_to_jpeg q80: 3,522,711 → 647,518 B, render
  mean-abs-diff worst page 0.000081, mean 0.000032 (≤0.0005 gate).
- Web PDF webpdf.py + flate_to_jpeg q80: 943,488 → 333,760 B, render
  mean-abs-diff worst page 0.000370, mean 0.000112 (≤0.0005).
  Text layer byte-identical to print.
- pdffonts web: Newsreader Regular/Bold/Italic + UnifrakturMaguntia +
  Noto Sans/Serif CJK SC subsets embedded (fullwidth separators only);
  reader layer Latin (Newsreader), no tofu seen on cards.
- 8 cards viewed in full (P3 re-viewed after fix3/fix4): no
  overflow/overlap/footer intrusion; images and credits as core
  (P1 Berlin fireworks, P3 Sternsinger, P4 1907 ski jump, P7 reading
  room, P8 darts).
- Weekdays re-verified (`date -d`, Europe/Berlin): 28 Dec Mon,
  29 Dec Tue, 30 Dec Wed, 31 Dec Thu, 1 Jan Fri, 2 Jan Sat,
  3 Jan Sun, 5 Jan Tue, 6 Jan Wed, 8 Jan Fri — all as printed.

## Final files (SHA-256, lowercase)

- `2026-w53-de-fr.text.md` — 45,561 B —
  `14119b65c7227ac34cee14f7e13d583aebecaa27a34110078fbaf4cc27c9e0b7`
- `Die-Lucerna-VOL10-de-fr.pdf` (print, q80) — 647,518 B —
  `0fa4910af22c6f9098195635a4e15c60051ed14ff21f8a9893fecd30b5db10f5`
- `Die-Lucerna-VOL10-de-fr.web.pdf` (web, q80) — 333,760 B —
  `9a853b803e5c637722b0b92856a5bbe824cf0de0438012721cbfc3f397e7c557`
- `ABSTRACT.txt` (French, one line, no ASCII double quotes) — 494 B —
  `bb969c171073facd294335abfe291f1663b9b42c32d71485b594911081c97593`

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
   the French defer line, verbatim).
9. [TO-FILL 9 · fällig 1. Januar] P6 — fireworks sales/PM values.

Grep-verified: text.md 10 (1,2,3,5,6,7,8,9 once each, 4 twice),
pdftotext 10. Nothing invented, no results pre-written.

## Proofread

proofread-round1.md: builder self-check (not FINAL). Fresh full
independent round still required before FINAL (SOP §8.4).
No insert/commit/push; index.json untouched.
