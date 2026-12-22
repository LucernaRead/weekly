# WEEKLY-KIT — 2026-w53-it-fr

## §1 Identity
- Edition: `2026-w53-it-fr` — Italian target, FRENCH readers.
- Volume: VOL.10. Issue: 28 dicembre 2026 – 3 gennaio 2027 (Monday 28
  December 2026 – Sunday 3 January 2027; weekdays verified with
  `date -d`, Europe/Rome).
- Source: `production/2026-w53/core-it/` (Italian core, round-6
  independent proofread FINAL, 0 findings). Core four SHA verified at
  start and at end (unchanged) against core KIT §8: text
  `b1adebf286e73c7941daf43cd43a25237f9f4505dafe6c67d6769141dba2ff9a`
  (50,453 B), print
  `854822534111efea99811dcf87cfaf24dbffeb030595db6f3b42a2dbf24486bc`
  (449,679 B), web
  `a8111222f5dac4db590551f308f1c39c2d9691c3a6e25d3927216ee009282ec7`
  (371,943 B), ABSTRACT
  `f1ca415808d47b46749ebb68d26fcada3d843e2e0fd42e718ad0897d6f7c656f`
  (314 B).
- Target-language content (Italian articles, headlines, exercises,
  keys) is frozen from the core; the explanation layer (glosses,
  exercise instructions, captions, P8 answer notes, furniture) is in
  FRENCH, written natively. Masthead pairing badge:
  TEXTES EN ITALIEN　EXPLICATIONS EN FRANÇAIS — L'ÉDITION POUR LES
  LECTEURS FRANCOPHONES; footer HEBDOMADAIRE ITALIEN VOL.10　TEXTE EN
  ITALIEN　EXPLICATIONS EN FRANÇAIS; page line `Page {n} sur 8`;
  gloss prefix `Note — `; P8 separators `— PAGE {n} —` (tables.json
  fr furniture). TO-FILL markers: 11, preserved verbatim, no result
  pre-written. Reader-letters promise: editor's example printed with
  French disclosure, promise rolled to VOL.11, as in the core.
- Fan-out built 2026-12-21 by the it-fr fan-out builder. Not published.

## §2 Build / reproduce
- Sources: `bslib4.py`, `svglib.py`, `run.py`, `content12.py`,
  `content34.py`, `content56.py`, `content7.py`, `content8.py`,
  `render.py`, `dump_reg.py`, `checks.py`, `assets/` (7 images +
  CREDITS.md + lucerna-moth.svg, licences as verified in the core).
- Translation applied via scratch `map.json` + `apply_map.py`
  (two-phase: verify all [old, new, count] on a copy, abort writing
  nothing on any mismatch, then apply; 242 entries, 473 replacements;
  plus fix1–fix4 from builder self-proofread / card inspection:
  P7 B1 note shortened so the Manzoni image fits + avessi note in
  French, P7 frasi `Pagina` → `Page`, P7 box title shortened to
  ERRORI TIPICI　ERREURS, P1 top line shortened, P4 match rights
  shortened, P8 separators PAGINA → PAGE; whole issue re-rendered
  after fix4).
- Built with `/home/hatch/workspace/weekly-git/tools/venv/bin/python` only:
  1. `python run.py` — TOTAL 150, zero warnings.
  2. Claim render lock (`tools/render.lock.d/` + owner.txt; first render
     claimed after 13 tries at 5 s polling, available 1256 MB;
     re-render after fix4 claimed after 1 try, available 982 MB),
     `python render.py` in the edition dir (8 cards + print PDF + web
     PDF via `tools/webpdf.py`), release own lock.
  3. `tools/flate_to_jpeg.py --quality 80` on both PDFs (7 image
     streams swapped in each; text layer byte-identical pre/post;
     render mean-abs-diff at 72 dpi worst page print 0.000102, web
     0.000267; gate ≤0.0005).
  4. `python dump_reg.py` — registry.json to scratch +
     `2026-w53-it-fr.text.md` from SVG text.
  5. `python checks.py`; `tools/freeze.py baseline|diff`;
     `tools/p8.py extract|compare`; `tools/occlusion_audit.py`;
     `tools/boxtitle_check.py`; `tools/spill_sweep.py`;
     `pdftotext` plain + `-layout` print vs web.
- `ABSTRACT.txt`: one line, French, practice framing, no ASCII
  double quotes.

## §3 Counts (registry, verified)
- TOTAL exercises: **150**.
- By page: P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38.
- By level: A2 46, B1 71, B2 33.
- By type: Complète la phrase 62, Choix multiple 61, Associe les mots
  12, Forme des phrases 7, Vrai ou faux 3, Trouve l'erreur 4,
  Rédaction 1.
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
- P2 VITA　VIE QUOTIDIENNE (A2, 18 ex.): lenticchie/cotechino;
  Federconsumatori cenone €57,78 / €33,27, 32,5% cut a course;
  Tecnè/Federalberghi travel (19M all holidays, 91% stay in Italy;
  10M Capodanno); botti bans (Treviso); saldi + Epifania/Lotteria
  Italia; ponti 2027 box. Ex. 11–28.
- P3 CULTURA　CULTURE (A2→B1, 18 ex.): Fenice New Year concerts,
  Noseda; Umbria Jazz Winter Orvieto; cinema 31 Dec / 1 Jan, box
  office TO-FILL; Sanremo bridge. Ex. 29–46.
- P4 SPORT (B1, 18 ex.): Bormio Stelvio downhill/super-G 28–29 Dec,
  results TO-FILL; volleyball Coppa Italia quarter-finals 29–30 Dec;
  Serie A MD17 resumes Sat 2 Jan, all ten fixtures; Tuffo nel Tevere
  expected 1 Jan. Ex. 47–64.
- P5 GIOVANI　JEUNESSE (B1, 18 ex.): Sanremo 2027, 25 Campioni, songs
  secret until 16–20 Feb; New Year's Eve piazzas; Gen Z savings
  surveys (Acri-Ipsos Doxa; GenerationShip named in print);
  «Angry Birds 3». Ex. 65–82.
- P6 APPROFONDIMENTO　DOSSIER (B2, 18 ex.): manovra 2027 — Senate
  28–30 Dec, 31 Dec deadline, esercizio provvisorio, vote outcomes
  TO-FILL; president's year-end message TO-FILL; real-data chart
  (single scale): cenone €57,78 / €33,27, travel €582 / €1.388.
  Ex. 83–100.
- P7 LINGUA　LANGUE (A2→B2, 12 ex.): dates/times, spero che +
  congiuntivo, periodo ipotetico; ERRORI TIPICI　ERREURS; LA PAROLA
  (il brindisi); LETTERE DEI LETTORI (editors' example — no real
  letter arrived, disclosure in French, promise rolled to VOL.11);
  FRASI DELLA SETTIMANA (8, verbatim from this issue); LA PROSSIMA
  SETTIMANA (VOL.11).
- P8 VALUTAZIONE E RISPOSTE　EXERCICES ET RÉPONSES (38 ex.): sections
  A–H, the week's test; RISPOSTE　RÉPONSES — all 150 answers with
  short French notes; 150. ✓ model text (88 words).

## §5 Files — sizes and SHA-256
- Print PDF `Lucerna-VOL10-it-fr.pdf`: 456,200 B
  `c1a4ee7b7cf2a7951cfcdedbdb6a168993a770b02e9ecfad2dface6f597a13f0`
- Web PDF `Lucerna-VOL10-it-fr.web.pdf`: 378,472 B
  `2e42415ba3410a08971fdcd5ebd4fbc116fc69a0631838906ad1b09b2d9e9ae1`
- Text `2026-w53-it-fr.text.md`: 51,667 B, 1,868 lines
  `5efe9f3fc4ea58f7bcf7d079c0cf808944aa0a39718e18b6abfd19d0895641c7`
- `ABSTRACT.txt`: 341 B
  `594b5a3368a2829c75c290fe62b66120ba82daf15e6f5e454698fff6d6f95f86`
- SVGs: p1 `df20a2dd…13ee` (112,225 B), p2 `e74332df…417d`
  (70,011 B), p3 `bb023ca6…ea43` (59,046 B), p4 `45290f06…d09301`
  (96,403 B), p5 `b155b180…ae3` (57,999 B), p6 `cbfbfbda…ce3`
  (39,512 B), p7 `5caa1ce7…7836` (40,228 B), p8 `241d4251…25c8`
  (101,001 B).
- Cards (1950×2700 PNG): p1 1,070,094 B, p2 1,034,210 B, p3 918,423 B,
  p4 962,079 B, p5 957,116 B, p6 898,487 B, p7 689,441 B,
  p8 1,109,280 B.

## §6 Gates (all passed 2026-12-21)
- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE / 0 NOSPACE.
- `checks.py`: PASS (8 golden FRASI quotes with measured counts
  [1,1,2,2,1,1,1,1]; footer ×8; badge ×1; page lines 1–8 ×1;
  TO-FILL == 11; forbidden 2026-w53 / W53 / TODO / standalone
  "cover" all 0).
- Freeze baseline (core reproduction): **8/8 byte-identical**,
  core SVGs unchanged by the run.
- Freeze diff core-vs-edition: adjudicated — added CJK is only U+3000
  (45, the bilingual-head separator); added Latin 441 strings are the
  French explanation layer; removed strings are explanation-layer /
  furniture / instruction / answer-note strings only; no article text
  removed.
- `p8.py extract`: **150/150**. `p8.py compare`: **CLEAN,
  missing=[] extra=0 keydiff=[]** (note-set equality with core).
- Occlusion audit: **0 flags** (selftest OK, all 6 planted classes
  fired, clean controls silent; NEW vs core 0).
- Boxtitle check: **0 DEFECT**, 0 OBSERVE, 0 marginal (24 titles,
  201 body lines).
- Spill sweep: **0 SPILL** (29 boxes, 98 candidates, 98 OBSERVE —
  adjudicated: head/band texts near box edges or geometry identical
  to the core).
- pdftotext print vs web: plain **byte-identical** (52,860 B);
  `-layout` **byte-identical** (113,796 B). Both 8 pages,
  1462.5×2025 pt, embedded text layer (pdffonts: subset embedded
  Newsreader/UnifrakturMaguntia + CJK faces from shared furniture,
  no CJK text printed beyond U+3000 separators).
- JPEG q80 re-encode: 7 image streams swapped in each PDF; text
  layer byte-identical pre/post both PDFs; render mean-abs-diff
  worst page print 0.000102, web 0.000267 (gate ≤0.0005).
- P8 min answer font: **9.75 pt** (both PDFs, PyMuPDF spans).
- P8 last answer baseline: **1910.7 pt** on a 2025 pt page (real
  span origin, answers region; note 112), above the footer (1968 pt).
- All 8 cards visually inspected page by page: findings fixed
  (P1 top-line overlap, P4 match-rights overflow, P8 PAGINA
  separators, P7 box-title EDGE flag, P7 Manzoni NOSPACE) and the
  whole issue re-rendered; gates above are post-fix values;
  P1/P4/P8 re-inspected clean.
- Weekdays verified with `date -d` Europe/Rome: 28 Mon, 29 Tue,
  30 Wed, 31 Thu Dec 2026; 1 Fri, 2 Sat, 3 Sun, 5 Tue, 6 Wed
  Jan 2027; 16 Tue, 20 Sat Feb 2027.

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
- Explanation layer is French throughout; Italian remains only as
  target-language core text, quoted terms, gloss word lists and
  verb-form answer notes (e.g. «mangiare: noi mangiamo le
  lenticchie»), mirroring the W52 it-fr / W53 it-en reference
  editions. Italian section headings and bylines are retained with
  French bilingual heads, as in the references.
- Reader letters: no real letter arrived; P7 prints the editors'
  example with French disclosure, promise rolled to VOL.11.
- Builder self-proofread round 1 in `proofread-round1.md`
  (self-check only, not FINAL).
- Nothing published: no insert, commit, push or index.json change.

## §9 Correction 2026-12-22 (published-edition fix, awaiting independent re-proof)
- P7 B1 Note restored both core triggers: before `Note — après
  «spero che», le subjonctif présent : sia, faccia, vinca.`; after
  `Note — après «spero che» et «è bello che», le subjonctif
  présent : sia, faccia, vinca.` (content7.py:33, count-asserted
  replace; explanation layer only, core untouched, no layout
  change).
- Whole edition re-rendered print/web; §5 four SHA above are the
  corrected values (ABSTRACT unchanged). Gates rerun, logs in
  `qc/`: TOTAL 150, freeze baseline 8/8 + diff (added CJK 45 all
  U+3000, added Latin 441), p8 150/150 CLEAN, occlusion 0,
  boxtitle 0/0/0, spill 0, pdftotext print=web plain 52,860 B /
  layout 113,796 B, .text.md internal-semantics grep 0 (sole
  `sans` hit is the French word in answer 103), both triggers in
  .text.md + pdftotext, P7 card viewed clean. See `FIX-LOG.md`.
  Not published by this fix; correction commit is the publisher's
  step.
