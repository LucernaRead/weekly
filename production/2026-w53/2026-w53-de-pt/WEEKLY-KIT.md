# WEEKLY-KIT — 2026-w53-de-pt

German target, Portuguese reader explanations (European Portuguese).
Die Lucerna VOL.10, week 28 December 2026–3 January 2027. Fan-out of
FINAL core `core-de` (independent proofread round 4, FINAL).
Builder self-proofread only (proofread-round1.md) — NOT FINAL; an
independent proofread round is still required before insert.

- Source core: `/home/hatch/workspace/weekly-git/production/2026-w53/core-de/`
  Core four SHA recomputed at start, all match core KIT §8:
  - text `4a2d001aa25a089023b79f84dbe7ff300118ce18c1c34dcfe34705ca25e76cea` 45,249 B
  - print `1fd0321b740509c5484196a0be937334e4f797861cdfb6c418ea6128c1834fcb` 642,022 B
  - web `bcec307289b085da0109e4fe798c421e0589bd4ccfac2b99dddf592f6e744c44` 328,233 B
  - ABSTRACT `f70b5c26f4d0eae1411c6328e20c1c2c03839838436d8902195c03f2586457e2` 314 B
- Reference editions: W52 `2026-w52-de-pt` (Portuguese furniture,
  gloss prefix `Nota — `, type/instr labels, ABSTRACT frame, VOL.9→10)
  and published W53 `2026-w53-de-en` (explanation-layer scope).
- Excerpt for insert: copy verbatim from published donor de-en
  frontmatter (exercises 150): "Am Montag springen die Frauen in
  Oberstdorf. Am 28. Dezember um 15.15 Uhr beginnt dort die
  Vierschanzentournee der Frauen — zum ersten Mal springen sie an
  allen vier Orten mit: Oberstdorf, Garmisch-Partenkirchen,
  Innsbruck und Bischofshofen."
- This edition: 8 pages, 150 exercises (by page 10/18/18/18/18/18/12/38;
  A2 69 / B1 68 / B2 13), same numbering, keys and printed notes.
- Scratch/logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-de-pt/`

## Translation conventions (explanation layer only)

Frozen byte-identical: German articles, exercise prompts/options/matching
words, keys AND notes, MUSTER text, captions, heads, box titles/items,
chart labels, table rows, P7 lesson paras/examples, clinic wrong/right
sentences, `label`/`invite`/reader letter, teaser, P8 writing prompt,
`— SEITE n —` separators, 10 TO-FILL markers 1:1.

Translated (native European Portuguese, reader addressed as "tu" in
UND SIE? boxes, as W52): bridges/glosses (German term kept),
vocab `words` lists, P7 `tb` explanations after `=`, clinic notes,
P7 intro, `defer` (TO-FILL 8 marker verbatim inside), word-of-week
explanation, phrases second elements, masthead/tagline/top strip,
"Mais na página 3/2.", BLITZQUIZ caption, "Respostas na página 8",
"Os dados da semana", etvous boxes, instr + type labels, `Opções:`.

- Type labels: Texto com lacunas 55 / Escolha múltipla 52 /
  Construção de frases 13 / Verdadeiro ou falso 8 / Ligar as
  palavras 12 / Reescrita 4 / Diálogo 5 / Redação 1.
- instr: Completa / Calcula / Decide / Ordena / Ligar as palavras /
  Reescreve.
- Furniture: footer `Die Lucerna　SEMANÁRIO ALEMÃO VOL.10　TEXTOS EM
  ALEMÃO　EXPLICAÇÕES EM PORTUGUÊS` + `Página {n} de 8`; gloss prefix
  `Nota — `; top strip `WÖCHENTLICH AUF DEUTSCH　UM NÚMERO POR
  SEMANA`; subtitle `SEMANÁRIO ALEMÃO　VOL.10　MULHERES NA RAMPA`;
  tagline `TEXTOS EM ALEMÃO　EXPLICAÇÕES EM PORTUGUÊS — A EDIÇÃO PARA
  OS LEITORES PORTUGUESES`; P8 band `ÜBUNGEN & ANTWORTEN　Exercícios
  e respostas` / `SCHLUSSTEST　Teste final　Alle Antworten unten auf
  dieser Seite　Todas as respostas no fim desta página`; MUSTER label
  `MUSTER　Texto modelo (100 palavras)`; ANTWORTEN header
  `ANTWORTEN　TODAS AS RESPOSTAS COM NOTAS CURTAS (PÁGINAS 1–8)`.

Applied via scratch `map.json` (98 literal rules, 297 replacements) +
`apply_map.py` (two-phase: every count verified sequentially on
in-memory copies, abort writing nothing on mismatch). One rule was
context-qualified before applying (`", "Geschäfte machen früher zu.",
"` — the bare phrase also occurs in frozen P2 article text).
Post-map scoped fix: P7 toolbox/defer/NOCH-EIN-WORT lines shortened
after occlusion flagged the word box crossing the SÄTZE rule
(2 LINEX/TEXTX flags → 0); see proofread-round1.md.
Build sources edited only via exec Python scripts.

## Build / reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-de-pt
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # reg.json + 2026-w53-de-pt.text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print PDF, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-fat> Die-Lucerna-VOL10-de-pt.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> Die-Lucerna-VOL10-de-pt.web.pdf
```

Render lock claimed atomically (mkdir + owner.txt `w53-de-pt builder`)
after contention polling, memory available 1,991,408 kB at claim
(≥500 MB gate), released after verifying own marker; foreign locks
never touched. Stale core PDFs/text/KIT/proofreads copied with the
core were moved (not deleted) to scratch `stale-core/`.

## Measurements / gates (final build, 2026-12-22)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  Flow ends: P1-headline 1713, P1-quiz 2486, P2-ex 2247, P3-ex 2141,
  P4-ex 2347, P5-ex 2132 (col 2/3), P6-ex 2220, P7 col3 1572.5,
  P8-battery 1260, P8-keys 2171 (bottom 2560).
- verify.py rc=0: TOTAL 150, numbering continuous, SVGs
  byte-identical on re-run, SOP 1.1 style audit True, P7 verbatim
  ≥2 each (phrase 1 = 3 incl. MUSTER), forbidden terms none, no CJK,
  headline 30/56, Portuguese footer + `Página N de 8` 8/8, top band
  no overlap, edition line width 1015.5 of 1774, MUSTER label +
  100 words, P8 min font 13.0 units = 9.75 pt floor True.
- Registry vs core: n/page/level/key/note identical 150/150,
  non-type diffs = 0 (types differ legitimately by translated labels).
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged.
- freeze.py diff core→edition: rc=0; added CJK = 5 chars, all U+3000
  fullwidth furniture separators, no CJK glyphs; 257 added Latin
  strings, all explanation-layer/furniture; removed strings all
  German explanations/furniture.
- p8.py compare: CLEAN, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], keydiff=[] (note-set equal to core).
  P8 answer min font 9.75 pt; last answer baseline y=2553.86 SVG
  units (footer 2624), same as core.
- occlusion_audit.py: selftest OK (6 planted classes fired),
  0 flags (after the P7 shortening above).
- boxtitle_check.py: 28 titles, 229 body lines, 0 DEFECT / 0 OBSERVE.
  spill_sweep.py: 32 boxes, 0 SPILL / 88 OBSERVE (adjudicated non-spill).
- .text.md internal-semantics grep (word-boundary serif/sans, colour
  codes, font names, SOP/proofread/lint/scratch): 0 hits.
- pdftotext print vs web: byte-identical, 46,167 bytes each;
  unchanged by JPEG passthrough; 10 TO-FILL markers in each.
  Both PDFs 8 pages, 1462.5×2025 pts.
- Print PDF flate_to_jpeg q80: 3,524,241 → 649,048 B, render
  mean-abs-diff at 100 dpi worst page 0.000087, mean 0.000019
  (≤0.0005 gate).
- Web PDF webpdf.py + flate_to_jpeg q80: 944,976 → 335,248 B, render
  mean-abs-diff worst page 0.000370, mean 0.000112 (≤0.0005).
  Text layer byte-identical to print.
- pdffonts web: Newsreader Regular/Bold/Italic + UnifrakturMaguntia +
  Noto Sans/Serif CJK SC subsets, all embedded/subset/unicode
  (fullwidth separators only); reader layer Latin (Newsreader).
- 8 cards viewed in full: no overflow/overlap/footer intrusion;
  images and credits as core (P1 Berlin fireworks, P3 Sternsinger,
  P4 1907 ski jump, P7 reading room, P8 darts).
- Weekdays re-verified (`date -d`, Europe/Berlin): 28 Dec Mon,
  29 Dec Tue, 31 Dec Thu, 1 Jan Fri, 2 Jan Sat, 3 Jan Sun,
  5 Jan Tue, 6 Jan Wed, 8 Jan Fri — all as printed.

## Final files (SHA-256, lowercase)

- `2026-w53-de-pt.text.md` — 45,079 B —
  `b791f0e69eff32bef31b33b46aea0bc4a6882768c2ce186cb5d956a69a481426`
- `Die-Lucerna-VOL10-de-pt.pdf` (print, q80) — 649,048 B —
  `51948c9b1efc5e428d9d90a0bf1fdea3860f2e8fa43978b1e36af6f3c740c713`
- `Die-Lucerna-VOL10-de-pt.web.pdf` (web, q80) — 335,248 B —
  `517cb49b3ad5bdaf108bb8ad4b5232187c59959ba029ca384f573c573abcb331`
- `ABSTRACT.txt` (Portuguese, one line, no ASCII double quotes) — 516 B —
  `40807edf155ea44b4c19e64e47b08231b7a067a9665fd351229a84e9581de392`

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
   the Portuguese defer line, verbatim).
9. [TO-FILL 9 · fällig 1. Januar] P6 — fireworks sales/PM values.

Grep-verified: text.md 10 (1,2,3,5,6,7,8,9 once each, 4 twice),
pdftotext 10. Nothing invented, no results pre-written.

## Proofread

proofread-round1.md: builder self-check (not FINAL). Fresh full
independent round still required before FINAL (SOP §8.4).
No insert/commit/push; index.json untouched.
