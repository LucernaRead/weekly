# WEEKLY-KIT — 2026-W50 · Deutsch × Portuguese (português) (2026-w50-de-pt)

- **Status: BUILT (fix1) — all mechanical gates green, ready for independent proofread round 3. NOT finalised:** a fresh independent full proofread round with zero findings is still required before sign-off (SOP §8.4). This KIT is the builder's self-check record, not a finalisation claim.
- **Issue:** 2026-W50, 7–13 December 2026, VOL.7. Target language German, reader language Portuguese (português). Built from core-de (round 3 zero findings) by fan-out B (continuation round 8, 2026-12-01); predecessor de-fanout-B died 2026-11-30 23:59 waiting on the render lock with 0 print PDFs — this round re-ran all gates independently on the shipped SVGs and completed the serial render. Sync-B re-render 2026-12-01 (core-de round7 fix1–fix4 synced into content12/34/56/7, see SYNC-LOG in `hidden_files/w50/scratch-de-sync-B/`): new print/web SHAs in §5, fresh gates in §6, sync fix list in §7. **Fix1 re-render 2026-12-02 10:31 UTC** (proofread-round2 G-1/G-2/G-3 + P4, see FIX1-LOG.md in this directory and logs in `hidden_files/w50/scratch-de-pt-fix1/`): new print/web/text SHAs in §5, fresh gates in §6, fix list in §7. Still NOT finalised — a fresh independent full proofread round (round 3) with zero findings is required before sign-off (SOP §8.4).

## §1 Contents

- 8 pages, 1950×2700, 4 columns. **150 exercises**, continuous numbering 1–150, all in the registry (registry pages {1: 10, 2: 18, 3: 18, 4: 18, 5: 18, 6: 18, 7: 12, 8: 38}).
- Masthead "Die Lucerna" VOL.7; footer furniture in the reader language: "EXPLICAÇÕES EM PORTUGUÊS".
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

- Sources: `production/2026-w50/2026-w50-de-pt/` (`content12/34/56/7/8.py`, `bslib4.py`, `svglib.py`, `run.py`, `render.py`, `render_serial.py`, `assets/`), copied from core-de with the explanation layer translated; German body text untouched.
- Build: `tools/venv/bin/python run.py` (SVG build, zero FLOW OVERFLOW / TOO WIDE, TOTAL 150) → serial render under the shared W50 lock with `hidden_files/w50/scratch-de-fanout-B/render8_de.sh` (noclobber atomic take, read-back verify, content-checked release; render_serial.py one page per process + pdf merge) → `tools/venv/bin/python tools/webpdf.py svg/ Die-Lucerna-VOL7-de-pt-web.pdf`.
- Text export: `tools/venv/bin/python scratch-de-fanout-B/export_de.py` (writes `2026-w50-de-pt.text.md` from the build source in reading order, 591 recorded strings; includes the Answers appendix with notes 1–150 and image captions/credits; never extracted from PDF).

## §4 Images (all public domain / CC0; full verification in `assets/CREDITS.md`)

- `christmarkt.jpg` — P1 front photo, NEW for W50, PD (Wikimedia Commons, unknown artist, 19th c. lithograph). Printed credit: "Lithografie: unbekannter Künstler, 19. Jahrhundert — public domain".
- `chanukkia.jpg` — P3, CC0 (Metropolitan Museum of Art object photo, Pietro Borrani, Turin, c. 1830).
- `kopfball.jpg` — P4, PD (DVIDS, Armed Forces Soccer Championship, Destin, Florida, 2010).
- `christkind.jpg` — P5, reuse (W47/W48).
- `lesesaal.jpg` — P7, reuse (W47/W48).
- `fussball1905.jpg` — P8, reuse (W47/W48).
- Not used this week (in assets, not printed): `fussball.jpg`, `nikolaus.jpg`, `weihnachtsmarkt1930.jpg`.

## §5 Deliverables (final for this round)

- Print PDF: `Die-Lucerna-VOL7-de-pt.pdf` — 14,194,551 bytes, SHA-256 `30fefda0ea6169eb646825573a371b547448d3bb117fa8acdb5eaa86c70bb6a6`, 8 pages, 1462.5 × 2025 pts. (Pre-fix1: 14,194,207 bytes, `185a0489723d890593d3da259f6cf919e19f395d1233f25480156ae325ca2184`.)
- Web PDF: `Die-Lucerna-VOL7-de-pt-web.pdf` — 1,680,376 bytes (< 7 MB), SHA-256 `47637c982e8cc31b665c6b02326f2c927cfe4e8372e802b6cdd803ac3fd5f1af`, 8 pages, 46,807 text bytes (pdftotext, byte-identical to print). (Pre-fix1: 1,680,024 bytes, `9eff7ca106dbcda705d96942a8285b993aadf5c48b4015927a7d5843ea57f50b`.)
- Cards: `cards/p1-front.png` … `cards/p8-uebungen.png` (1950 px wide), 8,572,610 bytes total.
- Text export: `2026-w50-de-pt.text.md` — 45,801 bytes, 1185 lines, SHA-256 `ae5f36906bf5d6fc157febef13bc1e1d4e13fc343909f8f294145332a8f8e7c2`, 591 entries, 150 exercises, Answers appendix 1–150. (Pre-fix1: 45,772 bytes, `9fc2e1d6b2d007b7e7f03de674d0622b83c453f7e2fa871a3d77039938fd0859`.)
- `ABSTRACT.txt` (one line, reader language, no ASCII double quotes), SHA-256 `81b2d7acde0d163b36947de392e053401b86da4d3a41f48c45026b3cf77d1092`: "Die Lucerna, semanário alemão VOL.7: terceiro domingo do Advento, Chanukka e festa de Santa Luzia na mesma semana, orçamento federal de 2027 de 555,94 mil milhões de euros e imposto sobre a eletricidade, bilhete mensal alemão a 66,80 euros, Europeu feminino de andebol, Spotify Wrapped e rumores do campo de selva; texto em alemão, explicações em português, níveis A2–B2, 150 exercícios com os temas desta semana."
- SVG hashes (sha256, 16-char prefix):
  - p1-front: `db147252a45f08bb…`
  - p2-leben: `d13ce094cd997698…`
  - p3-kultur: `8006b4f3de3cb6a9…`
  - p4-sport: `7d9c6712f43ed52d…` (pre-fix1: `c11ae98f81ad267e…`)
  - p5-jugend: `1aae488436ec196a…`
  - p6-vertiefung: `3b4ab6ff96826cc8…`
  - p7-sprache: `1aa9e4ff86e3a2c9…` (pre-fix1: `e9b2c8c85b2ec844…`)
  - p8-uebungen: `7a00014163b5c46b…`

## §6 Gates (round 8, 2026-12-01; logs in `hidden_files/w50/scratch-de-fanout-B/`)

### fix1 re-render (2026-12-02 10:30–10:32 UTC; logs in `hidden_files/w50/scratch-de-pt-fix1/`, full record in FIX1-LOG.md)

- `run.py` (`fix1-render.log`): **zero FLOW OVERFLOW / TOO WIDE**, TOTAL 150; serial render p1–p8 rc=0 each, pdf merge rc=0, `webpdf.py` rc=0 (8 pages, 46,807 text bytes).
- `tools/freeze.py baseline` (`svg-gates-pt-fix1.log` / `freeze-baseline-pt-fix1/`): **8/8 SVGs byte-identical** to a fresh rebuild from the fixed source.
- `tools/freeze.py diff` (`freeze-diff-pt-fix1.json`, core-de SVG vs edition SVG): rc=0. Added CJK characters: 4 (all U+3000, same as pre-fix1); added Latin strings: 306 (pre-fix1: 288 — the +18 is the fix1 PT rewording) — explanation-layer translation, as ruled in §6a.
- `tools/p8.py extract` (`p8-extract-pt-fix1.json`): 150/150. `tools/p8.py compare` (`p8-compare-pt-fix1.json`): **CLEAN**, missing=[] extra_count=0 uncertain=[] keydiff=[].
- `tools/occlusion_audit.py` (`occlusion-pt-fix1.json`): selftest OK (all 6 planted classes fired, clean controls silent); **0 flags**.
- `tools/boxtitle_check.py` (`svg-gates-pt-fix1.log`): 26 titles, 238 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**.
- `tools/spill_sweep.py` (`svg-gates-pt-fix1.log`): 32 boxes, 80 candidates, **0 SPILL, 80 OBSERVE** (same observe-level count as pre-fix1).
- `sweep_text_overflow_de.py` (`svg-gates-pt-fix1.log`): **0 flags**.
- `pdf_gates_fix1.py` (`gates-pt-fix1.json`): print/web text layers identical (PyMuPDF per-page + pdftotext 46,807 bytes each, equal=True); P8 min font **9.75pt** (keys zone and page min — exactly at the §1.1 floor); fix1 residual scan **remaining=0** (all 14 old strings absent from the exported text); new PT strings **missing=0** (all 14 present). New strings also confirmed present in the rendered print PDF text layer; old strings absent there too.
- Text export re-run (`export_de.py pt`): 45,801 bytes, 1185 lines, 591 entries, 150 exercises; new PT 14/14 present, old strings 0.

### sync-B render round (2026-12-01; logs in `hidden_files/w50/scratch-de-sync-B/`)

- `run.py` (`pt-run-render.log`, full re-run on the synced sources): **zero FLOW OVERFLOW / TOO WIDE**, TOTAL 150; re-run SVGs byte-identical to the sync agent's post-sync build (`svg-sha-before-render-pt.txt` vs `svg-sha-after-run-pt.txt`, diff empty).
- `tools/freeze.py baseline` (`freeze-baseline-pt-rerender.log`, fresh re-run): **8/8 SVGs byte-identical**.
- `tools/freeze.py diff` (`gates-pt.json` / `freeze-diff-pt.json`, core-de SVG vs edition SVG): rc=0. Added CJK characters: 4 (all U+3000); added Latin strings: 288 — explanation-layer translation, as ruled in §6a.
- `tools/p8.py extract` (`p8-extract-pt.json`): 150/150. `tools/p8.py compare` (`p8-compare-pt.json`): **CLEAN**, missing=[] extra=[] keydiff=[].
- `tools/occlusion_audit.py` (`gates-pt.json` / `occlusion-pt.json`): selftest OK (all 6 planted classes fired, clean controls silent); **0 flags**.
- `tools/boxtitle_check.py` (`boxtitle-pt-rerender.log` / `boxtitle-pt/`): 26 titles, 238 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**.
- `tools/spill_sweep.py` (`spill-pt-rerender.log` / `spill-pt/`): 32 boxes, 80 candidates, **0 SPILL, 80 OBSERVE**.
- `sweep_text_overflow_de.py` (`gates-pt.json`): **0 flags**.
- P8 minimum font: keys-zone min **9.75pt**, page min 9.75pt — exactly at the §1.1 floor (≥9.75pt).
- Print/web text layers: pdftotext byte-identical (46,777 bytes each); 8 pages, 1462.5 × 2025 pts on both PDFs.
- Independent re-verification (de-sync-B接续员, 2026-12-02 01:10–01:15 UTC; logs `verify-pt.log`, `gates-pt.json`, `freeze-baseline-pt-verify2.log`, `boxtitle-pt-verify.log`, `spill-pt-verify.log` in `hidden_files/w50/scratch-de-sync-B/`): freeze baseline 8/8, freeze diff rc=0, p8 extract 150/150, compare CLEAN, occlusion 0 flags, boxtitle 0 DEFECT, spill 0 SPILL / 80 OBSERVE, sweep 0 flags, print/web text identical (46,777 B), P8 min 9.75pt — every value identical to the sync-B round above; §5 SHAs re-confirmed on disk.
- Independent re-verification (de-sync-B 收尾员, 2026-12-02 04:10–04:30 UTC; logs `svg-gates-pt-verify3.log`, `gates-B-verify3.log`, `gates-pt-verify3.json` in `hidden_files/w50/scratch-de-sync-B/`): freeze baseline 8/8, freeze diff rc=0, p8 extract 150/150, compare CLEAN, occlusion 0 flags, boxtitle 0 DEFECT, spill 0 SPILL / 80 OBSERVE, sweep 0 flags, print/web pdftotext identical (46,777 B), P8 min 9.75pt; `.text.md` re-export byte-identical — every value identical to the sync-B round above; §5 SHAs re-confirmed on disk.
- `run.py` (`run6-pt.log`, predecessor's last full build; shipped SVGs verified identical to that build's output (sorted SHA-256 set match vs svg-sha-before-pt.txt)): **zero FLOW OVERFLOW / TOO WIDE**, TOTAL 150.
- `tools/freeze.py diff` (`freeze8-pt.log/json`, core-de SVG vs edition SVG): rc=0. Added CJK characters: 4; added Latin strings: 288 — see §6a freeze ruling.
- `tools/p8.py compare` (`p8-compare8-pt.log/json`): **CLEAN**, core 150 noted / edition 150 noted, missing=[] extra_count=0 uncertain=[] keydiff=[].
- `tools/occlusion_audit.py` (`occlusion8-pt.log/json`): selftest OK (all 6 planted classes fired, clean controls silent); **0 flags**.
- Right-edge / footer sweep (`sweep_de.py`, `sweep8.log`): **0 flags** on all 4 B-group editions (right>1890 or y>2690 or left<0).
- Adjudication (`adjudicate_de.py`, `adjudicate8-pt.log`, two-layer source-literal + rendered-string check): **PASS** — unexplained removed/added literals 0, unexplained removed/added rendered strings 0.
- P8 minimum font: 13.0 SVG units → **9.75pt** on the P8 SVG and on both PDFs (PyMuPDF), exactly at the §1.1 floor (≥9.75pt).
- Print/web text layers: pdftotext byte-identical (46,648 bytes each); 8 pages, 1462.5 × 2025 pts on both PDFs.
- P8 answer notes: all 150 notes present in the P8 SVG (compare CLEAN) and in the text.md Answers appendix (numbers 1–150, none missing); notes translated into the reader language, keys frozen German — no untranslated note left (adjudication layer B: 0 unexplained rendered strings).
- Q75 check: stem "Bei Darts wirft man einen ___." frozen German, key "Pfeil" identical in core and all 4 B editions; neighbouring "sollen + Infinitiv" notes (Q77/78) match stem/key infinitive use in the reader language.
- Recap numbers box (P6): frozen German verbatim in all 4 editions — "555,94 Milliarden Euro", "2,05 … 0,1 Cent", "66,80", "49 € / 58 €" all byte-identical to core; never translated.

### §6a Freeze ruling

- The added Latin strings are the translated explanation layer (glosses, instructions, answer notes, furniture) — expected for a fan-out; the tool's `--strict-latin` gate is a same-slug before/after gate and does not apply to a core-vs-edition diff.
- Added CJK: 4 characters. For pt/nl/ru these are only U+3000 ideographic spaces in the P1/P8 page separators — no CJK word was added.
- No German body string was removed or altered without an explained translation counterpart (adjudication PASS, 0 unexplained on both layers).

## §7 Defects fixed

- **Fix1 (proofread-round2 G-1/G-2/G-3 + P4, 2026-12-02; see FIX1-LOG.md)**: G-1 — 8 gloss 2nd elements in `content7.py` DE → PT; G-2 — 4 P7 clinic notes DE → PT; G-3 — `content7.py:73` "die Kerze = uma vela (de cera)" (was "uma luz de cera"); P4 — `content34.py:150` handball sentence "die Ergebnisse stehen noch aus." → "die Ergebnisse erscheinen in VOL.8." (now byte-identical to core-de, closing the known pre-existing divergence below). All 13 old strings count 0 in source and in the exported text; all 14 new strings present in source, `.text.md`, and the rendered print PDF. Full re-render + all gates green (see §6 fix1 subsection). **Not finalised — round 3 proofread still required.**
- **Render-lock record (fix1)**: attempts #1 (07:22–07:52 UTC) and #2 (10:02–10:22 UTC) both BLOCKED on the 20-min cap (holders in turn, see BLOCKED.md in `hidden_files/w50/scratch-de-pt-fix1/`); attempt #3 with the 45-min cap: waited 10:24:35–10:30:16 (holders core-ko-fix4, fr-nl-sync-q117), lock taken 10:30:16 (token `de-pt-fix1-render-2026-12-02T1023Z`), mem 1063 MB available, render + webpdf done, released 10:31:43 after owner-content verification. No foreign lock deleted or overwritten; no stale removal needed.
- **Sync-B (core-de round7 fix1–fix4, 2026-12-01; see SYNC-LOG in `hidden_files/w50/scratch-de-sync-B/`)**: 14 places in `content12/34/56/7.py` — fix1 Mittwoch → Donnerstag ×3; fix2 E1 560,92 rewording + P7 quote/gloss; E2 Achtelfinale "wurde" → "wird"; E3 Bundesrat sentence + Q91 key B → A ("a data está marcada"); E4 Pfeil gloss "Darts-Wurf" → "der Wurfpfeil" / pt "o dardo"; fix3 handball "spielte" → "spielt"; fix4 P5 boxtitle 24 → 23pt; P1 bridge added "Kerze anmachen = " headword. All verified by `freeze.py diff` (old German strings 0 remaining) and `p8.py compare` CLEAN.
- **Render-lock record (sync-B)**: round 3 (this agent) waited 22:14:42–22:34:45 UTC and timed out at the 20-min cap (holders in turn: fr-ja-sync, fr-ko-sync, de-sync-C zh-cn, ru-fanout-B, fr-nl-sync); round 4 waited 22:35:45–22:47:33, taken 22:47:33, mem 947 MB available, render.py rc=0 + webpdf.py rc=0, released 22:48:52 after owner-content verification. No foreign lock was deleted or overwritten at any point; no stale removal was needed (all holders under 30 min with live render processes, or the lock was free).
- **Known pre-existing divergence (not sync-B, not fix1–fix4; found by the接续员's freeze-diff re-check, 2026-12-02) — CLOSED by fix1 P4 (2026-12-02)**: P4 handball sentence read "die Ergebnisse stehen noch aus" in all four B editions (and in de-en/es/fr), vs core "die Ergebnisse erscheinen in VOL.8" — already present in the pre-sync `.text.md` copies, i.e. fan-out-wide since round 8. Fix1 rewrote `content34.py:150` to the core sentence (byte-identical, verified by diff); new print/web/text SHAs in §5.
- **No other defects** found in this round: the shipped SVGs are the predecessor's round-6 build (re-verified round 8), and all gates above pass on the shipped files. No source changes since the round-6 build.
- **Render-lock record:** waited 02:10:04–02:22:54 UTC (holders in turn: es-sync-C, fr-fanout-B2, de-fanout-C ko, de-fanout-C zh-cn, de-fanout-A fr, de-fanout-C zh-tw); taken 02:22:54, mem 1082 MB, released 02:23:43. No foreign lock was deleted or overwritten at any point; no stale removal was needed (all holders under 30 min with live render processes, or the lock was free).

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
