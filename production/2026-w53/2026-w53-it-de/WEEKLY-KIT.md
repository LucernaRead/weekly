# WEEKLY-KIT — 2026-w53-it-de

## §1 Identity
- Edition: `2026-w53-it-de` — Italian target, GERMAN readers.
- Volume: VOL.10. Issue: 28 dicembre 2026 – 3 gennaio 2027 (Monday 28
  December 2026 – Sunday 3 January 2027; weekdays verified with
  `date -d`, Europe/Rome).
- Source: `production/2026-w53/core-it/` (Italian core, round-6
  independent proofread FINAL, 0 findings). Core four SHA verified at
  start and again at the end against core KIT §8: text
  `b1adebf286e73c7941daf43cd43a25237f9f4505dafe6c67d6769141dba2ff9a`
  (50,453 B), print
  `854822534111efea99811dcf87cfaf24dbffeb030595db6f3b42a2dbf24486bc`
  (449,679 B), web
  `a8111222f5dac4db590551f308f1c39c2d9691c3a6e25d3927216ee009282ec7`
  (371,943 B), ABSTRACT
  `f1ca415808d47b46749ebb68d26fcada3d843e2e0fd42e718ad0897d6f7c656f`
  (314 B).
- Target-language content (Italian articles, headlines, exercises,
  keys) is frozen from the core; the explanation layer (glosses with
  German meanings, exercise instructions, captions, P8 answer notes,
  furniture) is in GERMAN, written natively. Masthead badge:
  ITALIENISCHER TEXT　DEUTSCHE ERKLÄRUNGEN — DIE AUSGABE FÜR
  DEUTSCHSPRACHIGE LESER; footer: TEXT AUF ITALIENISCH　ERKLÄRUNGEN
  AUF DEUTSCH (tables.py furniture de × it). TO-FILL markers: 11,
  preserved verbatim, no result pre-written. Reader-letters promise:
  editor's example printed with German disclosure, promise rolled to
  VOL.11, as in the core.
- Fan-out built 2026-12-21 by the it-de fan-out builder. Not published.

## §2 Build / reproduce
- Sources: `bslib4.py`, `svglib.py`, `run.py`, `content12.py`,
  `content34.py`, `content56.py`, `content7.py`, `content8.py`,
  `render.py`, `dump_reg.py`, `checks.py`, `assets/` (7 images +
  CREDITS.md + lucerna-moth.svg, licences as verified in the core).
- Translation applied via scratch `map.json` + `apply_map.py`
  (two-phase: verify all [old, new, count] on a copy, abort writing
  nothing on any mismatch, then apply; 260 entries, 493 replacements;
  plus builder fix scripts fix1–fix6 in scratch: German gloss/bridge/
  answer-note shortening for flow, box-title shortening, P1 top-line
  overlap, verb-note German glosses; whole issue re-rendered after
  the last fix).
- Built with `/home/hatch/workspace/weekly-git/tools/venv/bin/python` only:
  1. `python run.py` — TOTAL 150, zero warnings.
  2. Claim render lock (`tools/render.lock.d/` + owner.txt; final
     render claimed after 1 try, available 887 MB), `python render.py`
     in the edition dir (8 cards + print PDF + web PDF via
     `tools/webpdf.py`), release own lock.
  3. `tools/flate_to_jpeg.py --quality 80` on both PDFs (7 image
     streams swapped in each; text layer byte-identical pre/post;
     render mean-abs-diff at 72 dpi worst page print 0.000102, web
     0.000267; gate ≤0.0005).
  4. `python dump_reg.py` — registry.json to scratch +
     `2026-w53-it-de.text.md` from SVG text.
  5. `python checks.py`; `tools/freeze.py baseline|diff`;
     `tools/p8.py extract|compare`; `tools/occlusion_audit.py`;
     `tools/boxtitle_check.py`; `tools/spill_sweep.py`;
     `pdftotext` plain + `-layout` print vs web.
- `ABSTRACT.txt`: one line, German, practice framing, no ASCII
  double quotes.
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-it-de/`
  (make_map.py, map.json, apply_map.py, fix1–fix6, gate logs/JSON,
  pdftotext extracts, registry.json).

## §3 Counts (registry, verified)
- TOTAL exercises: **150**.
- By page: P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38.
- By level: A2 46, B1 71, B2 33.
- By type: Sätze vervollständigen 62, Multiple Choice 61, Wörter
  zuordnen 12, Sätze bilden 7, Richtig oder falsch 3, Fehler finden
  4, Schreiben 1.
- Model text (P8 H): 88 words (80–100).
- `run.py`: TOTAL 150, **0 FLOW OVERFLOW / 0 HEAD TOO WIDE / 0 NOSPACE**.
- Registry keys vs core registry: identical except no. 150 open-task
  label translated; levels/pages identical.

## §4 Per-page contents
- P1 PRIMA (A2, 10 ex.): Capodanno in piazza Thu 31 Dec; Rai 1
  «L'anno che verrà» from Palermo, Marco Liorni; Napoli/Roma/Genova/
  Sassari/Bologna concerts; Milano free with reservation, 20.000
  places; Torino Inalpi Arena; Canale 5 from Alghero; week calendar;
  Politeama PD photo; cenone mini-feature; IN BREVE. Ex. 1–10.
- P2 VITA　LEBEN (A2, 18 ex.): lenticchie/cotechino;
  Federconsumatori cenone €57,78 / €33,27, 32,5% cut a course;
  Tecnè/Federalberghi travel (19M all holidays, 91% stay in Italy;
  10M Capodanno); botti bans (Treviso); saldi + Epifania/Lotteria
  Italia; ponti 2027 box. Ex. 11–28.
- P3 CULTURA　KULTUR (A2→B1, 18 ex.): Fenice New Year concerts,
  Noseda; Umbria Jazz Winter Orvieto; cinema 31 Dec / 1 Jan, box
  office TO-FILL; Sanremo bridge. Ex. 29–46.
- P4 SPORT (B1, 18 ex.): Bormio Stelvio downhill/super-G 28–29 Dec,
  results TO-FILL; volleyball Coppa Italia quarter-finals 29–30 Dec;
  Serie A MD17 resumes Sat 2 Jan, all ten fixtures; Tuffo nel Tevere
  expected 1 Jan. Ex. 47–64.
- P5 GIOVANI　JUGEND (B1, 18 ex.): Sanremo 2027, 25 Campioni, songs
  secret until 16–20 Feb; New Year's Eve piazzas; Gen Z savings
  surveys (Acri-Ipsos Doxa; GenerationShip named in print);
  «Angry Birds 3». Ex. 65–82.
- P6 APPROFONDIMENTO　VERTIEFUNG (B2, 18 ex.): manovra 2027 — Senate
  28–30 Dec, 31 Dec deadline, esercizio provvisorio, vote outcomes
  TO-FILL; president's year-end message TO-FILL; real-data chart
  (single scale): cenone €57,78 / €33,27, travel €582 / €1.388.
  Ex. 83–100.
- P7 LINGUA　SPRACHE (A2→B2, 12 ex.): dates/times, spero che +
  congiuntivo, periodo ipotetico; ERRORI TIPICI　FEHLER; LA PAROLA
  (il brindisi); LETTERE　LESERBRIEFE (editors' example — no real
  letter arrived, disclosure in German, promise rolled to VOL.11);
  FRASI DELLA SETTIMANA (8, verbatim from this issue); LA PROSSIMA
  SETTIMANA (VOL.11).
- P8 VALUTAZIONE E RISPOSTE　TEST UND ANTWORTEN (38 ex.): sections
  A–H, the week's test; RISPOSTE — all 150 answers with short German
  notes; 150. ✓ model text (88 words).

## §5 Files — sizes and SHA-256
- Print PDF `La-Lucerna-VOL10-it-de.pdf`: 458,449 B
  `694317994e69eb8566f6937f11412615f15d7d8609bfb056a94073160743ba3e`
- Web PDF `La-Lucerna-VOL10-it-de-web.pdf`: 380,772 B
  `ad770cb7ed2af9007d334dba6b88d1ef412045ef8fccfc0bd60e6e4444aeb7ed`
- Text `2026-w53-it-de.text.md`: 51,297 B, 1,876 lines
  `3f81b41e62c6e3a56eafd28e5f22303767adcc778c5b37f82c12970959d289cd`
- `ABSTRACT.txt`: 441 B
  `77f174a9a138ab5e08c13c53a5210d879be407d70d451fce321da1071bde15f7`
- SVGs: p1 `0a772ce7…354` (112,132 B), p2 `bd2451b4…961`
  (70,235 B), p3 `9e1df916…5f5` (59,116 B), p4 `38769d24…c08`
  (96,931 B), p5 `bb0eabdf…59b` (58,245 B), p6 `fe2db5fb…d68`
  (39,857 B), p7 `a4874e67…ea` (40,271 B), p8 `399a14f1…baa`
  (101,023 B).
- Cards (1950×2700 PNG): p1 1,087,052 B, p2 1,046,646 B, p3 928,911 B,
  p4 984,772 B, p5 973,614 B, p6 913,933 B, p7 704,540 B,
  p8 1,144,605 B.

## §6 Gates (all passed 2026-12-21)
- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE / 0 NOSPACE.
- `checks.py`: PASS (8 golden FRASI quotes with measured counts
  [1,1,2,2,1,1,1,1]; footer ×8; badge ×1; page lines 1–8 ×1;
  TO-FILL == 11; forbidden 2026-w53 / W53 / TODO / standalone
  "cover" all 0).
- Freeze baseline (self-reproduction): **8/8 byte-identical**,
  core SVGs unchanged by the run.
- Freeze diff core-vs-edition: adjudicated — added CJK is only
  U+3000 (49, the bilingual-head separator); added Latin 479 strings
  are the German explanation layer; the only removed strings longer
  than 90 chars are the P1 Politeama caption (explanation layer);
  no article text removed.
- `p8.py extract`: **150/150**. `p8.py compare`: **CLEAN,
  missing=[] extra_count=0 uncertain=[] keydiff=[]** (note-set
  equality with core).
- Occlusion audit: **0 flags** (selftest OK, all 6 planted classes
  fired, clean controls silent; NEW vs core 0).
- Boxtitle check: **0 DEFECT**, 0 OBSERVE, 0 marginal (26 titles,
  212 body lines).
- Spill sweep: **0 SPILL** (29 boxes, 101 candidates, 101 OBSERVE —
  adjudicated: head/band texts near box edges or geometry identical
  to the core).
- pdftotext print vs web: plain **byte-identical** (52,506 B);
  `-layout` **byte-identical** (114,538 B). Both 8 pages,
  1462.5×2025 pt, embedded text layer (pdffonts: subset embedded
  Newsreader/UnifrakturMaguntia + CJK faces from shared furniture,
  no CJK text printed beyond U+3000 separators).
- JPEG q80 re-encode: 7 image streams swapped in each PDF; text
  layer byte-identical pre/post both PDFs; render mean-abs-diff
  worst page print 0.000102, web 0.000267 (gate ≤0.0005).
- P8 min answer font: **9.75 pt** (both PDFs, PyMuPDF spans).
- P8 last answer baseline: **1902.3 pt** on a 2025 pt page (real
  span origin, answers region), above the footer (1968 pt).
- All 8 cards visually inspected page by page: no overflow, overlap,
  footer intrusion or caption/image mismatch. Findings fixed during
  build (P1 top-line overlap, P1/P7 box titles too wide, gloss flow
  overflows) and the whole issue re-rendered; gates above are
  post-fix values.
- Weekdays verified with `date -d` Europe/Rome: 28 Mon, 29 Tue,
  30 Wed, 31 Thu Dec 2026; 1 Fri, 2 Sat, 3 Sun, 5 Tue, 6 Wed
  Jan 2027; 16 Tue, 20 Sat Feb 2027.
- Gloss terms (with articles) all occur in this issue's articles;
  German meanings added in the HINWEIS boxes.

## §7 TO-FILL (11 markers, 8 groups — stay printed and unfilled)
1. Rai «L'anno che verrà» full cast/scaletta, piazza crowds, TV
   ratings — P1 «CHI CANTA A PALERMO?» (2 markers) — after 31 Dec.
2. Cinema weekend box-office ranking — P3 and P5 (2 markers) —
   after 4 Jan.
3. Bormio downhill + super-G results — P4 — after 28/29 Dec.
4. Volleyball Coppa Italia semifinalists + SuperLega scores — P4 —
   after 30 Dec / 3 Jan.
5. Serie A MD17 ten scores + standings — P4 (article, fixtures box,
   programme line; 3 markers) — after 3 Jan.
6. Tuffo nel Tevere confirmation — P4 (printed «atteso») — 1 Jan.
7. Manovra Camera/Senate vote outcomes + Gazzetta Ufficiale — P6 —
   by 31 Dec.
8. President's year-end message time/words — P6 — 31 Dec evening.
Total printed TO-FILL occurrences: 11, as in the core. No result,
cast, score, vote or lyric is pre-written anywhere.

## §8 Notes for the independent proofreader
- Explanation layer is German throughout; Italian remains only as
  target-language core text, quoted terms, gloss word lists and
  verb-form answer notes (e.g. «mangiare (essen): noi mangiamo le
  lenticchie»).
- Reader letters: no real letter arrived; P7 prints the editors'
  example with German disclosure, promise rolled to VOL.11.
- Builder self-proofread round 1 in `proofread-round1.md`
  (self-check only, not FINAL).
- Independent proofread round 2 (`proofread-round2-independent.md`)
  NOT FINAL, 4 findings in the German layer (P8 notes 14/87/123
  91% denominator, P4 gloss «das eine Spiel», P6 gloss
  «Großantrag», P8 note 141 «Glas um Mitternacht»). Fix round 3
  (2026-12-21) applied all four in source, whole issue re-rendered,
  all gates re-run green — see `FIX-LOG-round3.md`; fixer
  self-check in `proofread-round3.md` (not FINAL). §5 SHA and §6
  pdftotext byte counts above are post-fix values. A fresh full
  independent proofread round is still required.
- Nothing published: no insert, commit, push or index.json change.
