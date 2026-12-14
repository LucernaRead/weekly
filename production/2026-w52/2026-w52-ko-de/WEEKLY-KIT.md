# WEEKLY-KIT — 2026-W52 ko-de (VOL.9)

Fan-out edition (target ko, reader de), built 2026-12-14. Build + self-check
only: no insert, no commit, no push, index.json untouched. Korean core layer
byte-identical to core-ko; only the explanation layer was written in German.
Reference edition: 2026-w51-ko-de WEEKLY-KIT (Build/repro + Measurements
followed; PDF slimming per W52 core-ko KIT).

## Spec

- Issue 2026-12-21 (Mon) – 2026-12-27 (Sun), VOL.9, 8 pages, 150 exercises
  (P1 10, P2–P6 18 each, P7 12, P8 38; A2 50 / B1 73 / B2 27).
- Types (German): Satz vervollständigen 48, Mehrfachauswahl 52,
  Wörter zuordnen 16, Umschreiben 4, Sätze bilden 8, Richtig oder falsch 4,
  Lückentext 13, Übersetzen 4, Schreiben 1. Model text 158 chars.
- Masthead badge: KOREANISCHER TEXT / DEUTSCHE ERKLÄRUNGEN — DIE AUSGABE
  FÜR DEUTSCHSPRACHIGE LESER; footer and page line from tables.py furniture
  (de x ko, VOL.9): Seite {n} von 8; P8 separators — SEITE {n} —;
  gloss prefix HINWEIS.
- Fonts: Korean runs Noto Serif/Sans CJK KR face; German explanation runs
  Newsreader (Latin, _D5_READER = "latin" in svglib.py). pdffonts print/web:
  Newsreader, Noto Serif/Sans CJK KR, UnifrakturMaguntia; no SC face (no Han
  ideographs on reader surfaces).

## Core (FINAL, verified at start)

proofread-round3-independent.md: whole round zero findings. Four SHA
recomputed and matching dispatch/KIT:
- text 2026-w52-ko-zh-cn.text.md: 39,888 B,
  cd5d874757e20fedde99efbab9fa42847d0923f518ef88490987cc37b962f1ef
- print Lucerna-VOL9.pdf: 725,160 B,
  13fff154091eda55fbbd9ada58011da399c8a573bb76b862c12d28349d8db958
- web Lucerna-VOL9-web.pdf: 1,494,217 B,
  ac66fdc60cffc3306ece7fa757b86e25b67e755af794c26f333e48b7c02f68e6
- ABSTRACT.txt: 320 B,
  491789d0e15820131185c8e086c2ac6e005faadc0554f2aa454f3810d5565dd1

## Contents

Same as core-ko (target content unchanged): P1 Christmas Friday, 3-day
holiday, SBS Gayo Daejeon 30th, first two nights, 44 acts; P2 Dongji
12-22 05:50, markets, lanterns, rink, cake/KTX; P3 year-end galas map,
cinema, winter festival 52 days; P4 Gwangju FC stays up (agg. 3:2),
ski closures, Christmas-day games; P5 OTT releases, season songs,
winter break; P6 KDCA week-49 flu deep read + official chart
(441 / 460 / 930 / 1,361 / 1,738); P7 weekday/date -에, -부터 -까지,
처음으로/-이래, clinic, pattern, reader corner, 8 quotes, VOL.10 teaser;
P8 assessment + writing + all 150 answers with German notes.

## TO-FILL (7 markers, verbatim from core, KIT items 1–6)

1. P3 rail [TO-FILL 2026-12-25] Gayo Daejeon stage results/broadcast times.
2. P6 [TO-FILL 2026-12-18] KDCA week-50 flu numbers.
3. P4 [TO-FILL 2026-12-25] Christmas-day V리그/KBL matchups and times.
4. P4 [TO-FILL 2026-12-20] ski temporary-closure reopening dates.
5. P3 [TO-FILL 2026-12-26] KBS 연예대상 MCs (reported).
6. P3 film [TO-FILL 2026-12-25] + P5 OTT [TO-FILL 2026-12-25] release dates.
Markers counted 7 in source, text.md and pdftotext; surrounding Korean
wording unchanged, nothing unconfirmed asserted in German either.

## Translation scope

German: glosses (HINWEIS), exercise type/instruction labels, answer notes,
match notes (Korean left term = German gloss), headings/box titles with
Korean retained first, band subtitles, masthead kicker/badge, footer,
page lines, P8 separators and answers header, photo credits
(Foto: / Archivfoto), date cards, clinic/frame/letter disclosures,
quote translations, E-section translation keys Q137–139 and Q150 key
(W51 ko-de precedent), Q140 stem in German (key stays Korean).
Kept Korean byte-identical: articles, headlines, stems, options, P7
teaching paragraphs, example letter, model text, bylines, date line,
captions, TO-FILL sentences, glossline instructions.

Map: scratch map.json (253 literal pairs with counts) + gen_map.py
(simulates against pristine core) + apply_map.py (two-phase: verifies all
counts on in-memory copies, aborts without writing on mismatch).

## Build / repro commands

Python: /home/hatch/workspace/weekly-git/tools/venv/bin/python
(render under tools/render.lock.d claim + available >= 500MB; 5s polling).

    cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ko-de
    python run.py                       # TOTAL 150, zero warnings
    python dump_reg.py <scratch>/reg.json
    python textmd.py . 2026-w52-ko-de 2026-w52-ko-de.text.md "Lucerna Koreanische Wochenzeitung VOL.9 — Weihnachten · Gayo Daejeon · Dongji"
    sh <scratch>/render_driver.sh       # lock + memory gate, then:
    #   python render.py                # cards/ + Lucerna-VOL9.pdf (raw)
    #   python tools/webpdf.py svg <scratch>/web-raw.pdf
    #   python tools/flate_to_jpeg.py --quality 80 Lucerna-VOL9.pdf <scratch>/print-jpeg.pdf
    #   python tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL9.pdf
    #   python tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf Lucerna-VOL9-web.pdf
    # gates (from weekly-git/tools/)
    ./venv/bin/python freeze.py baseline --build ../production/2026-w52/core-ko --core-svg ../production/2026-w52/core-ko/svg --out <scratch>/freeze-base
    ./venv/bin/python freeze.py diff --core-svg ../production/2026-w52/core-ko/svg --edition-svg ../production/2026-w52/2026-w52-ko-de/svg --json <scratch>/freeze-diff.json
    ./venv/bin/python p8.py extract --p8 ../production/2026-w52/2026-w52-ko-de/svg/p8-siheom.svg --total 150
    ./venv/bin/python p8.py compare --core-p8 ../production/2026-w52/core-ko/svg/p8-siheom.svg --edition-p8 ../production/2026-w52/2026-w52-ko-de/svg/p8-siheom.svg --total 150
    ./venv/bin/python occlusion_audit.py ../production/2026-w52/2026-w52-ko-de/svg/
    ./venv/bin/python boxtitle_check.py ../production/2026-w52/2026-w52-ko-de --json-dir <scratch>
    ./venv/bin/python spill_sweep.py ../production/2026-w52/2026-w52-ko-de --json-dir <scratch>

## Measurements (2026-12-14)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO
  WIDE. Flow ends: P1-headline 1765/1828, P1-weekend 2246/2290,
  P1-quiz 2491/2540, P2-feature 1404/1540, P2-ex 2309/2580,
  P3-feature 1216/1560, P3 col3 1557.1, P3-ex 2234/2580,
  P4-feature 957/1180, P4-ex 2053/2580, P5-feature 1023/1560,
  P5-ex 2430/2580, P6-feature 1024/1180, P6-ex 2194/2580,
  P7-a2 1023, P7-b1/b2 1056 (photo at 1180), P7 col3 1774.82,
  P7 teaser ends 2516.82 (footer rule 2580), P8-ex 531/1252,
  P8-keys 2366/2540.
- freeze baseline: 8/8 core SVGs byte-identical, core integrity intact.
- freeze diff: added CJK 54 chars total, all adjudicated — U+3000
  furniture separator (16), P7 clinic/frame quoted Korean words
  (사흘 연휴, 동안, ~는 게 좋아요, 은/을 net), P8 German notes quoting
  Korean titles/names (천천히 강렬하게, 기프트, 아이데일) and match-note
  left terms. No new target-language prose; removed strings are the
  Chinese explanation layer and Korean inside translated
  headings/notes/furniture. Source diff vs core: only map replacements
  (content*.py, bslib4 footer/gloss prefix, svglib _D5_READER line,
  render BASE, OUT paths).
- Registry keys vs core: 146/150 identical; diffs only Q137–139
  (German translation keys) and Q150 (open-task key), by design.
- p8.py extract: noted set 150/150. compare vs core: CLEAN, missing=[],
  extra_count=0, keydiff=[137, 138, 139].
- occlusion_audit: selftest OK (6 planted classes fired), 0 flags.
- boxtitle_check: 102 titles, 966 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. spill_sweep: 52 boxes, 369 candidates, 0 SPILL.
- pdftotext print = web byte-identical, 50,513 B (>0).
- Print PDF: raw 7,592,295 B -> JPEG passthrough 6,484,551 B ->
  font_dedup 596,703 B (<1MB). Web PDF: raw 2,042,682 B -> JPEG q80
  1,199,405 B. Raster mean-abs diff raw vs slim at 100dpi: print pages
  0.000000–0.000083, web pages 0.000000–0.000278 (all <= 0.0005);
  text layers byte-identical before/after slimming (pdftotext above).
- P8 answer minimum font 9.975pt (278 answer spans, PyMuPDF);
  last answer baseline 2514.9 SVG units (1886.19pt), footer rule ~2580.
  Page minima: p1–p4/p7 11.625pt, p5/p6 12.75pt, p8 9.975pt.
- Dates/weekdays verified with date -d (Asia/Seoul): 12-21 Mon,
  12-22 Tue, 12-24 Thu, 12-25 Fri, 12-26 Sat, 12-27 Sun, 2027-01-01 Fri.
- All 8 cards viewed individually: masthead/badge fit, German
  notes/glosses/captions clean, CJK-Latin boundaries clean (DDP,
  Christmas Tree는, »은«/»을«/»동안«, SBS 가요대전은), no overflow,
  overlap, truncation or footer intrusion; TO-FILL markers sit in flow.

## Deliverable hashes

- text 2026-w52-ko-de.text.md: 40,426 B,
  sha256 cb1d1d9c44fb6c1edd80429e711ef45806a68cd400f59fbf61e842cc9e2c5def
- print Lucerna-VOL9.pdf: 596,703 B,
  sha256 1366ca671f7e83e262da0fc72cd757a9485711385a5928f7ee317b76f13b5d55
- web Lucerna-VOL9-web.pdf: 1,199,405 B,
  sha256 045b28bbcf3eb3c8d1eb2a32d8f267fd851392990b36a2736947874134e717cf
- ABSTRACT.txt: 539 B (German single line, no ASCII double quotes),
  sha256 a891376f1b42e785a165b13270ffcf16b5ced7171fe56b59fa7e2b58e42c8280

## Proofread record

Builder self-check round 1: proofread-round1.md (not FINAL; independent
proofreading still required). Defects found and fixed during build:
P2-feature overflow and P7 teaser crossing content bottom in build 1
(German gloss/clinic lines shortened; build 2 zero warnings).
