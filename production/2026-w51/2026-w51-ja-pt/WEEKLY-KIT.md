# WEEKLY-KIT.md — W51 Japanese (ja) fan-out, Portuguese reader edition (ja-pt)

- Target: Japanese (ja), VOL.8 Issue No. 8, week Monday 14 – Sunday 20 December 2026, slug week 2026-w51.
- Reader: Portuguese (pt, Brazilian spelling for nouns). Japanese target text byte-identical to the core; only the explanation layer is Portuguese.
- Edition: `production/2026-w51/2026-w51-ja-pt/`.
- Exercises: 150 (A2 48 / B1 75 / B2 27); per page 10 / 18 / 18 / 18 / 18 / 18 / 12 / 38.
- Types: completar 50 / escolha múltipla 51 / relacionar 12 / construção de frases 8 / verdadeiro-falso 11 / cloze 13 / tradução 4 / escrita 1.
- Core (FINAL, round 3, 0 issues): `production/2026-w51/core-ja/`.
  - print `Lucerna-VOL8.pdf`: 930,374 B, SHA-256 `1c5d6e60350f0652275f269232ced38d27e68f2ab8e9252f9fb3c641b76c1b2c`
  - web `Lucerna-VOL8-ja-web.pdf`: 2,626,490 B, SHA-256 `989f5da1ba4330770be22adf1bda16bec5cf2b3ec9f6bb585fd98ff5c38bab99`

## 1. Contents (same as core KIT §2; Portuguese layer noted)

- **P1 — front page.** Lead: film 『VIVANT』 ¥5.8B in 3 days, all-time Japan record (opened 4 December, Friday). Geminids peak 14 December (Monday) ~23:00. Kanji of the year announced 14 December. Word of the week 興行収入. "Week in numbers" 58 / 443 / 19 / 193.6. "In this issue" P2–P8. Quiz 7–10 ("Lê a primeira página e escolhe a resposta certa. Respostas na página 8").
- **P2 — 生活 くらし (Year-end money and the lottery).** Year-end adjustment ¥30,000–60,000 per person; new support payment up to ¥25,000 a year per person; year-end jumbo lottery to 25 December (Friday), draw 31 December (Thursday). "December words" (給付金 / 減税 / 宝くじ / イルミネーション) with Portuguese glosses. "Your turn" with Portuguese ("E tu? Vais comprar um bilhete do jackpot de fim de ano? … Escreve duas frases em japonês e envia-as.").
- **P3 — 文化 ぶんか (Kanji of the year and Kōhaku).** Kanji announced 14 December at Kiyomizu-dera; entries closed 9 December (Wednesday) 18:00; Kōhaku 31 December (Thursday) 19:20–23:45, 41 groups + special. Culture calendar 14 Mon / 17 Thu / 18 Fri / 19 Sat / 20 Sun / 23 Wed. Two TO-FILL bridges.
- **P4 — スポーツ 体育 (The high-school ekiden and the J1).** Ekiden 20 December (Sunday), Kyoto; men 77th / women 38th, 58 schools; women 10:20, 21.0975 km; men 12:30, 42.195 km. J1 16 December (Wednesday) 19:00 postponed matchday 16 ×2; 19 December (Saturday) matchday 20 ×10. Table tennis mixed-team World Cup, 29 November–6 December, Chengdu: Japan 1–8 China. One TO-FILL bridge.
- **P5 — 若者・エンタメ 青年 (The M-1 final and young people's words).** M-1 final 20 December 18:30, revival round 15:00; 12,663 entries; 9 finalists + 1 revival = 10; ¥10M prize. Mashle live-action film opens 19 March 2027 (Friday); anime S3 from 9 January 2027. Lawson lucky bag 1 December (Tuesday) 07:00, ¥2,160. One TO-FILL bridge.
- **P6 — 深読み ふかよみ (The Bank of Japan and film records).** BOJ 17 December (Thursday)–18 December (Friday); rate 1.25% → 1.5%; third hike; ~31 years since 1995; 37-year pace; oil + weak yen → upside inflation risk. 2026 film records: VIVANT ¥5.8B, Demon Slayer ¥5.52B, Chiikawa ¥19.36B in 136 days. Chart "Three-day box office" 58億円 vs 55.2億円. One TO-FILL bridge.
- **P7 — ことば Language (Three levels, three themes).** A2 Geminids words (101–104); B1 buzzwords (105–108); B2 rate-rise words (109–112). Error clinic 4 items with Portuguese. Frame of the week ("Estrutura: ir ver …"). Readers' corner: editor's example letter (middle-schooler, kanji 「星」, 14 December Geminids with family) + disclosure; new theme 「私の今年の漢字」. 8 golden phrases with Portuguese translations + page refs. Next issue (VOL.9) teaser.
- **P8 — テストと答え Test and answers.** 150 answers with Portuguese notes, grouped by page; E-section translation keys match the P7 quotes (cross-refs "Ver pág. 1/3/4/7").

## 2. Promises / TO-FILL

- **5 TO-FILL slots, carried verbatim** (no invented content): P3 kanji winner; P3 Kōhaku song list; P4 ekiden winners; P5 M-1 winner; P6 BOJ decision.
- **F-MAIL:** the P7 letter is the editor's example + disclosure, carried over. Only letters the user sends directly count; no reader letter was invented.
- Weekday/date pairings re-checked with `date -d` (Asia/Tokyo): 14 December Monday, 17 Thursday, 18 Friday, 19 Saturday, 20 Sunday, 23 Wednesday, 24 Thursday, 31 Thursday; 27 December Sunday; 9 December Wednesday; 3 December Thursday; 30 November Monday; 1 December Tuesday; 24 July Friday.

## 3. Build + reproduction + deliverables

- Mechanism: whole-tree copy of core-ja (excluding svg/, cards/, __pycache__/, WEEKLY-KIT.md, ABSTRACT.txt, FIX-LOG.md, PDFs, .text.md), then AST position-precise replacement of the explanation layer only (pattern of W50 `scratch-ja-fanout-B/apply_fanout_ja_pt.py` and W51 ja-en). Frozen roles (level, body, lefts, rights, keys, title, byline, caption, box-item) byte-identical; exception: P8 E-section translation-stem keys, translated exactly as W50 did (hence p8 compare keydiff [137–140], expected). 466 replacements; verification 0 problems.
- Scratch: `hidden_files/w51/scratch-fanout-ja-pt-dec07/` (`apply_fanout_ja_pt.py`, `translations.json` — 250 entries: W50-B PT reuse + new Portuguese translations, NEW wins on conflict; `gates_w51_pt.py`; `export_textmd_pt.py`; `junction_scan_pt.py`; `wait-and-render-pt.sh`).
- Furniture (mirrors W50 ja-pt, VOL.8): footer `Lucerna　SEMANÁRIO JAPONÊS VOL.8　Texto em japonês　Explicações em português`; page line `Página {n} de 8`; gloss prefix `Nota — `; PDF name `Lucerna-VOL8-JA-PT.pdf` / `Lucerna-VOL8-JA-PT-web.pdf`.
- Portuguese style (mirrors W50 ja-pt): Brazilian spelling for nouns (`prêmio`, `bônus`, `juros`), dates `a 14 de dezembro`, weekday abbrevs `(seg/ter/qua/qui/sex/sáb/dom)`, `tu` imperatives (`Escreve… envia-as`), `Ver pág. N` for E-section cross-refs.
- ABSTRACT.txt: Portuguese, one line, practice framing, no ASCII double quotes (305 B).
- .text.md: exported from the edition SVGs (`export_textmd_pt.py`), 54,593 B, 3845 lines.
- Build 2 (final sources): run.py TOTAL 150, 0 warnings; P8-keys flow ends 2444/2540. SVG hashes in scratch `svg-hashes-build2.txt`.
- Print PDF slimming (wired `tools/run_build.py` path, same tools, run by hand after the lock render because the waiter chain runs render.py directly): `jpeg_passthrough.py` (A4 150 PPI q80, 4 images swapped) 14,904,480 → 9,595,415 B, then `font_dedup.py` (4 CJK families merged, 8/8 pages remapped) → 806,264 B. Text verified byte-identical raw vs slimmed (pdftotext plain + layout).
- Reproduction (run.py only in a scratch copy, never in the edition dir; render under the shared lock):

```sh
cd <scratch-copy-of-edition>
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/ (TOTAL 150)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # -> cards/*.png + Lucerna-VOL8-JA-PT.pdf (render lock)
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/jpeg_passthrough.py Lucerna-VOL8-JA-PT.pdf <edition-dir> Lucerna-VOL8-JA-PT.slim-tmp.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py Lucerna-VOL8-JA-PT.slim-tmp.pdf Lucerna-VOL8-JA-PT.dedup-tmp.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL8-JA-PT-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_textmd_pt.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/gates_w51_pt.py
```

- Deliverables (final, SHA-verified 2026-12-07):

| File | Bytes | SHA-256 |
|---|---|---|
| print `Lucerna-VOL8-JA-PT.pdf` | 806,264 | `b931ef4a47cd1d9f596e09c6a0a0d6bfa4200cbb0dd2b291d112585a4d6713cd` |
| web `Lucerna-VOL8-JA-PT-web.pdf` | 2,384,506 | `91c0cfb17843a48617dee5b9df010302e67b0aa9b4c9fe4e2383f2ea94f99dfe` |
| text `2026-w51-ja-pt.text.md` | 54,593 | `71aa62c85815d6550956d2514cf6be2766108c3f09caffec94caeac130e08b6a` |
| `ABSTRACT.txt` | 305 | `b42b847d83c7492c05b11c5647006cc70396bfe9137049fb1e3af57101a9562c` |

  Print PDF note: raw render.py output was 14,904,480 B (SHA of the raw file kept in scratch as `print-raw-14.9MB.pdf`); the shipped file is the slimmed 806,264 B version, text byte-identical to the raw render. Web PDF text layer verified byte-identical to the print PDF (52,476 B each).

## 4. Gate outputs (final build, `gates/gates-ja-pt.json`, 2026-12-07 — 17/17 PASS)

| Gate | Result |
|---|---|
| run.py TOTAL 150 (A2 48 / B1 75 / B2 27; per page 10/18/18/18/18/18/12/38) | TOTAL 150, 0 HEAD / FLOW / BOX warnings |
| freeze repro (clean dir re-run, 8 SVG sha256) | 8/8 |
| freeze diff vs core (adjudicated) | CJK added 21, Latin added 426. CJK adds: U+3000×8 (ideographic-space separators between Japanese head and PT gloss) + 13 Japanese headwords re-spelled inside PT notes (P1 興行収入; P8 物価の上振れリスク, 給付金, 減税, 言語化, etc.). Per-page identical to EN except P3 (EN U+3000×1, PT 0). Latin adds are the Portuguese explanation layer. No new target-language content. (EN: CJK 22, Latin 422.) |
| p8.py extract 150/150 | 150/150 |
| p8.py compare vs core (`--total 150`) | CLEAN, keydiff [137, 138, 139, 140] (E-section translation stems, expected) |
| single-letter key distribution | 64 (A24 / B23 / C17) |
| print vs web extracted text (PyMuPDF, position-sorted) | 8/8 pages, posdiff=0, msdiff=0 (P1 261/261 … P8 2083/2083) |
| pdftotext print = web | 52,476 B each, byte-identical; web < 7 MB |
| P8 answer-zone min font size | 9.98 pt (median 9.98 pt, 283 spans) |
| P8 last printed key baseline (acceptance measure, NOT flow cursor) | 2518.4 card px (guide 2560; same as EN) |
| P8 level chips vs core | A2 9 / B1 24 / B2 2, both sides identical |
| §1.1 SVG audit | off-palette 0, no gold, no stroked rects, VOL.8 10 (= core), paper fills 8, footer dot 0 |
| spill_sweep.py | 0 SPILL |
| occlusion_audit.py | core 0 flags; NEW vs core 0 |
| boxtitle_check.py | 0 DEFECT (41 titles, 485 body lines) |
| ja-core-checks.py | PASS (8 golden phrases ×1 each, kinsoku [], P6 chart rects verified) |
| ja-core-bandscan.py | PASS (collisions ok ok; chart labels 『VIVANT』 ink end 221.08 / 『鬼滅の刃』無限城編 308.0 vs bar start 338) |

## 5. Fix record (full text in FIX-LOG.md)

- **Fix 1 — P8 answer notes overflow (build 1):** `flow[P8-keys]` ended y=2569 vs bottom 2540 (7 FLOW OVERFLOW warnings). PT notes wrap longer than EN (175 key lines vs 157). Shortened 19 notes (22 replacements incl. E-section cross-refs `对照第N版` → `Ver pág. 1/3/4/7`, all four changed for consistency). Verified build 2: P8-keys ends 2444/2540, 0 overflow. Font NOT shrunk (kept 13.3 px).
- **Fix 2 — waiter stale-lock check disabled (2026-12-07 21:04Z):** `owner.txt` format changed to a single line `<slug>-<pid>-<ts> <claim-time>`; the waiter's `awk '{print $2}'` PID parse no longer yields a PID, so the stale check could remove a LIVE holder's lock after 30 min. Removed the removal block; the waiter only polls now. A stale lock is handled by hand with verified PID death.
- **Fix 3 — ABSTRACT.txt missing (2026-12-07 22:40Z):** the file was not in the edition dir (nor anywhere in scratch) despite the build notes saying it was written. Re-wrote it from the recorded text (305 B, trailing newline per W50/W51 convention) and SHA-verified.
- **Fix 4 — qc_crops.py scale (2026-12-07 22:44Z):** junction y values are already card px (SVG viewBox is 0 0 1950 2700); the crop script wrongly scaled by 4/3 and cropped the wrong region on the first run. Corrected to SC=1.0 and re-ran; all 13 crops re-made.

## 6. Notes carried over

- **P1-geminids 8 px over nominal bottom is NOT a defect:** `flow[P1-geminids]` ends y=2298 vs bottom 2290 in BOTH the edition and the core (verified by running core run.py in a scratch copy). Japanese content byte-identical; quiz hline at 2346 leaves 48 px clearance. No action taken.
- **P6-ex is tight but core-identical:** `flow[P6-ex]` ends 2574/2580 in both edition and core. No action taken.
- **"第8版の作文" in the VOL.9 teaser is frozen core text** — keep; it is not a page-ref error.
- **P8 subtitle kept Japanese per W50 precedent** (same as EN §5).
- **D2/D3 junctions — measured and visually verified.** Junction scan on the final SVGs (SVG geometry + two-model PIL ink prediction): 1913 junctions; 254 spaced; minimum true ink gap among spaced junctions 2.4 px (fill-in blank `___` → CJK at 19.0 pt, P5 y=1771.5); 30 spaced junctions <4 px (29 blank junctions 2.4–3.8 px + 1 PT P8 key-note junction "impostos chama-se → 減税" 3.4 px + 1 P7 gloss junction "forma em → て" 3.8 px); 0 zero-width gaps. EN comparison: same minimum 2.4 px, 29 spaced <4 px — the blank class is core-identical. Visually verified on the rendered cards at 2× zoom: P5 blank (2.4 px), P8 "134. M-1 → の決勝は" (1.4 px, unspaced frozen key), P8 "21. 3 → 万〜" (1.6 px), P8 "impostos chama-se → 減税" (3.4 px), P7 "forma em → て" (3.8 px), P2 blank (2.5 px) — ink does not touch in any of them. The 33 unspaced mid<0 rows are the known `（` → `8` / digit-inside-Japanese model artifact class, identical in EN (33) and core.
- **Render lock:** waiter claimed 22:36:37Z (824 MB free) after ~1.6 h of polling through 5 holders (ja-it → it-es → it-en → ja-nl → it-nl → fix-en-fr-p7); render chain rc=0 at 22:39:28Z. The waiter itself was SIGTERM-killed once (~21:59Z, runtime event) and restarted. No other agent's lock was touched.
- **No commit, no push.** Not run: `node lint.mjs --write`, insert.py, Discord.

## 7. Proofread

- Self-proofread round 1: see `proofread-round1.md`. Fresh-eyes pass on the rendered product: all headline facts re-checked against new sources (VIVANT, Geminids/NAOJ, BOJ, M-1, ekiden, Kōhaku, Chiikawa, lottery, table tennis, Emperor's Cup, figure skating, year-end adjustment, Lawson, Mashle, Osaka lights, nengajo); all dates re-verified with `date -d`; all 150 keys verified via p8 extract/compare; 8 cards visually inspected; PT layer scanned (0 double spaces, 0 unaccented common words, 0 ASCII double quotes, consistent `tu` imperatives). **Verdict: FINAL — 0 issues.** (This "FINAL" is only the self-proofread round 1; an independent proofreader follows.)
