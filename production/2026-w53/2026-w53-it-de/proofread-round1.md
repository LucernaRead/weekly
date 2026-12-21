# Builder self-proofread round 1 — 2026-w53-it-de (NOT FINAL)

Date: 2026-12-21. Builder self-check only; a fresh full independent
proofread round is still required before any FINAL verdict.

## Scope
- SOP, fan-out brief, trend-it, core-it KIT, it-en KIT and es-de KIT
  read in full before building.
- Core-it round-6 independent proofread FINAL (0 findings); core
  four SHA verified against core KIT §8 before copying and again
  after the final render (unchanged).
- All visible text checked via the text export (1,876 lines) and all
  8 cards visually inspected page by page.
- All 150 answer keys compared with the core registry (identical
  except the no. 150 open-task label, translated); levels/pages
  identical. P8 note-set equality with core via p8.py compare CLEAN.
- Weekdays re-verified with `date -d` Europe/Rome (28 Mon – 3 Sun,
  5 Tue, 6 Wed Jan; 16 Tue, 20 Sat Feb 2027).
- TO-FILL: 11 printed markers, matching the core's 8 groups; nothing
  pre-written. Reader-letters disclosure in German, promise rolled
  to VOL.11, as in the core.
- Gloss terms (with articles) checked against this issue's
  articles; German meanings in the HINWEIS boxes.

## Findings during build (all fixed, whole issue re-rendered)
1. German gloss boxes overflowed P2/P3/P6 main flows and P8 answer
   notes overflowed the keys flow: gloss term lists trimmed and
   German notes shortened (explanation layer only).
2. P7 Manzoni image NOSPACE from a longer German bridge note:
   bridge shortened.
3. Box titles too wide: P1 «LA PAROLA DELLA SETTIMANA　WORT DER
   WOCHE» ran off-page (occlusion EDGE), P7 «ERRORI TIPICI　TYPISCHE
   FEHLER» and «LETTERE DEI LETTORI　LESERBRIEFE» boxtitle DEFECTs:
   shortened to LA PAROLA　WORT DER WOCHE, ERRORI TIPICI　FEHLER,
   LETTERE　LESERBRIEFE.
4. P1 top centre line overlapped the date line: centre line is now
   «JEDE WOCHE AUF ITALIENISCH» only.
5. Verb-form answer notes still Italian («al futuro», «plurale»):
   Germanised («im Futur», «Plural», German verb glosses).
6. render.py inherited `os.getsize` typo from the it-en map entry:
   fixed to `os.path.getsize`.

## Final self-check result
- run.py TOTAL 150, zero warnings; checks.py PASS; freeze baseline
  8/8 byte-identical; freeze diff adjudicated (added CJK only
  U+3000 ×49; added Latin = German explanation layer; no article
  text removed); p8 extract 150/150, compare CLEAN; occlusion
  0 flags; boxtitle 0 DEFECT; spill 0 SPILL; pdftotext print/web
  byte-identical plain (52,421 B) and -layout (113,704 B); JPEG q80
  text layer byte-identical, render diff ≤0.000267; P8 min answer
  font 9.75 pt, last answer baseline 1902.3 pt.
- No remaining builder findings. Not self-certified FINAL.
