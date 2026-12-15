# WEEKLY-KIT — 2026-w52-de-nl

German target, Dutch reader explanations. Die Lucerna VOL.9,
week 21–27 December 2026. Fan-out of FINAL core `core-de`
(independent proofread round 4, FINAL). Takeover build: a previous
builder was killed by a restart drain after translating and passing
the mechanical gates in scratch; this builder verified the existing
progress, applied three Dutch fixes, rebuilt, re-ran all gates,
rendered under the shared lock and finished the deliverables.

- Source core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-de/`
  Core four SHA recomputed, all match core KIT §7 / round-4 report:
  - text `e27a13ed94e0345bae5d9cda3cc24cf24700fd57c593828e15cc60acea6688b3` 44,627 B
  - print `bd8ed9bc25dba0986ffa5af7bb1018a936f36d15c6c0adde4d206ef83833011a` 602,160 B
  - web `bdc708144bc23037cc1ee97a1b94b7b764a1b00280e4288c34c5f30a78527974` 312,986 B
  - ABSTRACT `4ba68580fa49c55ec44aacae436c970ce7bb1a26896cddce09bf80562f92cb71` 295 B
- Reference editions: W52 `2026-w52-de-en` (same German core,
  build/gates layout) and W52 `2026-w52-en-nl` (Dutch furniture:
  gloss prefix `Uitleg — `, `Pagina N van 8`).
- This edition: 8 pages, 150 exercises (by page 10/18/18/18/18/18/12/38;
  A2 69 / B1 68 / B2 13), same numbering, keys and printed notes.
- Scratch/logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-de-nl/`

## Translation conventions (explanation layer only)

Frozen byte-identical: German articles, exercise prompts/options/matching
words, keys AND notes, MUSTER text, captions (incl. the P1 Adventskranz
caption and the P3 Sternsinger sentence with 20 and 27 = 2027), heads,
box titles/items, chart labels, table rows, P7 lesson paras/examples,
clinic wrong/right sentences, `label`/`invite`/reader letter, teaser,
P8 writing prompt, `— SEITE n —` separators, P8 keys header German part.

Translated (native Dutch): bridges/glosses (German term kept,
explanation in Dutch — e.g. das Pfand: geld dat je voor de beker
terugkrijgt; geheim: niemand mag het weten; Grundform → grondvorm in
both bridge lines), vocab `words` lists, P7 `tb` explanations after `=`,
clinic notes (Euro item keeps both qualifiers: Na een getal krijgt Euro
geen -s: ein Euro, fünf Euro. Maar: die Euros in spreektaal.), P7 intro
at y=262, `defer` (TO-FILL 10 marker verbatim inside), word-of-week
explanation, phrases second elements, masthead/tagline/top strip,
"Meer hierover op pagina 7 / 1 en 7", BLITZQUIZ caption,
"Antwoorden op pagina 8", "De cijfers van de week", etvous ("En u? …
Schrijft u twee zinnen in het Duits!"), instr + type labels, `Opties:`.

- Type labels: Lückentext→Invuloefening, Multiple Choice→Meerkeuze,
  Richtig oder falsch→Juist of onjuist, Satzbau→Zinnen bouwen,
  Umschreiben→Herschrijven, Wortpaare→Woorden koppelen,
  Dialog→Dialoog, Schreiben→Schrijven.
- instr: Ergänzen→Vul in, Rechnen→Bereken, Entscheiden→Beslis,
  Ordnen→Orden, Ordnen Sie zu→Koppel de woorden, Umschreiben→Herschrijf.
- Furniture: footer `Die Lucerna　DUITS WEEKBLAD VOL.9　TEKSTEN IN HET DUITS
  UITLEG IN HET NEDERLANDS` + `Pagina {n} van {total}`; gloss prefix
  `Uitleg — `; top strip `WÖCHENTLICH AUF DEUTSCH　ELKE WEEK EEN NUMMER`;
  subtitle `DUITS WEEKBLAD　VOL.9　DUITSLAND ZINGT`;
  tagline `TEKSTEN IN HET DUITS　UITLEG IN HET NEDERLANDS — DE EDITIE VOOR
  NEDERLANDSTALIGE LEZERS`; P8 band `ÜBUNGEN & ANTWORTEN　Oefeningen en
  antwoorden` / `SCHLUSSTEST　Eindtoets　Alle Antworten unten auf dieser
  Seite　Alle antwoorden onderaan deze pagina`; MUSTER label
  `MUSTER　Modeltekst (100 woorden)`; ANTWORTEN header
  `ANTWORTEN　ALLE ANTWOORDEN MET KORTE UITLEG (PAGINA'S 1–8)`.

Applied by the previous builder via scratch `map.json` + `apply_map.py`
(two-phase count-verified) plus `fix_takeover.py`; this takeover added
three count-verified Dutch fixes in content7.py: phrase gloss
"Pauze tot de herstart op 8 januari." (no ambiguous bare "tot"),
"Wie het niet opvraagt, verliest het geld." (abrufen = opvragen),
"Vier fouten die taalleerders vaak maken" (Lernende, not leerlingen).

## Build / reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-de-nl
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings (run in scratch copy)
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # reg.json + 2026-w52-de-nl.text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print PDF, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-fat> Die-Lucerna-VOL9-de-nl.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> Die-Lucerna-VOL9-de-nl.web.pdf
```

Build/verify/render were run in the scratch copy
(`scratch-fanout-de-nl/build/`, verify.py BUILD repointed there);
final svg/cards/PDFs/text/reg copied into the edition dir. Render lock
claimed atomically (mkdir + owner.txt
`w52-fanout-de-nl-takeover2-66329`, tight poll 31,000 tries / 2,062 s
under contention), memory available 790 MB at claim and 741 MB before
webpdf (≥500 MB gate), released after verifying own marker; foreign
locks never touched.

## Measurements / gates (final build, 2026-12-14/15)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  Flow ends: P1-headline 1841 (rule 1844, same as core, visually clear),
  P1-quiz 2486, P2-ex 2508, P3-ex 2141, P4-ex 2347, P5-main 1053,
  P5-ex 2132, P6-main 1060, P6-ex 2352, P7 col3 1513.5, P8-battery 1227,
  P8-keys 2327 (bottom 2560).
- verify.py rc=0: TOTAL 150, by page 10/18/18/18/18/18/12/38, levels
  A2 69 / B1 68 / B2 13, types Invuloefening 55 / Meerkeuze 52 /
  Zinnen bouwen 13 / Juist of onjuist 8 / Woorden koppelen 12 /
  Dialoog 5 / Herschrijven 4 / Schrijven 1, numbering continuous,
  SVGs byte-identical on re-run, SOP 1.1 style audit True, P7 verbatim
  ≥2 each (phrase 1 = 3 incl. MUSTER), forbidden terms none, no CJK,
  headline 25/56, Dutch footer + `Pagina N van 8` 8/8, top band no
  overlap, MUSTER label + 100 words, P8 min font 13.0 units = 9.75 pt.
- Registry vs core: page/level/key/note identical 150/150 (0 diffs).
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged (previous builder's log, scratch freeze-baseline.log).
- freeze.py diff core→edition: rc=0; added CJK = 5 chars, all U+3000
  fullwidth furniture separators, no CJK glyphs; 254 added Latin
  strings, all explanation-layer/furniture, removed strings all German
  explanations/furniture.
- p8.py compare: **CLEAN**, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], **keydiff=[]** (note-set equal to core).
  P8 answer min font 9.75 pt; last content bbox bottom 1971.4 pt / 2025 pt.
- occlusion_audit.py: selftest OK (6 planted classes fired), **0 flags**.
- boxtitle_check.py: 28 titles, 234 body lines, 0 DEFECT / 0 OBSERVE.
  spill_sweep.py: 32 boxes, 0 SPILL / 86 OBSERVE (adjudicated non-spill).
- pdftotext print vs web: **byte-identical, 45,486 bytes each**
  (cmp clean; unchanged by JPEG passthrough; 10 TO-FILL markers).
  Both PDFs 8 pages, 1462.5×2025 pts.
- Print PDF flate_to_jpeg **q80**: 3,325,180 → 602,268 B, render
  mean-abs-diff worst page 0.000087, mean 0.000044 (≤0.0005 gate).
- Web PDF webpdf.py + flate_to_jpeg **q80** (q85 not needed): 923,094 →
  313,117 B, render mean-abs-diff worst page 0.000332, mean 0.000131
  (≤0.0005). Text layer byte-identical to print.
- pdffonts web: Newsreader Regular/Bold/Italic + UnifrakturMaguntia +
  Noto Sans/Serif CJK SC subsets embedded (fullwidth separators only);
  reader layer Latin (Newsreader), no tofu seen on cards.
- 8 cards viewed in full: no overflow/overlap/footer intrusion;
  images and credits as core (P1 four Advent flames visible, caption
  matches; P3 Sternsinger 20*C+M+B+27 with 20/27 = 2027 printed).
- Weekdays re-verified (`date -d`, Europe/Berlin): 21 Dec Mon,
  23 Dec Wed, 24 Dec Thu, 27 Dec Sun, 29 Dec Tue, 31 Dec Thu,
  1 Jan Fri — all as printed.

## Final files (SHA-256, lowercase)

- `2026-w52-de-nl.text.md` — 44,421 B —
  `307619f184e248071481d4216ec3cfa61df2bfaa1179554e743a722f6dc81979`
- `Die-Lucerna-VOL9-de-nl.pdf` (print, q80) — 602,268 B —
  `4aa2f62925af043e9c5c55a34d00c0fe52b66a8f7f8f200fc3947536006a2d97`
- `Die-Lucerna-VOL9-de-nl.web.pdf` (web, q80) — 313,117 B —
  `4cb8d0bc41b2802fef68b4e808886ce7ce7ee130f64dc2171de962c0826a6e6f`
- `ABSTRACT.txt` (Dutch, one line, no ASCII double quotes) — 419 B —
  `844cc682bec2bc262374242afef42d5b5235076f6518f22875ff9ab21c35ce15`

## TO-FILL (10, carried verbatim from the core, 1:1 with core KIT §5)

1. [TO-FILL 1 · fällig 18. Dezember] P6 — Bundesrat decision Haushalt/Pflegereform.
2. [TO-FILL 2 · fällig 20. Dezember] P4 — Handball-EM semi-finals + final.
3. [TO-FILL 3 · fällig 20. Dezember] P4 — Bundesliga MD14 results + Christmas table.
4. [TO-FILL 4 · fällig 19./23. Dezember] P4 — Darts-WM German results R1/R2.
5. [TO-FILL 5 · fällig 20. Dezember] P4 — Sportler des Jahres winners.
6. [TO-FILL 6 · fällig 23. Dezember] P1 — Deutschland singt / Union actual attendance.
7. [TO-FILL 7 · fällig 24. Dezember] P2 — Heiligabend actual weather.
8. [TO-FILL 8 · fällig 28. Dezember] P3 — Jumanji / Dunesday box office.
9. [TO-FILL 9 · fällig 28. Dezember] P5 — Christmas chart week #1 (GfK).
10. [TO-FILL 10 · fällig vor VOL.10] P7 — real reader letters (marker inside
    the Dutch defer line, verbatim).

Grep-verified: text.md 10 (1–10 once each), pdftotext 10. Nothing invented.

## Proofread

proofread-round1.md: builder self-check (takeover, not FINAL).
Fresh full independent round still required before FINAL (SOP §8.4).
No insert/commit/push; index.json untouched; weekly-direct untouched.
