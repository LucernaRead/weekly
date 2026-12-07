# WEEKLY-KIT.md — W51 Japanese (ja) fan-out, English reader edition (ja-en)

- Target: Japanese (ja), VOL.8 Issue No. 8, week Monday 14 – Sunday 20 December 2026, slug week 2026-w51.
- Reader: English (en). Japanese target text byte-identical to the core; only the explanation layer is English.
- Edition: `production/2026-w51/2026-w51-ja-en/`.
- Exercises: 150 (A2 48 / B1 75 / B2 27); per page 10 / 18 / 18 / 18 / 18 / 18 / 12 / 38.
- Core (FINAL, round 7, 0 issues): `production/2026-w51/core-ja/`.
  - print `Lucerna-VOL8.pdf`: 930,374 B, SHA-256 `1c5d6e60350f0652275f269232ced38d27e68f2ab8e9252f9fb3c641b76c1b2c`
  - web `Lucerna-VOL8-ja-web.pdf`: 2,626,490 B, SHA-256 `989f5da1ba4330770be22adf1bda16bec5cf2b3ec9f6bb585fd98ff5c38bab99`
  - `assets/kiyomizu-red-house.jpg`: 960×668, SHA-256 `4c0b0aced0fc008934e85a0247b26436d5964127341d8da27adcbc0d7266b7e6`

## 1. Contents (same as core KIT §2; English layer noted)

- **P1 — front page.** Lead: film 『VIVANT』 ¥5.8B in 3 days, all-time Japan record (opened 4 December, Friday). Geminids peak 14 December (Monday) ~23:00. Kanji of the year announced 14 December. Word of the week 興行収入. "Week in numbers" 58 / 443 / 19 / 193.6. "In this issue" P2–P8. Quiz 7–10 ("Read the front page and choose the correct answer. Answers on page 8").
- **P2 — 生活 くらし (Year-end money and the lottery).** Year-end adjustment ¥30,000–60,000 per person; new support payment up to ¥25,000 a year per person; year-end jumbo lottery to 25 December (Friday), draw 31 December (Thursday). "December words" (給付金 / 減税 / 宝くじ / イルミネーション) with English glosses. "Your turn" with English.
- **P3 — 文化 ぶんか (Kanji of the year and Kōhaku).** Kanji announced 14 December at Kiyomizu-dera; entries closed 9 December (Wednesday) 18:00; Kōhaku 31 December (Thursday) 19:20–23:45, 41 groups + special. Culture calendar 14 Mon / 17 Thu / 18 Fri / 19 Sat / 20 Sun / 23 Wed. Two TO-FILL bridges.
- **P4 — スポーツ 体育 (The high-school ekiden and the J1).** Ekiden 20 December (Sunday), Kyoto; men 77th / women 38th, 58 schools; women 10:20, 21.0975 km; men 12:30, 42.195 km. J1 16 December (Wednesday) 19:00 postponed matchday 16 ×2; 19 December (Saturday) matchday 20 ×10. Table tennis mixed-team World Cup, 29 November–6 December, Chengdu: Japan 1–8 China. One TO-FILL bridge.
- **P5 — 若者・エンタメ 青年 (The M-1 final and young people's words).** M-1 final 20 December 18:30, revival round 15:00; 12,663 entries; 9 finalists + 1 revival = 10; ¥10M prize. Mashle live-action film opens 19 March 2027 (Friday); anime S3 from 9 January 2027. Lawson lucky bag 1 December (Tuesday) 07:00, ¥2,160. One TO-FILL bridge. Ex. 71 key unchanged.
- **P6 — 深読み ふかよみ (The Bank of Japan and film records).** BOJ 17 December (Thursday)–18 December (Friday); rate 1.25% → 1.5%; third hike; ~31 years since 1995; 37-year pace; oil + weak yen → upside inflation risk. 2026 film records: VIVANT ¥5.8B, Demon Slayer ¥5.52B, Chiikawa ¥19.36B in 136 days. Chart "Three-day box office" 58億円 vs 55.2億円. One TO-FILL bridge.
- **P7 — ことば Language (Three levels, three themes).** A2 Geminids words (101–104); B1 buzzwords (105–108); B2 rate-rise words (109–112). Error clinic 4 items with English. Frame of the week ("Pattern: go and see …."). Readers' corner: editor's example letter (middle-schooler, kanji 「星」, 14 December Geminids with family) + disclosure; new theme 「私の今年の漢字」. 8 golden phrases with English translations + page refs. Next issue (VOL.9) teaser.
- **P8 — テストと答え Test and answers.** 150 answers with English notes, grouped by page; E-section translation keys match the P7 quotes.

## 2. Promises / TO-FILL

- **5 TO-FILL slots, carried verbatim** (no invented content): P3 kanji winner; P3 Kōhaku song list; P4 ekiden winners; P5 M-1 winner; P6 BOJ decision.
- **F-MAIL:** the P7 letter is the editor's example + disclosure, carried over. Only letters the user sends directly count; no reader letter was invented.
- **P2 has no weather box in the W51 core** (the task brief's "P2 weather TO-FILL" line was a W50 carryover; verified by grep — the 5 slots above are the only ones).
- Weekday/date pairings re-checked with `date -d` (Asia/Tokyo): 14 December Monday, 17 Thursday, 18 Friday, 19 Saturday, 20 Sunday, 23 Wednesday, 24 Thursday, 31 Thursday.

## 3. Build + reproduction + deliverables

- Mechanism: whole-tree copy of core-ja (excluding svg/, cards/, __pycache__/, WEEKLY-KIT.md, ABSTRACT.txt, FIX-LOG.md, PDFs, .text.md), then AST position-precise replacement of the explanation layer only (pattern of W50 `scratch-ja-fanout-C/apply_fanout_ja.py`). Frozen roles (level, body, lefts, rights, keys, title, byline, caption, box-item) byte-identical; exception: P8 E-section translation-stem keys, translated exactly as W50 did (hence p8 compare keydiff [137–140], expected). 466 replacements; verification 0 problems.
- Scratch: `hidden_files/w51/scratch-fanout-ja-en-dec07/` (`apply_fanout_ja_en.py`, `translations.json` — 250 entries: W50 reuse per category + new English translations, NEW wins on conflict; `gates_w51.py`; `export_textmd.py`; `junction_scan.py`).
- Furniture (mirrors W50 ja-en, VOL.8): footer `Lucerna　JAPANESE WEEKLY VOL.8　Japanese text　English explanations`; page line `Page {n} of 8`; gloss prefix `Note — `; P8 separator `— Page {N} —`; PDF name `Lucerna-VOL8-JA-EN.pdf` / `Lucerna-VOL8-JA-EN-web.pdf`.
- ABSTRACT.txt: English, one line, practice framing, no ASCII double quotes (274 B).
- .text.md: exported from the edition SVGs (`export_textmd.py`), 53,449 B, 3833 lines.
- Build 4 (final sources): run.py TOTAL 150, 0 warnings; P8-keys flow ends 2444/2540; P7 teaser ends 2553.94 (exactly core); only p7-kotoba.svg changed vs build 3 (Fix 4). SVG hashes in scratch `svg-hashes-build4.txt`.
- Cascade rebuild (2026-12-07, from fixed core-ja r5/r7 — full account in FIX-LOG.md): re-fan-out with the same apply script (repointed to cascade scratch `hidden_files/w51/scratch-cascade-ja-en-dec07/`), 466 replacements, 0 problems. Source diff vs build 4 is exactly the two core fixes: content12.py:122 caption `映画館の客席` → `映画館の外観。`, CREDITS.md "Cinema auditorium" → "Cinema facade (exterior)", kiyomizu asset 960×720 → 960×668. Scratch rebuild TOTAL 150, 0 warnings; only p1-hyoushi.svg + p3-bunka.svg changed vs build 4 (other 6 byte-identical); P7 col 3 ends 1793.94, teaser 2553.94, P8-keys 2444/2540 — all exactly the build-4 values. Rendered under the shared lock 23:01–23:02 UTC (claimed with 1,226 MB available; the `free`-memory gate starved ~40 min while `available` sat ~1.2 GB — gate switched to `available` per the core r4/r5 precedent). Print PDF slimmed via the wired run_build.py path (JPEG passthrough + font dedup, A4 × 150 PPI q80; font dedup on print only): raw 14,763,121 B → passthrough 9,586,518 B → dedup 797,219 B (<1 MB), text byte-identical raw vs dedup and print vs web (51,331 B each). SVG hashes in cascade scratch `svg-hashes-cascade.txt`.
- Recovery: at ~20:29 UTC a stray run of a verbatim copy of this build's apply script (in the ja-de scratch dir) rebuilt the edition dir and wiped all rendered products; .py sources came out byte-identical to build 4 (`cmp` vs scratch build copy). SVGs restored from the scratch build copy (SHA-256 checked); FIX-LOG.md/ABSTRACT.txt restored from backup (Fixes 3–4 re-appended); .text.md re-exported (SHA matches build 4); cards + PDFs re-rendered under the shared render lock by the ja-de restore waiter (20:39–20:44 UTC) and SHA-verified. The ja-de copy must be repointed or removed before its next run, or it will wipe this edition again. Full account in FIX-LOG.md ("Recovery note").
- Reproduction (run.py only in a scratch copy, never in the edition dir; render under the shared lock):

```sh
cd <scratch-copy-of-edition>
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/ (TOTAL 150)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # -> cards/*.png + Lucerna-VOL8-JA-EN.pdf (render lock)
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL8-JA-EN-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_textmd.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/gates_w51.py
```

- Deliverables (cascade rebuild, SHA-verified 2026-12-07):

| File | Bytes | SHA-256 |
|---|---|---|
| print `Lucerna-VOL8-JA-EN.pdf` | 797,219 | `4d80bc13c782f82112fd5c075578b407a50afd6e00a03a0997627a66bd030a7b` |
| web `Lucerna-VOL8-JA-EN-web.pdf` | 2,363,776 | `6c649574372cfb5428676aa73503c3964db9d9ed8d21b1e57542ebd451a81c50` |
| text `2026-w51-ja-en.text.md` | 53,449 | `4b4b8bc9b952df27eea6bce09ac29a3aad69b7593c5cbfde8cff3a6e30ac9d1d` |
| `ABSTRACT.txt` | 274 | `dcf074028c5ba80f13369983e2eaef8ad04573b818849036fe389ceec99b4e68` |

  Previous (build 4 / recovery) deliverables: print 14,897,098 B `caa392b688670cf787f12c1ebc77513aab13656c4b3e16c5c071d37908508bb3` (raw, never slimmed — the cascade is the first slimmed print build for this edition); web 2,376,638 B `a4dc0154680de4bbf8e6c94aeeea810f2352c890cfe50e65d9a969c754eb28b5`; text 53,449 B `f3d0e4917123e59350583556204cb82ed40b9ff02dffe91ad6f0db1e6f919ef9` (only the caption line changed). Web PDF note: the cascade web file differs from the recovery build-4 file by 12,862 bytes (font-subset non-determinism across webpdf.py runs, same class as the 19-byte difference in the recovery build); its text layer is verified byte-identical to the print PDF (51,331 B each).

## 4. Gate outputs (recovered build, `gates-run4.log`, 2026-12-07 — 16/16 PASS)

(Cascade rebuild gates, `cascade-gates.log` in the cascade scratch, 2026-12-07 — 17/17 PASS; same gates plus the run-log scan split out. All values below are the cascade re-run: run log clean TOTAL 150, 0 warnings; freeze repro 8/8; freeze diff CJK 22 / Latin 422 — identical to the adjudicated build-4 baseline; p8 extract 150/150, compare CLEAN, keydiff [137–140]; key distribution 64 A24/B23/C17; print/web text 8/8 pages posdiff=0 msdiff=0; pdftotext print = web 51,331 B each; P8 answer-zone min font 9.98 pt; P8 last baseline 2514.92 true SVG `<text y>` (gates-script bbox-bottom proxy 2518.4, guide 2560); P8 chips A2 9 / B1 24 / B2 2 = core; §1.1 SVG audit clean; spill 0 SPILL; occlusion 0 flags, 0 new vs core; boxtitle 0 DEFECT (41 titles, 477 body lines); ja-core-checks PASS; ja-core-bandscan PASS.)

| Gate | Result |
|---|---|
| run.py TOTAL 150 (A2 48 / B1 75 / B2 27; per page 10/18/18/18/18/18/12/38) | TOTAL 150, 0 HEAD / FLOW / BOX warnings |
| freeze repro (clean dir re-run, 8 SVG sha256) | 8/8 |
| freeze diff vs core (adjudicated) | CJK added 22, Latin added 422. CJK adds: P1 U+3000×1 + 興×1 + 収×1 (word-of-week term 興行収入 quoted in the English para); P2–P6 U+3000×1–2 each (ideographic spaces in furniture/footer); P7 U+3000×1 + 週×1 (core vocabulary quoted in an English note); P8 11 chars (Japanese terms quoted inside English P8 notes: #111 物価の上振れリスク, #16/#17 給付金/減税 repeats, #137–140 言語化). Latin adds are the English explanation layer. No new target-language content. (W50 precedent: CJK 14, Latin 414.) |
| p8.py extract 150/150 | 150/150 |
| p8.py compare vs core (`--total 150`) | CLEAN, keydiff [137, 138, 139, 140] (E-section translation stems, expected) |
| single-letter key distribution | 64 (A24 / B23 / C17) |
| print vs web extracted text (PyMuPDF, position-sorted) | 8/8 pages, posdiff=0, msdiff=0 (P1 266/266 … P8 1886/1886) |
| pdftotext print = web | 51,331 B each, byte-identical; web < 7 MB |
| P8 answer-zone min font size | 9.98 pt (median 9.98 pt, 283 spans) |
| P8 last printed key baseline (acceptance measure, NOT flow cursor) | 2518.4 card px (guide 2560; last keys #38 and #115; footer baseline at 2628.5 excluded) |
| P8 level chips vs core | A2 9 / B1 24 / B2 2, both sides identical |
| §1.1 SVG audit | off-palette 0, no gold, no stroked rects, VOL.8 10 (= core), paper fills 8, footer dot 0 |
| spill_sweep.py | 0 SPILL |
| occlusion_audit.py | core 0 flags; NEW vs core 0 |
| boxtitle_check.py | 0 DEFECT (41 titles, 477 body lines) |
| ja-core-checks.py | PASS (8 golden phrases ×1 each, kinsoku [], P6 chart rects verified) |
| ja-core-bandscan.py | PASS (collisions ok ok; chart labels 『VIVANT』 ink end 221.08 / 『鬼滅の刃』無限城編 308.0 vs bar start 338) |

## 5. Fix record (full text in FIX-LOG.md)

- **Fix 1 — P8 answer notes overflow (build 1):** `flow[P8-keys]` ended y=2569 vs bottom 2540 (+29 px, 2 FLOW OVERFLOW warnings). Shortened 12 P8 answer notes to one line each at 13.3 pt serif in 422.5 px (#21, #22, #59, #87, #93, #98, #111, #114, #115, #116, #118, #119). Verified build 2: P8-keys ends 2444/2540. Not shortened: #133/#135/#136 (2-line notes with long frozen Japanese keys) and #137/#139 (E-section keys, kept identical to the P7 quote translations).
- **Fix 2 — P7 teaser crossing the footer line (build 1):** P7 col 3 ended 1851.94 (core 1793.94) because the English letter note wrapped to 5 lines at 20 pt sans vs 3 for the Chinese; teaser ended 2611.94, past the 2560 content bottom and across the footer hline at 2596. Shortened the letter note to "An editor’s example letter, not a real one. Nothing arrived; both in VOL.9. New theme: “My kanji of the year”." (3 lines). Verified build 2: col3 1793.94, teaser 2553.94 — exactly core values.
- **Fix 3 — P1 word-of-week para crossed the section rule (build 2):** occlusion audit flagged 1 NEW [LINEX]: the English para wrapped to 2 lines; last line "ticket sales." crossed the rule at y=1884. Shortened to one line: "興行収入 = box-office takings, ticket sales." Verified build 3: one line at y=1870.4; occlusion 0 flags.
- **Fix 4 — P7 golden-phrase page refs left in Japanese (build 3):** self-proofread found phrases 7–8 rendering "(第7面)" instead of "(p. 7)". Added "第7面" → "p. 7" to the translation table (var + common). Verified build 4: only p7-kotoba.svg changed; re-rendered + re-gated + re-read (see proofread-round1.md).
- **Investigated and NOT changed — P8 band subtitle:** "第8面　週の大きなテスト + 全ての答え" stays Japanese (Japanese target-language furniture; W50 ja-en kept it byte-identical too; the build verifier requires no translation-table source to remain in the edition files).
- **Cascade Fix 1 — P1 caption (core Fix 3 ported, 2026-12-07):** `映画館の客席。` → `映画館の外観。` (content12.py:122; CREDITS.md "Cinema facade (exterior)"). The photo is the exterior facade of the Opéra cinema, Reims. Verified on the rendered P1 card and in both PDFs' text layers (`外観` 1×, `客席` 0×). Only p1-hyoushi.svg changed.
- **Cascade Fix 2 — Kiyomizu watermark (core Fix 4 ported, 2026-12-07):** asset cropped 960×720 → 960×668 (bottom 52 px removed; watermark band gone). Embedded JPEG in p3-bunka.svg hashes to the cropped asset SHA. Verified on the rendered P3 card at 2× (full photo + bottom strip): no watermark text remains; temple subject intact. Only p3-bunka.svg changed.

## 6. Notes carried over

- **P1-geminids 8 px over nominal bottom is NOT a defect:** `flow[P1-geminids]` ends y=2298 vs bottom 2290 in BOTH the edition and the core (verified by running core run.py in a scratch copy). Japanese content byte-identical; quiz hline at 2346 leaves 48 px clearance. No action taken.
- **P6-ex is tight but core-identical:** `flow[P6-ex]` ends 2574/2580 in both edition and core. No action taken.
- **"第8版の作文" in the VOL.9 teaser is frozen core text** — keep; it is not a page-ref error.
- **P8 subtitle kept Japanese per W50 precedent** (see §5).
- **D2/D3 junctions — no port needed.** W51 core-ja svglib.py has no D2 fix. Junction scan on the final SVGs (SVG geometry + two-model PIL ink prediction, zh-tw-pt method): 1922 Latin↔CJK boundaries; 192 with trailing space (D2 class); minimum predicted mid-gap 4.3 px (P8 y=1841.2, 13.3 pt, "he state is called" → "給付金"); zero COLLAPSED-risk, zero AT-RISK. Visually verified on the rendered P8 card: "16. 給付金 — Money from the state is called 給付金" and "17. 減税 — Less tax is called 減税" show clearly visible spaces. P8 has no `=` legend (header is "テストと答え Test and answers" + exercise chips), so the zh-tw-ja `=` lesson does not apply here.
- **Render lock:** single `&&`-chained claim; build 4 render claimed 20:25:21Z (602 MB free); recovery render claimed by the ja-de restore waiter 20:39:36Z (916 MB free); cascade render claimed 23:01:54Z (1,226 MB available — gate measures `available` per the core r4/r5 precedent). No other agent's lock was touched.
- **No commit, no push.** Not run: `node lint.mjs --write`, insert.py, Discord.

## 7. Proofread

- Self-proofread round 1: see `proofread-round1.md`. Pass 1 (build 3 cards) found 2 issues (P7 "(第7面)" ×2; P8 subtitle investigated, not a defect); Fix 4 applied and rebuilt. Pass 2 (re-rendered cards, from scratch) found 0 new issues. **Verdict: FINAL — 0 issues.** (This "FINAL" is only the self-proofread round 1; an independent proofreader follows.)
- Independent proofread round 2: see `proofread-round2-independent.md`.
- Self-proofread round 3 (cascade rebuild): see `proofread-round3.md`. All 8 cascade cards read visually from scratch; both cascade fixes verified in the rendered output (P1 caption on the card; P3 photo at 2×); exercises 7–150 spot-checked in order. **Verdict: FINAL — 0 issues.** (This "FINAL" is only the cascade self-proofread; a fresh independent round follows per SOP §8.)
