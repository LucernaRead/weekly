# WEEKLY-KIT — 2026-W50 · Deutsch × Dutch (Nederlands) (2026-w50-de-nl)

- **Status: BUILT — all mechanical gates green, ready for independent proofread. NOT finalised:** a fresh independent full proofread round with zero findings is still required before sign-off (SOP §8.4). This KIT is the builder's self-check record, not a finalisation claim.
- **Issue:** 2026-W50, 7–13 December 2026, VOL.7. Target language German, reader language Dutch (Nederlands). Built from core-de (round 3 zero findings) by fan-out B (continuation round 8, 2026-12-01); predecessor de-fanout-B died 2026-11-30 23:59 waiting on the render lock with 0 print PDFs — this round re-ran all gates independently on the shipped SVGs and completed the serial render. Sync-B re-render 2026-12-02 (core-de round7 fix1–fix4 synced into content12/34/56/7, see SYNC-LOG in `hidden_files/w50/scratch-de-sync-B/`): new print/web SHAs in §5, fresh gates in §6, sync fix list in §7. Still NOT finalised — a fresh independent full proofread round with zero findings is required before sign-off (SOP §8.4). fix1 (D-1, 2026-12-02 10:02–10:06 UTC): 20 strings translated to Dutch, full re-render, all gates green, §5 SHAs updated; round3 proofread still pending.

## §1 Contents

- 8 pages, 1950×2700, 4 columns. **150 exercises**, continuous numbering 1–150, all in the registry (registry pages {1: 10, 2: 18, 3: 18, 4: 18, 5: 18, 6: 18, 7: 12, 8: 38}).
- Masthead "Die Lucerna" VOL.7; footer furniture in the reader language: "UITLEG IN HET NEDERLANDS".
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

- Sources: `production/2026-w50/2026-w50-de-nl/` (`content12/34/56/7/8.py`, `bslib4.py`, `svglib.py`, `run.py`, `render.py`, `render_serial.py`, `assets/`), copied from core-de with the explanation layer translated; German body text untouched.
- Build: `tools/venv/bin/python run.py` (SVG build, zero FLOW OVERFLOW / TOO WIDE, TOTAL 150) → serial render under the shared W50 lock with `hidden_files/w50/scratch-de-fanout-B/render8_de.sh` (noclobber atomic take, read-back verify, content-checked release; render_serial.py one page per process + pdf merge) → `tools/venv/bin/python tools/webpdf.py svg/ Die-Lucerna-VOL7-de-nl-web.pdf`.
- Text export: `tools/venv/bin/python scratch-de-fanout-B/export_de.py` (writes `2026-w50-de-nl.text.md` from the build source in reading order, 591 recorded strings; includes the Answers appendix with notes 1–150 and image captions/credits; never extracted from PDF).

## §4 Images (all public domain / CC0; full verification in `assets/CREDITS.md`)

- `christmarkt.jpg` — P1 front photo, NEW for W50, PD (Wikimedia Commons, unknown artist, 19th c. lithograph). Printed credit: "Lithografie: unbekannter Künstler, 19. Jahrhundert — public domain".
- `chanukkia.jpg` — P3, CC0 (Metropolitan Museum of Art object photo, Pietro Borrani, Turin, c. 1830).
- `kopfball.jpg` — P4, PD (DVIDS, Armed Forces Soccer Championship, Destin, Florida, 2010).
- `christkind.jpg` — P5, reuse (W47/W48).
- `lesesaal.jpg` — P7, reuse (W47/W48).
- `fussball1905.jpg` — P8, reuse (W47/W48).
- Not used this week (in assets, not printed): `fussball.jpg`, `nikolaus.jpg`, `weihnachtsmarkt1930.jpg`.

## §5 Deliverables (final for this round)

- Print PDF: `Die-Lucerna-VOL7-de-nl.pdf` — 14,187,670 bytes, SHA-256 `5b176c4c5fa5eacc555a3ca6958e98db7216f19b82f924609ab496737a5604d1`, 8 pages, 1462.5 × 2025 pts.
- Web PDF: `Die-Lucerna-VOL7-de-nl-web.pdf` — 1,673,518 bytes (< 7 MB), SHA-256 `b12234d1d89825ff456ed648be718e2fecc15a6ed9cbe55319179aabbb6baef4`, 8 pages, 46,857 text bytes (pdftotext, byte-identical to print).
- Cards: `cards/p1-front.png` … `cards/p8-uebungen.png` (1950 px wide), 8,554,870 bytes total.
- Text export: `2026-w50-de-nl.text.md` — 45,870 bytes, 1185 lines, SHA-256 `9ed62c35e32ef0ee436fa8aa29816c781702c1740ade0139577ff534de6ffcb4`, 591 entries, 150 exercises, Answers appendix 1–150.
- `ABSTRACT.txt` (one line, reader language, no ASCII double quotes), SHA-256 `16410f66eed7b30fe93720ea95aa4d66f4c577a0883837b546d059b635f15215`: "Die Lucerna, Duits weekblad VOL.7: derde zondag van de Advent, Chanoeka en het Luciafeest in één week, de federale begroting 2027 van 555,94 miljard euro en de stroomtaks, het Duitslandticket van 66,80 euro, het EK handbal vrouwen, Spotify Wrapped en geruchten uit het junglekamp; tekst in het Duits, uitleg in het Nederlands, niveaus A2–B2, 150 oefeningen met de thema's van deze week."
- SVG hashes (sha256, 16-char prefix):
  - p1-front: `bba6a40c3ead9732…`
  - p2-leben: `b16332e3d1e824c3…`
  - p3-kultur: `484034c946ee05f2…`
  - p4-sport: `d0685783ba9a4134…`
  - p5-jugend: `cc548c3b48a0655a…`
  - p6-vertiefung: `5d98e228bfb4d58e…`
  - p7-sprache: `965a57d7101dade2…`
  - p8-uebungen: `8b2494c5678336bd…`

## §6 Gates (round 8, 2026-12-01; logs in `hidden_files/w50/scratch-de-fanout-B/`)

### sync-B render round (2026-12-02; logs in `hidden_files/w50/scratch-de-sync-B/`)

- `run.py` (`nl-run2.log`, full re-run on the synced sources): **zero FLOW OVERFLOW / TOO WIDE**, TOTAL 150; re-run SVGs byte-identical to the sync agent's post-sync build (all 8 SHA-256 match `freeze-baseline-nl.log`).
- `tools/freeze.py baseline` (`freeze-baseline-nl-verify2.log`, fresh re-run): **8/8 SVGs byte-identical**.
- `tools/freeze.py diff` (`gates-nl.json` / `freeze-diff-nl-verify2.json`, core-de SVG vs edition SVG): rc=0. Added CJK characters: 4 (all U+3000); added Latin strings: 298 — explanation-layer translation, as ruled in §6a.
- `tools/p8.py extract` (`p8-extract-nl-verify2.json`): 150/150. `tools/p8.py compare` (`p8-compare-nl-verify2.json`): **CLEAN**, missing=[] extra=[] keydiff=[].
- `tools/occlusion_audit.py` (`gates-nl.json` / `occlusion-nl-verify2.json`): selftest OK (all 6 planted classes fired, clean controls silent); **0 flags**.
- `tools/boxtitle_check.py` (`svg-gates-nl-verify2.log`): 26 titles, 239 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**.
- `tools/spill_sweep.py` (`svg-gates-nl-verify2.log`): 32 boxes, 81 candidates, **0 SPILL, 81 OBSERVE**.
- `sweep_text_overflow_de.py` (`gates-nl.json`): **0 flags**.
- P8 minimum font: keys-zone min **9.75pt**, page min 9.75pt — exactly at the §1.1 floor (≥9.75pt).
- Print/web text layers: pdftotext byte-identical (46,884 bytes each); 8 pages, 1462.5 × 2025 pts on both PDFs.
- `.text.md` re-export (`export-nl2.log`, `export_de.py`): 45,900 bytes, 150 exercises, 591 recorded strings; byte-identical to the sync agent's post-sync export.
- Independent re-verification (de-sync-B 收尾员, 2026-12-02 04:10–04:30 UTC; logs `svg-gates-nl-verify3.log`, `gates-B-verify3.log`, `gates-nl-verify3.json` in `hidden_files/w50/scratch-de-sync-B/`): freeze baseline 8/8, freeze diff rc=0, p8 extract 150/150, compare CLEAN, occlusion 0 flags, boxtitle 0 DEFECT, spill 0 SPILL / 81 OBSERVE, sweep 0 flags, print/web pdftotext identical (46,884 B), P8 min 9.75pt; `.text.md` re-export byte-identical — every value identical to the sync-B round above; §5 SHAs re-confirmed on disk.

### fix1 render round (2026-12-02 10:02–10:06 UTC; logs in `hidden_files/w50/scratch-de-nl-fix1/`, FIX1-LOG.md)

- D-1 fix (proofread-round2 §1): 20 explanation-layer strings translated into Dutch (P1 word-of-the-week gloss, P2–P5 UND SIE? prompts, P7 Sätze-der-Woche glosses ×8, P7 header sentence, Fehlerklinik notes ×4, LESERBRIEFE no-letters disclosure, NOCH EIN WORT). Source check `verify20.py`: 20 German originals 0 remaining, 20 Dutch translations exactly 1 each.
- Render (`fix1-render.sh`, lock taken 10:02:22 at first try, mem 700 MB, no wait): `run.py` rc=0 (zero FLOW OVERFLOW / TOO WIDE, TOTAL 150) → `render_serial.py` 8 pages rc=0 → pdf merge rc=0 → `webpdf.py` rc=0; lock released 10:05:52 after owner-content verification. No foreign lock touched; no stale removal.
- `tools/freeze.py baseline` (`svg-gates-nl-fix1.log`): **8/8 SVGs byte-identical**.
- `tools/freeze.py diff` (`freeze-diff-nl-fix1.json`, core-de SVG vs edition SVG): rc=0. Added CJK characters: 4 (all U+3000, same 4 as round 8 — pre-existing, not introduced by fix1); added Latin strings: 340 (was 297 in round 8; +43 from the 20 translated strings re-flowing into more SVG text nodes).
- `tools/p8.py extract` (`p8-extract-nl-fix1.json`): 150/150. `tools/p8.py compare` (`p8-compare-nl-fix1.json`): **CLEAN**, missing=[] extra_count=0 keydiff=[].
- `tools/occlusion_audit.py` (`occlusion-nl-fix1.json`): selftest OK (all 6 planted classes fired, clean controls silent); **0 flags**.
- `tools/boxtitle_check.py` (`svg-gates-nl-fix1.log`): 26 titles, 237 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**.
- `tools/spill_sweep.py` (`svg-gates-nl-fix1.log`): 32 boxes, 80 candidates, **0 SPILL, 80 OBSERVE**.
- `sweep_text_overflow_de.py` (`svg-gates-nl-fix1.log`): **0 flags**.
- P8 minimum font: keys-zone min **9.75pt**, page min 9.75pt — exactly at the §1.1 floor (≥9.75pt).
- Print/web text layers (`gates-nl-fix1.json`): PyMuPDF per-page text identical on all 8 pages; pdftotext byte-identical (46,857 bytes each).
- `.text.md` re-export (`export_de.py nl`): 45,870 bytes, 1185 lines, 150 exercises, 591 recorded strings; 20 Dutch strings ×1 each, 0 German residuals. Print + web PDFs (raw reading order): 20 Dutch strings present, 0 German residuals. (Note: a `sort=True` PyMuPDF pass spuriously "missed" 9 strings — block-ordering artefact; raw-order extraction passes 20/20 on both PDFs.)
- Visual check of the rendered cards: P1 DAS WORT DER WOCHE, P2–P5 UND SIE? boxes, P7 header sentence / Sätze-der-Woche glosses / Fehlerklinik notes / LESERBRIEFE disclosure / NOCH EIN WORT (fixed 150-high box, text fits with room to spare) — all Dutch strings in place, no overflow, no overlap (crops `qc-p2/p3/p4/p5-undsie.png` in `scratch-de-nl-fix1/`).

- `run.py` (`run6-nl.log`, predecessor's last full build; shipped SVGs verified identical to that build's output (sorted SHA-256 set match vs svg-sha-before-nl.txt)): **zero FLOW OVERFLOW / TOO WIDE**, TOTAL 150.
- `tools/freeze.py diff` (`freeze8-nl.log/json`, core-de SVG vs edition SVG): rc=0. Added CJK characters: 4; added Latin strings: 297 — see §6a freeze ruling.
- `tools/p8.py compare` (`p8-compare8-nl.log/json`): **CLEAN**, core 150 noted / edition 150 noted, missing=[] extra_count=0 uncertain=[] keydiff=[].
- `tools/occlusion_audit.py` (`occlusion8-nl.log/json`): selftest OK (all 6 planted classes fired, clean controls silent); **0 flags**.
- Right-edge / footer sweep (`sweep_de.py`, `sweep8.log`): **0 flags** on all 4 B-group editions (right>1890 or y>2690 or left<0).
- Adjudication (`adjudicate_de.py`, `adjudicate8-nl.log`, two-layer source-literal + rendered-string check): **PASS** — unexplained removed/added literals 0, unexplained removed/added rendered strings 0.
- P8 minimum font: 13.0 SVG units → **9.75pt** on the P8 SVG and on both PDFs (PyMuPDF), exactly at the §1.1 floor (≥9.75pt).
- Print/web text layers: pdftotext byte-identical (46,725 bytes each); 8 pages, 1462.5 × 2025 pts on both PDFs.
- P8 answer notes: all 150 notes present in the P8 SVG (compare CLEAN) and in the text.md Answers appendix (numbers 1–150, none missing); notes translated into the reader language, keys frozen German — no untranslated note left (adjudication layer B: 0 unexplained rendered strings).
- Q75 check: stem "Bei Darts wirft man einen ___." frozen German, key "Pfeil" identical in core and all 4 B editions; neighbouring "sollen + Infinitiv" notes (Q77/78) match stem/key infinitive use in the reader language.
- Recap numbers box (P6): frozen German verbatim in all 4 editions — "555,94 Milliarden Euro", "2,05 … 0,1 Cent", "66,80", "49 € / 58 €" all byte-identical to core; never translated.

### §6a Freeze ruling

- The added Latin strings are the translated explanation layer (glosses, instructions, answer notes, furniture) — expected for a fan-out; the tool's `--strict-latin` gate is a same-slug before/after gate and does not apply to a core-vs-edition diff.
- Added CJK: 4 characters. For pt/nl/ru these are only U+3000 ideographic spaces in the P1/P8 page separators — no CJK word was added.
- No German body string was removed or altered without an explained translation counterpart (adjudication PASS, 0 unexplained on both layers).

## §7 Defects fixed

- **fix1 (D-1, proofread-round2 §1, 2026-12-02; see FIX1-LOG in `hidden_files/w50/scratch-de-nl-fix1/`)**: 20 explanation-layer strings translated into Dutch (see §6 fix1 round); full re-render + all gates green; §5 SHAs updated. Still NOT finalised — round3 full proofread required.
- **Sync-B (core-de round7 fix1–fix4, 2026-12-01; see SYNC-LOG in `hidden_files/w50/scratch-de-sync-B/`)**: 15 places in `content12/34/56/7.py` — fix1 Mittwoch → Donnerstag ×3; fix2 E1 560,92 rewording + P7 quote/gloss; E2 Achtelfinale "wurde" → "wird"; E3 Bundesrat sentence + Q91 key B → A ("de datum staat vast"); E4 Pfeil gloss "Darts-Wurf" → "der Wurfpfeil" / nl "de dart"; fix3 handball "spielte" → "spielt"; fix4 P5 boxtitle 24 → 23pt; round1 F-3 toolbox "die Kerze = een licht van was" → "die Kerze = een kaars (van was)"; P1 bridge added "Kerze anmachen = " headword. All verified by `freeze.py diff` (old German strings 0 remaining) and `p8.py compare` CLEAN.
- **Render-lock record (sync-B)**: round 1 waited 01:18:30–01:20:37 UTC (holder fr-de-fix1, whose PDFs were already written 01:10/01:12 — lock cleared without any deletion by this agent); taken 01:20:42, mem 1043 MB available, render.py rc=0 (01:22:25) + webpdf.py rc=0 (01:24:17), released 01:24:17 after owner-content verification. No foreign lock was deleted or overwritten at any point.
- **Known pre-existing divergence (not sync-B, not fix1–fix4)**: P4 handball sentence reads "die Ergebnisse stehen noch aus" in all four B editions (and in de-en/es/fr), vs core "die Ergebnisse erscheinen in VOL.8" — already present in the pre-sync `.text.md` copies, i.e. fan-out-wide since round 8. Left untouched for the coordinator / core editor to rule; not a sync-B defect.
- **No other defects** found in this round: the shipped SVGs are the predecessor's round-6 build (re-verified round 8), and all gates above pass on the shipped files. No source changes since the round-6 build.
- **Render-lock record:** waited 02:24:17–02:27:50 UTC (holders: fr-fanout-C, fr-fanout-B2); taken 02:27:50, mem 811 MB, released 02:28:52. No foreign lock was deleted or overwritten at any point; no stale removal was needed (all holders under 30 min with live render processes, or the lock was free).

## §8 Honest shortfalls

- **TO-FILL slots (results not yet existing at press time Mon 30 Nov; text writes fixtures/previews + a "stehen noch aus — sie erscheinen in VOL.8" disclosure, never invents results):**
  1. Bundesliga MD12 results (played 4–6 Dec) + new table (P4 table is labelled "nach dem 11. Spieltag").
  2. DFB-Pokal R16 results (1–2 Dec).
  3. Handball-EM results (Germany vs Sweden 4 Dec, vs Serbia 6 Dec).
  4. Spotify Wrapped: appeared on 2 Dec or not? Only a confirmed state may be printed (forecast labelled).
  5. Darts-WM draw (30 Nov) + first German fixtures.
  6. Biathlon Hochfilzen results (4–6 Dec).
  7. Bundesrat: date known — 18 December 2026 (scheduled, in print P6 + Q91); result still pending VOL.8.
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
