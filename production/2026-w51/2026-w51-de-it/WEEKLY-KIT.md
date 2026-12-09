# WEEKLY-KIT — 2026-W51 · de-it (German target, Italian reader)

- Edition: `2026-w51-de-it` (fan-out of core-de)
- Week: Mon 2026-12-14 – Sun 2026-12-20 · VOL.8 · Press time: Mon 2026-12-07
- Lead story: **Vier Kerzen, ein Finale** (frozen from core)
- Core build: `2026-w51-de` — FINAL, proofread round 5, 0 issues
  (verdict `proofread-round5.md:129`). Core SHAs re-verified before and
  after this build — unchanged:
  - Print `Die-Lucerna-VOL8-de.pdf`: 7,428,649 B,
    SHA-256 `cc4747e5988dfa8b6ecc26e4349ecdf1dba219245d0360e4e3276b90b2839b5d`
  - Web `Die-Lucerna-VOL8-de-web.pdf`: 1,193,560 B,
    SHA-256 `1a85075675f315d10bbee968f27be59456519e09f94b08020b844c8856b88bd0`
  - ABSTRACT.txt (German, core): 269 B,
    SHA-256 `3becb811480a21d25c63363243f0f7c7afdd5735b3fdd75f4a124548549a7306`
  - text.md: none at core stage (core has no `.text.md`).

## §1 Spec

- 8 pages, 1462.5 × 2025 pts, 150 exercises (A2 69 / B1 68 / B2 13),
  MUSTER 100 words. Style §1.1 (paper #fbfaf6, Newsreader/Noto Serif).
- Explanation layer in Italian; German articles, exercise stems, options,
  matching words, keys AND notes, MUSTER text, captions, heads, box
  titles/items, chart labels, table rows, P7 lessons, clinic sentences,
  `label`/`invite`/reader letter, teaser, P8 writing prompt and
  `— SEITE n —` separators byte-identical to core.
- Furniture (Italian): footer
  `Die Lucerna　SETTIMANALE TEDESCO VOL.8　TESTI IN TEDESCO　SPIEGAZIONI IN ITALIANO`;
  page line `Pagina {n} di {total}`; gloss prefix `Nota — `; tagline
  `TESTI IN TEDESCO　SPIEGAZIONI IN ITALIANO — L'EDIZIONE PER I LETTORI ITALIANI`;
  top strip `WÖCHENTLICH AUF DEUTSCH　OGNI SETTIMANA`; subtitle
  `SETTIMANALE TEDESCO　VOL.8　QUARTO AVVENTO E FINALE DI PALLAMANO`.

## §2 Contents (frozen from core)

- P1 Front: Vierter Advent (20 Dec), Handball-EM final, Bundesrat 18 Dec,
  Weihnachtsferien ab 21 Dec, Baumpreise, Spotify Wrapped teaser.
- P2 Leben: Weihnachtsbäume (16 Mio.), Weihnachtsmärkte, Glühwein 4,60 €,
  Advent 26 Tage, RECHNEN (Tannenbaum-Preise).
- P3 Kultur: Weihnachtsmärkte, Adventskranz, Glühwein, Wintersonnenwende,
  Pfand, Avengers: Doomsday 16 Dec.
- P4 Sport: Bundesliga MD12, DFB-Pokal R16 (all eight), Handball-EM der
  Frauen, Champions League MD6, Biathlon Hochfilzen.
- P5 Jugend: Bitcoin-Absturz (−31 %), Spotify Wrapped 2026, Dschungelcamp
  S20 (18 Folgen), Darts-WM (9 Deutsche, Schindler seed 12).
- P6 Vertiefung: Pflegereform (131→393 €), Sachsen-Anhalt (AfD 39/83),
  Rente mit 63 (Übergang bis 2047).
- P7 Sprache: Wortfeld Advent (A2), Komposita (B1), Passiv (B2),
  Werkzeugkasten, Leserbriefe (editor example + disclosure), Sätze der
  Woche (8), Fehlerklinik (4).
- P8 Übungen & Antworten: Schlusstest A–H (113–150), MUSTER 100 words,
  ANTWORTEN 1–150.

## §3 TO-FILL (carried verbatim from core §8/§9)

1. Handball-EM final result (Sun 20 Dec).
2. Bundesliga MD14 results.
3. Darts-WM first-round results.
4. Bundesrat Pflege decision result (Fri 18 Dec).
5. Sachsen-Anhalt vote result (Tue 8 Dec).
6. Real reader letters / best P8 writing.

## §4 W50 promises — all 10 covered

(`w50-promises.md` §1, German (de) — 10 promises; verified against this
edition 2026-12-09.)

1. Fourth Advent Sun 20 Dec — P1 lead. ✓
2. Handball-EM final Sun 20 Dec — P1 + P4 (scheduled; result is TO-FILL → VOL.9). ✓
3. Bundesliga MD12 results — P4, filled. ✓
4. DFB-Pokal R16 results — P4, all eight. ✓
5. Bundesrat decision on the Haushaltsbegleitgesetz 2027 (plenary Fri 18 Dec) —
   P1 teaser line + P6 Bundesrat vote 18 Dec (result is TO-FILL → VOL.9). ✓
6. Handball-EM main round + knockouts — P4. ✓
7. Spotify Wrapped date/result (conditional, confirmed) — P5. ✓
8. Darts-WM first round running — P5. ✓
9. Christmas holidays begin Mon 21 Dec — P1. ✓
10. Real reader letters / best P8 writing — P7 example + disclosure; none
    arrived by press time; carried to VOL.9. ✓

## §5 Translation scope

- Map: `apply_map_it.py` (120 rules, 285 replacements, all applied with
  exact pre-count assertions, zero mismatches) — Italian forms follow W50
  de-it wherever they exist (verified by grepping W50 de-it sources).
- Type labels: Lückentext→`Cloze`, Multiple Choice→`Scelta multipla`,
  Richtig oder falsch→`Vero o falso`, Satzbau→`Costruzione di frasi`,
  Umschreiben→`Riscrittura`, Wortpaare→`Abbinamento`, Dialog→`Dialogo`,
  Schreiben→`Scrittura`.
- Instructions: Ergänzen→`Completa`, Rechnen→`Calcola`,
  Entscheiden→`Decidi`, Ordnen→`Ordina`, Ordnen Sie zu→`Abbina`,
  Umschreiben→`Riscrivi`.
- etvous: `E Lei? … Scriva due frasi in tedesco!` (formal Lei, W50 form);
  `Continua a pagina 3` / `Continua alle pagine 3 e 7.`; `Risposte a pagina 8`;
  `I dati della settimana`; `Scelte:` for `Auswahl:`; P8 band
  `ÜBUNGEN & ANTWORTEN　Esercizi e risposte` /
  `SCHLUSSTEST　Test finale　Alle Antworten unten auf dieser Seite　Tutte le risposte in fondo a questa pagina`;
  MUSTER `Testo modello (100 parole)`; ANTWORTEN
  `TUTTE LE RISPOSTE CON BREVI NOTE (PAGINE 1–8)`; P7 intro = W50 verbatim.
- Gloss style: `term: gloss` with ASCII colon + space (W50 Italian style,
  NOT French `: `). Furniture keeps the German term and translates the gloss
  (e.g. `der Adventskranz: la corona con quattro candele`).
- Post-map grep for leftover German explanation strings (Lückentext,
  Multiple Choice, Antworten auf Seite 8, HINWEIS, Und Sie?, Wählen Sie,
  Lesen Sie, Ergänzen Sie, Die Daten der Woche, Mehr dazu, Entscheiden Sie,
  Ordnen Sie, ERKLÄRUNGEN AUF DEUTSCH, Auswahl:, MUSTERTEXT,
  ALLE ANTWORTEN) across content*.py + bslib4.py: zero hits.

## §6 Build / repro commands

All in the scratch dir
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-de-it-dec08/`
(`build/` = scratch build copy; `run.py`/`verify.py` run ONLY there, never
in the edition dir). Tools venv:
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`.

1. Map: `python apply_map_it.py` (core → edition sources, 285 replacements).
2. Build: `cd build && python run.py` → `run2.log` (after the F2 fix).
3. Registry: `python dump_reg.py` / `python dump_core_reg.py`
   (core registry dumped from `core-build/`, never by running inside core-de).
4. Verify: `python verify.py` → `verify.log`.
5. Freeze: `python tools/freeze.py baseline …` / `diff …` (see logs).
6. P8: `python tools/p8.py extract …` / `compare --total 150`.
7. Occlusion: `python tools/occlusion_audit.py …` (selftest OK).
8. Boxtitle / spill: `python tools/boxtitle_check.py …` /
   `python tools/spill_sweep.py …`.
9. Render (lock `tools/render.lock.d/`, owner.txt protocol; claim via
   atomic `mkdir`, release by deleting ONLY owner.txt):
   `sh render_driver.sh` (foreground 5s poll; held 2026-12-09 02:29:57Z–02:32:17Z).
10. Web slim: `python tools/flate_to_jpeg.py --quality 80` → `slim.log`.
11. Text export: `python export_text_fanout_de_it.py` → `export.log`.
12. Own checks: `python own_checks.py` (span-overlap, eaten-space,
    150-key token-aware) → `own_checks.log` / `own_checks2.log` (post-slim).

## §7 Measurements

- Edition SHAs (final, computed after ABSTRACT.txt overwrite):
  - Print `Die-Lucerna-VOL8-de-it.pdf`: 7,430,266 B,
    SHA-256 `bd666e4a8c31452615aca85dff62c40d9baad3c177514416bff51269c369f455`
  - Web `Die-Lucerna-VOL8-de-it.web.pdf` (slimmed): 348,926 B,
    SHA-256 `2d785d9e1a268a4490b61b932af7c8506280e03f04cccc861b63d7981c614eee`
  - text.md `2026-w51-de-it.text.md`: 48,794 B,
    SHA-256 `6b198471fb1abe9c1df7d3a5a5dc0862c201586090f1e2da31d6d89b0fd32271`
  - ABSTRACT.txt (Italian): 287 B,
    SHA-256 `9243c2cb4f5e8452078976782f3d58bf05d3d77efd46b84c15ac5e2b4531a3cb`
- SVG hashes (first 8 hex, edition `svg/`):
  P1 `dccb7a92`, P2 `b9638661`, P3 `fef3cc97`, P4 `ca39b4f6`,
  P5 `f3f3aaba`, P6 `a68760cb`, P7 `d967c386`, P8 `86b9b749`.
- Cards (bytes): p1 1,303,801; p2 825,250; p3 995,425; p4 1,221,356;
  p5 836,314; p6 846,147; p7 889,765; p8 1,228,036.
- Flow ends (run2.log): TOTAL 150, 0 FLOW OVERFLOW / TOO WIDE.
  P1-headline 1836, P4-main 1062, P8-keys 2327 (all = core); P2-ex 2270
  (core 2326, fits).
- P8 true last baseline: 2559.10 SVG units (`— SEITE 6 —` separator;
  1919.32pt in PDF), inside the 2560 guide; footer rule at 2596 gives
  36.9 clearance. Last keys-text baseline 2551.96. (The raw max span
  origin 1968.00pt / SVG 2624.00 is the footer line itself and must NOT be
  reported as the last baseline.)
- Registry: 150 entries; page/level/key/note identical to core 150/150,
  keydiff `[]`. By page {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38};
  levels A2 69 / B1 68 / B2 13; types Cloze 55, Scelta multipla 52,
  Abbinamento 12, Vero o falso 8, Costruzione di frasi 13, Riscrittura 4,
  Dialogo 5, Scrittura 1.

## §8 Gate results (all green; logs in the scratch dir)

- `run.py` (run2.log): TOTAL 150, 0 FLOW OVERFLOW / TOO WIDE.
- `verify.py` (verify.log): rc=0 — TOTAL 150, numbering continuous,
  SVGs byte-identical after verify run, SOP §1.1 style audit True,
  old-style hexes [], P7 verbatim 2× each OK, forbidden terms empty
  (incl. VOL.7/6/5, Nikolaus, TO-FILL, TODO, CJK, HINWEIS,
  ERKLÄRUNGEN AUF DEUTSCH, Antworten auf Seite 8), no CJK on any page,
  footer `Pagina N di 8` on all 8 pages, P1 masthead/subtitle/week header
  True, top band no same-baseline overlap, P1 edition line width 1470.5 <
  1774, P5 bars 706.8/489.6/582, P6 bars 288.2/864.6, MUSTER label +
  100 words (whitespace + strict), P8 min SVG font 13.0 → 9.75pt,
  floor ≥9.75pt True, chart checks (2×25=50, 2×33=66, 2×17=34, 2×22=44,
  393−131=262, 131×3=393, 58.9→40.8=−30.7%), date checks
  (13 Dec+7, 20 Dec+1, 8 Dec+7, 11 Dec+7, 2 Dec+5) all True, registry
  freeze OK 150/150.
- Freeze baseline (freeze-baseline.log): 8/8 SVGs byte-identical; core
  integrity confirmed.
- Freeze diff (freeze-diff.log/json + freeze-diff-adjudication.txt, 436
  lines): rc=0; added CJK only U+3000 (6 total: P1 3, P8 3 — same as de-fr);
  added Latin 252, removed ~258. Adjudicated string-by-string: every added
  string is Italian explanation/furniture or a wrap fragment thereof;
  every removed string is German furniture/explanation or a wrap fragment
  thereof. No article text, key, or note removed. One wrap-fragment
  collision (P1 removed `vier.` / added `e quattro.`, same class as
  de-fr's `vier Kerzen` collision).
- `p8.py` extract (p8-extract.log/json): 150/150 noted; compare
  (p8-compare.log/json): CLEAN, missing=[] extra_count=0 uncertain=[]
  keydiff=[].
- Occlusion (occlusion.log/json): 0 flags (selftest OK: all 6 planted
  classes fired, clean controls silent).
- Boxtitle (boxtitle.log): 0 DEFECT, 28 titles, 237 body lines, 0 OBSERVE,
  0 marginal.
- Spill (spill.log): 1 SPILL, 75 OBSERVE — the 1 SPILL is the inherited
  core cosmetic N2 (P1 KURZ & GUT last line +10.40px below box, identical
  coordinates in core-de; core's own scan: 1 SPILL / 74 OBSERVE). NOT
  repaired (core layout).
- pdftotext print vs web: byte-identical, 46,675 bytes default,
  105,134 bytes layout — verified BEFORE slimming and again AFTER slimming.
- style_check (style_check.log): rc=0 — P8 min font 9.75pt
  (P1–P7 min 11.62–12.75pt), paper #fbfaf6 present, CJK chars in visible
  text: 0, badges 141 total (A2 66 / B1 62 / B2 13), badge mismatches none,
  badge non-ASCII none.
- pdf_edge_scan (edge_scan.log): 8 pages, 0 TOUCH, 0 NEAR; min ink
  distance to edges ~54–66pt per page. (First run was BLOCKED by the core
  leftover print PDF — deleted; see FIX-LOG.md R1.)
- Own checks (own_checks.py, own_checks.log / own_checks2.log):
  whole-document PDF span-overlap scan (same baseline ±1.0pt, overlap
  >0.5pt): 0 overlapping pairs on print AND web (slimmed) PDFs.
  Generalized D2 eaten-space scan (5,988 intended spaces): EATEN=0 on
  print and web, align ratio 1.0000. Full 150-key token-aware check:
  150/150.
- Web slim (slim.log): 5 images swapped, 0 skipped;
  1,195,207 → 348,926 B (29.2%). Text layers re-verified identical after
  slimming (see §7).

## §9 Fixes applied (see FIX-LOG.md for detail)

- F2 (blocking): P2 RECHNEN rule cut through `Jahr.` — fixed with
  `dy = max(sy3 + sh + 26, 1545)` in `content12.py`; rebuilt, all gates
  re-run, verified visually at 2×.
- F1: not applicable (Italian P4 gloss fits in 6 lines).
- D2: trailing-space run advance ported verbatim from core-ko `svglib.py`
  into this edition's `svglib.py` (only `svglib.py` diff vs core-de);
  re-verified via eaten-space scan 0 EATEN.
- R1: core leftovers (core PDFs, core proofread reports, `gates/`,
  `__pycache__/`) removed from the edition dir before the final gates.
  (`__pycache__/` regenerates when tools run in the edition dir; removed
  again at the very end.)
- Q150: verified per edition — printed P8 key and text.md Answers line
  150 agree; the de-family print path prints no ✓ for the writing
  exercise (correct form).

## §10 Proofread record

- Self-proofread: `proofread-round1-self.md` — full text.md read
  (lines 1–1501) + all 8 cards viewed + 2× crops; verdict CLEAN, 0 new
  issues; inherited cosmetics N1 (P3 word-bank split), N2 (P1 KURZ & GUT
  +10.4px spill), N3 (P2 section headers at column bottoms).
- Self-proofread is NOT FINAL. An independent round follows.

## §11 Files

Edition dir `production/2026-w51/2026-w51-de-it/`:
`Die-Lucerna-VOL8-de-it.pdf`, `Die-Lucerna-VOL8-de-it.web.pdf` (slimmed),
`2026-w51-de-it.text.md`, `ABSTRACT.txt`, `FIX-LOG.md`, `WEEKLY-KIT.md`,
`proofread-round1-self.md`, `assets/`, `bslib4.py`, `cards/` (8 PNGs),
`content12.py`, `content34.py`, `content56.py`, `content7.py`,
`content8.py`, `render.py`, `render_serial.py`, `run.py`, `svg/` (8 SVGs),
`svglib.py` (with D2 port), `verify.py` (Italian-adapted).
No core leftovers: no `Die-Lucerna-VOL8-de*.pdf`, no
`proofread-round*.md` from core, no `gates/`, no `__pycache__/`.
Scratch (scripts, maps, logs, crops):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-de-it-dec08/`.
