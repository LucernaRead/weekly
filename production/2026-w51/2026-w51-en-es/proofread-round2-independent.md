# Proofread — round 2 INDEPENDENT (2026-12-07)

Edition 2026-w51-en-es (target en, reader es), VOL.8, week Dec 14–20, 2026.
Cascade build 3 (after the E1–E4 fix). Independent proofread on the
RENDERED product + fresh sources searched by me today. I did not build
this edition and did not run the cascade; the cascade FIX-LOG and the
round-1 independent report were read first, then every claim was
re-measured or re-checked from the files and the web. No edition source
was edited. No commit, no push.

Logs for this round:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-en-es-r2-dec07/`
(run.log, registry.json, freeze-diff.txt/json, p8-extract/compare,
occlusion/boxtitle/spill, print/web pdftotext, pymupdf.txt,
svg-sha256-*.txt, sha256-edition-before.txt).

## Measured artifacts (SHA-256, measured by me from the files)

- Print PDF `The-Lucerna-VOL8-en-es.pdf` — 16,618,162 bytes —
  `f0a643298f2e6d0aade012c462624789b835a214c3518338de9da92fd9830afd`
- Web PDF `The-Lucerna-VOL8-en-es.web.pdf` — 1,844,719 bytes (< 7 MB) —
  `2658822dc241fb6dc3935647b0f9c93cbab05379e6d7096e7e20f940003a4324`
- Text export `2026-w51-en-es.text.md` — 52,588 bytes / 50,937 chars —
  `f28ff55258b8c80811eb75891ba5e0df76e49f5f4c70e4400ceb56c63e16307c`
- ABSTRACT.txt — 488 bytes / 478 chars —
  `e900b0f825ee047b1351212a0f4d3a0f1baca620986cddd98e739c6eedece87b`
- All four match the FIX-LOG build-3 values and the WEEKLY-KIT.md §3
  values exactly. Core for comparison: build 7, whose round-4
  independent proofread is FINAL, 0 issues (verified on disk).

## E1–E4 fresh verification (my own web searches today, not the cascade's notes)

- **E1 — two days, not three.** Screen Daily UK release calendar,
  Radio Times, ornapo (all Dec 2026): Avengers: Doomsday opens in UK
  cinemas Wednesday, December 16; Dune: Part Three opens Friday,
  December 18 — two days apart in the UK; both open December 18 in
  the US. Weekdays re-checked with `date -d` (America/Toronto):
  Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 21 Mon,
  Dec 10 Thu, Dec 6 Sun, Dec 13 Sun — all match the edition.
  Occurrence count (not line count) in the sources: "two days" 2× in
  content34.py:17 (lede + closing sentence on the same line), 2× in
  content7.py (:52 golden, :69 Q102 stem), 4× in text.md, 1×
  "en dos días" in ABSTRACT.txt. "three days" 0× in all content*.py
  + ABSTRACT.txt + text.md + both PDF text layers. "en tres días" 0×.
  The five fixed target lines are byte-identical to core build-7
  (Q102 differs only in the Spanish instr label "Completa").
- **E2 — Tongue for Atkinson; Wood already out.** ICC, TNT Sports,
  ESPNcricinfo-derived reports (Dec 2026): England made one change
  for the third Test, Josh Tongue replacing Gus Atkinson; fast bowler
  Mark Wood ruled out for the rest of the series (left knee injury,
  after Perth; Will Jacks took Wood's place in the XI from the
  second Test). content34.py:106 now reads verbatim the core
  build-7 sentence: "England have made one change: Josh Tongue
  comes in for Gus Atkinson. Mark Wood is already out of the rest of
  the series with a knee injury." The old sentence
  "Josh Tongue comes in, and Mark Wood is out with a knee injury."
  is 0× everywhere (sources, text.md, both PDF layers).
- **E3 — day Test, red ball.** ECB/Cricket Australia fixtures and
  third-Test previews: third Test Adelaide Oval Dec 17–21, first
  ball 10:30am AEDT, red Kookaburra (only the third red-ball Test
  at Adelaide since 2015); the day-night pink-ball Test was the
  second, Gabba Dec 4–8. content34.py:117 now reads: "The third
  Test is played in daylight, with a red ball — and the first
  session, in the Adelaide heat, is the hardest time to bat."
  "under lights" 0× everywhere.
- **E4 — more than double.** Meta compliance update Dec 6, 2026
  (reported Dec 6–7): 1,536,000 accounts barred (1,059,000 Instagram
  + 477,000 Facebook), Meta's own wording "a significant increase
  on the more than 750,000" reported in the August update (to
  June 30). 1,536,000 / 750,000 = 2.048, so "more than double" is
  arithmetically correct. content56.py:17 now reads: "That is more
  than double the 750,000 it reported at the end of June."
  "That is double the 750,000" 0× everywhere.

## Gates re-run by me (shared tools, tools/venv/bin/python throughout)

- **run.py (scratch copy only, never in the edition dir): rc=0,
  TOTAL exercises: 150, MODEL words: 99.** Zero FLOW OVERFLOW /
  HEAD TOO WIDE / BOX TITLE TOO WIDE. All flow ends match the KIT
  §3 figures exactly (P1-quiz 2487, P2-ex 2231, P3-main 1694,
  P4-main 1375, P5-main 1375, P6-main 2471, P7-main 1977,
  P8-keys 2512/2560 flow cursor).
- **Freeze baseline (core-en): 8/8 SVGs byte-identical, rc=0**;
  core SVGs re-hashed unchanged afterwards. **My scratch build
  reproduces the shipped edition SVGs 8/8 identical** (sha256 diff
  empty) — the shipped SVGs are exactly what the current sources
  build. SVG first-16 hashes match WEEKLY-KIT.md §5, all 8.
- **Build-2 → build-3 SVG text-node diff: exactly the four fixes,
  nothing else.** p1/p2/p6/p8 byte-identical to build 2; p3 only
  the two E1 lines; p4 only the E2 paragraph re-wrap (225→227
  nodes) + the E3 box re-wrap; p5 only the two E4 lines; p7 only
  the golden sentence + Q102 stem. This independently proves build 3
  = build 2 + the four cascade fixes, so round 1's full fresh
  fact-check of build 2 (0 issues) still covers everything else.
- **Freeze diff (core build-7 SVG → edition SVG): rc=0.** Per page
  +21…+76 / −17…−77 strings (identical ranges to build 2). Added
  CJK = 9 chars, all U+3000 ideographic spaces (SOP §1.1
  separator, no CJK text). Added Latin strings 271 = Spanish
  explanation layer only.
- **p8.py extract (edition p8-test.svg): noted set 76/150, all 150
  keys present, missing=[].** **compare --total 150: EXTRA_ONLY,
  missing=[], extra=[38, 41], keydiff=[150], rc=0** — identical to
  the build-2 adjudicated acceptance. Extras are the Spanish notes
  "taquillazo b" / "latiguillo c" (12 chars, print) vs the core's
  English "blockbuster b" / "catchphrase c" (13 chars, do not
  print). I re-ran the same compare on W50 en-es as the reference:
  EXTRA_ONLY, extra=[95], keydiff=[150] — the same adjudicated
  class, not a new deviation.
- **Occlusion audit: 0 flags** (selftest OK, all 6 planted classes
  fired), rc=0. **boxtitle_check.py: 22 titles, 195 body lines,
  0 DEFECT, 0 OBSERVE, 0 marginal.** **spill_sweep.py: 36 boxes,
  155 candidates, 0 SPILL, 155 OBSERVE.**
- **Font minima (PyMuPDF on the print PDF): whole-doc min 11.25pt,
  P8 min 11.25pt** — at the SOP target.
- **Print vs web PDF text: raw byte-identical (46,836 bytes) and
  -layout byte-identical (101,138 bytes).** Web PDF has a text
  layer. In the print layer: "two days" 4×, "more than double the
  750,000" 1×, "already out of the rest of the series" 1× and
  "in daylight, with a red ball" 1× (whitespace-collapsed; raw
  pdftotext interleaves columns, so the E2 sentence reads split —
  "change: Josh Tongue comes in for Gus" / "Atkinson. Mark Wood is
  already out" — and is verified whole in the SVG text nodes and
  on the P4 card). Old wordings 0× in both layers, raw and collapsed.

## Target identity (diff vs core build-7, checked by me)

- content*.py diffs: **0 f.para / f.head / f.title lines differ**
  in content12/34/56/7.py; content8.py has exactly 2, both the
  "— Page N —" → "— PÁGINA N —" separator. **f.ex key sequences
  identical in all five files.** All other diffs are explanation
  layer (Spanish glosses/bridges, instr labels, type names, match
  word lists, notes, masthead/tagline, Readers' Corner, P8
  answer-note translations). content56.py has zero f.para/f.head
  diffs at all.
- text.md vs core text.md: 408 changed lines, all Spanish
  explanation-layer translations (sampled and classified; answer
  lines unchanged except Q150's label).
- Registry (re-dumped by me from the edited sources into my own
  scratch dir): **150 entries, n 1–150; by page 10/17/18/18/18/
  18/12/39; by level A2 58 / B1 68 / B2 24; types match the KIT.**
  Keys vs core registry: **identical except Q150** (translated
  label only — "pregunta abierta: texto modelo en el cuadro" vs
  the core's "open question — see the writing box; model text in
  the box"). Q102 unchanged: {"n": 102, "page": 7, "level": "A2",
  "type": "Completar la frase de oro", "key": "films",
  "note": "films = en el cine"}. No registry key or note contains
  "three", "Tongue", "Wood", "Atkinson", "lights" or "double".
  **Printed keys in the P8 SVG vs registry: 150/150 present,
  none missing.**

## P8 keys flow end — measured by me on the RENDERED print PDF

- Last key baseline (PyMuPDF span origins, pt ×4/3 → SVG units):
  **y = 2558.78** ("(ayuda del gobierno: 100 libras) · 88. A ·
  89. B · 90. C · 91. B ·" / "previews started on December 15."),
  i.e. **1.22 units inside the 2560 line**. Q150 itself sits at
  y=2465.5 with its wrap at y=2485.0. Footer rule at 2596, footer
  text baseline at 2624. **Judgment: acceptable, NOT a defect.**
  (My first pass read the line-bbox bottom, 2562.76 — that is the
  descent, not the baseline; the baseline figure above governs
  and matches the FIX-LOG and round 1 exactly.) Confirmed on the
  P8 card: the last key line "150. pregunta abierta: texto modelo
  en el cuadro (se valora por el contenido)" sits clear of the
  footer, no clip, no intrusion.

## TO-FILL ×6 — all verbatim, boxed, unfilled

T1 I'm a Celebrity winner (P1), T2 SPOTY winner (P1), T3 Strictly
winner (P3), T4 Ashes 3rd Test result (P4), T5 Matchweek 16
results (P4), T6 Bank of England decision (P6). All six present
verbatim in the sources, the text.md export and the printed text
layer, and boxed on the cards with "will be filled in here before
printing" and no winner/result/decision stated as fact anywhere.

## Page-by-page visual review (all 8 cards viewed by me)

- **P1:** kicker, lead (114/115, 958 pages, £830.69m), TO-FILL
  T1/T2 boxes, SEARCHES, IN BRIEF, word of week, Lightning Quiz
  Q7–Q10, footer "Página 1 de 8". Clean.
- **P2:** gloss box, THE CALENDAR, SAY IT strip, AND YOU? in
  Spanish, exercises 11–27 fit, footer clean. Clean.
- **P3:** lede "open two days apart" + closing "Two films, two
  days — and one very busy cinema." read in full; TO-FILL T3
  boxed; Q28–Q33 options consistent with the article (Dec 16 /
  Dec 18 / Dec 19 / Dec 24 / Dec 25 / 75th); footer clean. Clean.
- **P4:** WHY ADELAIDE? box reads in full ("played in daylight,
  with a red ball — and the first session, in the Adelaide heat,
  is the hardest time to bat."), fits inside the box; "one change"
  paragraph reads "...Josh Tongue comes in for Gus Atkinson.
  Mark Wood is already out of the rest of the series with a knee
  injury." in full; TO-FILL T4/T5 boxed; footer clean. Clean.
- **P5:** "That is more than double the 750,000 it reported at
  the end of June." reads in full, fits in the column; THE BAN IN
  NUMBERS box (1,536,000 / 81% / A$99m); the photo's two-letter
  edge sliver is the known core non-defect (part of the PD source
  photo); footer clean. Clean.
- **P6:** TO-FILL T6 boxed; chart numbers all present
  (14m / 10.3m / 4% / £2,166 / £1,723 / £443 / £100; 2,166−1,723
  = 443 checks); footer clean. Clean.
- **P7:** golden sentence "Two films, two days — and one very busy
  cinema." and Q102 "“Two ___, two days — and one very busy
  cinema.”" both read in full; Readers' Corner + example-letter
  disclosure in Spanish, promise rolled to VOL.9, no invented
  reader letter; Error Clinic Q108–111 fit; footer clean. Clean.
- **P8:** "Opciones:" label; ANSWERS header in Spanish;
  "— PÁGINA N —" separators; H WRITING [B1] + MODEL box
  (99 words); keys end per the measurement above. Clean.

## Notes (not issues)

- Round 1's full fresh fact-check of build 2 stands: build 3
  differs from build 2 only in the four fixes (proven above by
  the SVG text-node diff), and I fresh-verified all four fixes
  plus the weekdays myself.
- Side effect to know about: the edition's `dump_reg.py` hardcodes
  its output path to the builder's scratch dir
  (`scratch-fanout-en-es-dec07/registry.json`); running it in my
  scratch copy rewrote that file. Content is byte-identical to my
  own registry dump (verified with `cmp`), so nothing was lost or
  changed — but the hardcoded path is a wart worth fixing in the
  tool, not in this edition.
- The KIT §3 "P8-keys 2512/2560" figure is the run.py flow-cursor
  value (my run.log shows the same 2512); the stricter baseline
  measurement (2558.78) is given alongside it in the KIT and
  governs. Not an issue.

## Issues

### 1. WEEKLY-KIT.md:48 — ABSTRACT.txt byte count is stale (build-2 figure)

- **File:line:** `WEEKLY-KIT.md:48` (Spec section).
- **Evidence:** line 48 says "ABSTRACT.txt: Spanish, one line,
  practice framing, **489 bytes**." The file on disk is **488
  bytes** (478 chars) — `ls`, `wc -c` and SHA-256 all agree, and
  the FIX-LOG itself records "ABSTRACT.txt: 488 bytes (was 489)".
  The KIT's own §3 line 174 correctly says 488 bytes, so the KIT
  contradicts itself: 489 at :48 vs 488 at :174. The cascade
  refreshed §3 to the build-3 sizes but missed the Spec-section
  line, so the FIX-LOG claim "WEEKLY-KIT.md §3 refreshed" is
  true only for §3. Every other byte/size figure in the KIT was
  re-measured by me and is correct (print PDF 16,618,162; web PDF
  1,844,719; pdftotext 46,836 / 101,138; text.md 52,588 bytes /
  50,937 chars; all SVG hashes; all flow ends).
- **Pages affected:** none — the KIT is not rendered into the
  paper; the paper itself (all 8 cards, both PDFs, text.md,
  ABSTRACT.txt) is correct.
- **Fix:** change "489 bytes" → "488 bytes" on WEEKLY-KIT.md:48.
  No rebuild, no re-render needed; re-verification is re-reading
  the line. (I did not make the fix: the task forbids editing
  edition files.)

**Verdict: NOT FINAL — 1 issue.**
