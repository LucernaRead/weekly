# WEEKLY KIT — La Lucerna Spanish Weekly, VOL.6 (2026-W49, 30 Nov–6 Dec 2026)

Fan-out edition (target=es, reader=en): `2026-w49-es-en`. 8 pages,
150 exercises, A2–B2. Built 2026-12-23 by the W49 es-en fan-out builder.
No insert, no commit, no push. Spanish core frozen from
`weekly-git/production/2026-w49/core-es` (final, proof-es-r4 PASS;
29-N result and Liga matchday 15 filled 2026-12-23, TO-FILL 0);
only the explanation layer is English: vocabulary glosses, Notes,
page-7 language column bridges, exercise instructions, page-8 answer
notes, masthead badge and footer pairing, the H-01 bilingual
disclosure (Spanish + English), ABSTRACT.txt and this KIT.
Builder self-check only — final sign-off is the independent proofreader.

## Spec

- Masthead VOL.6, week of 30 November–6 December 2026. Pairing badge:
  "TEXT IN SPANISH　EXPLANATIONS IN ENGLISH — THE EDITION FOR
  ENGLISH-SPEAKING READERS"; footer "Spanish text　English
  explanations", "Page n of 8". Paper #fbfaf6, cloth green #37402f,
  olive #46581f, badges A2 #5c6e30 / B1 #46581f / B2 #37402f (SOP §1.1).
- Fonts: Latin reader, Newsreader throughout (svglib `_D5_READER =
  "latin"`); no CJK glyphs remain in the edition (measured 0).
- Exercises 150; by page 10/18/18/18/18/18/12/38; by level A2 47 /
  B1 75 / B2 28; by type Sentence completion 47, Multiple choice 51,
  Cloze choice 13, Vocabulary matching 12, True or false 9, Sentence
  building 7, Sentence transformation 6, Translation 4, Writing 1.
- P8 model text 99 words. P8 answers minimum font 10.12pt (≥9.75pt
  SOP §1.1 floor; below the 11.25pt target, as in the core).
- Translation exercises 137–140 re-aimed at English (137/138 es→en
  keys in English; 139/140 English stems, Spanish keys unchanged).
  All other 146 keys byte-identical to the core (p8.py compare).
- Contents identical to the core: P1 Spain voted 29-N, official result
  PP 132 seats, turnout 79.52%, PP+Vox 184 (186 with UPN-PP), word of
  the week «el puente»; P2 the week day by day, Cyber Monday,
  Constitution Day and the December long weekend, Madrid lights,
  El Gordo; P3 Teatro Real best opera house again (Vienna, 21 Nov),
  belén; P4 Liga matchday 15 fixtures and results (44 goals),
  Copa del Rey round 2, Champions preview; P5 TikTok #gta6,
  «Dame Hombro», Karol G, exam season; P6 reading the 29-N result
  (D'Hondt, 3% threshold, 350/176, polls 40dB/Data10/CIS, result
  table); P7 present perfect / two pasts / subjunctive, typical
  mistakes, «el escrutinio general», example reader letter (Marta)
  with Spanish+English disclosure covering letters and best page-8
  texts, both promises moved to VOL.7, eight sentences of the week
  quoted verbatim with English glosses, next-week preview; P8
  38 exercises A–H plus all 150 answers with one English note each.

## Sources and images (from the core KIT, not re-researched)

- Trend pool and fact sources: core KIT §4/§6 (`hidden_files/w49/
  trend-es.md`); seats from the escrutinio general 4–7 Dec with CERA
  vote (JEC Acuerdo 567/2026), votes/turnout from Interior
  provisional count 99.99% (30 Nov 03:12), labelled on the page as
  "Fuente: JEC / Interior"; matchday 15 scores from LaLiga.
  Polls cited only as polls, with institute and date.
- Images: P1 editorial line drawing of ballot box (labelled, not a
  photo); P3 Teatro Real 1890 engraving, Narciso Méndez Bringa,
  public domain (Wikimedia Commons); P7 medieval book of hours,
  public domain; P8 swan pen photo, public domain (Wikimedia
  Commons). Same assets as the core; unused core assets copied
  along (adviento_kepler.jpg, mercado_navidad1930.jpg) are not
  printed in this issue.

## Build (reproduce)

```sh
cd /home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-en
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py     # 8 SVG, registry 150
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # cards PNG + print PDF + web PDF (tools/webpdf.py)
```

Render lock `hidden_files/w49/render.lock.d/owner.txt` (atomic create,
pid read back, only own lock removed); available memory at render
1,142 MB (≥500 MB gate); proof-fix re-render 2026-12-23: 809 MB at
build, 756 MB before render (≥500 MB gate), lock held throughout. Build and render are separate processes;
one edition per process.

## Gates (all run 2026-12-23, logs in hidden_files/w49/scratch-es-en/)

- Build: exit 0, 0 FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150
  (A2 47 / B1 75 / B2 28; pages 10/18/18/18/18/18/12/38).
- occlusion_audit.py (weekly-direct/tools): self-test OK, **0 flags**.
  Round 1 had 3 flags from longer English (P1 word gloss crossing the
  rule, P7 quote-4 gloss covered by the next-week band, P8 caption
  crossing the answers rule); round 2 had 1 (P1 gloss 426.2px > column
  422.5px, measured with text_w); shortened, rebuilt, 0 flags.
- p8.py extract: noted set 150 of 150. p8.py compare vs core:
  **CLEAN**, missing=[], extra=0, keydiff=[137, 138] only — the two
  es→en translation keys, re-aimed at the reader's language.
- freeze.py diff core vs edition: added CJK = 7 characters, all
  U+3000 full-width furniture separators; no Chinese explanation
  remains (CJK count in print/web/text.md = 0). Spanish body, stems,
  options, numbers and keys frozen; source replacements were exact
  substrings with occurrence assertions (scratch-es-en/apply_en.py).
- Print/web text layers: pdftotext both 103,845 bytes / 8,191 words,
  word-multiset diff 0 both ways; web PDF 417,904 bytes (<7 MB),
  text layer 44,857 bytes. (After proof fix F-01/F-02, 2026-12-23;
  see KIT/FIX-LOG.md.)
- P8 minimum font 10.12pt (PyMuPDF, print and web, 400 spans).
- TO-FILL occurrences: 0 in print, web and text.md.
- All 8 rendered pages inspected visually: no overflow, overlap,
  footer intrusion or tofu; P1 masthead badge, P7 disclosure and
  quotes, P8 answers 1–150 checked item by item against the stems.
- Full self-read of 2026-w49-es-en.text.md (1,473 lines): explanation
  layer English throughout, no Chinese residue.

## Deliverables (measured)

- `La-Lucerna-VOL6-es-en.pdf` (print, 8 pages): 1,549,211 bytes,
  SHA-256 fbdbc2fdc0453bc3456c0d7c610aaf347e6afb9f05f738626b1c3701d9e0f529
- `La-Lucerna-VOL6-es-en-web.pdf` (web, text layer): 417,904 bytes,
  SHA-256 b60ae7579cfe9c6cbeb9d791a9a5483213b91fc6cc8dd91159cdad4e6786d452
- `2026-w49-es-en.text.md`: 44,455 bytes, 1,473 lines,
  SHA-256 503d2368494849f10f3b587ed792f91dbe8463c2ee6d3693ff35e5f928648113
- `ABSTRACT.txt`: 405 bytes, one line, English, no ASCII double quotes,
  SHA-256 e45723a255e09e182f82bb2521d65847c80a5a458cf2320b1936efadb030ef0b
- 8 SVG in `svg/` (p1 4a7da2be…, p2 87deb14d…, p3 a2f1394c…,
  p4 053135c1…, p5 aed62fa9…, p6 dc347475…, p7 67284dd7…,
  p8 c3262441…) and 8 PNG 1950×2700 in `cards/`.
- Sources: content12/34/56/7/8.py, bslib4.py, svglib.py, run.py,
  render.py, assets/. Gate logs: hidden_files/w49/scratch-es-en/
  (run.log, render.log, extract.log, gates.log, occlusion.log/json,
  p8extract.log, p8compare.log, freeze-diff.log/json, fix-log.md,
  apply_en.py; proof-fix round: run-fix1.log, render-fix1.log,
  extract-fix1.log, occlusion-fix1.log, p8extract-fix1.log,
  p8compare-fix1.log, gates-fix1.log).
