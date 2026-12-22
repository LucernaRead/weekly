# Proofread round 2 (independent) — 2026-w53-ru-de

FINAL — whole round zero issues.

Independent proofread (suspicion perspective, rendered product) of
Russian target × German reader, VOL.10, week 28 Dec 2026 – 3 Jan 2027.
SOP and proofreader brief read in full; KIT and builder round 1 read;
core-ru FINAL (round 4 independent) as frozen source. No files changed
except this report; nothing published.

## Method and evidence

- **All 8 cards viewed page by page** (1950×2700): no overflow, overlap,
  footer collision, or image/caption mismatch. P1/P2 photos (Retired
  electrician, CC0, Wikimedia Commons) and P7/P8 Bilibin „Morosko"
  (public domain, Wikimedia Commons) credits present in German form.
- **P1 masthead top line zoom crop** (scratch-proof-ru-de/qc/
  crop-p1-badge-date.png): badge `TEXT AUF RUSSISCH　ERKLÄRUNGEN AUF
  DEUTSCH` and date string `НЕДЕЛЯ С 28 ДЕКАБРЯ 2026 ГОДА ПО 3 ЯНВАРЯ
  2027 ГОДА` are clearly separated, no text–text collision. Seam crops
  also viewed: P2 HINWEIS gloss (`ярмарка ein festlicher Markt`, clear
  space), P7 error clinic, P8 answers head.
- **Cyrillic↔Latin seam scan, both directions** (own char-geometry scan
  on print PDF, PyMuPDF rawdict): 429 junctions (265 Cyr→Lat, 164
  Lat→Cyr), **0 overlaps** (gap < −0.5 pt).
- **Russian core frozen verbatim**: text.md comparison vs core — all
  long Russian article paragraphs present unchanged; differences are
  only explanation layer, exercise-type labels and the #150 label.
  Matching/cloze stems frozen: 135 stem entries identical except the 5
  matching instruction labels translated (`Daten zuordnen`, `Zuordnen`,
  `Daten und Städte zuordnen`); all 20 matching items and matching
  answer notes Russian verbatim, dates in stems not translated.
  Answer keys identical to core (150/150; #150 model label German).
- **German explanation layer native and complete**: text.md read in
  full (922 lines) — glosses, bridges, word cards, captions, error
  clinic, golden-phrase glosses, all 150 answer notes checked against
  keys and stems. No residual Russian/English explanation (`Пояснение`
  ×0 in print text; `key:`/`## Page`/`## Answers` are exporter
  convention, identical in core). Source-limit qualifiers retained
  (P6 chart: „Bundesweite Zahlen nach dem Gesetz; die Renten ändern
  sich im Januar nicht"; box-office and federal figures as in core).
- **Exercises/answers**: numbering 1–150 continuous (matching ranges
  25–28/39–42/57–60/75–78/141–144), answers section 150/150, model
  text recounted 89 words. Spot arithmetic re-verified: 28 935 −
  27 093 = 1 842 (6.8%); P6 week 4 holiday / 3 work days; chart values
  27 093 / 28 935 / 20 227 / 19 620 as printed.
- **Dates/weekdays** (`date -d`, Europe/Moscow): 28 Dec Mon, 29 Tue,
  30 Wed, 31 Thu, 1 Jan Fri, 2 Sat, 3 Sun, 7 Jan Thu, 9 Sat, 10 Sun,
  11 Mon, 14 Thu — all printed weekday/date pairings correct, incl.
  P6 calendar strip (пн 28 … вс 3) and P7 next-week preview.
- **text.md internal semantics grep = 0** (standalone serif/sans, colour
  values, font names, build-log fragments, `P*-col*` flow labels, SOP/
  proofread/occlusion/lint/excerpt/scratch). Stems present, golden-
  phrase sources Seite 1–7 present (8 phrases, check_core golden 8,
  BAD 0), TOC page numbers Стр. 2–8 present and correct.
- **ABSTRACT.txt**: German, single line, no ASCII double quotes,
  framework „150 Übungen zu den Themen dieser Woche" present, topics
  match the issue.
- **TO-FILL ×10** carried verbatim — list identical to core, none
  filled (text.md and print text both ×10).
- **Mechanical gates re-run by proofreader**: occlusion_audit 0 flags
  (selftest OK); boxtitle 81 titles, 0 DEFECT/0 OBSERVE/0 marginal;
  spill_sweep 0 SPILL (188 OBSERVE); p8 compare CLEAN, noted 150/150
  both sides, missing/extra/keydiff empty; check_core golden 8, gloss
  fails 0, orphan line-starts [] (one same-baseline p1 `полночь` vs `»`,
  core-identical, card viewed clean); freeze diff added CJK only
  U+3000 ×55, added Latin = German explanation layer; pdftotext print
  = web byte-identical (64,940 B each); both PDFs 8 pages,
  1462.5×2025 pt; P8 minimum font 9.75 pt; footer `Seite N von 8` ×8,
  `RUSSISCHE WOCHENZEITUNG VOL.10` ×8.

## Four SHA re-verified (match KIT and dispatch)

- text `2026-w53-ru-de.text.md`: 70,026 B
  `76710856e2a3628e2bd90b06e4f22b729628a323ff0e2973a210c854f1736a97`
- print `Lucerna-VOL10-ru-de.pdf`: 573,883 B
  `2b50ea0672913e53ab0e495d58efbfa1a34cae3cf876943e5ea785c5116cc855`
- web `Lucerna-VOL10-ru-de.web.pdf`: 599,595 B
  `dc3bdc3976ced346edffe157a844b64b4f73b0f28ea111b5318b99da4a3a8ec8`
- ABSTRACT.txt: 573 B
  `d12316f6fc53bb985d86279dbf6646b808c2f7e2bd1ee648c28322f65b7f8cde`

## Verdict

FINAL — zero issues in this independent round. Ready for insert.
