# La Lucerna — WEEKLY KIT — 2026-w51-it-zh-cn

- Edition: `2026-w51-it-zh-cn` — Italian target, Simplified Chinese reader
- Volume: VOL.8 — Issue: 2026-12-14 – 2026-12-20
- Source core: `production/2026-w51/core-it/` (round-3 independent proofread FINAL, 0 issues)
- Fan-out build: 2026-12-08, build 3 (final; build 2 = ko D2 fix, build 3 = D2 margin extension, see FIX-LOG.md)
- Pages: 8 — Exercises: 150
- By page: P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38
- By level: A2 46 / B1 71 / B2 33
- By type (Simplified Chinese): 完成句子 62, 单选 61, 词汇配对 12,
  造句 7, 判断对错 3, 找错误 4, 写作 1
- Model text (P8 H): 87 words (counted)
- P8 minimum answer font: 9.75 pt (same floor as core)

## Files (final)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-it-zh-cn.pdf` (print) | 540,614 | `92600417598d069eec293e5490dcadb784d407f08fbcf96895b950bea530309b` |
| `Lucerna-VOL8-it-zh-cn.web.pdf` (web) | 1,267,346 | `d5c6abfad7888fc8e6fcd9d23294d64034a839962662d4b5bdaa0b3b863b535a` |
| `2026-w51-it-zh-cn.text.md` | 48,751 | `94ccfc4db4eea324233725cb4728a003629de01477b29fb8ef9ae065593db2a2` |
| `ABSTRACT.txt` | 264 | `7bad914f114b514b59d3ce54a1ec070b310092c96777e540c29eb956547f6e0c` |

Print PDF: fat 12,248,397 B → JPEG passthrough + A4×150 q80 → 1,602,362 B
→ font_dedup → 540,614 B (4.4%). (Passthrough alone leaves 1.6 MB because
the CJK font subsets are large; dedup is the same step `run_build.py` runs.)
Web PDF carries a real text layer; print/web pdftotext plain + layout byte-identical;
slim print vs fat print plain + layout byte-identical; font-deduped print vs
pre-dedup print plain + layout byte-identical.

## Page SVGs (final, build 3)

| Page | SHA-256 (first 16) |
|---|---|
| p1-prima | `fdbe1cb116c7cff2` |
| p2-vita | `daeb7f4cc09b5491` |
| p3-cultura | `ffb279dc3885054a` |
| p4-sport | `512720e209a71015` |
| p5-giovani | `f412261e06a21669` |
| p6-approfondimento | `3dd4290634d8f195` |
| p7-lingua | `614317271a7af6de` |
| p8-valutazione | `127acef689c0483d` |

Cards (`cards/*.png`, 1950×2700): p1 `0c939b7142020b43`,
p2 `2f626d5a1c8c24cb`, p3 `6b2280d4fdb509ec`, p4 `7a8565f9f420472a`,
p5 `6a9c45f0f247cb2d`, p6 `2a8c365e69806758`, p7 `9e45da9853f0fce3`,
p8 `58302740c11a1635`.

## Gates (all PASS, final build 3)

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE (`build3.log`)
- `head_check.py`: PASS, 0 defects (`headcheck3.log`)
- `checks.py`: NO edition-local `checks.py` exists for this edition (none in
  the edition dir, none in `tools/`); `run_build.py` never invokes one and
  `build3.log` (155 lines) records no such run — the earlier "PASS" line was
  copied from the sibling it-en pattern and is withdrawn. The equivalent
  checks were verified instead in independent proofread round 2
  (`proofread-round2-independent.md`, 2026-12-08), all passing: 8 golden P7
  FRASI quotes verbatim with counts [1,2,1,1,1,1,1,1]; footer
  `La Lucerna　意大利语周报　VOL.8　正文意大利语　讲解简体中文` on all 8
  pages; TO-FILL == 8 in text.md and in SVGs; no `2026-w51` / `W51` / `TODO` /
  standalone `cover` in SVG text; page lines present on all 8 pages.
- Freeze baseline: 8/8 OK (core hashes reproduced exactly; core untouched)
- Freeze diff: rc=0 — added CJK 2546 (Chinese explanations + U+3000
  furniture separators), added Latin 259 (Italian headwords/grammar terms
  inside Chinese explanations, kept-Latin furniture, and fragments of
  changed P8 answer lines whose keys are identical); adjudicated: all added
  strings are Chinese explanations, all removed strings are Italian
  explanations (`freeze-diff3.log/json`)
- Registry three-way check: keys identical to core for all 150 (page/level/
  key, keydiff [] — including ex. 150, whose parenthetical key is kept
  Italian); types match rename map; notes changed in 146/150, 4 unchanged
  (arithmetic 36 − 33 = 3, 33 + 33 = 66; grammar notes already in → form);
  counts match core exactly
- `p8.py` extract: 150/150; compare vs core: CLEAN — missing=[], extra_count=0,
  uncertain=[], keydiff=[] (`p8-compare3.log`)
- Occlusion audit: 0 flags (selftest OK, all 6 planted classes fired; clean controls silent)
  (`occlusion3.log`)
- Spill sweep: 0 SPILL (29 boxes, 107 candidates, 107 OBSERVE) (`spill3.log`)
- Boxtitle check: 0 DEFECT, 0 OBSERVE, 0 marginal (24 titles, 240 body lines) (`boxtitle3.log`)
- Text layers: print == web (plain + layout), slim == fat (plain + layout),
  deduped print == pre-dedup print (plain + layout), all byte-identical
- P8 last key baseline (rendered print PDF): 1862.75 pt = **2483.67 SVG units**,
  inside the 2560 guide (margin 57.25 pt / 76.33 units). Last key: 150. ✓ H 区范文（87 词）.
  (SVG measurement agrees: 2483.66.)
- D2 cross-script junctions: 102 Latin↔CJK junctions measured by TRUE ink gap
  on the rendered cards; **minimum gap 3 px, 0 at ≤1 px** (build 3).
  (Build 1 had 10 at 0–1 px, genuinely swallowed — see FIX-LOG.md; the
  first metric, empty-run-containing-boundary, misread CJK ink starting at
  the run origin as gap 0 and was replaced by the true ink-to-ink gap.)

## Translation scope

- Translated natively to Simplified Chinese (never from it-zh-tw or any
  Traditional source): exercise type names and instruction labels, bridges,
  glosses (`Nota —` → `译注｜`), ex notes (Italian key terms/verb forms kept,
  `:` → `→` in grammar notes), band subtitles (Italian kept + Chinese appended),
  section headings (Italian kept + Chinese appended), E TU? Chinese paragraphs
  (P2/P3/P5; P4 header only — no room), P7 error explanations, FRASI DELLA
  SETTIMANA glosses, P7 LA PAROLA note, LETTERE disclosure, RISPOSTE headers,
  P8 writing bridge, footer, top strip, kicker, `— 第 {N} 版 —`.
- Kept byte-identical to core: articles, headlines, stems, keys, captions + credits,
  bylines, P7 language-column paragraphs, P7 example letter, FRASI quotes, MODEL text,
  schedule/classifica tables, facts boxes, TO-FILL text.
- Kept Italian (W50 precedent): verb-form grammar notes, `(Pagina N)` refs in quotes.
- `svglib.py`: `_D5_READER = "cjk"`; otherwise byte-identical to core except
  the D2 fix (+0.05px/char margin extension) in `Page.text()`.
- Deliberate deviation from W50 it-zh-cn: the P8 key-150 check is `== "写作"`,
  so key 150 prints the core ✓ form (`150. ✓ H 区范文（87 词）`) instead of
  W50's long form (W50's `== "Scrittura"` never fires with type 写作 — latent
  W50 bug). p8 compare still CLEAN.

## TO-FILL (stay boxed and unfilled — 8 markers, 5 items)

1. Sanremo 2027: 23 Big + Giovani winner (P3)
2. Serie A MD14 Monday 7 Dec games (P4)
3. Champions League MD6 8–9 Dec (P4)
4. Serie A MD15 results 11–14 Dec (P4)
5. Manovra commission votes 16 Dec (P6)

## Proofread

- Round 1 (self, 2026-12-08): `proofread-round1.md` — **0 issues.**
  Text read in full (150 exercises), all 8 cards viewed, dates/weekdays
  re-checked with `date -d`, numbers cross-checked, TO-FILL verified verbatim.
  1 real defect found and fixed in this round (D2 swallowed spaces, build 1 → 3);
  all gates re-run green on build 3. See FIX-LOG.md.
- Independent proofread round 2 (2026-12-08): `proofread-round2-independent.md` —
  NOT FINAL, 1 issue, a KIT record defect only (the `checks.py` line above,
  corrected 2026-12-08 — see FIX-LOG.md); the paper itself had 0 content
  issues, all gates re-run green by the proofreader.
