# WEEKLY-KIT — 2026-w52-it-ru

## §1 Identity
- Edition: `2026-w52-it-ru` — Italian target, RUSSIAN readers.
- Volume: VOL.9. Issue: 21–27 dicembre 2026 (Monday 21 – Sunday 27
  December 2026; weekdays verified with `date -d`, Europe/Rome:
  21 Mon, 22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun;
  31 Thu Dec, 2 Sat Jan 2027).
- Source: `production/2026-w52/core-it/` (Italian core, round-3
  independent proofread FINAL, zero findings). Core four SHA verified
  at start, all match dispatch: text
  `ea4a36942ae634ad2b442d0d15a8a26e2c95fb589307e03daf3531b82a97332b`
  (47,151 B), print
  `83c8c4cae54be971976a5b1046be33df8517908ad6e1e517acbc2e14ff1440c4`
  (428,296 B), web
  `59f8a14f653346fd7db5ae845ee3247192fb099557a2f8818fde989a9be2d32f`
  (358,207 B), ABSTRACT
  `1e8f85c09390575be82e24333fce366715d6af0dec6cf3f1f0833a2de79aed07`
  (263 B).
- Target-language content (Italian articles, headlines, exercises,
  keys) is byte-identical to the core; the explanation layer (glosses,
  exercise instructions, captions, P8 answer notes, furniture) is in
  RUSSIAN, written natively. TO-FILL markers: 11, preserved verbatim.
- Fan-out built 2026-12-14 by the it-ru fan-out builder. Not published.

## §2 Build / reproduce
- Sources: `bslib4.py`, `svglib.py`, `run.py`, `content12.py`,
  `content34.py`, `content56.py`, `content7.py`, `content8.py`,
  `render.py`, `dump_reg.py`, `checks.py`, `assets/` (7 images +
  CREDITS.md + lucerna-moth.svg).
- Translation applied via scratch `map.json` + `apply_map.py`
  (two-phase: verify all [old, new, count] sequentially on copies,
  abort writing nothing on any mismatch, then apply; 464
  replacements), plus three count-verified fix scripts in scratch:
  `fix_bslib.py` (W51 it-ru adaptations: P8-keys line-height clamp
  1.08, match_set instruction wrapping), `fix_inbreve.py` (P1 IN
  BREVE briefs shortened after occlusion LINEX), `fix_boxtitle.py`
  (P7 box title shortened after boxtitle DEFECT).
- Font routing: `svglib.py` `_D5_READER = "ru"` — explanation sans
  (Latin + Cyrillic) in Noto Sans Medium/Bold; Italian serif in
  Newsreader; Cyrillic serif runs (captions, P8 notes) in Noto Serif
  CJK SC, as in W51 it-ru. Masthead line set 34/6.0 to fit the
  Russian刊别. pdffonts: all fonts embedded, subset, ToUnicode.
- Built with `/home/hatch/workspace/weekly-git/tools/venv/bin/python` only:
  1. `python run.py` — TOTAL 150, zero warnings.
  2. Claim render lock (`tools/render.lock.d/` + owner.txt, available
     3903 MB at claim), `python render.py` in the edition dir (8 cards
     + print PDF + web PDF via `tools/webpdf.py`), release own lock.
  3. `tools/flate_to_jpeg.py --quality 80` on both PDFs (text layer
     byte-identical pre/post; render mean-abs-diff worst page print
     0.000045, web 0.000312; gate ≤0.0005).
  4. `python dump_reg.py` — registry.json to scratch +
     `2026-w52-it-ru.text.md` from SVG text.
  5. `python checks.py`; `tools/freeze.py baseline|diff`;
     `tools/p8.py extract|compare`; `tools/occlusion_audit.py`;
     `tools/boxtitle_check.py`; `tools/spill_sweep.py`;
     `pdftotext` plain + `-layout` print vs web.
- `ABSTRACT.txt`: one line, Russian, no ASCII double quotes.

## §3 Counts (registry, verified)
- TOTAL exercises: **150**.
- By page: P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38.
- By level: A2 46, B1 71, B2 33.
- By type: Дополните предложение 62, Выберите ответ 61,
  Соотнесите слова 12, Составьте предложения 7, Верно или неверно 3,
  Найдите ошибку 4, Письмо 1.
- Model text (P8 H): 95 words.
- Registry vs core: keys identical except ex. 150 parenthetical
  (translated, never printed as a key); level/page identical;
  31/150 notes identical to core (grammar-formula notes, kept
  Italian per W51 it-ru precedent), 119 translated.
- `run.py`: TOTAL 150, **0 FLOW OVERFLOW / 0 HEAD TOO WIDE / 0 NOSPACE**.
- P8 answer minimum font 9.75 pt (PyMuPDF span sizes); last answer
  baseline 1910.54 pt = 2547.38 SVG units (real span origin, answers
  region, footer excluded), above the footer line (2596 units).

## §4 Per-page contents
- P1 PRIMA (A2, 10 ex.): La Supercoppa torna a casa — Inter–Lazio
  Tue 22 Dec 21:00 San Siro, single-match final after four Riyadh
  editions; Serie A Christmas break, resumes 2 Jan; week calendar;
  Christmas cinema mini-feature (Dunesday bilancio TO-FILL); IN BREVE.
- P2 VITA (A2, 18 ex.): Panettone o pandoro? — 42,0% vs 38,8%
  (AstraRicerche), generations, Federconsumatori +4,1%, 181,60
  euro/person; school holidays, travel peaks, strike ban; Vigilia
  and avanzi; winter solstice Mon 21 Dec 21:50.
- P3 CULTURA (A2→B1, 18 ex.): three films Fri 25 Dec; Dunesday
  bilancio TO-FILL; Sanremo 25 Campioni (Primogenito + Santamarea ex
  aequo), Festival 16–20 Feb 2027; Greccio/Matera living nativities;
  Vatican Christmas schedule; Gubbio light tree.
- P4 SPORT (B1, 18 ex.): Lazio top and unbeaten 39 pts, derby 2–1;
  MD15/MD16 results TO-FILL; Champions MD6; Alta Badia night slalom
  Mon 21 Dec, 3Tre Wed 23 Dec (results TO-FILL); Santo Stefano
  volleyball + basketball; standings box; Christmas week fixtures.
- P5 GIOVANI (B1, 18 ex.): Google «Un anno di ricerche» — «Cosa vuol
  dire six seven», growth-not-volume basis; Sinner; Christmas books;
  Sanremo Giovani winners; Ballando final 19 Dec winner TO-FILL.
- P6 APPROFONDIMENTO (B2, 18 ex.): manovra 2027 — ~26 mld euro, 157
  articles, ~6.558 amendments, Irpef 33% to 55.000 euro, health fund
  146,3 mld; committee/Aula/Senate timetable, vote outcomes TO-FILL;
  real-data Serie A standings chart (Lazio 39 … Juventus 24).
- P7 LINGUA (A2→B2, 12 ex.): futuro semplice / congiuntivo / periodo
  ipotetico; ERRORI TIPICI; LA PAROLA (la finale secca); LETTERE DEI
  LETTORI (editors' example — no real letter arrived); FRASI DELLA
  SETTIMANA (8, verbatim from this issue); LA PROSSIMA SETTIMANA
  (VOL.10).
- P8 VALUTAZIONE E RISPOSTE (38 ex.): sections A–H, the week's test;
  RISPOSTE — all 150 answers with short Russian notes; 150. ✓ model
  text.

## §5 Files — sizes and SHA-256
- Print PDF `Lucerna-VOL9-it-ru.pdf`: 781,986 B
  `0970bdc2440e3be673419fde0112b66b7edffd9aedf33c36d4b344a6ada55cda`
- Web PDF `Lucerna-VOL9-it-ru.web.pdf`: 625,664 B
  `b3b8138558b6e2b2b45f8ab29ce089a6ab01ef5f456f3edda71033d51433da27`
- Text `2026-w52-it-ru.text.md`: 55,743 B, 2,690 lines
  `8ff72505850adbc0daa2aeb29e9c00fdb3b4e1abb6e86859258455d9858e5076`
  (line count higher than Latin siblings: Cyrillic serif runs are
  separate SVG text nodes, as in W51 it-ru rendering)
- `ABSTRACT.txt`: 484 B
  `121015622a60a235bdc7e2347c68cf228d0f8ba1b55580f2ae4b64a72604eb93`
- SVGs: p1 `82f0c245…5bacb8`, p2 `83a49681…0de120b`,
  p3 `4d6008b4…aa9859`, p4 `347d5fbc…10123`, p5 `684720de…a0e9da`,
  p6 `b56a8364…0efe20a2`, p7 `3bd896ce…42704d7`,
  p8 `f04abb9e…8045` (full hashes in scratch freeze-baseline.log).
- Cards (1950×2700 PNG): p1 1,075,521 B, p2 1,014,038 B,
  p3 963,051 B, p4 796,456 B, p5 824,108 B, p6 820,081 B,
  p7 643,843 B, p8 1,312,671 B.

## §6 Gates (all passed 2026-12-14)
- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE / 0 NOSPACE.
- `checks.py`: PASS (8 golden FRASI quotes with measured counts
  [1,3,2,1,1,1,1,1]; footer fragments ×8; page lines 1–8 ×1;
  TO-FILL == 11; forbidden 2026-w52 / W52 / TODO all 0).
- Freeze baseline (self-reproduction): **8/8 byte-identical**;
  shipped core SVGs unchanged.
- Freeze diff core-vs-edition: adjudicated — added CJK is only
  U+3000 (35, the bilingual-head separator); added strings are the
  Russian explanation layer (word-split serif runs inflate counts,
  esp. P8 +1204); removed strings >60 chars are only explanation
  layer (P1 caption/quiz instruction, P6 chart note re-split by the
  ≠ run, P7 frasi gloss, P8 answer notes); no article text removed.
- `p8.py extract`: **150/150**. `p8.py compare`: **CLEAN,
  missing=[] extra=0 keydiff=[]**.
- Occlusion audit: **0 flags** (selftest OK, all 6 planted classes
  fired, clean controls silent). Initial 3 LINEX on P1 (IN BREVE
  overflow) fixed by shortening the three briefs, rerun clean.
- Boxtitle check: **0 DEFECT**, 0 OBSERVE, 0 marginal (24 titles,
  289 body lines). Initial 1 DEFECT (P7 title) fixed, rerun clean.
- Spill sweep: **0 SPILL** (29 boxes, 90 candidates, 90 OBSERVE —
  adjudicated: head/band texts near box edges, geometry as core).
- Text layers: print == web (plain 56,657 B + layout 118,172 B),
  pre/post JPEG re-encode byte-identical.
- PDFs: 8 pages, 1462.5×2025 pt, print < 1 MB.
- Self-proofread round 1: see `proofread-round1.md` (builder
  self-check only, not FINAL).
- Independent round 2 (`proofread-round2-independent.md`): NOT
  FINAL, 1 blocking finding (P1 IN BREVE «победили у Giovani» →
  «победили среди Giovani», `content12.py:123`). Fixed 2026-12-14,
  same-class sweep clean, re-rendered under render lock,
  flate_to_jpeg q80 (render diff worst print 0.000019 / web
  0.000312 ≤0.0005; text plain 56,665 B + layout 118,180 B,
  print == web byte-identical); gates rerun clean (checks PASS,
  TO-FILL 11, occlusion 0, boxtitle 0 DEFECT, spill 0,
  p8 CLEAN 150/150). See `FIX-LOG.md`. Awaiting fresh full
  independent round.
- Card visual inspection: 8/8 cards viewed, 0 defects (no overlap,
  overflow, tofu; Russian furniture and notes legible).

## §7 TO-FILL list (11 printed markers, verbatim from core)
1. Supercoppa result/scorers/winner — P1 «CHI VINCE?» (1 marker) —
   after 22 Dec evening.
2. Dunesday bilancio — P1 cinema mini-feature (1) + P3 main text,
   «IL BILANCIO (TO-FILL)» head and box text (3) — after 16 Dec
   opening / first weekend.
3. Serie A MD15 Monday results (Atalanta–Genoa, Juventus–Monza) —
   P4 main (1) + classifica note (1) — after 14 Dec evening.
4. Serie A MD16 results 18–20 Dec — P4 main (1) — after 20 Dec.
5. Alta Badia (21 Dec) and 3Tre (23 Dec) slalom results — P4 ski
   paragraph (1) — after each race.
6. Ballando con le Stelle winner (final 19 Dec) — P5 (1) — after
   19 Dec.
7. Manovra committee + Camera Aula vote outcomes — P6 (1) —
   16 Dec / before Christmas (Senate by 31 Dec).
Total printed TO-FILL markers in SVG/text: 11 (checks.py verified).

## §8 Notes
- No git/publish/insert actions taken; index.json untouched;
  weekly-direct untouched; core untouched.
- Scratch: `hidden_files/w52/scratch-fanout-it-ru/` (map.json,
  apply_map.py, make_map.py, fix scripts, gate logs, registry.json,
  fat/comp PDFs, core-copies/).
