# WEEKLY-KIT — Le Lucerna · French Weekly VOL.9 · German (de) explanations

- Target language: French (fr); reader native language: German (de); VOL.9, Ausgabe Nr. 9.
- Issue week: Monday 21 December – Sunday 27 December 2026; slug `2026-w52-fr-de`.
- Masthead: `Le Lucerna`. Format: 8 pages, 1950×2700, 4 columns, footer pairing visible on every page, P1 pairing badge visible.
- Exercises: 150 (P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42), levels A2 51 · B1 76 · B2 23. P8 answers all generated from the registry; printed notes 121/150 (`tools/p8.py extract`, same design as the core).
- Explanation layer: `expl.py`, 309 keys (key set identical to core-fr; `stem_e1`–`stem_e5` frozen French, byte-identical to the core), written natively in German. `note_wrap` is `half`, gloss prefix is `HINWEIS　`. Furniture follows `tools/tables.json` de column (badge `FRANZÖSISCHER TEXT　DEUTSCHE ERKLÄRUNGEN — DIE AUSGABE FÜR DEUTSCHSPRACHIGE LESER`, footer `FRANZÖSISCHE WOCHENZEITUNG VOL.9　TEXT AUF FRANZÖSISCH　ERKLÄRUNGEN AUF DEUTSCH`, `Seite N von 8`) and the W51 same-pair edition (2026-w51-fr-de). Note: `tables.py furniture de --target fr --week 2026-W52` errors (no VOL allocated in volumes.json for 2026-W52); VOL.9 taken from the core KIT/dispatch, furniture strings from tables.json templates + W51.
- Core: core-fr FINAL (proofread-round3-independent.md, full round zero problems). Core four SHA recomputed before starting, all match dispatch:
  - text `5a43705333a8aa4332a1b8a04b9629e6cc3ec08cf7e58ca8a044a896d7cb8760` (48,082 B)
  - print `c12a1c4652985b057e76843af38f3aa6ec2a8919edcfe0244a137ac844ec4ad7` (830,538 B)
  - web `d9731dd18103f7d9c96506e151340375e9d3aa520343e44bbadb411425b30099` (393,579 B)
  - ABSTRACT `f2734450f7a031c0bb89d7d78ec2454c370c47b363d1e642c87f8606d18bda3a` (338 B)
- **Proofread round 1 (builder self-check, 2026-12-14): 0 issues in the final round** (see `proofread-round1.md`; not a FINAL certification — independent proofread still required).

## 1. Contents

Identical to the core (core-fr WEEKLY-KIT): P1 Noël Friday long weekend + Cofidis/CSA budget (581 € mean, 400 € median, 7 gifts, 62% worried) + Strasbourg closing; P2 solstice Mon 21 Dec 21 h 50, parcel deadlines, réveillon table, winter sales 6 Jan, 26 Dec regional holiday; P3 Strasbourg Christmas market, bûche 2026, cinema Wed 23 Dec; P4 Top 14 Boxing Day Sun 27 Dec (7 matches), Ligue 1 winter break, Coupe de France, ski; P5 Miss France 2027 Shana Mendes, cinema, 2026 year in review; P6 2027 presidential polls (Ifop 7–9 Dec), Noël budget mean vs median, calendar chart; P7 A2/B1/B2 language columns, 8 golden sentences verbatim from P1–P6, error clinic Q105–108, readers' corner (editor example + disclosure), VOL.10 preview; P8 assessment Q109–149 + writing Q150 « Mon réveillon » (model 85 words) + all 150 answers, notes 121/150.

Facts, sources and images: see core KIT — not repeated here; nothing changed. Only the explanation layer is German.

## 2. TO-FILL (literal markers in print, 10 markers / 8 items, as core)

| item | due | printed slot |
|---|---|---|
| La Poste parcel-deadline official verification | 2026-12-20 | P2 colis para `[TO-FILL 2026-12-20]` |
| PSG Intercontinental final result | 2026-12-16 | P4 Coupe para `[TO-FILL 2026-12-16]` |
| Budget decision follow-up | 2026-12-17 | P6 budget para `[TO-FILL 2026-12-17]` |
| Handball final result | 2026-12-20 | P4 Coupe para `[TO-FILL 2026-12-20]` |
| Coupe de France R32 results + R16 draw | 2026-12-20 | P4 Coupe para `[TO-FILL 2026-12-20]` |
| Snow conditions update | 2026-12-21 | P4 ski para `[TO-FILL 2026-12-21]` |
| Top 14 Boxing Day results | 2026-12-27 | P4 closing para, P6 chart note, P8 cloze Q111 `[TO-FILL 2026-12-27]` ×3 |
| Cinema opening-weekend box office | 2026-12-28 | P3 cinema para `[TO-FILL 2026-12-28]` |

TO-FILL count verified: 10 in SVG text, 10 in `.text.md`, 10 in print PDF text, 10 in web PDF text.

## 3. Build and reproduction

Build directory: `production/2026-w52/2026-w52-fr-de/` (copied from core-fr: `*.py` + `assets/` + `svg/` + `cards/`; only `expl.py` replaced via map.json + apply_map.py two-phase literal replacement in scratch-fanout-fr-de, `render.py` print PDF name `La-Lucerna-VOL9-fr-de.pdf`, `svglib.py` `_D5_READER = "latin"`; `content*.py`, `bslib4.py`, `run.py`, `dump_reg.py` byte-identical to core, verified with `cmp`). Interpreter: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.

```bash
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-fr-de
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
# render under tools/render.lock.d + memory gate (available >= 500 MB):
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards/ + print PDF (fat)
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL9-fr-de.web.tmp.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 La-Lucerna-VOL9-fr-de.web.tmp.pdf La-Lucerna-VOL9-fr-de.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 La-Lucerna-VOL9-fr-de.pdf <print-jpeg.pdf>  # then replace print PDF after text/render verification
```

`.text.md` exported from the edition SVG text runs (same format as core text.md; German header `Le Lucerna　FRANZÖSISCHE WOCHENZEITUNG VOL.9` / `Woche vom 21. bis 27. Dezember 2026　150 Übungen　A2–B2　Text auf Französisch　Erklärungen auf Deutsch`): `2026-w52-fr-de.text.md`, item 150 verified intact.

Deliverables (final build, rendered 2026-12-14 under render lock, available 1,702 MB at claim):
- Print PDF: `La-Lucerna-VOL9-fr-de.pdf` — 837,548 bytes, SHA-256 `57b6dfdf33b3af3d9cb004469fc741699f9b70d08a3cd61bd8ba122482e8b6c7`, 8 pages, 1462.5 × 2025 pts (flate_to_jpeg q80 from 4,933,202 B).
- Web PDF: `La-Lucerna-VOL9-fr-de.web.pdf` — 400,581 bytes, SHA-256 `7c7f2b3294bc5b5f4bed57d023918fd955e712231bffc8795306b0ed1d4cbbb8`, 8 pages (flate_to_jpeg q80 from 1,450,806 B).
- `.text.md`: `2026-w52-fr-de.text.md` — 48,054 bytes, SHA-256 `d8ae48107a5064782140c00f08b59667b684715ac532104d0779fb095f1c32ca`.
- `ABSTRACT.txt`: one line of German, no ASCII double quotes — 395 bytes, SHA-256 `4b2b971540c156f566612b3684a631ab467dc8a6e5a2a7de9a80d2a350157d35`.

## 4. Gate outputs (measured, final build)

- `run.py`: exit 0, zero `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`; TOTAL 150 (by page 10/15/18/18/17/18/12/42; A2 51 · B1 76 · B2 23). Flow ends: P1-headline 1825/1812 (same as core, visually clear above rule); P1-quiz 2557/2560; P6-ex 2555/2560 (5 px margin, as core — do not add lines); P6-opinion 1289/1300; P8-battery 1470/1485; P8-keys 2214/2560.
- `tools/freeze.py baseline` (core-fr): 8/8 SVGs byte-identical, core integrity re-hash unchanged.
- `tools/freeze.py diff` vs core: added CJK 29, **all U+3000** (furniture separator); added Latin strings 516 — adjudicated: `content*.py` byte-identical to core, so every added fragment traces to the German `expl.py` layer or German furniture; no unexplained French/CJK additions. (`freeze-diff.json` in scratch.)
- `tools/p8.py extract --total 150`: printed notes 121/150 (design value). `p8.py compare` vs core: **CLEAN** (`missing=[]`, `extra_count=0`, `keydiff=[150]` — #150 is the translated writing label).
- `tools/occlusion_audit.py svg`: **0 flags** (selftest 6 planted classes fired).
- `tools/boxtitle_check.py .`: 40 titles, 296 body lines, **0 DEFECT**, 0 OBSERVE.
- `tools/spill_sweep.py .`: 33 boxes, 109 candidates, **0 SPILL** / 109 OBSERVE.
- `checks.py` (8 golden sentences verbatim with core-identical counts 4/2/2/3/3/3/4/4, badge, footer VOL.9 ×8, TO-FILL = 10, no week codes/`cover`/TODO in SVG text, `Seite N von 8` on all 8 pages): PASS.
- Print vs web text layer: byte-identical (48,605 bytes each, sha256 `0268329a…`; `pdftotext`, one explicit input file each). Unchanged by JPEG passthrough (fat vs slim text identical for both print and web).
- JPEG passthrough render diff (pdftoppm 100 dpi, mean abs diff /255): print worst 0.000038 (P1), web worst 0.000480 (P1), all pages ≤ 0.0005.
- P8 minimum font size: 11.25 pt print and web (PyMuPDF). P8 last answers baseline origin y=1911.4 pt (bbox bottom 1914.4 pt, page 2025 pt) — same as core.
- Fonts: web PDF embeds Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC subsets (pdffonts); `_D5_READER = "latin"` so German/Latin runs never sit in a CJK face.
- Dates/weekdays verified with `TZ='Europe/Paris' date -d` (21 Mon … 27 Sun, 12 Dec Sat, 6 Jan Wed, 18 Apr 2027 Sun).
- All 8 cards viewed: no overflow, overlap, footer intrusion, or stray glyphs; images credited, captions match pictures.

## 5. Fix record (builder rounds)

- **P1-headline FLOW OVERFLOW + HEAD TOO WIDE (build r1 → r2)**: German g1 gloss too long (flow y=1939 vs bottom 1812), `head_dieppe_ex` too wide, P6-opinion 1319/1300. Shortened g1, head, `box_senat`/`box_bouger`, `quiz_sub`, `writing_instr`. Rebuilt: zero warnings, P1-headline 1825 (as core), P6-opinion 1289.
- **Boxtitle 6 DEFECT (r2 → r3)**: side-box titles `LES MOTS DE LA FÊTE　FESTWÖRTER`, `LES CHIFFRES DU SPORT　ZAHLEN`, `LES MOTS DU SPORT　SPORTWÖRTER`, `À SUIVRE　WIE ES WEITERGEHT` and two word-list lines overran their boxes. Shortened titles/lines. Rebuilt: boxtitle 0 DEFECT.
- **German wording (r3 → r4)**: `gp1` „Kalenderfaktum“ → „festes Datum“; `n_micro6a` „Eingetragene“ → „Wahlberechtigte“. Rebuilt, re-exported `.text.md`, checks PASS.
- Render lock: first claim attempt timed out under contention (121 × 5 s, no lock touched); second attempt with 1 s tight poll claimed after 101 waits, released by trap. No other agent's lock touched.

## 6. Notes carried over (not defects)

- P8 printed notes 121/150: `PRINT_NOTES` design, identical to core. Answer keys byte-identical to core (p8 compare CLEAN except #150 translated label).
- P6-ex 5 px margin and P1-quiz 3 px margin are core layout; fill round must not add lines to these flows.
- P8 section heads A/B/E (`TEXTE À TROUS`, `CHOIX MULTIPLE`, `REFORMULATION`) are hardcoded French in core `content8.py` (frozen); C/D/F/G/H carry German labels.
- F-MAIL: P7 editor example + disclosure (no real reader letter); nothing invented.
- `tables.py furniture` cannot render for 2026-W52 until VOL is allocated in volumes.json (see header note); furniture strings themselves are from tables.json/W51.

## 7. Proofread

See `proofread-round1.md` (builder self-check on the rendered product, 2026-12-14). Not a FINAL certification; independent proofread required before publication.

**Verdict: ready for independent proofread — builder round 0 issues.**
