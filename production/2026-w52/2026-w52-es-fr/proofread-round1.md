# Proofread round 1 (builder self-check) — W52 es-fr, VOL.9

Builder's own full pass, 2026-12-14. Not a FINAL verdict; an independent
proofreader follows.

## Scope

- Read the full exported text (`2026-w52-es-fr.text.md`, 2,042 lines,
  all 8 pages) line by line: Spanish core against the core edition
  (frozen; freeze diff + registry diff below), French explanation layer
  for grammar, agreement, deadline semantics and consistency with the
  Spanish examples it glosses.
- All 150 answer notes checked against stems, article and charts
  (prize/tax arithmetic: 400 000 − 40 000 = 360 000, 20 % = 72 000,
  328 000 in hand; second prize 125 000 − 17 000 = 108 000;
  176 = absolute majority of 350).
- Dates/weekdays re-checked with `date -d` (Europe/Madrid):
  Mon 21, Tue 22, Wed 23, Thu 24, Fri 25, Sat 26, Sun 27, Mon 28,
  Thu 31 Dec 2026; Fri 1, Tue 5, Wed 6 Jan 2027; Mon 22 Mar 2027.
  All consistent with the edition text.
- TO-FILL census: 10 in the SVGs, 10 in the text export, identical
  slots to the core. 29-N wording verbatim: proclamation not complete
  at the 14 Dec close; no party seats printed as official results.
- Sentences of the week: each of the 8 quoted sentences occurs in the
  body (P1–P6) and again in the P7 box, verbatim Spanish; French
  translations one line each.
- Known defect classes checked specifically: French glosses of Spanish
  examples (compartir/tocar/corazonada, cuando + subjunctive,
  es probable que, me gustaría as polite conditional); deadline
  semantics (market "jusqu'au 31 déc. inclus", prizes "réclamables
  jusqu'au 22 mars 2027 inclus", groups "dans les cinq jours");
  first-vs-order (premier tour wording); same-string mapping against
  answer keys and fact boxes (registry diff only [137, 138, 150], the
  two translation keys and the open-task label); no CJK in visible
  text, so no CJK-Latin junction ink issues (style/edge scans in KIT).

## Findings fixed during the build

1. P1 headline flow overflow (French bridge/box glosses longer than the
   core's Chinese): shortened glosses; flow ends 1743/1828, zero
   FLOW OVERFLOW / HEAD TOO WIDE.
2. P3 exercises ended 2584/2580 and P8 keys 2590/2560: shortened
   instructions/notes; P3-ex 2554/2580, P8-keys 2533/2560.
3. boxtitle_check 5 DEFECT (box subtitles too wide): shortened to
   Chiffres / Sommaire / Chiffres / Probabilité / Erreurs; 0 DEFECT.
4. French polish from the full read: "Volume 1 sorti…" fragment to a
   full sentence; "sous cinq jours" to "dans les cinq jours";
   "Focus langue" to "Point langue"; "Offres-tu de l'occasion" to
   "Offres-tu un cadeau d'occasion".

## Verdict

Zero findings remaining after the fixes above; all mechanical gates
green (see WEEKLY-KIT.md Measurements). Cards visually checked after
render. Independent proofread still required before FINAL.

## Takeover verification (2026-12-14, second builder)

First builder was killed by restart drain after SVG generation, before
render. Takeover re-verified instead of trusting: core four SHA re-hashed
(match), run.py re-run reproduced all 8 SVGs byte-identical, freeze
diff / p8 compare / occlusion / boxtitle / spill re-run with identical
results, French layer re-read in full via core-vs-edition text diff
(482 changed lines; defect classes re-checked: example glosses, modal
envisage for se plantea, deadline inclus/dans les cinq jours, premier
tour, same-string keys, French number format 400 000 / 8,6 %, dates
via date -d Europe/Madrid). Render done under render lock (avail
1444MB at claim); 8 cards visually checked — no overflow, overlap or
footer intrusion; badge and footer on every page. pdftotext print/web
byte-identical (55,810 B). One observation kept: P1 figures box French
gloss omits the 1.807 prize balls (Spanish line in same box carries
it); not an error. Zero findings requiring changes. Independent
proofread still required before FINAL.

## Takeover verification 2 (2026-12-14, third builder)

Second builder's report was lost in the 13:46 EST restart drain; files
were already complete on disk. Re-verified without trusting the record:
core four SHA re-hashed (match dispatch), run.py re-run reproduced all
8 SVGs byte-identical (TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE),
checks.py PASS (TO-FILL 10, CJK ideographs 0, ABSTRACT one French line),
freeze diff (added CJK 9 = U+3000 only, added Latin 480), p8 compare
CLEAN 150/150 keydiff=[137,138], occlusion 0 flags, boxtitle 0 DEFECT,
spill 0 SPILL, style rc=0 (P8 min 10.12pt), edge scan 0 TOUCH/0 NEAR,
pdftotext print/web byte-identical 55,810 B, both PDFs 8 pages.
8 cards visually checked page by page: no overflow, overlap or footer
intrusion; French layer spot-checked (envisage for se plantea,
jusqu'au 31 déc. inclus, réclamables jusqu'au 22 mars 2027 inclus,
dans les cinq jours, 400 000 / 8,6 %); dates via date -d Europe/Madrid.
29-N: no party seats printed as official results. Zero findings
requiring changes; no re-render needed (SVGs identical, PDFs already
q80-compressed). Independent proofread still required before FINAL.
