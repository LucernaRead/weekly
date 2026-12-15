# WEEKLY-KIT — 2026-w52-de-en

German target, English reader explanations. Die Lucerna VOL.9,
week 21–27 December 2026. Fan-out of FINAL core `core-de`
(independent proofread round 4, FINAL).

- Source core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-de/`
  Core four SHA recomputed at start, all match dispatch:
  - text `e27a13ed94e0345bae5d9cda3cc24cf24700fd57c593828e15cc60acea6688b3` 44,627 B
  - print `bd8ed9bc25dba0986ffa5af7bb1018a936f36d15c6c0adde4d206ef83833011a` 602,160 B
  - web `bdc708144bc23037cc1ee97a1b94b7b764a1b00280e4288c34c5f30a78527974` 312,986 B
  - ABSTRACT `4ba68580fa49c55ec44aacae436c970ce7bb1a26896cddce09bf80562f92cb71` 295 B
- Reference edition: W51 `2026-w51-de-en` — furniture, badge, gloss
  prefix `Note — `, font layer (`_D5_READER = "latin"`, already latin
  in core svglib), PDF naming followed from it.
- This edition: 8 pages, 150 exercises (by page 10/18/18/18/18/18/12/38;
  A2 69 / B1 68 / B2 13), same numbering, keys and printed notes.
- Scratch/logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-de-en/`

## Translation conventions (explanation layer only)

Frozen byte-identical: German articles, exercise prompts/options/matching
words, keys AND notes, MUSTER text, captions, heads, box titles/items,
chart labels, table rows, P7 lesson paras/examples, clinic wrong/right
sentences, `label`/`invite`/reader letter, teaser, P8 writing prompt,
`— SEITE n —` separators, P8 keys header German part.

Translated (native English): bridges/glosses (German term kept,
explanation in English), vocab `words` lists (term kept, gloss in
English), P7 `tb` explanations after `=`, clinic notes, P7 intro at
y=262, `defer` (TO-FILL 10 marker verbatim inside), word-of-week
explanation, phrases second elements, masthead/tagline/top strip,
"More on page 7", "More on pages 1 and 7", BLITZQUIZ caption,
"Answers on page 8", "The data of the week", etvous ("And you? …
Write two sentences in German!"), instr + type labels, `Options:`.

- Type labels: Lückentext→Cloze, Multiple Choice→Multiple choice,
  Richtig oder falsch→True or false, Satzbau→Sentence building,
  Umschreiben→Rewrite, Wortpaare→Matching, Dialog→Dialogue,
  Schreiben→Writing.
- instr: Ergänzen→Fill in, Rechnen→Calculate, Entscheiden→Decide,
  Ordnen→Order, Ordnen Sie zu→Match them up, Umschreiben→Rewrite.
- Furniture: footer `Die Lucerna　GERMAN WEEKLY VOL.9　TEXT IN GERMAN
  EXPLANATIONS IN ENGLISH` + `Page {n} of {total}`; gloss prefix
  `Note — `; top strip `WÖCHENTLICH AUF DEUTSCH　ONE ISSUE A WEEK`;
  subtitle `GERMAN WEEKLY　VOL.9　GERMANY SINGS`;
  tagline `TEXT IN GERMAN　EXPLANATIONS IN ENGLISH — THE EDITION FOR
  ENGLISH-SPEAKING READERS`; P8 band `ÜBUNGEN & ANTWORTEN　Exercises &
  answers` / `SCHLUSSTEST　Final test　Alle Antworten unten auf dieser
  Seite　All answers at the bottom of this page`; MUSTER label
  `MUSTER　Model text (100 words)`; ANTWORTEN header
  `ANTWORTEN　ALL ANSWERS WITH SHORT NOTES (PAGES 1–8)`.

Applied via scratch `map.json` (90 literal rules) + `apply_map.py`
(two-phase: every count verified sequentially on in-memory copies,
abort writing nothing on mismatch; applied cleanly first run).

## Build / reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-de-en
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings (run in scratch copy)
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # reg.json + 2026-w52-de-en.text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print PDF, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-fat> Die-Lucerna-VOL9-de-en.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> Die-Lucerna-VOL9-de-en.web.pdf
```

Build/verify/render were run in the scratch copy
(`scratch-fanout-de-en/build/`, verify.py BUILD repointed there);
final svg/cards/PDFs/text copied into the edition dir. Render lock
claimed atomically (mkdir + owner.txt `w52-fanout-de-en`) after
contention retries, memory available 3,211 MB at claim (≥500 MB gate),
released after verifying own marker; foreign locks never touched.

## Measurements / gates (final build, 2026-12-14)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  Flow ends: P1-headline 1841 (rule 1844, same as core, visually clear),
  P1-quiz 2486, P2-ex 2508, P3-ex 2141, P4-ex 2347, P5-ex 2132,
  P6-main 1030, P6-ex 2352, P7 col3 1454.5, P8-battery 1227,
  P8-keys 2327 (bottom 2560).
- verify.py rc=0: TOTAL 150, numbering continuous, SVGs byte-identical
  on re-run, SOP 1.1 style audit True, P7 verbatim ≥2 each (phrase 1
  = 3 incl. MUSTER), forbidden terms none, no CJK, headline 25/56,
  English footer + `Page N of 8` 8/8, top band no overlap, MUSTER
  label + 100 words, P8 min font 13.0 units = 9.75 pt.
- Registry vs core: page/level/key/note identical 150/150;
  **keydiff = []** (types differ legitimately by translated labels:
  Cloze 55 / Multiple choice 52 / Sentence building 13 / True or
  false 8 / Matching 12 / Dialogue 5 / Rewrite 4 / Writing 1).
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged.
- freeze.py diff core→edition: rc=0; added CJK = 6 chars, all U+3000
  fullwidth furniture separators, no CJK glyphs; 249 added Latin
  strings (248 pre-fix; +1 wrap line from the round-2 clinic-note fix), all explanation-layer/furniture (bridges, glosses, instr
  labels, furniture), removed strings all German explanations/furniture.
- p8.py compare: **CLEAN**, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], **keydiff=[]** (note-set equal to core).
  P8 answer min font 9.75 pt; last content bbox bottom 1971.4 pt / 2025 pt.
- occlusion_audit.py: selftest OK (6 planted classes fired), **0 flags**.
- boxtitle_check.py: 28 titles, 229 body lines, 0 DEFECT / 0 OBSERVE.
  spill_sweep.py: 32 boxes, 0 SPILL / 84 OBSERVE (adjudicated non-spill).
- pdftotext print vs web: **byte-identical, 45,105 bytes each**
  (cmp clean; unchanged by JPEG passthrough; 10 TO-FILL markers).
  Both PDFs 8 pages, 1462.5×2025 pts.
- Print PDF flate_to_jpeg q80: 3,326,663 → 603,751 B, render
  mean-abs-diff worst page 0.000091, mean 0.000032 (≤0.0005 gate).
- Web PDF webpdf.py + flate_to_jpeg q80: 924,569 → 314,592 B, render
  mean-abs-diff worst page 0.000331, mean 0.000131 (≤0.0005; q80 kept,
  no q85 needed). Text layer byte-identical to print.
- pdffonts web: Newsreader Regular/Bold/Italic + UnifrakturMaguntia +
  Noto Sans/Serif CJK SC subsets embedded (fullwidth separators only);
  reader layer Latin (Newsreader), no tofu seen on cards.
- 8 cards viewed in full: no overflow/overlap/footer intrusion;
  images and credits as core (P1 four Advent flames visible).
- Weekdays re-verified (`date -d`, Europe/Berlin): 21 Dec Mon,
  23 Dec Wed, 24 Dec Thu, 27 Dec Sun, 29 Dec Tue, 31 Dec Thu,
  1 Jan Fri — all as printed.

## Final files (SHA-256, lowercase)

- `2026-w52-de-en.text.md` — 44,044 B —
  `122ff0ef0efd0022ecc83c0ffc286797d960c1279bf202e6eb45c526f390bcfd`
- `Die-Lucerna-VOL9-de-en.pdf` (print, q80) — 603,751 B —
  `9b584a9ae1760c18a44a285c11c4c1876db0be393cc81b54e797280f98c2defc`
- `Die-Lucerna-VOL9-de-en.web.pdf` (web, q80) — 314,592 B —
  `dd252f083a2dced7de0b81fdb0caf157f43c32861171f0e41c6091c153bea25e`
- `ABSTRACT.txt` (English, one line, no ASCII double quotes) — 409 B —
  `3360b6053d29027ebd77fc7f5bd56c645a5a657965856c888fa2cb8ce8df1560`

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
    the English defer line, verbatim).

Grep-verified: text.md 10 (1–10 once each), pdftotext 10. Nothing invented.

## Proofread

proofread-round1.md: builder self-check (not FINAL).
proofread-round2-independent.md: NOT FINAL, 1 finding (P7
FEHLERKLINIK item 3 English note mistranslated ein Euro / fünf Euro
as one euro / five euros). Fixed 2026-12-14 — see FIX-round2.md:
note now “After a number, German Euro takes no -s: ein Euro, fünf
Euro. But: die Euros in colloquial speech.”; whole-edition
same-class sweep clean; rebuilt under render lock; gates re-run
(occlusion 0 flags, boxtitle 0 DEFECT, p8 CLEAN keydiff=[],
pdftotext print/web byte-identical 45,105 B, render diff print
worst 0.000091 / web worst 0.000331 at q80); four SHA above are
post-fix (ABSTRACT unchanged). Fresh full independent round still
required before FINAL (SOP §8.4). No insert/commit/push;
index.json untouched.
