# WEEKLY-KIT — 2026-W50 · Deutsch × Japanese (日本語) (2026-w50-de-ja)

- **Status: BUILT — all mechanical gates green, ready for independent proofread. NOT finalised:** a fresh independent full proofread round with zero findings is still required before sign-off (SOP §8.4). This KIT is the builder's self-check record, not a finalisation claim.
- **Issue:** 2026-W50, 7–13 December 2026, VOL.7. Target language German, reader language Japanese (日本語). Built from core-de (round 3 zero findings) by fan-out B (continuation round 8, 2026-12-01); predecessor de-fanout-B died 2026-11-30 23:59 waiting on the render lock with 0 print PDFs — this round re-ran all gates independently on the shipped SVGs and completed the serial render. Sync-B re-render 2026-12-02 (core-de round7 fix1–fix4 synced into content12/34/56/7, see SYNC-LOG in `hidden_files/w50/scratch-de-sync-B/`): new print/web SHAs in §5, fresh gates in §6, sync fix list in §7. **Fix1 (proofread round2 R2-1, 2026-12-02; see FIX1-LOG in `hidden_files/w50/scratch-de-ja-fix1/`): 21 explanation-layer German strings translated into Japanese, SVG rebuilt, print/web re-rendered 10:02–10:07 UTC, all gates re-green — new SHAs in §5, gates in §6, fix list in §7.** **Fix2 (proofread round3 R3-1, 2026-12-02; see FIX2-LOG in the edition directory): P3 exercise B word box kept together — B block moved to the top of column 2, SVG rebuilt, print/web re-rendered 13:45–13:52 UTC, all gates re-green — new SHAs in §5, gates in §6, fix list in §7.** Still NOT finalised — a fresh independent full proofread round with zero findings is required before sign-off (SOP §8.4).

## §1 Contents

- 8 pages, 1950×2700, 4 columns. **150 exercises**, continuous numbering 1–150, all in the registry (registry pages {1: 10, 2: 18, 3: 18, 4: 18, 5: 18, 6: 18, 7: 12, 8: 38}).
- Masthead "Die Lucerna" VOL.7; footer furniture in the reader language: "ドイツ語テキスト・日本語解説 / 日本語話者向けエディション".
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

- Sources: `production/2026-w50/2026-w50-de-ja/` (`content12/34/56/7/8.py`, `bslib4.py`, `svglib.py`, `run.py`, `render.py`, `render_serial.py`, `assets/`), copied from core-de with the explanation layer translated; German body text untouched.
- Build: `tools/venv/bin/python run.py` (SVG build, zero FLOW OVERFLOW / TOO WIDE, TOTAL 150) → serial render under the shared W50 lock with `hidden_files/w50/scratch-de-fanout-B/render8_de.sh` (noclobber atomic take, read-back verify, content-checked release; render_serial.py one page per process + pdf merge) → `tools/venv/bin/python tools/webpdf.py svg/ Die-Lucerna-VOL7-de-ja-web.pdf`.
- Text export: `tools/venv/bin/python scratch-de-fanout-B/export_de.py` (writes `2026-w50-de-ja.text.md` from the build source in reading order, 591 recorded strings; includes the Answers appendix with notes 1–150 and image captions/credits; never extracted from PDF).

## §4 Images (all public domain / CC0; full verification in `assets/CREDITS.md`)

- `christmarkt.jpg` — P1 front photo, NEW for W50, PD (Wikimedia Commons, unknown artist, 19th c. lithograph). Printed credit: "Lithografie: unbekannter Künstler, 19. Jahrhundert — public domain".
- `chanukkia.jpg` — P3, CC0 (Metropolitan Museum of Art object photo, Pietro Borrani, Turin, c. 1830).
- `kopfball.jpg` — P4, PD (DVIDS, Armed Forces Soccer Championship, Destin, Florida, 2010).
- `christkind.jpg` — P5, reuse (W47/W48).
- `lesesaal.jpg` — P7, reuse (W47/W48).
- `fussball1905.jpg` — P8, reuse (W47/W48).
- Not used this week (in assets, not printed): `fussball.jpg`, `nikolaus.jpg`, `weihnachtsmarkt1930.jpg`.

## §5 Deliverables (final for this round)

- Print PDF: `Die-Lucerna-VOL7-de-ja.pdf` — 16,933,733 bytes, SHA-256 `97996a5558140a82903b984019449d78441329db5f5ad02ee58ba02d13aeb407`, 8 pages, 1462.5 × 2025 pts.
- Web PDF: `Die-Lucerna-VOL7-de-ja-web.pdf` — 2,007,540 bytes (< 7 MB), SHA-256 `f211b84f347831dff2966daeaccf95f0215540199ffd8e1bd680b758cb193e04`, 8 pages, 47,862 text bytes (pdftotext, byte-identical to print).
- Cards: `cards/p1-front.png` … `cards/p8-uebungen.png` (1950 px wide), 8,910,229 bytes total.
- Text export: `2026-w50-de-ja.text.md` — 46,604 bytes, 1185 lines, SHA-256 `17468b21e284bb851050b3f33f54c7ba0bd096aa365c98fca9312aa940f5d3bb`, 591 entries, 150 exercises, Answers appendix 1–150.
- `ABSTRACT.txt` (one line, reader language, no ASCII double quotes), SHA-256 `d3ae57256a546b78ea94b46eaecb5a4deb1ce1f8c4b298d56991307ee4d99ba1`: "Die Lucerna ドイツ語週刊 VOL.7：待降節第3主日とハヌカ、聖ルシア祭が同じ週に、2027年度連邦予算5559.4億ユーロと電気税、66.80ユーロのドイツチケット、女子ハンドボール欧州選手権、Spotify Wrappedとジャングルキャンプの噂；ドイツ語本文・日本語解説、A2–B2レベル、今週の話題による150問の練習。"
- SVG hashes (sha256, 16-char prefix):
  - p1-front: `c860cbcb0853d68e…`
  - p2-leben: `b77ecd2d50cb45b8…`
  - p3-kultur: `299b8b1e9ffd2bd4…`
  - p4-sport: `68e7ed94ba931b3a…`
  - p5-jugend: `a92790eb81cbaa67…`
  - p6-vertiefung: `79a5553c206465ad…`
  - p7-sprache: `b7e30d0a1c543faf…`
  - p8-uebungen: `c4c2ca6184a959b8…`

## §6 Gates (round 8, 2026-12-01; logs in `hidden_files/w50/scratch-de-fanout-B/`)

### sync-B render round (2026-12-02; logs in `hidden_files/w50/scratch-de-sync-B/`)

- `run.py` (`ja-run2.log`, full re-run on the synced sources): **zero FLOW OVERFLOW / TOO WIDE**, TOTAL 150.
- `tools/freeze.py baseline` (`freeze-baseline-ja-verify3.log`, fresh re-run): **8/8 SVGs byte-identical**.
- `tools/freeze.py diff` (`gates-ja-verify3.json` / `freeze-diff-ja-verify3.json`, core-de SVG vs edition SVG): rc=0. Added CJK characters: 1749; added Latin strings: 185 — explanation-layer translation, as ruled in §6a.
- `tools/p8.py extract` (`p8-extract-ja-verify3.json`): 150/150. `tools/p8.py compare` (`p8-compare-ja-verify3.json`): **CLEAN**, missing=[] extra=[] keydiff=[].
- `tools/occlusion_audit.py` (`gates-ja-verify3.json` / `occlusion-ja-verify3.json`): selftest OK (all 6 planted classes fired, clean controls silent); **0 flags**.
- `tools/boxtitle_check.py` (`svg-gates-ja-verify3.log`): 31 titles, 300 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**.
- `tools/spill_sweep.py` (`svg-gates-ja-verify3.log`): 32 boxes, 83 candidates, **0 SPILL, 83 OBSERVE**.
- `sweep_text_overflow_de.py` (`gates-ja-verify3.json`): **0 flags**.
- P8 minimum font: keys-zone min **9.75pt**, page min 9.75pt — exactly at the §1.1 floor (≥9.75pt).
- Print/web text layers: pdftotext byte-identical (47,367 bytes each); 8 pages, 1462.5 × 2025 pts on both PDFs. Note: the stricter PyMuPDF position-sorted extraction differs by +5 chars on P8 only (web 19,765 vs print 19,760 — a span-boundary whitespace artifact from webpdf.py re-emitting text, same value in the verify2 run); the SOP 附则四 criterion (pdftotext byte-identical) passes.
- `.text.md` re-export (`export-ja2.log`, `export_de.py`): 46,130 bytes, 150 exercises, 591 recorded strings; verify3 re-export byte-identical to the on-disk file.
- Independent re-verification (de-sync-B 收尾员, 2026-12-02 04:10–04:30 UTC; logs `svg-gates-ja-verify3.log`, `gates-B-verify3.log`, `gates-ja-verify3.json` in `hidden_files/w50/scratch-de-sync-B/`): freeze baseline 8/8, freeze diff rc=0, p8 extract 150/150, compare CLEAN, occlusion 0 flags, boxtitle 0 DEFECT, spill 0 SPILL / 83 OBSERVE, sweep 0 flags, print/web pdftotext identical (47,367 B), P8 min 9.75pt — every value identical to the sync-B round above; §5 SHAs re-confirmed on disk.

### fix1 render round (proofread round2 R2-1, 2026-12-02; logs in `hidden_files/w50/scratch-de-ja-fix1/`)

- 21 strings verified in source before render (`verify21_fix1c.py`): each new Japanese string exactly once in its stated file; old German strings 0 remaining (the P1 masthead old line `WÖCHENTLICH AUF DEUTSCH` survives only as the prefix of the new `WÖCHENTLICH AUF DEUTSCH　毎週`).
- `tools/freeze.py baseline` (`svg-gates-ja-fix1c.log`, re-run on the fix1 SVGs): **8/8 SVGs byte-identical**.
- `tools/freeze.py diff` (`gates-ja-fix1c.log` / `gates-ja.json`, core-de SVG vs edition SVG): rc=0. Added CJK characters: 2383 (was 1749, +634 from the 21 translations); added Latin strings: 195 (was 185, +10 — all German headwords/proper names retained inside the Japanese glosses, same class as the existing 185).
- `tools/p8.py extract` (`gates-ja.json`): 150/150. `tools/p8.py compare`: **CLEAN**, missing=[] extra=[] keydiff=[].
- `tools/occlusion_audit.py` (`gates-ja.json`): selftest OK; **0 flags**.
- `tools/boxtitle_check.py` (`svg-gates-ja-fix1c.log`): 31 titles, 322 body lines (was 300 — Japanese re-wrapping), **0 DEFECT, 0 OBSERVE, 0 marginal**.
- `tools/spill_sweep.py` (`svg-gates-ja-fix1c.log`): 32 boxes, 82 candidates, **0 SPILL, 82 OBSERVE**.
- `sweep_text_overflow_de.py` (`gates-ja.json`): **0 flags**.
- Print/web text layers: pdftotext **byte-identical (47,864 bytes each)**; P1–P7 PyMuPDF position-sorted text identical per page; P8 differs by 5 spaces only (web 19,765 vs print 19,760 chars — span-boundary whitespace from webpdf.py re-emitting text, no content word differs; SOP 附则四 criterion is pdftotext, which passes).
- P8 minimum font: keys-zone min **9.75pt**, page min 9.75pt — exactly at the §1.1 floor (≥9.75pt).
- `.text.md` vs both PDF text layers: 21 new strings present in print, web and `.text.md`; 20 old strings absent from both PDFs (whitespace-normalised check, BAD=0).
- Visual check (new print PDF at 100 dpi, P1/P2/P3/P4/P5/P7 viewed): all 21 strings in place, no overflow / overlap / footer intrusion; P3 UND SIE? +1 line as predicted, P7 gloss/clinic spacing normal.

### fix2 render round (proofread round3 R3-1, 2026-12-02; logs in `hidden_files/w50/scratch-de-ja-fix2/`)

- R3-1 fix: `Flow.newcol()` added to the edition-local `bslib4.py`, called in `content34.py` before the B block — B block (head + bridge + word box + Q34–38) moved to the top of column 2; word-box string unchanged, zero text change (freeze diff CJK 2383 / Latin 195, identical to fix1).
- `run.py` (13:47:52 UTC): **zero FLOW OVERFLOW / TOO WIDE**, TOTAL 150; changed SVG exactly p3-kultur (`e8280dcb…` → `299b8b1e…`), other 7 byte-identical.
- `tools/freeze.py baseline` (`gates-ja-fix2.json`): **8/8 SVGs byte-identical**.
- `tools/freeze.py diff` (core-de SVG vs edition SVG): rc=0. Added CJK characters: 2383; added Latin strings: 195 — identical to fix1 (pure layout fix).
- `tools/p8.py extract`: 150/150. `tools/p8.py compare`: **CLEAN**, missing=[] extra=[] keydiff=[].
- `tools/occlusion_audit.py`: selftest OK; **0 flags**.
- `tools/boxtitle_check.py`: 31 titles, 322 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**.
- `tools/spill_sweep.py`: 32 boxes, 82 candidates, **0 SPILL, 82 OBSERVE**.
- `sweep_text_overflow_de.py`: **0 flags**.
- Print/web text layers: pdftotext **byte-identical (47,862 bytes each)**; P1–P7 PyMuPDF position-sorted text identical per page; P8 differs by 5 spaces only (web 19,765 vs print 19,760 chars — span-boundary whitespace from webpdf.py re-emitting text, no content word differs; SOP 附则四 criterion is pdftotext, which passes). Closeout independent re-verification: whitespace-stripped texts identical, non-space character multisets equal.
- P8 minimum font: keys-zone min **9.75pt**, page min 9.75pt — exactly at the §1.1 floor (≥9.75pt).
- R3-1 targeted check (SVG + both PDFs, closeout independently re-verified): B head + bridge + both word-box lines all in column 2 (x=538.5 SVG), ordered top-to-bottom, word-box lines consecutive (27px apart) directly under the bridge and directly above Q34 in the same column; print/web P3 span coordinates identical. Note: the gate script's `same_column=False` is a pattern artifact — it compared the x of the "WÖRTER AUS DEM TEXT" title fragment (584.5, offset by the "B　" prefix) against the other three items (538.5); the "B" letter itself is at x=538.5, so by column membership all four items are in column 2.
- `.text.md` unchanged (46,604 bytes, SHA `17468b21…`, identical to fix1) — no text change in fix2.

- `run.py` (`run6-ja.log`, predecessor's last full build; shipped SVGs verified identical to that build's output except ja P1, see §7): **zero FLOW OVERFLOW / TOO WIDE**, TOTAL 150.
- `tools/freeze.py diff` (`freeze8-ja.log/json`, core-de SVG vs edition SVG): rc=0. Added CJK characters: 1749; added Latin strings: 183 — see §6a freeze ruling.
- `tools/p8.py compare` (`p8-compare8-ja.log/json`): **CLEAN**, core 150 noted / edition 150 noted, missing=[] extra_count=0 uncertain=[] keydiff=[].
- `tools/occlusion_audit.py` (`occlusion8-ja.log/json`): selftest OK (all 6 planted classes fired, clean controls silent); **0 flags**.
- Right-edge / footer sweep (`sweep_de.py`, `sweep8.log`): **0 flags** on all 4 B-group editions (right>1890 or y>2690 or left<0).
- Adjudication (`adjudicate_de.py`, `adjudicate8-ja.log`, two-layer source-literal + rendered-string check): **PASS** — unexplained removed/added literals 0, unexplained removed/added rendered strings 0.
- P8 minimum font: 13.0 SVG units → **9.75pt** on the P8 SVG and on both PDFs (PyMuPDF), exactly at the §1.1 floor (≥9.75pt).
- Print/web text layers: pdftotext byte-identical (47,206 bytes each); 8 pages, 1462.5 × 2025 pts on both PDFs.
- P8 answer notes: all 150 notes present in the P8 SVG (compare CLEAN) and in the text.md Answers appendix (numbers 1–150, none missing); notes translated into the reader language, keys frozen German — no untranslated note left (adjudication layer B: 0 unexplained rendered strings).
- Q75 check: stem "Bei Darts wirft man einen ___." frozen German, key "Pfeil" identical in core and all 4 B editions; neighbouring "sollen + Infinitiv" notes (Q77/78) match stem/key infinitive use in the reader language.
- Recap numbers box (P6): frozen German verbatim in all 4 editions — "555,94 Milliarden Euro", "2,05 … 0,1 Cent", "66,80", "49 € / 58 €" all byte-identical to core; never translated.

### §6a Freeze ruling

- The added Latin strings are the translated explanation layer (glosses, instructions, answer notes, furniture) — expected for a fan-out; the tool's `--strict-latin` gate is a same-slug before/after gate and does not apply to a core-vs-edition diff.
- Added CJK: 1749 characters. Japanese is the reader language: the 1749 added CJK characters are the Japanese explanation layer (glosses, instructions, answer notes). No added CJK appears in frozen German body text — adjudication layer A/B: 0 unexplained literals.
- No German body string was removed or altered without an explained translation counterpart (adjudication PASS, 0 unexplained on both layers).

## §7 Defects fixed

- **Round-6/7 fix (predecessor, 2026-11-30 23:29–23:39): ja P1 LINEX** — occlusion audit flagged 1 LINEX on P1 ("ページ参照。" line struck by a rule). Fix in build source only: `content12.py:111`, `wy+10` → `wy+14`. Re-rendered P1, occlusion re-run 0 flags, freeze/p8 re-run PASS. Only P1 SVG changed vs the pre-fix snapshot (`svg-sha-before-ja.txt` → post-render set: 7/8 identical, P1 hash `ef50deea…` → `e74fccef…`).
- **Sync-B (core-de round7 fix1–fix4, 2026-12-02; see SYNC-LOG in `hidden_files/w50/scratch-de-sync-B/`)**: 17 places in `content12/34/56/7.py` — fix1 Mittwoch → Donnerstag ×3; fix2 E1 560,92 rewording + P7 quote/gloss; E2 Achtelfinale "wurde" → "wird"; E3 Bundesrat sentence + Q91 key B → A ("日程は決まっている"); E4 Pfeil gloss "Darts-Wurf" → "der Wurfpfeil" / ja "ダーツの矢"; fix3 handball "spielte" → "spielt"; fix4 P5 boxtitle 24 → 23pt; round1 V1 FESTWÖRTER "die Lichtträgerin — ろうそくのリースのルチア" → "die Lichtträgerin — 光をもたらす女性"; V3 toolbox "die Kerze = 蝋の光" → "die Kerze = ろうそく"; P1 bridge added "Kerze anmachen = " headword. All verified by `freeze.py diff` (old German strings 0 remaining) and `p8.py compare` CLEAN.
- **Render-lock record (sync-B)**: waited 01:41:09–01:55:11 UTC (holders in turn: de-sync-C zh-tw, it-fanout-A); taken 01:55:11, mem 1102 MB available, render.py rc=0 (01:56:37) + webpdf.py rc=0 (01:57:35), released 01:57:35 after owner-content verification. No foreign lock was deleted or overwritten at any point.
- **Known pre-existing divergence (not sync-B, not fix1–fix4)**: P4 handball sentence reads "die Ergebnisse stehen noch aus" in all four B editions (and in de-en/es/fr), vs core "die Ergebnisse erscheinen in VOL.8" — already present in the pre-sync `.text.md` copies, i.e. fan-out-wide since round 8. Left untouched for the coordinator / core editor to rule; not a sync-B defect.
- **No other defects** found in this round: the shipped SVGs are the sync-B build (run.py re-run on the synced sources, all gates above pass on the shipped files). Apart from the sync-B fixes, the ja P1 fix above is the only source change since the round-6 build.
- **Render-lock record:** lock free on arrival; taken 02:31:14, mem 1283 MB, released 02:32:16. No foreign lock was deleted or overwritten at any point; no stale removal was needed (all holders under 30 min with live render processes, or the lock was free).
- **Fix1 (proofread round2 R2-1, 2026-12-02; see FIX1-LOG in `hidden_files/w50/scratch-de-ja-fix1/`)**: 21 explanation-layer German strings translated into Japanese — P1 masthead gloss + word of the week (#1–2), UND SIE? on P2/P3/P4/P5 (#3–6), P7 intro + 8 glosses + 4 Fehlerklinik notes + NOCH EIN WORT + LESERBRIEFE deferral (#7–21). SVG rebuilt via `run.py` (rc=0, zero FLOW OVERFLOW / TOO WIDE, TOTAL 150; changed SVGs exactly p1/p2/p3/p4/p5/p7, p6/p8 byte-identical); `.text.md` re-exported (46,604 bytes, SHA `17468b21…`, diff exactly 21 lines swapped). M1 (P4 fixture table missing Sweden) and M2 (Q99 Mindestmaß not introduced in body) are core-inherited issues for the core editor to rule — untouched in this round, not fix1 items.
- **Render-lock record (fix1)**: first two attempts 07:31–07:52 UTC timed out at the 20-minute wait cap (holders in turn: zh-cn-render-de, de-ru-fix1, core-fr-q117-fix, en-zh-tw-fix1) with no rendering done and no foreign lock touched; attempt C 10:02:43–10:07:47 UTC waited 3m09s (holder de-nl-fix1, released after ~3 min), took the lock 10:05:52, mem 1347 MB available, render_serial.py p1–p8 + pdf merge rc=0, webpdf.py rc=0, released 10:07:47 after owner-content verification. No foreign lock was deleted or overwritten at any point; no stale removal was used.
- **Fix2 (proofread round3 R3-1, 2026-12-02; see FIX2-LOG in the edition directory)**: P3 exercise B word box kept together — `Flow.newcol()` added to edition-local `bslib4.py` (core-de and sibling editions have no such method; shared `tools/` untouched), called in `content34.py:104` before the B block so the whole B block starts at the top of column 2. SVG rebuilt via `run.py` (rc=0, zero FLOW OVERFLOW / TOO WIDE, TOTAL 150; changed SVG exactly p3-kultur, other 7 byte-identical); `.text.md` unchanged (SHA `17468b21…`). M1 and M2 untouched, still for the core editor to rule.
- **Render-lock record (fix2)**: attempts 1 (10:25:42) and 2 (13:26:11) died waiting on the lock (holders in turn: en-zh-cn-fix1, fr-zh-tw-sync-q117-r2), both cut off mid-wait by environment restarts with no rendering done and no foreign lock touched; successful round 13:30:16–13:52:34 UTC waited 14m48s (holder fr-zh-tw-sync-q117-r2), took the lock 13:45:04, mem 1143 MB available, render_serial.py p1–p8 + pdf merge rc=0, webpdf.py rc=0, released 13:52:34 after owner-content verification. No foreign lock was deleted or overwritten at any point; no stale removal was used.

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
