FINAL — W52 es-de (VOL.9, 2026-12-21–27) independent proofread, fresh full round after fixes

Zero findings in this complete round. No insert/commit/push performed;
weekly-direct untouched; no edition file modified except this report.

## Previous-round findings re-verified (all truly fixed)

1. Self-proof report: proofread-round1.md now exists (full-text read,
   150 answer notes, 8 cards, dates, gates).
2. KIT: WEEKLY-KIT.md is this edition's own (cmp vs core-es KIT differs
   from line 1; German layer, German ABSTRACT, edition four SHA,
   measurements). Counts re-measured in a scratch rebuild (registry):
   150 total, by page 10/18/18/18/18/18/12/38, by level A2 48 / B1 74 /
   B2 28, by type Sätze vervollständigen 47, Multiple Choice 52,
   Wörter zuordnen 16, Sätze bilden 7, Sätze umformen 6, Richtig oder
   falsch 4, Lückentext (Auswahl) 13, Übersetzen 4, Schreiben 1;
   MODELO 89 words (recounted). All match the KIT. SVG sha256 in the
   KIT match the files on disk (8/8).
3. Answer 103: "escribir → escribiremos (wir werden schreiben)" —
   future kept, matching 101 (wird gezogen) and 102 (ich werde essen).
4. Modality (se plantea = considering): answer 65 "56 % erwägen
   Gebrauchtes (Milanuncios)", answer 128 "56 % erwägen Gebrauchtes",
   P5 chart "erwägen Gebrauchtes (Milanuncios/Appinio)". The old
   strengthenings ("wir schreiben)", "56 % gebraucht/schenken") occur
   nowhere in text/KIT/SYNC-LOG.
5. SYNC keydiff: SYNC-LOG.md carries an explicit correction —
   p8.py compare keydiff is [137, 138], not [137, 138, 150] (150 note
   wording only, key identical); KIT states keydiff=[137, 138].
   Re-run below confirms [137, 138].

## Full round (not only the fixed spots)

- Whole exported text read (2,017 lines, P1–P8, all 150 answer notes)
  against the Spanish core: Spanish core text/stems/keys unchanged
  (diff vs core is the explanation layer only); German glosses name
  words present in the articles; no Chinese/other-language explanation
  residue (freeze: added CJK 15, all U+3000; style_check CJK visible 0).
- Tense/modality sweep of the whole German layer: 16–20 ir a +
  Infinitiv (ich/du/wir/sie werde(n)); 101 wird gezogen, 102 ich werde
  essen, 103 wir werden schreiben; 106 me gustaría = ich hätte gern;
  109–111 cuando / es probable que + Subjuntivo, P7 bridge "es
  probable que / quizá + Subjuntivo = unsicher"; 140 hay que = man
  muss; considering modality kept at P5 chart and answers 65/128.
  No flattening or strengthening found. Scope/denominator/total and
  deadline anchors kept (OCU 17 alimentos / 7 ciudades "Stichprobe,
  kein Landespreis"; 56 %/70,4 % Milanuncios/Appinio, 42,7 %/177 Euro
  Shopfully/YouGov, 31 %/73 % OBS; 176 of 350; 400.000 − 40.000
  exento, 20 % of 360.000 = 72.000, netto 328.000; 2. Preis netto
  108.000; 192 + 178 = 370; "binnen 5 Tagen", "Abholung bis
  22.3.2027" — deadline inclusive).
- German number formats correct throughout (56 % with space, 8,6 %,
  42,7 %, 2,87 Mrd., 400.000, 328.000, 15.304); no digit% without
  space anywhere. Spanish core formats untouched.
- Golden sentences P7: 8/8 quoted from this issue (spot-checked
  occurrence count 2 = body + P7), German short glosses keep their
  qualifiers (incl. "Plattform brach kurz ein" for temporalmente);
  And-you bridges and VOL.10 preview keep dates/qualifiers.
- Answers 1–150 rechecked against stems/articles/charts; numbering
  continuous 1–150 (registry), P8 note-set equal to core.
- TO-FILL: 10 markers, set byte-identical to core (P1x1 P2x2 P3x1
  P4x4 P6x2). 29-N: proclamation stated not completed at 14 Dec close,
  no party seats printed as official results (P6 + answer 91
  "14.12.: Proklamation offen"); El Gordo Tue 22 9:00, new Cortes
  Wed 23 10:00 as in core.
- Dates/weekdays re-verified with date -d (Europe/Madrid): 21 Mon,
  22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon, 31 Thu;
  2027-01-01 Fri, 01-02 Sat, 01-04 Mon, 01-05 Tue, 01-06 Wed,
  03-22 Mon; 2026-11-06 Fri, 11-26 Thu, 12-19 Sat, 12-20 Sun — all
  match print and German notes.
- ABSTRACT.txt: German, single line, 356 B, no ASCII double quote,
  names La Lucerna / VOL.9 / 21.–27. Dezember 2026 / topics / 150
  exercises A2–B2 / German explanations.
- Section headers match core (VIDA/CULTURA/DEPORTE/JUVENTUD/A FONDO/
  LENGUA/EJERCICIOS Y RESPUESTAS with German furniture); shortened
  box titles (Inhalt / Läufe / Zahlen / Fehler / Übungen + Antworten)
  fit their boxes.
- 8 cards viewed full size (P1–P8): no overflow, overlap, footer
  intrusion, clipped German, or header/instruction right-edge
  collision; images + credits present; masthead badge and footers
  correct (SPANISCHE WOCHENZEITUNG VOL.9 / Seite N von 8); fixes
  visible on P5 chart and P8 answers 65/103/128.

## Gates re-run by this proofreader (all green)

- occlusion_audit (venv python, real run, no --selftest flag):
  selftest OK internally, 0 flags, NEW vs core 0.
- boxtitle_check: 47 titles, 323 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep: 38 boxes, 158 candidates, 0 SPILL (158 OBSERVE).
- p8.py extract 150/150; compare CLEAN, missing=[], extra_count=0,
  uncertain=[], keydiff=[137, 138].
- freeze.py diff: added CJK 15 (all U+3000), added Latin strings 450
  (German layer + re-wrapped Spanish).
- style_check rc=0: 8 pages, paper #fbfaf6, badges 138
  (A2 42 / B1 71 / B2 25) mismatch 0, CJK visible 0, P8 min 10.12 pt.
- pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical, 52,911 B each; both PDFs
  8 pages (web text layer present).
- Scratch rebuild (run.py in a scratch copy, not the edition dir):
  rc=0, zero FLOW OVERFLOW / HEAD TOO WIDE, TOTAL 150, MODELO 89,
  8/8 SVG byte-identical to the edition SVG.

## Four SHA-256 re-computed (match fixer report and KIT)

- text 51,974 B b6727ec9268849bb07e43ba1d3688ceb72f0b8a6721efad8657de1e17b8c9435
- print 466,453 B cd05677ee66d7f408066d977e5e8659f77eb4b6f8b4a7a0cecbf0c4bb06c301f
- web 283,328 B ad56ed472976a354fae84ad79fe15db7ea3d5868a2afe9a90586cab0e7a2fa3c
- ABSTRACT 356 B ad327718e58e232acece5a2a11a8f31aa07fe7b575aa3c909902493ffbddcfd6

Core-es four SHA also re-verified unchanged (text 53,052 B
57d9c792…, print 2,429,198 B b0b9ba23…, web 711,879 B be76b5d6…,
ABSTRACT 244 B 4d55d5eb…).

Verdict: FINAL — one complete independent round, zero findings.
