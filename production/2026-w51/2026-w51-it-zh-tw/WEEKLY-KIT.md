# La Lucerna — WEEKLY KIT — 2026-w51-it-zh-tw

- Edition: `2026-w51-it-zh-tw` — Italian target, Traditional Chinese reader
- Volume: VOL.8 — Issue: 2026-12-14 – 2026-12-20
- Source core: `production/2026-w51/core-it/` (round-3 independent proofread FINAL, 0 issues; build 4)
- Fan-out build: 2026-12-08, build 3 (final; build 1 + P1 gloss fix → build 2;
  build 2 + D2 svglib fix → build 3, see FIX-LOG.md)
- Pages: 8 — Exercises: 150
- By page: P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38
- By level: A2 46 / B1 71 / B2 33
- By type (Traditional Chinese): 完成句子 62, 單選 61, 詞彙配對 12,
  造句 7, 判斷對錯 3, 找錯誤 4, 寫作 1
- Model text (P8 H): 87 words (counted)
- P8 minimum answer font: 9.75 pt (same floor as core)

## Files (final)

| File | Bytes | SHA-256 |
|---|---|---|
| `La-Lucerna-VOL8-it-zh-tw.pdf` (print) | 644,963 | `f05181818229b19676a3df8a6d009869546fa73f6deb143567d06f7fedbe0a12` |
| `La-Lucerna-VOL8-it-zh-tw.web.pdf` (web) | 1,353,842 | `64286554d9e8957269b5fef8185d534ba9bba0e99a3119c8b5ad9c2f13217272` |
| `2026-w51-it-zh-tw.text.md` | 48,920 | `9e5398d18b58cb65a5820ab371badf834ba6ae23985124c62d8546f12db1d24c` |
| `ABSTRACT.txt` | 265 | `36a1013bacadd92f24999e1edc2d6ab18c99a5d8f1006d83410ec4daefa69009` |

Print PDF: fat 12,303,405 B → JPEG passthrough + A4×150 q80 → 1,657,370 B
→ font dedup (4 CJK families merged) → 644,963 B (5.2% of fat).
Web PDF carries a real text layer; print/web pdftotext plain + layout byte-identical;
slim print vs fat print plain + layout byte-identical; font-deduped print vs
pre-dedup print plain + layout byte-identical.

## Page SVGs (final, build 3)

| Page | SHA-256 (first 16) |
|---|---|
| p1-prima | `c9bf8e36729a9513` |
| p2-vita | `b26f79e7015188dd` |
| p3-cultura | `e25cbd5846f9d275` |
| p4-sport | `b488b7bd73d40022` |
| p5-giovani | `c87f4878c8ea414b` |
| p6-approfondimento | `eb2cd09f6c00bda8` |
| p7-lingua | `7416a537098db459` |
| p8-valutazione | `02705c1d06a5e471` |

Cards (`cards/*.png`, 1950×2700): p1 `a6d85e58…`, p2 `c484abee…`,
p3 `f5abf7e4…`, p4 `8a1830b4…`, p5 `3f5ed050…`, p6 `32c11cc2…`,
p7 `d9ecdfce…`, p8 `d3cf6035…`.

## Gates (all PASS, final build 3)

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE (`build3.log`)
- `head_check.py`: PASS, 0 defects (`headcheck3.log`)
- `checks.py`: PASS (`checks3.log`)
- Freeze baseline: 8/8 OK (core hashes reproduced exactly; core untouched)
- Freeze diff: rc=0 — added CJK 2562, added Latin 272; adjudicated PASS:
  0 unexplained added, 0 unexplained removed, all added CJK traceable to the
  translation table, all added Latin strings are Italian terms cited inside
  TC notes (`freeze-diff3.log/json`, `adjudicate-freeze3.log`)
- Registry three-way check: keys identical to core (page/level/key), keydiff
  `[]`; types match the TC rename map (`export.log`)
- `p8.py` extract: 150/150; compare vs core: CLEAN — missing=[], extra_count=0,
  uncertain=[], keydiff=[] (`p8-compare3.log`)
- Occlusion audit: 0 flags (selftest OK, all 6 planted classes fired; clean controls silent)
  (`occlusion3.log`)
- Spill sweep: 0 SPILL (29 boxes, 109 candidates, 109 OBSERVE) (`spill3.log`)
- Boxtitle check: 0 DEFECT, 0 OBSERVE, 0 marginal (24 titles, 242 body lines) (`boxtitle3.log`)
- Text layers: print == web (plain + layout), slim == fat (plain + layout),
  deduped == pre-dedup (plain + layout), all byte-identical
- P8 last key baseline (rendered print PDF): 1851.63 pt = **2468.84 SVG units**,
  inside the 2560 guide (margin 91.16 units). Last key: 150. ✓ H 區範文（87 詞）.
  (SVG measurement agrees: 2468.84.)
- D2 cross-script junctions: 150 space-boundary junctions measured by true ink
  gap on the rendered cards; 98 excluding U+3000 heads, **min gap 3 px,
  0 at ≤1 px** (build 3). The 20 remaining gap-0 rows are U+3000 band/masthead
  heads, crop-verified as scan artifacts (clear full-width gap visible, same
  as the sibling it-zh-cn card); key 44 crop-verified `— 主語` properly spaced.

## Translation scope

- Translated to Traditional Chinese (built natively; never copied, converted,
  or derived from the it-zh-cn edition or any Simplified source):
  exercise type names and instruction labels, bridges, glosses,
  ex notes (Italian key terms kept), band subtitles (Italian kept + TC appended),
  box titles with appended TC (except width-forced bare boxes, per W50 precedent),
  E TU? instruction tails, P7 error explanations, FRASI DELLA SETTIMANA glosses,
  P7 LA PAROLA second paragraph, LETTERE disclosure, RISPOSTE headers, P8 writing bridge,
  footer, top strip, kicker, `— 第{N}版 —`.
- Kept byte-identical to core: articles, headlines, stems, keys, captions + credits,
  bylines, P7 language-column paragraphs, P7 example letter, FRASI quotes, MODEL text,
  schedule/classifica tables, facts boxes, TO-FILL text.
- Kept Italian (W50 precedent): verb-form grammar notes.
- `svglib.py`: SC → TC font index (`Noto Sans/Serif CJK TC`); `_D5_READER` stays `"cjk"`.
- Deliberate deviations from W50 it-zh-tw: the P8 key-150 check is `== "寫作"`,
  so key 150 prints the core ✓ form (`150. ✓ H 區範文（87 詞）`) instead of
  W50's long form. p8 compare still CLEAN. P4 E TU? is head-only (no TC
  paragraph — P4 col3 ends 1112.95, schedule table starts at ty=1140; same as W50).
  D2 fix in `svglib.py` (ko pattern + 0.05 px/char; see FIX-LOG.md) — render-path
  only, no content touched.

## TO-FILL (stay boxed and unfilled — 8 markers, 5 items)

1. Sanremo 2027: 23 Big + Giovani winner (P3)
2. Serie A MD14 Monday 7 Dec games (P4)
3. Champions League MD6 8–9 Dec (P4)
4. Serie A MD15 results 11–14 Dec (P4)
5. Manovra commission votes 16 Dec (P6)

## Proofread

- Round 1 (self, 2026-12-08): `proofread-round1.md` — **FINAL — 0 issues.**
  3 issues found during the build (P1 gloss LINEX, P2 E TU? follow-up,
  P8 D2 swallowed spaces), all fixed, all gates re-run green, cards
  re-rendered and re-inspected (all 8 viewed), text.md re-verified.
  See FIX-LOG.md.
