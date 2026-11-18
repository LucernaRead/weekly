# WEEKLY-KIT — La Lucerna VOL.5 · W48 IT pt (Italiano, explanations in Portuguese)

## 1. Spec
- Issue: week Mon Nov 23 – Sun Nov 29, 2026; issue dated Mon Nov 23, 2026. VOL.5 for Italiano.
- Format: 8 pages, 1950×2700 px, 4 columns. Visual system per SOP §1.1: PAPER `#fbfaf6`, INK `#302c28`, GREY `#6f675d`, LINE `#d8d2c4`, CLOTH `#37402f`, OLIVE `#46581f`, GOOSE `#f6e08e`, ONCLOTH `#f4efe1`, badges A2 `#5c6e30` / B1 `#46581f` / B2 `#37402f` (white text); NO gold / brick / near-black; no double outer frame. Furniture separators are full-width spaces, never `·` (`·` kept only inside exercise option strings and gloss word lists, as in the core).
- Masthead: "La Lucerna" (UnifrakturMaguntia) + `SEMANÁRIO ITALIANO VOL.5`.
- Pairing / explanation layer: **Italian text + explanations in Portuguese (pt)** — fan-out of the W48 IT core (`production/2026-w48/core-it/`, zh-CN reader edition, frozen). Only the explanation layer was rewritten: glosses, bridges, exercise instructions, P7 language boxes, P8 answer notes, masthead pairing line, footer and page line. Italian article text, exercise bodies, answer keys, numbers, facts and dates are byte-identical to the core (verified: `scratch-fanout-it/check_frozen2.py` — no core non-CJK literal lost, every extra literal is a map value).
- Exercises: 150 total, continuously numbered 1–150. By page: P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38. By level: A2 47 / B1 70 / B2 33. P8 writing model text: 92 words (brief 80–100).
- P8: sections A cronaca 8, B generali 8, C leggi e rispondi 4, D frasi 4, E traduci 4, F matching 4, G dialogo 5, H scrittura 1. Answers generated from the exercise registration table in the build code, not hand-typed. P8 answer style is the IT-family dash style: `N. key — note`, writing items `N. ✓ note`.
- P8 answer font size (measured on the print PDF with PyMuPDF): min **9.75 pt** (floor 9.75 pt; core is 9.75 pt).
- P7 col3 ends 1560.0 (FRASI rule at 1686; core ends 1589.0).

## 2. Contents per page
Same Italian contents as the core — see `production/2026-w48/core-it/WEEKLY-KIT.md` §2 (P1 Nations League lead; P2 25 November / red bench / 1522 / Advent; P3 BookCity; P4 Serie A MD12; P5 Torino Film Festival + Black Friday; P6 manovra / DPB / practice chart; P7 lingua; P8 valutazione e risposte). Only the explanation layer differs (this KIT §1).

## 3. Lead topic
«L'Italia cade a Bruxelles: addio ai quarti» — Nations League Group A1 final, framed as a sport + books + cinema week (not as geopolitics, not as a commemoration). The headline is 36 non-space characters, within the cover.mjs LIMITS.headline (other = 56).

## 4. Trend / fact sources
Same as the core — see `production/2026-w48/core-it/WEEKLY-KIT.md` §4 (checked 2026-11-16, web search). No new facts were introduced by the fan-out; no fact was changed. Frozen core facts kept: P6 timeline last step «Le Camere devono votare il testo.»; UN res. 54/134 adopted 17 Dec 1999 (7 Feb 2000 is only the resolution text's publication date); Q22 option «B. a Roma nel 2000» kept verbatim.

## 5. Images (public-domain / CC0 only, per SOP)
Same images as the core — see `production/2026-w48/core-it/WEEKLY-KIT.md` §5 and `assets/CREDITS.md` in the core dir. The fan-out reuses the core `assets/` verbatim (copied with the build dir).

## 6. Verification, corrections, and promises
- F-MAIL: same as the core — no real letters had arrived by press time (only user-sent submissions count; do not check email, do not invent). P7 prints the clearly labelled editor's example (no invented person name) PLUS the on-page disclosure in Italian and Portuguese stating no real letters and no best writing had arrived, promising real letters + best P8 writing in VOL.6. The promise rolls to **VOL.6**.
- Forward promises (same as the core): MD12 results + updated classifica; Euro 2028 qualifying draw (Dec 6, Belfast); BookCity report; real letters + best P8 writing — all in VOL.6.
- Fan-out fixes (source fixes in `content*.py`, never in rendered SVGs/PDFs; full re-build + full re-check after each round; logs in `hidden_files/w48/scratch-fanout-it/`): see §7.

## 7. Build / repro
- Build dir: `production/2026-w48/2026-w48-it-pt/` (copied from `production/2026-w48/core-it/`; core untouched, read-only template). Explanation layer rewritten from `hidden_files/w48/scratch-fanout-it/map-pt.json` (W47 harvest via `harvest47.py` + fresh translations; 241 core literals, 0 uncovered) by `scratch-fanout-it/apply_it.py pt`. Single one-process driver: `cd production/2026-w48/2026-w48-it-pt && ~/workspace/weekly-git/tools/venv/bin/python run.py` then `render.py` (repo tools venv; never /tmp). Render produces cards + print PDF only; the web PDF is built separately with `tools/webpdf.py` (never PIL whole-page JPEG).
- `svglib.py` `_D5_READER`: "latin" (Latin → Newsreader; CJK symbols → Noto Serif/Sans CJK SC fallback) — see `apply_it.py`.
- Render lock: `hidden_files/w48/render.lock.d` (mkdir race, one render at a time, owner.txt inside) + free ≥ 500 MB before each render, per the coordinator's render rule (lowered 2026-11-16 from 1.2 GB on measured evidence: render.py peak ~281 MB, webpdf.py ~141 MB). Pre-render available memory measured for this edition: **1325MB**.
- Fix record for this edition: see `hidden_files/w48/scratch-fanout-it/notes-en.txt` (masthead spacing patches) and the per-language run logs (`pt-run*.log`).

## 8. Gates (pt)
- Build: `run.py` exit 0; TOTAL 150; 0 FLOW OVERFLOW / 0 HEAD TOO WIDE / 0 NOSPACE; levels A2 47 / B1 70 / B2 33; pages 10/18/18/18/18/18/12/38; model text 92 words. Final run log: `pt-runfix.log`.
- `tools/occlusion_audit.py` (selftest OK): 0 flags on the 8 shipped SVGs (see `gates-pt.log`).
- `tools/p8.py extract --p8 .../p8-valutazione.svg --total 150`: noted set = 150 of 150. `p8.py compare` vs core: status CLEAN, keydiff = [137, 138, 139, 140] — exactly the 4 P8 translation questions (E区), whose keys are the reader-language translations by design; all other 146 keys identical to the core.
- `tools/freeze.py baseline`: 8/8 SVGs byte-identical repro + direct sha256 8/8 (see `freeze-pt*.log`).
- Print PDF: 10198497 bytes, 8 pages, 1462.5×2025 pt, sha256 `4b3406ab16ee4c901bea54c347804d91385793f95f50902de966d6632e2bcfa6`. Web PDF: `tools/webpdf.py svg/ La-Lucerna-VOL5-PT-web.pdf` — 1050303 bytes (< 7 MB), sha256 `0e939ed2a12341bbf9b9f0ba1b6d02a2bbf1acc3f9d4c24e18a1463323e692d7`; print/web text layer word-multiset diff IDENTICAL (see `pdfgates-pt.log`). P8 min font 9.75 pt (floor 9.75 pt).
- `.text.md` validation (`scratch-fanout-it/validate_edition.py`): forward-miss 0 / reverse-miss 0 (see `validate-pt.log`).
- Frozen-Italian check (`scratch-fanout-it/check_frozen2.py`): OK — no core Italian literal lost.
- Full text self-read: P7 language column spot-checked end-to-end in Portuguese; all 8 rendered cards visually inspected after the final build; 150-question keys verified automatically (p8 compare CLEAN, .text.md forward/reverse 0 miss); no Simplified-Chinese or other-language residue (Latin/Cyrillic editions: 0 CJK chars in `.text.md`).
- Visual: all 8 cards inspected after the final build (footer clearance, P1 boxes, P4 table, P6 chart + timeline, P7 boxes, P8 keys).

## 9. Files shipped (edition dir `production/2026-w48/2026-w48-it-pt/`)
- `svg/` — 8 shipped SVGs (p1-prima … p8-valutazione).
- `cards/` — 8 PNG cards (1950×2700).
- `La-Lucerna-VOL5-PT.pdf` — print PDF (vector, text layer), 10198497 bytes, sha256 `4b3406ab16ee4c901bea54c347804d91385793f95f50902de966d6632e2bcfa6`.
- `La-Lucerna-VOL5-PT-web.pdf` — web PDF (text layer, < 7 MB), 1050303 bytes, sha256 `0e939ed2a12341bbf9b9f0ba1b6d02a2bbf1acc3f9d4c24e18a1463323e692d7`.
- `2026-w48-it-pt.text.md` — manuscript text export (from the build sources via the AST exporter `scratch-fanout-it/export_edition.py`, never from PDF/SVG), 56221 bytes, sha256 `125e6766766d165f89ac9e36b8189b1802270d6ec2fe5b354e5a63e0bbc844fc`, 150 exercises.
- `ABSTRACT.txt` — Portuguese, one line, no ASCII double quotes.
- `WEEKLY-KIT.md` — this file.
- Build code: `bslib4.py`, `svglib.py`, `content12.py`, `content34.py`, `content56.py`, `content7.py`, `content8.py`, `run.py`, `render.py`, `assets/` (copied from the core).
- Build logs + gate outputs: `hidden_files/w48/scratch-fanout-it/` (build_map_pt.py, map-pt.json, pt-run*.log, render-pt.log, webpdf-pt.log, pdfgates-pt.log, gates-pt.log, freeze-pt*, validate-pt.log).
