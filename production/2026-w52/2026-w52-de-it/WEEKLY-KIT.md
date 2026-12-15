# WEEKLY-KIT — 2026-w52-de-it

German target, Italian reader explanations. Die Lucerna VOL.9,
week 21–27 December 2026. Fan-out of FINAL core `core-de`
(independent proofread round 4, FINAL).

- Source core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-de/`
  Core four SHA recomputed at start, all match dispatch:
  - text `e27a13ed94e0345bae5d9cda3cc24cf24700fd57c593828e15cc60acea6688b3` 44,627 B
  - print `bd8ed9bc25dba0986ffa5af7bb1018a936f36d15c6c0adde4d206ef83833011a` 602,160 B
  - web `bdc708144bc23037cc1ee97a1b94b7b764a1b00280e4288c34c5f30a78527974` 312,986 B
  - ABSTRACT `4ba68580fa49c55ec44aacae436c970ce7bb1a26896cddce09bf80562f92cb71` 295 B
- Reference edition: W51 `2026-w51-de-it` — Italian furniture, gloss
  prefix `Nota — `, type/instr labels, etvous formal Lei, PDF naming.
- This edition: 8 pages, 150 exercises (by page 10/18/18/18/18/18/12/38;
  A2 69 / B1 68 / B2 13), same numbering, keys and printed notes.
- Scratch/logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-de-it/`

## Translation conventions (explanation layer only)

Frozen byte-identical: German articles, exercise prompts/options/matching
words, keys AND notes, MUSTER text, captions, heads, box titles/items,
chart labels, table rows, P7 lesson paras/examples, clinic wrong/right
sentences, `label`/`invite`/reader letter, teaser, P8 writing prompt,
`— SEITE n —` separators, P8 keys header German part.

Translated (native Italian): bridges/glosses (German term kept,
explanation in Italian), vocab `words` lists, P7 `tb` explanations after
`=`, clinic notes, P7 intro second line, `defer` (TO-FILL 10 marker
verbatim inside), word-of-week explanation, phrases second elements,
masthead/tagline/top strip, "Continua a pagina 7", "Continua alle
pagine 1 e 7.", BLITZQUIZ caption, "Risposte a pagina 8", "I dati della
settimana", etvous ("E Lei? … Scriva due frasi in tedesco!"), instr +
type labels, `Scelte:`.

- Type labels: Lückentext→Cloze, Multiple Choice→Scelta multipla,
  Richtig oder falsch→Vero o falso, Satzbau→Costruzione di frasi,
  Umschreiben→Riscrittura, Wortpaare→Abbinamento, Dialog→Dialogo,
  Schreiben→Scrittura.
- instr: Ergänzen→Completa, Rechnen→Calcola, Entscheiden→Decidi,
  Ordnen→Ordina, Ordnen Sie zu→Abbina, Umschreiben→Riscrivi.
- Furniture: footer `Die Lucerna　SETTIMANALE TEDESCO VOL.9　TESTI IN
  TEDESCO　SPIEGAZIONI IN ITALIANO` + `Pagina {n} di {total}`; gloss
  prefix `Nota — `; top strip `WÖCHENTLICH AUF DEUTSCH　OGNI SETTIMANA`;
  subtitle `SETTIMANALE TEDESCO　VOL.9　LA GERMANIA CANTA`; tagline
  `TESTI IN TEDESCO　SPIEGAZIONI IN ITALIANO — L’EDIZIONE PER I LETTORI
  ITALIANI`; P8 band `ÜBUNGEN & ANTWORTEN　Esercizi e risposte` /
  `SCHLUSSTEST　Test finale　Alle Antworten unten auf dieser Seite　Tutte
  le risposte in fondo a questa pagina`; MUSTER label `MUSTER　Testo
  modello (100 parole)`; ANTWORTEN header `ANTWORTEN　TUTTE LE RISPOSTE
  CON BREVI NOTE (PAGINE 1–8)`.
- Known-class self-checks: FEHLERKLINIK Euro note keeps the German
  examples verbatim ("Euro non ha un plurale in -s: ein Euro, fünf Euro.
  Ma: die Euros nel linguaggio colloquiale.") — no Italian-form
  contradiction; deadline wording avoids `entro` ("Pausa fino all’8
  gennaio", "prima della chiusura"); `erstmals` = "per la prima volta";
  instr/type same-string pairs kept distinct (Riscrivi/Riscrittura,
  Ordina/Abbina); no partitive after `con`; keys/fact boxes untouched
  (registry diff 0).

Applied via scratch `map.json` (90 literal rules, 284 replacements,
two-phase count-verified, applied cleanly first run; old-string set
identical to the de-en/de-es sibling maps).

## Build / reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-de-it
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings (run in scratch copy)
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # reg.json + 2026-w52-de-it.text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print PDF, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-fat> Die-Lucerna-VOL9-de-it.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> Die-Lucerna-VOL9-de-it.web.pdf
```

Build/verify/render were run in the scratch copy
(`scratch-fanout-de-it/build/`, verify.py BUILD repointed there); final
svg/cards/PDFs/text copied into the edition dir. Render lock claimed
atomically (mkdir + owner.txt `w52-fanout-de-it`) after contention
retries, memory available 1,301 MB at claim (≥500 MB gate), released
after verifying own marker; foreign locks never touched.

## Measurements / gates (final build, 2026-12-14)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  Flow ends: P1-headline 1841 (rule 1844, same as core, visually clear),
  P1-quiz 2486, P2-ex 2508, P3-ex 2141, P4-ex 2347, P5-ex 2132,
  P6-main 1030, P6-ex 2352, P7 col3 1513.5, P8-battery 1227,
  P8-keys 2327 (bottom 2560).
- verify.py rc=0: TOTAL 150, numbering continuous, SVGs byte-identical
  on re-run, SOP 1.1 style audit True, P7 verbatim ≥2 each (phrase 1
  = 3 incl. MUSTER), forbidden terms none, no CJK, headline 25/56,
  Italian footer + `Pagina N di 8` 8/8, top band no overlap (751..1199),
  edition line width 1039.0 < 1774, MUSTER label + 100 words, P8 min
  font 13.0 units = 9.75 pt.
- Registry vs core: page/level/key/note identical 150/150, diffs 0
  (types differ legitimately by translated labels: Cloze 55 / Scelta
  multipla 52 / Costruzione di frasi 13 / Abbinamento 12 / Vero o falso
  8 / Dialogo 5 / Riscrittura 4 / Scrittura 1).
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged.
- freeze.py diff core→edition: rc=0; added CJK = 6 chars, all U+3000
  fullwidth furniture separators, no CJK glyphs; 254 added Latin
  strings, all explanation-layer/furniture, removed strings all German
  explanations/furniture.
- p8.py compare: **CLEAN**, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], **keydiff=[]** (note-set equal to core).
  P8 answer min font 9.75 pt; last content baseline 1913.97 pt
  (SVG 2551.96, footer baseline 1968 pt excluded).
- occlusion_audit.py: selftest OK (6 planted classes fired), **0 flags**.
- boxtitle_check.py: 28 titles, 233 body lines, 0 DEFECT / 0 OBSERVE.
  spill_sweep.py: 32 boxes, 0 SPILL / 88 OBSERVE (adjudicated non-spill).
- pdftotext print vs web: **byte-identical, 45,505 bytes each**
  (cmp clean; unchanged by JPEG passthrough; 10 TO-FILL markers).
  Both PDFs 8 pages, 1462.5×2025 pts.
- Print PDF flate_to_jpeg q80: 3,327,011 → 604,099 B, render
  mean-abs-diff worst page 0.000087, mean 0.000044 (≤0.0005 gate).
- Web PDF webpdf.py + flate_to_jpeg q80: 924,914 → 314,937 B, render
  mean-abs-diff worst page 0.000332, mean 0.000131 (≤0.0005; q80 kept,
  no q85 needed). Text layer byte-identical to print.
- pdffonts web: Newsreader Regular/Bold/Italic + UnifrakturMaguntia +
  Noto Sans/Serif CJK SC subsets embedded (fullwidth separators only);
  reader layer Latin (Newsreader), no tofu seen on cards.
- 8 cards viewed in full: no overflow/overlap/footer intrusion;
  images and credits as core (P1 four Advent flames visible).
- Weekdays re-verified (`date -d`, Europe/Berlin): 21 Dec Mon,
  23 Dec Wed, 24 Dec Thu, 27 Dec Sun, 29 Dec Tue, 31 Dec Thu,
  1 Jan Fri, 8 Jan Fri — all as printed.

## Final files (SHA-256, lowercase)

- `2026-w52-de-it.text.md` — 44,438 B —
  `21c78b9ab3a0f5483cbadba6cbd0362e4d446f4509745c92a8e8aadaee5b5926`
- `Die-Lucerna-VOL9-de-it.pdf` (print, q80) — 604,099 B —
  `05782f9bb0ce6cbc74b2426eeb9b7589c8c76f9646d04e301bde7c7f8f78e3fe`
- `Die-Lucerna-VOL9-de-it.web.pdf` (web, q80) — 314,937 B —
  `7f09237739ca7253caf8208495c3fd5f68129e09f9c15834dd4d23dd4d0dd6e3`
- `ABSTRACT.txt` (Italian, one line, no ASCII double quotes) — 440 B —
  `96a9a3d85bc901d819a0e2d4e69f8cd97fe0294d552d8c1db51f88c74affbac5`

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
    the Italian defer line, verbatim).

Grep-verified: text.md 10 (1–10 once each), pdftotext 10. Nothing invented.

## Proofread

proofread-round1.md: builder self-check (not FINAL). Independent round
still required before FINAL (SOP §8.4). No insert/commit/push;
index.json untouched.
