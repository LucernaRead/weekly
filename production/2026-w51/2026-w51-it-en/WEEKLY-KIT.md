# WEEKLY-KIT — 2026-w51-it-en

## §1 Identity
- Edition: `2026-w51-it-en` — Italian target, ENGLISH readers.
- Volume: VOL.8. Issue: 14–20 dicembre 2026 (Monday 14 – Sunday 20 December 2026).
- Source: `production/2026-w51/core-it/` (Italian core, round-3 independent
  proofread FINAL, 0 issues). Target-language content (Italian articles,
  headlines, exercises, keys) is byte-identical to the core; the explanation
  layer (glosses, exercise instructions, P8 answer notes, F-MAIL) is in
  ENGLISH.
- Fan-out built 2026-12-07 by the it-en fan-out builder.

## §2 Build
- Sources: `bslib4.py`, `svglib.py`, `run.py`, `content12.py`,
  `content34.py`, `content56.py`, `content7.py`, `content8.py`,
  `render.py`, `checks.py`, `assets/` (7 images + CREDITS.md +
  lucerna-moth.svg).
- Built with `/home/hatch/workspace/weekly-git/tools/venv/bin/python` only.
- SVGs via `tools/run_build.py --steps run` into scratch
  (`hidden_files/w51/scratch-fanout-it-en-dec07/run-build`); the 8 SVGs
  were copied into `svg/`; `render.py` ran in the edition dir under the
  shared render lock (claimed 21:01:26Z after 139×5 s polls, released
  21:03:47Z).
- Print PDF: `render.py` merged the 8 page PDFs (10,979,253 B), then
  `tools/jpeg_passthrough.py` (A4 × 150 PPI, q80) slimmed it to 333,217 B.
- Web PDF: `tools/webpdf.py` via `render.py` (vector text layer).
- `.text.md`: exported from the production source manuscript with the stub
  approach (`hidden_files/w51/scratch-fanout-it-en-dec07/export_it_en.py`).
- `ABSTRACT.txt`: one line, English, practice framing, no ASCII double quotes.

## §3 Counts (registry, verified)
- TOTAL exercises: **150**.
- By page: P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38.
- By level: A2 46, B1 71, B2 33.
- By type: Complete the sentence 62, Multiple choice 61, Match words 12,
  Make sentences 7, True or false 3, Find the error 4, Writing 1.
- Model text (P8 H): 87 words.
- `run.py`: TOTAL 150, **0 FLOW OVERFLOW / 0 HEAD TOO WIDE**.

## §4 Per-page contents
- P1 PRIMA (A2, 10 ex.): Dunesday — Dune – Parte Tre and Avengers: Doomsday
  open together in Italy Wed 16 Dec, US Fri 18 Dec; Özpetek Thu 17 Dec;
  quiz lampo 7–10.
- P2 VITA (A2, 18 ex.): Caro Natale — €17.8bn +8.4%, gifts €9.2bn, avg
  €216 +6%, cenoni €74 +17%, panettone €5.49–13.99/kg, heating +26%;
  tredicesime ~€57.4bn net; IMU saldo Wed 16 Dec; autotrasporto strike
  Fri 18 Dec 24h; tregua di Natale (legge 146/1990) 17–18 Dec → 7 Jan 2027;
  Milano Duomo market 4 Dec–6 Jan, 78 baite; Antonelli F1 champion, 3rd
  Abu Dhabi Sun 6 Dec.
- P3 CULTURA (A2→B1, 18 ex.): Sanremo 2027 — Sarà Sanremo Fri 11 Dec,
  Rai 1, De Martino; 23 Big + Giovani winner = 24th Campione; festival
  16–20 Feb 2027; Moretti 144,028 presenze / €1,061,425, Ficarra e Picone
  142,325 / €1,062,022; Cinetel ranks by presenze since 1 Dec.
- P4 SPORT (B1, 18 ex.): Serie A MD14 — Lazio 36, Roma 33, Inter 33,
  Milan 33, Como 29, Frosinone 24, Juventus 24; Lazio only unbeaten;
  MD15 fixtures 11–14 Dec; Coppa Italia R16 Bologna–Palermo Tue 15 Dec,
  Napoli–Fiorentina Wed 16 Dec 21:00; Champions MD6 8–9 Dec.
- P5 GIOVANI (B1, 18 ex.): Alex Fontana wins X Factor — 27, Secondigliano,
  team Jake La Furia, «Vivian», Warner, final Thu 3 Dec Assago, 7,500+;
  2nd Mad-Dog, 3rd Patrizia Napolano, 4th Giacomo Calò; Ballando final
  Sat 19 Dec, Anna Safroncik leads after the 5 Dec semifinal (100 bonus pts).
- P6 APPROFONDIMENTO (B2, 18 ex.): Manovra — DPB 15 Oct (+0.8%, deficit
  3.4%), 28 Oct ~€26bn, 157 articles, ~6,558 amendments / ~700 segnalati,
  Irpef 33% to €55,000, forfettario €100,000 pending EU, health fund
  €146.3bn +€3.4bn vs 2026; Meloni €2.5bn energy at Atreju; tredicesima
  detassata NOT in manovra.
- P7 LINGUA (A2→B2, 12 ex.): futuro semplice / congiuntivo / periodo
  ipotetico; ERRORI TIPICI; LA PAROLA (tredicesima); LETTERE DEI LETTORI
  (editors' example — no real letter arrived in time); FRASI DELLA
  SETTIMANA (8); LA PROSSIMA SETTIMANA (VOL.9).
- P8 VALUTAZIONE E RISPOSTE (38 ex.): sections A–H, the week's test;
  RISPOSTE — all 150 answers with short English notes; 150. ✓ model text.

## §5 Files — sizes and SHA-256
- Print PDF `Lucerna-VOL8-it-en.pdf`: 333,217 B
  `28cf7a1747aa02d714a082058cad46c1ce48e2f385523ada639027ea6c489ff8`
- Web PDF `Lucerna-VOL8-it-en.web.pdf`: 960,678 B
  `7240cac2bfc734d384348e66aaf1fcd7920b056fa66c13558a92b62f4d930b83`
- Text `2026-w51-it-en.text.md`: 46,203 B, 1327 lines
  `3accd6e3126f9b8d219c631c48b782599f27a2854041feac289de44817856e84`
- `ABSTRACT.txt`: 264 B
  `a43552ce08900d3d22fb9ddbd54871e91d47c55fd3835e87bae61197efa9c905`
- SVGs: p1 `5f206c1a9f9e51b8bd884bbecfd086a4b219c43f7e8426d1eb2feacc2bcfd633`
  (103,047 B), p2 `2a8149475fb68493984d0555151a228b0c9244fb6f427c29ac09ede9bef16543`
  (733,393 B), p3 `0c322cb2237efcb4e3cb10a7778b0ec468c746d6ca201235b84cb8366d7c77ec`
  (883,774 B), p4 `349aaa9721e703444745375a71ebbf5310d284da167d4c75a40d88f02203317b`
  (133,816 B), p5 `8eebf98f9333aecc953a944ae73280a877fea982acabf04702bc968d1f28243a`
  (114,434 B), p6 `c18663e68953c0d7b9084374b0834702e6c79f327b8080a2c494367b254ca778`
  (36,393 B), p7 `18cbc6ab14c53555c7b862311fe81f1ee0cff1d3aa21e47924438f1a53d94b04`
  (270,096 B), p8 `0f541b86475f28130daf80e05af81a841c6bba30969f3961f697ef16d3bfa0f2`
  (404,892 B).
- Cards (1950×2700 PNG): p1 985,542 B, p2 1,014,333 B, p3 909,136 B,
  p4 798,614 B, p5 702,495 B, p6 760,472 B, p7 663,583 B, p8 1,187,165 B.

## §6 Gates (all passed 2026-12-07)
- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE.
- `checks.py`: PASS (8 golden FRASI quotes with measured counts
  [1,2,1,1,1,1,1,1]; footer ×8; page lines 1–8 ×1; TO-FILL == 8;
  forbidden 2026-w51 / W51 / TODO / standalone "cover" all 0).
- Freeze baseline (self-reproduction): **8/8 byte-identical**.
- Freeze diff core-vs-edition: adjudicated — added CJK is only U+3000
  (44, the bilingual-head separator); added Latin 388 strings are the
  English explanation layer; no removed string longer than 100 chars
  (no article text removed).
- `p8.py extract`: **150/150**. `p8.py compare`: **CLEAN, keydiff=[]**
  (Q150 key is ✓ on both sides — the W50 "Scrittura" bug is fixed here).
- Occlusion audit: **0 flags** (selftest OK).
- Boxtitle check: **0 DEFECT**, 0 OBSERVE, 0 marginal (24 titles, 210 lines).
- Spill sweep: **0 SPILL** (73 OBSERVE — all adjudicated: head/band texts
  near box edges, or geometry byte-identical to the core; core itself has
  68 OBSERVE, 0 SPILL).
- pdftotext print vs web: plain **byte-identical** (46,815 B);
  `-layout` **byte-identical** (103,928 B). Both 8 pages, real text layer.
- P8 min answer font: **9.75 pt** (both PDFs).
- P8 last-baseline y (last key 150, rendered card): **2543.94** — inside the
  2560 guide.
- D2 cross-script junctions: 118 U+3000 junctions measured, **0 zero-width
  gaps**; minimum ink gap **16.93 px** geometric / 17.00 px text_w
  (footer `ITALIAN WEEKLY | VOL.8` at 17 pt; the U+3000 is 1 em wide).

## §7 TO-FILL (8 markers, 5 items — stay boxed and unfilled)
1. Sanremo 23 Big + Giovani winner (P3 article + head + note).
2. Serie A MD14 Mon 7 Dec games (P4 article + classifica note).
3. Champions MD6 8–9 Dec results (P4 article).
4. Serie A MD15 results 11–14 Dec (P4 article).
5. Manovra commission votes 16 Dec results (P6 article).

## §8 Reproduce
1. `tools/venv/bin/python tools/run_build.py --build weekly-git/production/2026-w51/2026-w51-it-en --out <scratch>/run-build --steps run`
2. Copy the 8 SVGs from `<scratch>/run-build/build-copy/svg/` into the
   edition `svg/` (only changed files).
3. Claim the render lock (`tools/render.lock.d/` + owner.txt), run
   `tools/venv/bin/python render.py` in the edition dir, then
   `tools/venv/bin/python tools/jpeg_passthrough.py Lucerna-VOL8-it-en.pdf <edition> <tmp>` and replace the print PDF; release the lock.
4. Export `.text.md` with `scratch-fanout-it-en-dec07/export_it_en.py`.
5. Run `checks.py`, `freeze.py baseline|diff`, `p8.py extract|compare`,
   `occlusion_audit.py`, `boxtitle_check.py`, `spill_sweep.py`; compare
   `pdftotext` plain + `-layout` print vs web.
