# WEEKLY-KIT — 2026-w53-it-nl

## §1 Identity
- Edition: `2026-w53-it-nl` — Italian target, DUTCH readers.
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
- Excerpt seed (it family, verbatim, exercises=150): «Giovedì 31
  dicembre l'Italia festeggia il Capodanno in piazza. A Palermo la Rai
  trasmette in diretta «L'anno che verrà», con Marco Liorni.» Verified
  present verbatim (whitespace-normalized) in the P1 text export.
- Target-language content (Italian articles, headlines, exercises,
  keys) is frozen from the core; the explanation layer (glosses,
  exercise instructions, captions, P8 answer notes, furniture) is in
  DUTCH, written natively (de/het, verb position, Dutch decimal
  comma). Furniture verbatim from `tables.py furniture nl --target it
  --week 2026-w53`: badge TEKSTEN IN HET ITALIAANS　UITLEG IN HET
  NEDERLANDS — DE EDITIE VOOR NEDERLANDSTALIGE LEZERS; footer La
  Lucerna　ITALIAANS WEEKBLAD VOL.10　TEKSTEN IN HET ITALIAANS　UITLEG
  IN HET NEDERLANDS; page line `Pagina {n} van 8`; gloss prefix
  `Uitleg — `; P8 separators `— PAGINA {n} —` (Pagina is also the
  Dutch word). TO-FILL markers: 11, preserved verbatim in core order,
  no result pre-written. Reader-letters promise: editor's example
  printed with Dutch disclosure, promise rolled to VOL.11, as in the
  core.
- Registry keydiff vs core registry: only no. 150 open-task label
  translated: core `(tema aperto, testo modello sotto)` → Dutch
  `(open opdracht, modeltekst hieronder)`. No other key differs;
  levels/pages identical. (p8.py compare printed-key diff: `[]`.)
- Fan-out built 2026-12-21 by the it-nl fan-out builder. Not published.

## §2 Build / reproduce
- Sources: `bslib4.py`, `svglib.py`, `run.py`, `content12.py`,
  `content34.py`, `content56.py`, `content7.py`, `content8.py`,
  `render.py`, `dump_reg.py`, `checks.py`, `assets/` (7 images +
  CREDITS.md + lucerna-moth.svg, licences as verified in the core).
- Translation applied via scratch `map.json` + `apply_map.py`
  (two-phase: verify all [old, new, count] on a copy, abort writing
  nothing on any mismatch, then apply; 226 entries, 459 replacements;
  plus fix1 from builder self-proofread: P7 B1 note shortened so the
  Manzoni image fits + 15 Dutch answer notes shortened so P8 keys
  fit; fix2 from card inspection / occlusion: P8 band title shortened
  to VALUTAZIONE E RISPOSTE　ANTWOORDEN, P8 match definition (d)
  translated; whole issue re-rendered after fix2).
- Built with `/home/hatch/workspace/weekly-git/tools/venv/bin/python` only:
  1. `python run.py` — TOTAL 150, zero warnings.
  2. Claim render lock (`tools/render.lock.d/` + owner.txt; renders
     claimed at 0 tries, available 892–980 MB; one render interrupted
     by a service restart, own stale lock cleared after pid check and
     re-rendered), `python render.py` in the edition dir (8 cards +
     print PDF + web PDF via `tools/webpdf.py`), release own lock.
  3. `tools/flate_to_jpeg.py --quality 80` on both PDFs (7 image
     streams swapped in each; text layer byte-identical pre/post;
     render mean-abs-diff at 72 dpi worst page print 0.000102, web
     0.000267; gate ≤0.0005).
  4. `python dump_reg.py` — registry.json to scratch +
     `2026-w53-it-nl.text.md` from SVG text.
  5. `python checks.py`; `tools/freeze.py baseline|diff`;
     `tools/p8.py extract|compare`; `tools/occlusion_audit.py`;
     `tools/boxtitle_check.py`; `tools/spill_sweep.py`;
     `tools/style_check.py`; `tools/pdf_edge_scan.py`;
     `pdftotext` plain + `-layout` print vs web.
- `ABSTRACT.txt`: one line, Dutch, practice framing, no ASCII
  double quotes.

## §3 Counts (registry, verified)
- TOTAL exercises: **150**.
- By page: P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38.
- By level: A2 46, B1 71, B2 33.
- By type: Vul de zin aan 62, Meerkeuze 61, Koppel de woorden 12,
  Maak zinnen 7, Waar of niet waar 3, Vind de fout 4, Schrijven 1.
- Model text (P8 H): 88 words (80–100).
- `run.py`: TOTAL 150, **0 FLOW OVERFLOW / 0 HEAD TOO WIDE / 0 NOSPACE**.
- Registry keys vs core registry: identical except no. 150 (above).

## §4 Per-page contents
- P1 PRIMA (A2, 10 ex.): Capodanno in piazza Thu 31 Dec; Rai 1
  «L'anno che verrà» from Palermo, Marco Liorni; Napoli/Roma/Genova/
  Sassari/Bologna concerts; Milano free with reservation, 20.000
  places; Torino Inalpi Arena; Canale 5 from Alghero; week calendar;
  Politeama PD photo; cenone mini-feature; IN BREVE　IN HET KORT.
  Ex. 1–10.
- P2 VITA　DAGELIJKS LEVEN (A2, 18 ex.): lenticchie/cotechino;
  Federconsumatori cenone €57,78 / €33,27, 32,5% cut a course;
  Tecnè/Federalberghi travel (19M all holidays, 91% stay in Italy;
  10M Capodanno); botti bans (Treviso); saldi + Epifania/Lotteria
  Italia; ponti 2027 box. Ex. 11–28.
- P3 CULTURA　CULTUUR (A2→B1, 18 ex.): Fenice New Year concerts,
  Noseda; Umbria Jazz Winter Orvieto; cinema 31 Dec / 1 Jan, box
  office TO-FILL; Sanremo bridge. Ex. 29–46.
- P4 SPORT (B1, 18 ex.): Bormio Stelvio downhill/super-G 28–29 Dec,
  results TO-FILL; volleyball Coppa Italia quarter-finals 29–30 Dec;
  Serie A MD17 resumes Sat 2 Jan, all ten fixtures; Tuffo nel Tevere
  expected 1 Jan. Ex. 47–64.
- P5 GIOVANI　JONGEREN (B1, 18 ex.): Sanremo 2027, 25 Campioni, songs
  secret until 16–20 Feb; New Year's Eve piazzas; Gen Z savings
  surveys (Acri-Ipsos Doxa; GenerationShip named in print);
  «Angry Birds 3». Ex. 65–82.
- P6 APPROFONDIMENTO　VERDIEPING (B2, 18 ex.): manovra 2027 — Senate
  28–30 Dec, 31 Dec deadline, esercizio provvisorio, vote outcomes
  TO-FILL; president's year-end message TO-FILL; real-data chart
  (single scale): cenone €57,78 / €33,27, travel €582 / €1.388.
  Ex. 83–100.
- P7 LINGUA　TAAL (A2→B2, 12 ex.): dates/times, spero che +
  congiuntivo, periodo ipotetico; ERRORI TIPICI　FOUTEN; LA PAROLA
  (il brindisi); LETTERE DEI LETTORI (editors' example — no real
  letter arrived, disclosure in Dutch, promise rolled to VOL.11);
  FRASI DELLA SETTIMANA　ZINNEN VAN DE WEEK (8, verbatim from this
  issue); LA PROSSIMA SETTIMANA　VOLGENDE WEEK (VOL.11).
- P8 VALUTAZIONE E RISPOSTE　ANTWOORDEN (38 ex.): sections A–H, the
  week's test; RISPOSTE　ANTWOORDEN — all 150 answers with short
  Dutch notes; 150. ✓ model text (88 words).

## §5 Files — sizes and SHA-256
- Print PDF `La-Lucerna-VOL10-it-nl.pdf`: 455,201 B
  `623789ab01030b3d1688b80e7bd24899e26aa84c420eadb0c150bda806b65c3e`
- Web PDF `La-Lucerna-VOL10-it-nl.web.pdf`: 377,437 B
  `8307df8f99c5ce90d8ea5f67a5848a5566d293490bf4592b0bb210a7c51aceb8`
- Text `2026-w53-it-nl.text.md`: 51,354 B, 1,864 lines
  `52a0f071072ec4e4c8b16bfe2e799c48fd18b71e0fdc5bf496fa38a06b2b9c5c`
- `ABSTRACT.txt`: 387 B
  `ad0ab2362eb12184d7c6abf669545c47aac0cd408ede946621cdf0a16c5bad20`
- SVGs: p1 111,981 B, p2 69,768 B, p3 58,899 B, p4 96,094 B,
  p5 57,943 B, p6 39,255 B, p7 39,723 B, p8 100,751 B.
- Cards (1950×2700 PNG): p1 1,073,949 B, p2 1,031,898 B, p3 916,998 B,
  p4 959,565 B, p5 962,912 B, p6 894,534 B, p7 689,728 B,
  p8 1,159,286 B.

## §6 Gates (all passed 2026-12-21)
- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE / 0 NOSPACE.
- `checks.py`: PASS (8 golden FRASI quotes with measured counts
  [1,1,2,2,1,1,1,1]; footer ×8; badge ×1; page lines 1–8 ×1;
  TO-FILL == 11; forbidden 2026-w53 / W53 / TODO / standalone
  "cover" all 0).
- Freeze baseline (core reproduction): **8/8 byte-identical**,
  core SVGs unchanged by the run.
- Freeze diff core-vs-edition: adjudicated — added visible CJK is
  only U+3000 (35, the bilingual-head separator); added Latin 439
  strings are the Dutch explanation layer; removed strings are
  explanation-layer / furniture / instruction / answer-note strings
  only; no article text removed.
- `p8.py extract`: **150/150**. `p8.py compare`: **CLEAN,
  missing=[] extra=0 keydiff=[]** (note-set equality with core).
- Occlusion audit: **0 flags** (selftest OK, all 6 planted classes
  fired, clean controls silent; NEW vs core 0).
- Boxtitle check: **0 DEFECT**, 0 OBSERVE, 0 marginal (24 titles,
  202 body lines).
- Spill sweep: **0 SPILL** (29 boxes, 99 candidates, 99 OBSERVE —
  adjudicated: head/band texts near box edges or geometry identical
  to the core).
- Style check rc=0: 8 pages, P8 min font 9.75 pt, badges 141
  (A2 43 / B1 68 / B2 30), badge mismatches none, CJK visible 0.
- PDF edge scan: **0 TOUCH, 0 NEAR** (8 pages).
- pdftotext print vs web: plain **byte-identical** (52,546 B);
  `-layout` **byte-identical** (114,938 B). Both 8 pages,
  1462.5×2025 pt, embedded text layer (pdffonts: subset embedded
  Newsreader/UnifrakturMaguntia + CJK faces from shared furniture,
  no CJK text printed beyond U+3000 separators).
- JPEG q80 re-encode: 7 image streams swapped in each PDF; text
  layer byte-identical pre/post both PDFs; render mean-abs-diff
  worst page print 0.000102, web 0.000267 (gate ≤0.0005).
- P8 min answer font: **9.75 pt** (PyMuPDF spans).
- P8 last answer baseline: **1911.7 pt** on a 2025 pt page (real
  span origin, answers region; note 112), above the footer (1968 pt).
- Gloss words: all 26 gloss terms verified present in the text.
- All 8 cards visually inspected page by page: findings fixed
  (P7 Manzoni NOSPACE, P8 keys overflow, P8 band-title overlap,
  P8 match definition (d) still Italian) and the whole issue
  re-rendered; gates above are post-fix values; P8 re-inspected clean.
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
Total printed TO-FILL occurrences: 11, as in the core, same order.
No result, cast, score, vote or lyric is pre-written anywhere.

## §8 Notes for the independent proofreader
- Explanation layer is Dutch throughout; Italian remains only as
  target-language core text, quoted terms, gloss word lists and
  verb-form answer notes (e.g. «mangiare: noi mangiamo le
  lenticchie»), mirroring the W53 it-fr reference edition. Italian
  section headings and bylines are retained with Dutch bilingual
  heads, as in the reference.
- Reader letters: no real letter arrived; P7 prints the editors'
  example with Dutch disclosure, promise rolled to VOL.11.
- Builder self-proofread round 1 in `proofread-round1.md`
  (self-check only, not FINAL).
- Nothing published: no insert, commit, push or index.json change.

## §9 Correction 2026-12-22 (published-edition fix, awaiting independent re-proof)
- P7 B1 Uitleg restored both core triggers: before `Uitleg — na
  «spero che»: de aanvoegende wijs, sia, faccia, vinca.`; after
  `Uitleg — na «spero che» en «è bello che»: de aanvoegende wijs,
  sia, faccia, vinca.` (content7.py:33, count-asserted replace;
  explanation layer only, core untouched, no layout change).
- Whole edition re-rendered print/web; §5 four SHA above are the
  corrected values (ABSTRACT unchanged). Gates rerun, logs in
  `qc/`: TOTAL 150, freeze baseline 8/8 + diff (added CJK 35 all
  U+3000, added Latin 439), p8 150/150 CLEAN, occlusion 0,
  boxtitle 0/0/0 (202 body lines), spill 0, pdftotext print=web
  plain 52,546 B / layout 114,938 B, .text.md
  internal-semantics grep 0, both triggers in .text.md +
  pdftotext, P7 card viewed clean. See `FIX-LOG.md`.
  Not published by this fix; correction commit is the publisher's
  step.
