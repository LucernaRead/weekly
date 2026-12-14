# WEEKLY-KIT — 2026-w52-it-en

## §1 Identity
- Edition: `2026-w52-it-en` — Italian target, ENGLISH readers.
- Volume: VOL.9. Issue: 21–27 dicembre 2026 (Monday 21 – Sunday 27
  December 2026; weekdays verified with `date -d`, Europe/Rome).
- Source: `production/2026-w52/core-it/` (Italian core, round-3
  independent proofread FINAL, 0 issues). Core four SHA verified at
  start: text `ea4a3694…732b` (47,151 B), print `83c8c4ca…40c4`
  (428,296 B), web `59f8a14f…32f` (358,207 B), ABSTRACT
  `1e8f85c0…d07` (263 B) — all match dispatch.
- Target-language content (Italian articles, headlines, exercises,
  keys) is byte-identical to the core; the explanation layer (glosses,
  exercise instructions, captions, P8 answer notes, furniture) is in
  ENGLISH, written natively. TO-FILL markers: 11, preserved verbatim.
- Fan-out built 2026-12-14 by the it-en fan-out builder. Not published.

## §2 Build / reproduce
- Sources: `bslib4.py`, `svglib.py`, `run.py`, `content12.py`,
  `content34.py`, `content56.py`, `content7.py`, `content8.py`,
  `render.py`, `dump_reg.py`, `checks.py`, `assets/` (7 images +
  CREDITS.md + lucerna-moth.svg).
- Translation applied via scratch `map.json` + `apply_map.py`
  (two-phase: verify all [old, new, count] on a copy, abort writing
  nothing on any mismatch, then apply; 461 replacements).
- Built with `/home/hatch/workspace/weekly-git/tools/venv/bin/python` only:
  1. `python run.py` — TOTAL 150, zero warnings.
  2. Claim render lock (`tools/render.lock.d/` + owner.txt, available
     1166 MB at claim), `python render.py` in the edition dir (8 cards
     + print PDF + web PDF via `tools/webpdf.py`), release lock.
  3. `tools/flate_to_jpeg.py --quality 80` on both PDFs (text layer
     byte-identical pre/post; render mean-abs-diff worst page print
     0.000045, web 0.000312; gate ≤0.0005).
  4. `python dump_reg.py` — registry.json to scratch +
     `2026-w52-it-en.text.md` from SVG text.
  5. `python checks.py`; `tools/freeze.py baseline|diff`;
     `tools/p8.py extract|compare`; `tools/occlusion_audit.py`;
     `tools/boxtitle_check.py`; `tools/spill_sweep.py`;
     `pdftotext` plain + `-layout` print vs web.
- `ABSTRACT.txt`: one line, English, practice framing, no ASCII
  double quotes.

## §3 Counts (registry, verified)
- TOTAL exercises: **150**.
- By page: P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38.
- By level: A2 46, B1 71, B2 33.
- By type: Complete the sentence 62, Multiple choice 61, Match words
  12, Make sentences 7, True or false 3, Find the error 4, Writing 1.
- Model text (P8 H): 95 words.
- `run.py`: TOTAL 150, **0 FLOW OVERFLOW / 0 HEAD TOO WIDE / 0 NOSPACE**.

## §4 Per-page contents
- P1 PRIMA (A2, 10 ex.): La Supercoppa torna a casa — Inter–Lazio
  Tue 22 Dec 21:00 San Siro, single-match final after four Riyadh
  editions; Serie A Christmas break, resumes 2 Jan; week calendar;
  Christmas cinema mini-feature (Dunesday bilancio TO-FILL); IN BREVE.
- P2 VITA (A2, 18 ex.): Panettone o pandoro? — 42.0% vs 38.8%
  (AstraRicerche), generations, Federconsumatori +4.1%, €181.60/person;
  school holidays, travel peaks, strike ban; Vigilia and avanzi;
  winter solstice Mon 21 Dec 21:50.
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
- P6 APPROFONDIMENTO (B2, 18 ex.): manovra 2027 — ~€26bn, 157
  articles, ~6,558 amendments, Irpef 33% to €55,000, health fund
  €146.3bn; committee/Aula/Senate timetable, vote outcomes TO-FILL;
  real-data Serie A standings chart (Lazio 39 … Juventus 24).
- P7 LINGUA (A2→B2, 12 ex.): futuro semplice / congiuntivo / periodo
  ipotetico; ERRORI TIPICI; LA PAROLA (la finale secca); LETTERE DEI
  LETTORI (editors' example — no real letter arrived); FRASI DELLA
  SETTIMANA (8, verbatim from this issue); LA PROSSIMA SETTIMANA
  (VOL.10).
- P8 VALUTAZIONE E RISPOSTE (38 ex.): sections A–H, the week's test;
  RISPOSTE — all 150 answers with short English notes; 150. ✓ model
  text.

## §5 Files — sizes and SHA-256
- Print PDF `Lucerna-VOL9-it-en.pdf`: 434,905 B
  `627a06bc4a8c137bb3cd93a07787c411a1ade429aa1410c94ff0600bcce4885e`
- Web PDF `Lucerna-VOL9-it-en.web.pdf`: 364,828 B
  `6026d7482f6c94d580bb4c4287b816643caaf5b49549d21db1ca788c0ff2220c`
- Text `2026-w52-it-en.text.md`: 47,430 B, 1,796 lines
  `1fc3a50cabd27bdf74ad32b11273194991ebe6229f3e5347ec88369618f50b60`
- `ABSTRACT.txt`: 275 B
  `c36d2bfe6226d86e7b55c331a435d3950d7caeb09f8a4517792b24fc60ded5e1`
- SVGs: p1 `03c10e36…2f0a` (142,932 B), p2 `80c4f9fb…cd` (55,045 B),
  p3 `5514e908…567` (58,591 B), p4 `3e069e4e…506de6` (58,567 B),
  p5 `d7a0c02c…af52` (44,667 B), p6 `01f13217…9bc0f` (38,607 B),
  p7 `62d2c412…bcc60` (37,896 B), p8 `cfb44c43…6d` (101,125 B).
- Cards (1950×2700 PNG): p1 1,070,897 B, p2 993,430 B, p3 933,406 B,
  p4 771,663 B, p5 803,192 B, p6 825,971 B, p7 612,260 B,
  p8 1,121,593 B.

## §6 Gates (all passed 2026-12-14)
- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE / 0 NOSPACE.
- `checks.py`: PASS (8 golden FRASI quotes with measured counts
  [1,3,2,1,1,1,1,1]; footer ×8; page lines 1–8 ×1; TO-FILL == 11;
  forbidden 2026-w52 / W52 / TODO / standalone "cover" all 0).
- Freeze baseline (self-reproduction): **8/8 byte-identical**.
- Freeze diff core-vs-edition: adjudicated — added CJK is only U+3000
  (44, the bilingual-head separator); added Latin 422 strings are the
  English explanation layer; removed strings longer than 100 chars
  are only the P1 quiz instruction line and the San Siro caption (both
  explanation layer); no article text removed.
- `p8.py extract`: **150/150**. `p8.py compare`: **CLEAN,
  missing=[] extra=0 keydiff=[]**.
- Occlusion audit: **0 flags** (selftest OK, all 6 planted classes
  fired, clean controls silent).
- Boxtitle check: **0 DEFECT**, 0 OBSERVE, 0 marginal (24 titles,
  201 body lines).
- Spill sweep: **0 SPILL** (29 boxes, 77 candidates, 77 OBSERVE —
  adjudicated: head/band texts near box edges or geometry identical
  to the core).
- pdftotext print vs web: plain **byte-identical** (48,553 B);
  `-layout` **byte-identical** (105,784 B). Both 8 pages,
  1462.5×2025 pt, embedded text layer (pdffonts: subset embedded).
- JPEG q80 re-encode: text layer byte-identical pre/post both PDFs;
  render mean-abs-diff worst page print 0.000045, web 0.000312
  (gate ≤0.0005).
- P8 min answer font: **9.75 pt** (both PDFs, PyMuPDF spans).
- P8 last answer baseline: **1902.3 pt** on a 2025 pt page (real span
  origin, answers region; key 150 at 1875.6 pt), above the footer.
- All 8 cards visually inspected page by page: no overflow, overlap,
  footer intrusion or caption/image mismatch.
- No CJK text beyond U+3000 separators; no font-face issue (Latin
  reader language, Newsreader throughout).

## §7 TO-FILL (11 markers, 7 groups — stay boxed and unfilled)
1. Supercoppa result/scorers/winner — P1 «CHI VINCE?» — after 22 Dec.
2. Dunesday bilancio (presenze/incassi) — P1 + P3 (3 markers) —
   after 16 Dec opening data.
3. Serie A MD15 Monday results + standings — P4 (2 markers) — after
   14 Dec evening.
4. Serie A MD16 results 18–20 Dec — P4 — after 20 Dec.
5. Alta Badia (21 Dec) and 3Tre (23 Dec) slalom results — P4.
6. Manovra committee + Camera vote outcomes; Senate schedule/final
   approval — P6 — 16 Dec / before Christmas / by 31 Dec.
7. Ballando con le Stelle winner (final 19 Dec) — P5.

## §8 Notes for the independent proofreader
- Explanation layer is English throughout; Italian remains only as
  target-language core text, quoted terms, gloss word lists and
  verb-form answer notes (e.g. «uscire con essere, plurale: sono
  usciti»), mirroring the W51 it-en reference edition.
- Reader letters: no real letter arrived; P7 prints the editors'
  example with English disclosure, promise rolled to VOL.10 (F-MAIL).
- Nothing published: no insert, commit, push or index.json change.
