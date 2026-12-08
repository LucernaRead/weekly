# Independent proofread — round 4 — 2026-w51-es-en, build 6 (Stranger Things reframe)

- Edition: `2026-w51-es-en` (Spanish target, English explanations), VOL.8
- Build under review: build 6 (FIX-LOG.md F7, Stranger Things anniversary reframe on top of build 5)
- Proofreader: independent (did not build or fix this edition). Round-3 FINAL verdict does not stand — build 5 carried the Stranger Things dating error; this round re-verifies from scratch.
- Method: all SHAs re-measured; source diff build 5 → build 6 re-derived from the build-5 backup; text.md diff re-derived; registry diff re-derived from a fresh dump; all seven reframe items checked in source, text.md, registry, SVGs and both PDF text layers; every gate re-run from scratch into `hidden_files/w51/scratch-proof-es-en-r4-dec08/` (logs `*-r4.log`); all 150 keys checked against the registry and the printed P8 answers; all weekday/date pairs re-checked with `date -d`; Stranger Things / Oxford-WOTY / "Puedes verlo todo" facts fresh-checked against the web; all 8 rendered cards viewed in full.
- Nothing in the edition was fixed. No commit/push/lint/Discord.

## 1. SHAs and build-5 diffs — all confirmed

Re-measured (identical after my own re-runs of run.py/keycheck/dump_reg, which rewrite SVGs — determinism re-proven, see §4):

| Artifact | Size | SHA-256 |
|---|---|---|
| Print PDF `La-Lucerna-VOL8-es-en.pdf` | 256,225 B | `1f3ed5097d7be81a1c797c0f2ada5304d5130ae04bdb545d7bd78fae92c8f2e9` |
| Web PDF `La-Lucerna-VOL8-es-en-web.pdf` | 275,383 B | `0e6acfdd2d1ce9d5a5f79339f1355173d5ee7ad5a339cf2d50d84f8c4a323c36` |
| `2026-w51-es-en.text.md` | 52,383 B / 1,383 lines | `40bf8deab6bf50fd5610aceb51395c7448624117a1f863c7b0e458fec00f7db2` |
| `ABSTRACT.txt` | 266 B, unchanged | `8a531d2bafbf257869030f124b7bda39f276b176f151139bbef8faa8269730be` |

- SVG hashes: p1–p4, p6, p7 byte-identical to build 5; only p5 (`86705c95…afa34`) and p8 (`9998377c…d98d`) changed — exactly as claimed.
- Source diff build 5 → build 6 (`content56.py.build5.bak` vs current `content56.py`): exactly the seven reframe items, all in `content56.py` — no other file touched.
- text.md diff vs build 5 (`scratch-fix-es-en-stranger-dec08/text-build5.md`): exactly 9 changed lines (text.md:603, 613, 623, 631, 633, 649, 679, 1219, 1221) — the seven items, nothing else.
- Registry diff vs build 5b (fresh dump `scratch-proof-es-en-r4-dec08/registry-r4.json` == builder's `registry-build6.json`, 150 entries): exactly two entries differ — Q68 and Q69 notes; all 150 keys equal. Q78's stem is not in the registry, as stated.

## 2. The seven reframe items — all verified in source + text.md + registry + rendered cards + BOTH PDF text layers

Weekdays re-verified with `date -d`: Thu 2025-12-25, Wed 2025-12-31, Fri 2026-12-25, Thu 2026-12-17. Stranger Things facts fresh-checked on the web (Tom's Guide / Screen Rant / Radio Times): Vol. 1 Wed 26 Nov 2025, 4 episodes; Vol. 2 Thu 25 Dec 2025, 3 episodes — "Shock Jock", "Escape from Camazotz", "The Bridge"; finale (Ch. 8 "The Rightside Up") Wed 31 Dec 2025, also in US cinemas. All match the edition.

1. **Article para** (`content56.py:24`, text.md:603): "Y en casa, en el sofá: hace un año, el jueves 25 de diciembre de 2025, llegó a Netflix el volumen 2… El volumen 1 se había estrenado el 26 de noviembre… El capítulo final, el miércoles 31 de diciembre, también en cines en Estados Unidos. La pregunta de la semana: ¿qué pasó con Once y con Vecna?" — present in text.md and in both PDF text layers (wrapped across lines, verified fragment-by-fragment); renders cleanly on the P5 card, reflow ending "¿qué pasó con Once y con Vecna?".
2. **Fact box** (`content56.py:29`, text.md:613): "25 — de diciembre, jueves: «Stranger Things», volumen 2, hace un año (Thu 25 December 2025: Stranger Things, volume 2, one year ago)" — in text.md and both PDF layers; on the P5 card it wraps to 4 lines inside its box, no spill.
3. **shb** (`content56.py:39`, text.md:623): "el viernes 25 vuelve «Stranger Things», un año después" — Dec 25, 2026 IS a Friday (rewatch framing); in text.md, both PDF layers, and on the P5 card.
4. **etvous** (`content56.py:51,58`, text.md:631,633): "¿Vuelves a ver «Stranger Things» el 25 o esperas al final?" / "Will you watch Stranger Things again on the 25th or wait for the finale?" — Spanish verbatim per the es-pt pattern; English gloss reworded in-edition style, same facts; in text.md, both PDF layers, and on the P5 card.
5. **Q68** (`content56.py:75-76`, text.md:649,1219): stem "El volumen 2 de «Stranger Things» se estrenó el... A. 26 de noviembre · B. 25 de diciembre · C. 31 de diciembre"; key B unchanged; note "Stranger Things vol. 2 premiered 25 Dec 2025" — in registry, text.md, both PDF layers, P5 card (3 lines) and P8 answers ("68. B — Stranger Things vol. 2 premiered 25 Dec 2025").
6. **Q69** (`content56.py:77`, text.md:1221): answer note "Finale Wed 31 Dec 2025, also in US cinemas" — key C unchanged, options unchanged; in registry, text.md, both PDF layers, P8 answers ("69. C — Finale Wed 31 Dec 2025, also in US cinemas"). Whole-edition sweep of Dec 25/31 weekday notes: this was the only wrong one. Other Thursday mentions are Dec 17 (Benidorm songs, Goya/Avengers) — Thu 2026-12-17, correct. The core still carries the error (core registry note 69: "大结局 12 月 31 日周四"); the fix is in-edition only, core untouched (freeze baseline 8/8, §4).
7. **Q78** (`content56.py:101`, text.md:679): "Todos estaban ___ el capítulo final. (esperar)" — key "esperando" unchanged; in text.md, both PDF layers, P5 card (one line).

**Old strings 0× everywhere** (source `content*.py`, all 8 SVGs, text.md, both PDF text layers, raw and `-layout`): "el viernes 25 de diciembre llega", "el jueves 31 de diciembre", "Todos están ___ el capítulo final", "¿qué pasará con Once", "Finale Thu 31 Dec", "Fri 25 December", "vol. 2 on 25 Dec", "llega el... A. 26", "¿Ves «Stranger Things»", "Will you watch Stranger Things on the 25th or wait", "el viernes 25 llega".

**Deliberately unchanged — verified:** Q69 options/key C (`content56.py:77`); Q76 gerund "viendo" (`content56.py:96`, text.md:76-answer "76. [B1] Sentence completion — viendo"); D V/F "El volumen 1 se estrenó el 26 de noviembre." key Verdadero (`content56.py:107-108`); P8 Q120 "«Stranger Things» ___ el 25 de diciembre. (A. duerme · B. vuelve)" key B (`content8.py:32`, text.md:120-answer "120. B — Stranger Things returns 25 Dec") — consistent with the Dec 25, 2026 rewatch; notes 14 ("La Navideña open until 7 January"), 45 ("S + V + predicative complement + time"), 135 ("Time first, verb, then subject") untouched (registry-r4.json entries 14/45/135).

## 3. KEYDIFF ADJUDICATION — pre-existing, unchanged by build 6, not a defect

`p8.py compare --total 150` (re-run myself, see §4) reads: `status: CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[137, 138]`. I adjudicated from scratch:

- **Build 5 already had it.** The builder's own build-5 logs (`scratch-fix-es-en-r3-dec08/p8-compare5.log`, `p8-compare5b.log`) show the identical `keydiff=[137, 138]`; registry entries 137/138 are byte-identical between build 5b and build 6.
- **What they are.** Core registry (`scratch-core-es-dec07/reg_w51.json`): 137 key "周二是圣诞彩票开奖日。" / 138 key "周四歌曲亮相。" — Chinese model answers for the core's Chinese readers. Edition registry: 137 "Tuesday is the El Gordo draw day." / 138 "The songs are unveiled on Thursday." — the same facts, rendered in English for this edition's English readers. Both are type Translation; the printed P8 keys match the registry (keycheck KEY DIFFS 0, §4); three-way (a) confirms 148/150 with diff exactly [137, 138].
- **Same class as es-nl build 6 / es-ko build 8**: translation-type English keys differing from the core's Spanish/Chinese keys by design. The facts are identical (Tuesday = El Gordo draw day; Thursday = songs unveiled). No build-6 regression: build 6 changed nothing at 137/138 (no source, SVG, text.md or registry change touches them).
- **Sloppy label, stated as instructed:** the tool prints `CLEAN` while listing a non-empty keydiff. Per `p8.py`'s own docs, keydiffs are informational and CLEAN means the noted sets are equal — so the verdict is technically correct under the tool's definition — but the label is misleading to a human reader: "CLEAN" next to `[137, 138]` reads as "no differences" when there are two (adjudicated, by-design) differences. This is a tool-labelling quirk, not an edition defect, and it does not block the verdict. The registry-vs-core key comparison should ideally print something like `CLEAN (sets equal; 2 translation keydiffs, adjudicated)` instead.

## 4. Gates — all re-run myself from scratch (logs in `scratch-proof-es-en-r4-dec08/`)

| Gate | My result | Log |
|---|---|---|
| `run.py` TOTAL 150 | 150 (A2 48 / B1 74 / B2 28; by page 10/18/18/18/18/18/12/38); 0 FLOW OVERFLOW / HEAD TOO WIDE; re-run SVGs byte-identical 8/8 to shipped (deterministic) | `run-r4.log`, `svg-hashes-rerun.txt` |
| `checks.py` | PASS (rc=0): 8/8 golden phrases 2×, badge 1, footer 8, TO-FILL 19, forbidden 0, CJK-in-SVG 0, page lines 8/8 | `checks-r4.log` |
| freeze baseline (core-es) | 8/8 SVGs byte-identical; core integrity unchanged | `freeze-baseline-r4.log` |
| freeze diff vs core | rc=0; added Latin 454 (build 5: 435, +19, all on p5: 63 vs 44); added CJK 9, all U+3000 (p1: 2, p2–p8: 1 each), identical per page to build 5; string-set diff vs build-5 freeze JSON: 26 new p5 fragments + 2 new p8 note lines, all reflow fragments of the seven items; 16 removed old-stranger core strings; nothing else changed on any other page | `freeze-diff-r4.json`, `freeze-compare.py` |
| freeze diff `--strict-cjk` | rc=1 solely on the same 9 adjudicated U+3000 separators, as build 5 | `freeze-diff-r4-strict.log` |
| p8 extract `--total 150` | 150/150 noted | `p8-extract-r4.log` |
| p8 compare `--total 150` (re-run properly with the flag) | CLEAN, keydiff [137, 138] — see §3 adjudication | `p8-compare-r4.log` |
| occlusion | 0 flags (selftest OK) | `occlusion-r4.log` |
| boxtitle | 0 DEFECT, 2 OBSERVE (P2 "Markets" +69.0px, core +112.0px; P5 "Figures" +55.7px, core +17.7px); both verified on the cards landing in empty next-column space | `boxtitle-r4.log` |
| spill | 0 SPILL, 75 OBSERVE | `spill-r4.log` |
| style_check (print PDF) | rc=0; min fonts p1 11.62, p2 12.75, p3 11.62, p4 12.75, p5 11.62, p6 12.75, p7 11.62, P8 10.12 pt; badges 138, 0 mismatches; CJK 0 | `style-r4.log` |
| keycheck (fresh REG dump + fresh P8 extract) | KEY DIFFS 0; printed answers 150; quotes 0 defective (8/8 body=1 p7=1) | `keycheck-r4.log` |
| three-way (fresh registry + fresh pdftotext) | (a) 148/150, diff [137, 138] by design; (b) 149/149 printed keys (excl. Q150); (c) 150/150 key-in-article | `three-way-r4.log` |
| edge scan | 8 pages, 0 TOUCH, 0 NEAR | `edge-r4.log` |
| P8 last baseline, measured from PDF span origins (PyMuPDF, not the flow cursor) | Entry 150 answers-block span: PDF y=1864.43 → SVG 2485.91 (builder: 2485.90 — matches within rounding). Lowest answer line: entry 74 at SVG 2553.69 (builder: 2553.70); footer rule at SVG 2596.00 exactly → 42.31 px clear. Scale 0.75 (1462.5/1950) verified via page rect. | — |
| Print vs web PDF text layers | byte-identical (raw and `-layout`) | `/tmp/r4-print.txt`, `/tmp/r4-web.txt` (scratch copies: `print-r4.txt`) |

Flow ends re-confirmed from my run.py re-run: P5-main 1244/1560, P5 col3 1462.28, P5-ex 2406/2580, P8-keys 2502/2560.

## 5. Full end-to-end read — 150 keys, arithmetic, weekdays, facts

- Read `2026-w51-es-en.text.md` end to end (1,383 lines). All 150 exercise stems match their registry keys; keycheck independently confirms registry-vs-printed keys 0 diffs and three-way (b) 149/149.
- **Arithmetic re-checked:** 176 = 350/2 + 1 ✓; 29 Nov → 23 Dec = 24 days ✓; 29 Nov → 15–20 Jan = 47–52 days ✓; 4–7 Dec = 4 days ✓; 2,870 million = 2.87 billion ✓; 8.6% is more than double 4.1% (2×4.1 = 8.2) ✓; 15 pts = 5 wins, 12 pts = 4 wins ✓; model text 99 words — counted by hand, 99 ✓.
- **Weekday pairs re-checked with `date -d`:** Mon 14, Tue 15, Wed 16, Thu 17, Fri 18, Sat 19, Sun 20, Tue 22 Dec 2026 ✓; Wed 23 Dec 2026 ✓; Thu 10 Dec 2026 ✓; Sun 29 Nov 2026 (election day, no weekday claimed) ✓; Tue 26 / Thu 28 / Sat 30 Jan 2027 ✓; Sat 6 Feb 2027 ✓; Wed 26 Nov 2025 ✓; Thu 25 Dec 2025 / Wed 31 Dec 2025 / Fri 25 Dec 2026 ✓. No other weekday error found anywhere in the edition (including the Dec 25/31 sweep in §2 item 6).
- **Facts fresh-checked:** Stranger Things schedule/episode titles/finale-in-cinemas (web, §2); Oxford Word of the Year 2026 "slopaganda", announced Tue 1 Dec 2026, usage +1,300% (web: OUP via AP/The Register/Gizmodo) — matches P7 exactly; "Puedes verlo todo" (You Can See Everything, Fielder/Oppenheim, Elizabeth Holmes) opens in Spanish cinemas 25 Dec 2026 (web: Avalon trailer + multiple Spanish outlets) — matches P3. Matching keys verified spot-wise: P2 matching a/b/c/d, P3 matching a/b/c/d, P4 matching a/b/c/d, P8 F matching a/b/c/d — all consistent with their definition order. Sentence-building keys 133–136 are correct Spanish word order; notes 45/135 grammar analyses are the corrected ones from F5/F6.
- **TO-FILL count 19** is the core's own count, verbatim (RAE director, 29-N results, pensions, Goya/Forqué results, jornada 16/Champions results) — by design, not a defect.

## 6. Rendered cards — all 8 viewed in full

- P1: clean; BREVES box holds its last line; quiz Q7–Q10 in 4 columns; no overlap.
- P2: clean; "Markets" gloss overhang lands in empty space (see §4 boxtitle).
- P3: clean; camera illustration + caption fine; TO-FILL lines as designed.
- P4: clean; Copa fixture table and both charts read correctly. Cosmetic only (not an issue): Q62's rewrite blank wraps to a lone "—" on the next line; the blank is present and unambiguous.
- P5: reframe renders as specified (§2); fact box wraps inside; no spill; exercises Q65–Q82 all legible, Q68 in 3 lines, Q78 on one line.
- P6: clean; both bar charts scale correctly (176 vs 174; 1/4/24/47–52 days); TO-FILL result box as designed.
- P7: clean; frases quotes match the articles word for word (keycheck quotes 0 defective); the documented inherited P7 2-line frase rows are as in the core.
- P8: clean; answers block complete 1–150 with entries 68/69 as reframed; entry 150 "✓ See the model text in section H on this page (99 words)" clear above the footer rule.

## 7. Observations (systemic / cosmetic — NOT defects, do not block)

1. **`.text.md` export header is the shared template.** The header (week slug line, "production source manuscript", "## Page P1" headings) is byte-identical in siblings es-pt and es-nl (checked `2026-w51-es-pt.text.md`, `2026-w51-es-nl.text.md`). Systemic observation, not a defect.
2. **p8.py "CLEAN" label with a non-empty keydiff** — see §3. Tool-labelling quirk; the two keydiffs are adjudicated by-design translation keys. Not an edition defect.
3. **P4 Q62 blank wraps** to a lone "—" on the next line (cosmetic; blank present, unambiguous). Not an issue.
4. **Inherited, documented, not fixed** (FIX-LOG "Not fixed", agreed): P5 "Figures" box-title overhang (+55.7px, core +17.7px, lands in empty space — verified on the card); P7 frases rows 2/6/7 wrapping to 2 lines (identical to the core, no glyph collision); Q150 registry key stays in Chinese by design (never printed; only its English note prints).

**Verdict: FINAL — 0 issues.**
