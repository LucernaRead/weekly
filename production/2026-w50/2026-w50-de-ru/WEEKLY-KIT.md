# WEEKLY-KIT — 2026-W50 · Deutsch × Russian (русский) (2026-w50-de-ru)

- **Status: BUILT — all mechanical gates green, ready for independent proofread. NOT finalised:** a fresh independent full proofread round with zero findings is still required before sign-off (SOP §8.4). This KIT is the builder's self-check record, not a finalisation claim.
- **Issue:** 2026-W50, 7–13 December 2026, VOL.7. Target language German, reader language Russian (русский). Built from core-de (round 3 zero findings) by fan-out B (continuation round 8, 2026-12-01); predecessor de-fanout-B died 2026-11-30 23:59 waiting on the render lock with 0 print PDFs — this round re-ran all gates independently on the shipped SVGs and completed the serial render. Sync-B re-render 2026-12-02 (core-de round7 fix1–fix4 synced into content12/34/56/7, see SYNC-LOG in `hidden_files/w50/scratch-de-sync-B/`): new print/web SHAs in §5, fresh gates in §6, sync fix list in §7. Fix1 re-render 2026-12-02 (round2 R2-1 + R2-2 + 12 residual translations, see FIX1-LOG.md): new print/web SHAs in §5, fresh gates in §6, fix list in §7. Still NOT finalised — a fresh independent full proofread round with zero findings is required before sign-off (SOP §8.4).

## §1 Contents

- 8 pages, 1950×2700, 4 columns. **150 exercises**, continuous numbering 1–150, all in the registry (registry pages {1: 10, 2: 18, 3: 18, 4: 18, 5: 18, 6: 18, 7: 12, 8: 38}).
- Masthead "Die Lucerna" VOL.7; footer furniture in the reader language: "footer furniture in Russian (ПОЯСНЕНИЯ…)".
- German body text frozen from core-de; explanation layer (glosses, box notes, exercise instructions, answer notes) rewritten natively in the reader language. P7 "本周金句" taken from this issue's own articles, as in the core.

| Page | Section | Level | Ex. |
|---|---|---|---|
| P1 | Front: headline + hot list + contents + newsflash | A2 | 10 |
| P2 | Leben | A2 | 18 |
| P3 | Kultur | A2→B1 | 18 |
| P4 | Sport | B1 | 18 |
| P5 | Jugend | B1 | 18 |
| P6 | Vertiefung + chart | B2 | 18 |
| P7 | Sprache: three-level language columns + clinic + golden sentence + readers' corner + next issue | A2/B1/B2 | 12 |
| P8 | Assessment + writing + all answers with notes | mixed | 38 |

## §2 Trend / fact sources

Inherited unchanged from core-de — see `production/2026-w50/core-de/WEEKLY-KIT.md` §2 (trend pool `hidden_files/w50/trends/de.md`, all checked 2026-11-30): three festivals of light in one week (3rd Advent 13 Dec, Chanukka 4–12 Dec, Luciafest 13 Dec); Bundestag budget 2027 €555.94bn (decided 27 Nov); Stromsteuer cut for 2027 (households 2.05 → 0.1 ct/kWh, only until 31.12.2027); Deutschlandticket €66.80 from 1 Jan 2027; Bundesliga table after MD11; Handball-EM women Group F (Germany–Sweden 4 Dec, –Serbia 6 Dec, –Slovakia 8 Dec, all 18:00); DFB-Pokal R16 1–2 Dec; Biathlon Le Grand-Bornand 10–13 Dec; Darts-WM from 11 Dec; Spotify Wrapped (no confirmed date as of 30 Nov — forecast only); Dschungelcamp 2027 rumours (unconfirmed, "soll" only). No new facts were introduced by the fan-out; the explanation layer adds no facts beyond the core.

## §3 Build / reproduce

- Sources: `production/2026-w50/2026-w50-de-ru/` (`content12/34/56/7/8.py`, `bslib4.py`, `svglib.py`, `run.py`, `render.py`, `render_serial.py`, `assets/`), copied from core-de with the explanation layer translated; German body text untouched.
- Build: `tools/venv/bin/python run.py` (SVG build, zero FLOW OVERFLOW / TOO WIDE, TOTAL 150) → serial render under the shared W50 lock with `hidden_files/w50/scratch-de-fanout-B/render8_de.sh` (noclobber atomic take, read-back verify, content-checked release; render_serial.py one page per process + pdf merge) → `tools/venv/bin/python tools/webpdf.py svg/ Die-Lucerna-VOL7-de-ru-web.pdf`.
- Text export: `tools/venv/bin/python scratch-de-fanout-B/export_de.py` (writes `2026-w50-de-ru.text.md` from the build source in reading order, 591 recorded strings; includes the Answers appendix with notes 1–150 and image captions/credits; never extracted from PDF).

## §4 Images (all public domain / CC0; full verification in `assets/CREDITS.md`)

- `christmarkt.jpg` — P1 front photo, NEW for W50, PD (Wikimedia Commons, unknown artist, 19th c. lithograph). Printed credit: "Lithografie: unbekannter Künstler, 19. Jahrhundert — public domain".
- `chanukkia.jpg` — P3, CC0 (Metropolitan Museum of Art object photo, Pietro Borrani, Turin, c. 1830).
- `kopfball.jpg` — P4, PD (DVIDS, Armed Forces Soccer Championship, Destin, Florida, 2010).
- `christkind.jpg` — P5, reuse (W47/W48).
- `lesesaal.jpg` — P7, reuse (W47/W48).
- `fussball1905.jpg` — P8, reuse (W47/W48).
- Not used this week (in assets, not printed): `fussball.jpg`, `nikolaus.jpg`, `weihnachtsmarkt1930.jpg`.

## §5 Deliverables (final for this round)

- Print PDF: `Die-Lucerna-VOL7-de-ru.pdf` — 14,403,856 bytes, SHA-256 `0af62163451a0f9d5285e679bd767cce5bbf8ade94b6c96af6cd2023c43f7f8a`, 8 pages, 1462.5 × 2025 pts.
- Web PDF: `Die-Lucerna-VOL7-de-ru-web.pdf` — 1,786,587 bytes (< 7 MB), SHA-256 `412dc2e503d16a71d1896e2230ce999de1d438aa18b7efda1fb024de60b7482c`, 8 pages, 52,116 text bytes (pdftotext, byte-identical to print).
- Cards: `cards/p1-front.png` … `cards/p8-uebungen.png` (1950 px wide), 8,879,746 bytes total.
- Text export: `2026-w50-de-ru.text.md` — 50,490 bytes, 1185 lines, SHA-256 `8e7f1a254fa1921ebdc3e43633fb292f30338d1e107ef90d76836f8752703a74`, 591 entries, 150 exercises, Answers appendix 1–150.
- `ABSTRACT.txt` (one line, reader language, no ASCII double quotes), SHA-256 `86484075100db4fe2f29af407c0f45a3560d230e168f319e0d5bd0f9dfcab904`: "Die Lucerna, немецкий еженедельник VOL.7: третье воскресенье Адвента, Ханука и праздник святой Люсии на одной неделе, федеральный бюджет 2027 года на 555,94 миллиарда евро и налог на электричество, проездной Deutschlandticket за 66,80 евро, чемпионат Европы по гандболу среди женщин, Spotify Wrapped и слухи о лагере в джунглях; текст на немецком, пояснения на русском, уровни A2–B2, 150 упражнений по темам этой недели."
- SVG hashes (sha256, 16-char prefix):
  - p1-front: `0dd84151d98a86b8…`
  - p2-leben: `eae21665d8063c87…`
  - p3-kultur: `89b804e600e79362…`
  - p4-sport: `90d7a37c82b66c1d…`
  - p5-jugend: `da5567bcc6bffb70…`
  - p6-vertiefung: `a4762eeea77f19fd…`
  - p7-sprache: `be7b495a807123a0…`
  - p8-uebungen: `72988ca22d0ed1ed…`

## §6 Gates (round 8, 2026-12-01; logs in `hidden_files/w50/scratch-de-fanout-B/`)

### sync-B render round (2026-12-02; logs in `hidden_files/w50/scratch-de-sync-B/`)

- `run.py` (`ru-run2.log`, full re-run on the synced sources): **zero FLOW OVERFLOW / TOO WIDE**, TOTAL 150; re-run SVGs byte-identical to the sync agent's post-sync build (all 8 SHA-256 match `freeze-baseline-ru.log`).
- `tools/freeze.py baseline` (`freeze-baseline-ru-verify2.log`, fresh re-run): **8/8 SVGs byte-identical**.
- `tools/freeze.py diff` (`gates-ru.json` / `freeze-diff-ru-verify2.json`, core-de SVG vs edition SVG): rc=0. Added CJK characters: 3 (all U+3000); added Latin strings: 189 — explanation-layer translation, as ruled in §6a.
- `tools/p8.py extract` (`p8-extract-ru-verify2.json`): 150/150. `tools/p8.py compare` (`p8-compare-ru-verify2.json`): **CLEAN**, missing=[] extra=[] keydiff=[].
- `tools/occlusion_audit.py` (`gates-ru.json` / `occlusion-ru-verify2.json`): selftest OK (all 6 planted classes fired, clean controls silent); **0 flags**.
- `tools/boxtitle_check.py` (`svg-gates-ru-verify2.log`): 26 titles, 382 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**.
- `tools/spill_sweep.py` (`svg-gates-ru-verify2.log`): 32 boxes, 95 candidates, **0 SPILL, 95 OBSERVE**.
- `sweep_text_overflow_de.py` (`gates-ru.json`): **0 flags**.
- P8 minimum font: keys-zone min **9.75pt**, page min 9.75pt — exactly at the §1.1 floor (≥9.75pt).
- Print/web text layers: pdftotext byte-identical (51,063 bytes each); 8 pages, 1462.5 × 2025 pts on both PDFs.
- `.text.md` re-export (`export-ru2.log`, `export_de.py`): 49,450 bytes, 150 exercises, 591 recorded strings; byte-identical to the sync agent's post-sync export.
- Independent re-verification (de-sync-B 收尾员, 2026-12-02 04:10–04:30 UTC; logs `svg-gates-ru-verify3.log`, `gates-B-verify3.log`, `gates-ru-verify3.json` in `hidden_files/w50/scratch-de-sync-B/`): freeze baseline 8/8, freeze diff rc=0, p8 extract 150/150, compare CLEAN, occlusion 0 flags, boxtitle 0 DEFECT, spill 0 SPILL / 95 OBSERVE, sweep 0 flags, print/web pdftotext identical (51,063 B), P8 min 9.75pt; `.text.md` re-export byte-identical — every value identical to the sync-B round above; §5 SHAs re-confirmed on disk.

### fix1 render round (2026-12-02; logs in `hidden_files/w50/scratch-de-ru-fix1/`, see FIX1-LOG.md)

- `run.py` (`run-fix1c.log`, full re-run on the fixed sources): **zero FLOW OVERFLOW / TOO WIDE**, TOTAL 150.
- `tools/freeze.py baseline` (`gates-fix1.log`, fresh re-run): **8/8 SVGs byte-identical**; core SVGs unchanged by the run.
- `tools/freeze.py diff` (`freeze-diff-ru-fix1.json`, core-de SVG vs edition SVG): rc=0. Added CJK characters: 3 (all U+3000); added Latin strings: 201 — explanation-layer translation (see §6a).
- `tools/p8.py extract` (`p8-extract-ru-fix1.json`): 150/150. `tools/p8.py compare` (`p8-compare-ru-fix1.json`): **CLEAN**, missing=[] extra_count=0 uncertain=[] keydiff=[].
- `tools/occlusion_audit.py` (`occlusion-ru-fix1.json`): selftest OK (all 6 planted classes fired, clean controls silent); **0 flags**.
- `tools/boxtitle_check.py` (`gates-fix1.log`): 26 titles, 482 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**.
- `tools/spill_sweep.py` (`gates-fix1.log`): 32 boxes, 99 candidates, **0 SPILL, 99 OBSERVE** (first fix1 render had 1 SPILL — P7 NOCH EIN WORT Russian gloss 4 lines; shortened to 3 lines, re-rendered, re-verified 0 SPILL).
- `sweep_text_overflow_de.py` (`gates-fix1.log`): **0 flags**.
- P8 minimum font: keys-zone min **9.75pt**, page min 9.75pt — exactly at the §1.1 floor (≥9.75pt).
- Print/web text layers: pdftotext byte-identical (52,116 bytes each); 8 pages, 1462.5 × 2025 pts on both PDFs.
- `.text.md` re-export (`export_de.py`): 50,490 bytes, 150 exercises, 591 recorded strings.

- `run.py` (`run6-ru.log`, predecessor's last full build; shipped SVGs verified identical to that build's output (sorted SHA-256 set match vs svg-sha-before-ru.txt)): **zero FLOW OVERFLOW / TOO WIDE**, TOTAL 150.
- `tools/freeze.py diff` (`freeze8-ru.log/json`, core-de SVG vs edition SVG): rc=0. Added CJK characters: 3; added Latin strings: 188 — see §6a freeze ruling.
- `tools/p8.py compare` (`p8-compare8-ru.log/json`): **CLEAN**, core 150 noted / edition 150 noted, missing=[] extra_count=0 uncertain=[] keydiff=[].
- `tools/occlusion_audit.py` (`occlusion8-ru.log/json`): selftest OK (all 6 planted classes fired, clean controls silent); **0 flags**.
- Right-edge / footer sweep (`sweep_de.py`, `sweep8.log`): **0 flags** on all 4 B-group editions (right>1890 or y>2690 or left<0).
- Adjudication (`adjudicate_de.py`, `adjudicate8-ru.log`, two-layer source-literal + rendered-string check): **PASS** — unexplained removed/added literals 0, unexplained removed/added rendered strings 0.
- P8 minimum font: 13.0 SVG units → **9.75pt** on the P8 SVG and on both PDFs (PyMuPDF), exactly at the §1.1 floor (≥9.75pt).
- Print/web text layers: pdftotext byte-identical (50,942 bytes each); 8 pages, 1462.5 × 2025 pts on both PDFs.
- P8 answer notes: all 150 notes present in the P8 SVG (compare CLEAN) and in the text.md Answers appendix (numbers 1–150, none missing); notes translated into the reader language, keys frozen German — no untranslated note left (adjudication layer B: 0 unexplained rendered strings).
- Q75 check: stem "Bei Darts wirft man einen ___." frozen German, key "Pfeil" identical in core and all 4 B editions; neighbouring "sollen + Infinitiv" notes (Q77/78) match stem/key infinitive use in the reader language.
- Recap numbers box (P6): frozen German verbatim in all 4 editions — "555,94 Milliarden Euro", "2,05 … 0,1 Cent", "66,80", "49 € / 58 €" all byte-identical to core; never translated.

### §6a Freeze ruling

- The added Latin strings are the translated explanation layer (glosses, instructions, answer notes, furniture) — expected for a fan-out; the tool's `--strict-latin` gate is a same-slug before/after gate and does not apply to a core-vs-edition diff.
- Added CJK: 3 characters. For pt/nl/ru these are only U+3000 ideographic spaces in the P1/P8 page separators — no CJK word was added.
- No German body string was removed or altered without an explained translation counterpart (adjudication PASS, 0 unexplained on both layers).

## §7 Defects fixed

- **Sync-B (core-de round7 fix1–fix4, 2026-12-01; see SYNC-LOG in `hidden_files/w50/scratch-de-sync-B/`)**: 14 places in `content12/34/56/7.py` — fix1 Mittwoch → Donnerstag ×3; fix2 E1 560,92 rewording + P7 quote/gloss; E2 Achtelfinale "wurde" → "wird"; E3 Bundesrat sentence + Q91 key B → A ("дата назначена"); E4 Pfeil gloss "Darts-Wurf" → "der Wurfpfeil" / ru "дротик"; fix3 handball "spielte" → "spielt"; fix4 P5 boxtitle 24 → 23pt; P1 bridge added "Kerze anmachen = " headword. All verified by `freeze.py diff` (old German strings 0 remaining) and `p8.py compare` CLEAN.
- **Render-lock record (sync-B)**: round 1 waited 01:31:23–01:36:04 UTC (holder en-de-fix1, live render until ~01:31, then post-render work); taken 01:36:09, mem 907 MB available, render.py rc=0 (01:37:21) + webpdf.py rc=0 (01:38:33), released 01:38:33 after owner-content verification. No foreign lock was deleted or overwritten at any point.
- **Fix1 (round2 R2-1 + R2-2 + 残留扫描，2026-12-02；见 FIX1-LOG.md)**: R2-1 P7 `phrases` 8 条 gloss 译俄（content7.py:114–123）；R2-2 P4 手球句恢复核心原文 `die Ergebnisse erscheinen in VOL.8.`（content34.py:150，协调员裁定：正文冻结硬规则）；残留扫描（freeze diff 对照 fr/en/es/it + `residual_scan.py`）补译 12 串——P1 词释 1、P2–P5「UND SIE?」邀约 4、P7 页首说明句 1、诊所注释 4、无来信说明 1、NOCH EIN WORT 1（初版俄译 4 行致 1 SPILL，缩短为 3 行后复测 0 SPILL）。复扫除 2 个 P4 核心句行切分误报外 0 残留。全部 21 处改动重渲染，全部门禁见 §6 fix1 小节。
- **Known pre-existing divergence — FIXED in fix1 (was sync-B, not fix1–fix4)**: P4 handball sentence read "die Ergebnisse stehen noch aus" in all four B editions (and in de-en/es/fr), vs core "die Ergebnisse erscheinen in VOL.8" — already present in the pre-sync `.text.md` copies, i.e. fan-out-wide since round 8. Restored to the core wording in fix1 (R2-2, coordinator ruling); `.text.md` now has 0 occurrences of "die Ergebnisse stehen noch aus".
- **No other defects** found in this round: the shipped SVGs are the predecessor's round-6 build (re-verified round 8), and all gates above pass on the shipped files. No source changes since the round-6 build.
- **Render-lock record:** waited 02:29:22–02:29:52 UTC (holder: de-fanout-A es); taken 02:29:52, mem 1072 MB, released 02:31:08. No foreign lock was deleted or overwritten at any point; no stale removal was needed (all holders under 30 min with live render processes, or the lock was free).

## §8 Honest shortfalls

- **TO-FILL slots (results not yet existing at press time Mon 30 Nov; text writes fixtures/previews + a "stehen noch aus — sie erscheinen in VOL.8" disclosure, never invents results):**
  1. Bundesliga MD12 results (played 4–6 Dec) + new table (P4 table is labelled "nach dem 11. Spieltag").
  2. DFB-Pokal R16 results (1–2 Dec).
  3. Handball-EM results (Germany vs Sweden 4 Dec, vs Serbia 6 Dec).
  4. Spotify Wrapped: appeared on 2 Dec or not? Only a confirmed state may be printed (forecast labelled).
  5. Darts-WM draw (30 Nov) + first German fixtures.
  6. Biathlon Hochfilzen results (4–6 Dec).
  7. Bundesrat: date/result on the Haushaltsbegleitgesetz 2027 (not found in the checked sources).
  8. Real reader letters, if any arrive (else editor's example + disclosure again).
  9. Bundesliga table after MD12 (not MD11) for the P4 table.
- The 9 TO-FILL sentences above are verbatim German in this edition (line-by-line vs core text.md: lines 423/427/429/431/443/511/933/1041 identical; line 923 differs only in the reader-language gloss of the phrase "Es steht noch aus." itself, which is explanation layer).
- No real reader letters/texts by press time — editor's example + disclosure instead (see §2/core KIT §3).
- P6 Deutschlandticket chart (49/58/63/66.80) is labelled "PREIS-ENTWICKLUNG NACH ANGABEN DES DEUTSCHLANDTICKETS"; the €81/yr saving is labelled an editorial example calculation ("eine Beispielrechnung, keine amtliche Zahl").
- P8 answers at **9.75pt** — exactly at the 9.75pt floor; no page expansion needed.
- P8 exercise stems at 15.375pt (20.5 SVG units) — the SOP §1.1 concession step 3 allows P8 stems to drop to 15.4pt; P1–P7 stems are at the full 16.5pt ladder floor (inherited W47 D1 fix).
- P8 cloze passage and dialogue passage at 14.625pt, option rows at 13.875pt — below the P8 15.4pt concession value; inherited structure (W47 §8 O1, pending coordinator's joint ruling).
- No drop cap on the P1 lead first paragraph (SOP §1.1 asks for one; the 33/33 zero-findings W46-FR edition has none). Flagged for the coordinator rather than unilaterally rebuilding P1's flow.
- All §8 items are inherited from core-de unchanged; the fan-out changed no layout, no font sizes, no page count.

## §9 VOL.8 promises (inherited from core)

- Sun 20 Dec: Der vierte Advent beginnt; Handball-EM final Sun 20 Dec.
- Bundesliga MD12 results + DFB-Pokal R16 results (the §8 TO-FILL items 1 and 2).
