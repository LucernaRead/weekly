# Proofread Round 4 — W51 nl-pt (INDEPENDENT, fresh)

- Edition: `2026-w51-nl-pt` (target NL, reader PT), VOL.8, 14–20 December 2026
- Proofreader: independent R4 agent (`proof-nl-pt-r4-dec08`)
- Date: 2026-12-09 (UTC)
- Scope: full fresh proofread after FIX3 (Q48/Q124 key A→B + note 0–1→1–0).
  Nothing from earlier rounds was reused or copied; every gate was re-run
  from scratch and the full text (1355 lines) was re-read in full.
- SOP: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/SOP-2026-w51.md` (read in full first).
- Scratch (all gate logs, scripts, JSONs):
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-pt-r4-dec08/`
  (`gates-r4.log`, `freeze-diff-r4.json`, `occlusion-r4.json`,
  `registry-ed-r4.json`, `registry-core-r4.json`, `print.txt`/`web.txt`,
  `print-layout.txt`/`web-layout.txt`, `run_repro_r4.py`, `gates_r4.sh`,
  `d2_r4.py`, `threeway_r4.py`, `p8_measure_r4.py`, `dump_registry_r4.py`).
- Render lock: NOT touched. No re-render was needed. (Lock was held by
  other agents throughout — `fix-nl-de-q48-dec08` at 06:29:30Z, later
  `fix-nl-zh-cn-q48-dec08` at 06:33:58Z; R4 ran read-only against the
  already-rendered files.)
- Nothing fixed, committed, pushed; no `index.json` edits; no other
  edition touched. No disk-quota failure occurred.

**Verdict: FINAL — 0 issues.**

## 1. FIX3 verification (all from the files, not from FIX3-LOG.md)

Article sentence (text.md line 469): "Feyenoord verloor verrassend met
1–0 bij hekkensluiter Willem II." — home-first score (Willem II 1,
Feyenoord 0), so the correct answer to "Feyenoord verloor bij Willem II
met..." (options A. 0–1 · B. 1–0 · C. 1–1) is B. The fix is correct.

| Check | Result |
|---|---|
| `content34.py:161` (Q48) | key `"B"`, note `"O Feyenoord perdeu 1–0 fora com o Willem II"` ✓ |
| `content8.py:39` (Q124) | key `"B"`, same note ✓ |
| text.md line 1151 (Q48) | `48. [B1] Escolha múltipla — B (O Feyenoord perdeu 1–0 fora com o Willem II)` ✓ |
| text.md line 1303 (Q124) | `124. [B1] Escolha múltipla — B (O Feyenoord perdeu 1–0 fora com o Willem II)` ✓ |
| Q48 stem (text.md line 511, P4 card) | unchanged: `A. 0–1 · B. 1–0 · C. 1–1` ✓ |
| Q124 stem (text.md line 973, P8 card) | unchanged, same options ✓ |
| Q47 (text.md line 1149, registry) | stays `B (O PSV ganhou 2–1 fora ao AZ)` ✓ |
| Q62 (text.md line 1179, registry, P8 card) | untouched: `Niet waar (Falso: o Feyenoord perdeu 0–1, não ganhou)` — subject-first reading, not wrong ✓ |
| Print PDF text layer | `48. B — O Feyenoord perdeu 1–0 fora com o Willem II`, `124. B — O Feyenoord perdeu 1–0 fora com o Willem II`, `47. B — O PSV ganhou 2–1 fora ao AZ`, `62. Niet waar — Falso: o Feyenoord perdeu 0–1, não ganhou` ✓ |
| Web PDF text layer | identical four lines ✓ |
| Registry (fresh dump, 150 entries) | Q47 B, Q48 B + note 1–0, Q62 Niet waar + note 0–1, Q124 B + note 1–0; levels A2 47 / B1 71 / B2 32 ✓ |

## 2. SHAs / sizes verified (exact match to expected post-FIX3 values)

| File | Bytes | SHA-256 |
|---|---|---|
| `2026-w51-nl-pt.text.md` | 56,869 | `9b3ff5a545a0db9d880bc4ac901ca8f704ef07ceef65e74264c0f09330ea211c` |
| `Lucerna-VOL8.pdf` (print) | 20,279,852 | `77b357816c6c4f6c37582abfebae48ba03f24abc5598bebeb1b41a4e493df710` |
| `Lucerna-VOL8.web.pdf` (slimmed) | 439,853 | `628981d361684e25be1d6305c1e356172042874b6bab4f253819afe132b68fa4` |
| `ABSTRACT.txt` | 582 | `3325e89dd3018148227b8fd58b9dd23fdb706509bc8876bbb538e08ccf9c1841` (unchanged) |

## 3. Gates (all re-run from scratch, `gates-r4.log`)

| Gate | Result |
|---|---|
| `run.py` repro (edition copy, OUT relative to copy) | TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE warnings; 8/8 SVGs byte-identical to shipped SVGs |
| `freeze.py baseline` (core-nl) | 8/8 SVGs byte-identical, rc=0 |
| `freeze.py diff` core vs edition (`--strict-cjk`) | rc=1 — STRICT-CJK FAIL, expected for a pt edition vs the nl core (added CJK 9 = ideographic spaces, added Latin 461; same as FIX2/FIX3). Diff JSON byte-identical to FIX3's (`freeze-diff-r4.json` vs FIX3's `freeze-diff-fix3.json`): the only content changes vs FIX2 are the two answer strings Q48/Q124 `A … 0–1` → `B … 1–0` |
| `p8.py extract` | 150/150 noted, rc=0 |
| `p8.py compare` core vs edition P8 | **CLEAN**, missing=[] extra_count=0 uncertain=[], **keydiff=[48, 124, 137, 138]** (48/124 = this fix; 137/138 inherited), rc=0 |
| `occlusion_audit.py` | selftest rc=0 (all 6 planted classes fired); real run **0 flags**, rc=0 |
| `boxtitle_check.py` | 25 titles, 237 body lines, **0 DEFECT, 1 OBSERVE** (P4 +40.5px, inherited from core, 'SPEELRONDE 16: NOG ONBEKEND'), rc=0 |
| `spill_sweep.py` | 26 boxes, 74 candidates, **1 SPILL** (P2 +7.77px, inherited, 'lijnnummers IC, ICD en S.'), 73 OBSERVE, rc=1 (expected) |
| `style_check.py` | rc=0; P1–P7 min font 11.62pt, **P8 min font 10.12pt** (n=384, floor 9.75); paper #fbfaf6 present; badges **144** (A2 44 / B1 71 / B2 29), 0 mismatches; CJK 0; VOL.4/5 counts 0; badge non-ASCII hits none |
| `pdf_edge_scan.py` | 8 pages, **0 TOUCH, 0 NEAR**, rc=0 |
| `pdftotext` print vs web | **BYTE-IDENTICAL, plain and layout** |
| D2 eaten-space junctions | **9/9 ok, 0 eaten** |
| Threeway (a) registry keydiff vs core | [48, 124, 137, 138, 150] (150 registry-only; typediff 150 = type strings in different languages, core Dutch vs edition Portuguese — same as FIX3) |
| Threeway (b) printed keys 1..149 in answers block | **149/149**, missing=[] |
| Threeway (c) key-in-article (64 sentence-completion) | **60/64**, missing [(45, '34', 3), (46, '1981', 3), (59, 'scoorde', 4), (85, '70', 6)] — identical to FIX2/FIX3 |
| P8 measure | SVG last key baseline 2551.3 (bottom 2560, spare 8.7px); PDF agrees (1913.5pt = 2551.3 SVG units); PDF min answer font 10.12pt; spans below footer line: 5, all footer text only |
| Web PDF slim check | **8 images, 8x DCTDecode, 0x Flate** (pypdf filter count + `pdfimages -list`: all 8 `jpeg`); 439,853 B |

## 4. Full text proofread (fresh read of all 1355 lines of text.md)

- Answers 1–150 continuous, no gaps or duplicates; every key re-checked
  against its stem, article, or chart: all 150 correct (including the
  arithmetic: Q46 2000−19=1981; Q85 41+29=70; Q87 41+29+18+12=100;
  Q21 45 m; Q22 9,5%; Q23 35%; Q24 3 January; Q43 28e; Q45 34e).
- Matching sets verified item by item (P2 D: 25=b, 26=a, 27=d, 28=c;
  P8 F: 141=c, 142=a, 143=d, 144=b).
- All 25 weekday+date pairs verified against the calendar
  (`TZ=Europe/Amsterdam date -d`): 2026-11-12 Thu, 11-17 Tue, 11-20 Fri,
  11-23 Mon, 11-30 Mon, 12-01 Tue, 12-02 Wed, 12-04 Fri, 12-06 Sun,
  12-07 Mon, 12-08 Tue, 12-11 Fri, 12-12 Sat, 12-13 Sun, 12-14 Mon,
  12-15 Tue, 12-16 Wed, 12-17 Thu, 12-18 Fri, 12-19 Sat, 12-20 Sun,
  12-24 Thu, 2027-01-03 Sun, 2027-01-04 Mon, 2027-02-28 Sun — all match
  the text (incl. Advent: 20 Dec 2026 is the 4th Sunday of Advent).
- Cross-page references check out: Belastingplan → p.6; Glazen Huis →
  p.5; Top 2000 → p.3; voetbal → p.4; Buma → p.1; agenda pp. 2–6;
  P1 "IN DEZE EDITIE" page/level list matches P2–P8.
- P7 "ZINNEN VAN DE WEEK": all 8 quotes verbatim from their source
  articles with correct page attributions.
- Q150 model text: 98 words (within the 80–100 requirement), as the key
  states.
- Dutch/Portuguese: no spelling, accent, agreement, or conjugation
  errors found; gloss words all occur in the articles; Q81 correctly
  "Niet waar" (most-streamed song is "I Just Might", "Moët Dat Nou" is
  only the most-streamed *Dutch* song); Q62's "perdeu 0–1" is the
  subject-first reading and is correct as written.
- ABSTRACT.txt: single line, no ASCII double quotes, reader-native
  (Portuguese), names the real topics (Buma deadline, Top 2000 list,
  speelronde 17, Serious Request Arnhem, fatbike 14, Belastingplan
  vote), masthead + VOL.8 + A2–B2 + 150 exercises.

## 5. Cards viewed (all 8, rendered PNGs)

- P1: masthead, headline, article, cijfers box, agenda, quiz — clean.
- P2: article, photo, boxes, exercises 11–28 — clean.
- P3: article, photo, cijfers box, exercises 29–46 — clean.
- P4: **Q48 stem reads `A. 0–1 · B. 1–0 · C. 1–1`**; article reads
  "Feyenoord verloor verrassend met 1–0 bij hekkensluiter Willem II";
  darts paragraph reads "José Marques" (no circumflex); exercises
  47–64 — clean.
- P5: article, photo, boxes, exercises 65–82 — clean.
- P6: article, chart bars 41/29/18/12 proportional, photo, exercises
  83–100 — clean.
- P7: three language columns, clinic, word of the week, readers' letters,
  quotes, next-week box, exercises 101–112 — clean.
- P8: test Q113–150; answers block reads **48. B — O Feyenoord perdeu
  1–0 fora com o Willem II**, **124. B — O Feyenoord perdeu 1–0 fora
  com o Willem II**, **47. B — O PSV ganhou 2–1 fora ao AZ**,
  **62. Niet waar — Falso: o Feyenoord perdeu 0–1, não ganhou**,
  150. ✓ model (98 palavras) — clean, last key baseline 8.7px above
  the flow bottom, nothing touches the footer.

## 6. Marquês check

- `Marquês`: **0x** in text.md, both PDF text layers, all SVGs, all
  content*.py.
- `Marques`: **1x** in each (text.md line 479, p4-sport.svg,
  content34.py:126, both PDFs) — "José Marques", correct.

## 7. Inherited adjudications — confirmed, NOT touched

- P2 SPILL +7.77px and P4 boxtitle OBSERVE +40.5px (core design).
- keydiff=[137, 138] (+ Q150 registry-only), threeway (c) exceptions
  Q45/Q46/Q59/Q85, freeze STRICT-CJK rc=1 (pt vs nl core, as in FIX2).
- 5 TO-FILL inherited from core (KIT §8, VOL.9) — not filled.
- P1 moth-title ideographs — non-rendered `<title>`, byte-identical
  to core.

## Issues

None. 0 issues found in this round.
