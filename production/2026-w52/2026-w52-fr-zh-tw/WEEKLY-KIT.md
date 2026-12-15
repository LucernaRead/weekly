# La Lucerna — WEEKLY KIT — 2026-w52-fr-zh-tw

- Edition: `2026-w52-fr-zh-tw` — French target, Traditional Chinese reader
- Volume: VOL.9 — Issue: 2026-12-21 – 2026-12-27
- Source core: `production/2026-w52/core-fr/` (FINAL, independent proofread
  round 3, zero problems; four SHA verified, unchanged)
- Fan-out build: predecessor build (2026-12-14) + takeover completion
  (see SYNC-LOG.md / proofread-round1.md)
- Pages: 8 — Exercises: 150
- By page: P1 10, P2 15, P3 18, P4 18, P5 17, P6 18, P7 12, P8 42
- By level: A2 51 / B1 76 / B2 23
- P8 minimum answer font: 11.25 pt (measured, PyMuPDF)
- P8 deepest content bbox bottom: 1920.6 pt (page 2025 pt, footer band
  starts 1935 pt)

## Files (final)

| File | Bytes | SHA-256 |
|---|---|---|
| `La-Lucerna-VOL9-fr-zh-tw.pdf` (print) | 1,108,014 | `e364cdc866761d56ea9eafbaaa43ce39f479922335d705e2c056c0288ea3edca` |
| `La-Lucerna-VOL9-fr-zh-tw.web.pdf` (web) | 852,357 | `5ae10dd3a28fe15b7bc81ceda819a50d1d393b5b9f31d465674b2e321a184702` |
| `2026-w52-fr-zh-tw.text.md` | 47,127 | `0b84cdaa9f9e9d5b11239c41196cd0453f813212a65cc95b800d88ebfd99ecd6` |
| `ABSTRACT.txt` | 333 | `bcec74da2604050ccd1a2fb058ff563ace4d8409508a8b911481d727d50e72b6` |

Core four SHA (verified, untouched): text
`5a43705333a8aa4332a1b8a04b9629e6cc3ec08cf7e58ca8a044a896d7cb8760`
48,082 B; print `c12a1c4652985b057e76843af38f3aa6ec2a8919edcfe0244a137ac844ec4ad7`
830,538 B; web `d9731dd18103f7d9c96506e151340375e9d3aa520343e44bbadb411425b30099`
393,579 B; ABSTRACT `f2734450f7a031c0bb89d7d78ec2454c370c47b363d1e642c87f8606d18bda3a`
338 B.

Print PDF: fat 6,438,595 B → flate_to_jpeg q80 2,342,942 B → font_dedup
(4 CJK TC families merged) 1,108,014 B. Web PDF: fat 1,887,953 B →
flate_to_jpeg q80 837,728 B with render diff worst page 0.000524
(> 0.0005 gate) → re-encoded q85 852,357 B, worst page 0.000141.
pdftotext byte-identical fat↔final (both PDFs) and print↔web
(47,180 B). Render diff (100 dpi, mean abs/255): print worst page
0.000137, web (q85) worst page 0.000141 — both ≤ 0.0005.

## Page SVGs (final, first 16 of SHA-256)

p1 `f78ea3a7dff4da40`, p2 `ebca9ac68036f490`, p3 `592ece11fdce0c1c`,
p4 `e661f6e4421cad70`, p5 `32d7932bb69b1cd7`, p6 `e0d6b52865d771a4`,
p7 `d8fb3036e4fee98d`, p8 `0ab5918db5a7f1dd`.

## Gates (all PASS; logs in scratch-fanout-fr-zh-tw)

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE warnings
  (`run-takeover.log`; P1 headline flow y=1825 vs bottom 1812 is the
  core's own known flow note, visually clear above the rule)
- `head_check.py`: PASS, 0 defects
- Freeze baseline (predecessor): 8/8 core SVGs byte-identical
  (`freeze-baseline.log`)
- Freeze diff: added CJK 2,424 chars, added Latin 260 strings — all
  traceable to the explanation layer (French terms cited inside TC
  notes, split runs); registry non-note diff vs core = Q150 key only
  (translated writing key)
- `p8.py compare`: CLEAN — core 121 noted, edition 121 noted,
  missing=[], extra_count=0, uncertain=[], keydiff=[150]
  (Q150 open writing key translated; informational)
- Occlusion audit: 0 flags (selftest OK, 6 planted classes fired)
- Boxtitle check: 38 titles, 402 body lines, 0 DEFECT/OBSERVE/marginal
- Spill sweep: 33 boxes, 116 candidates, 0 SPILL, 116 OBSERVE
- Ink-gap scan: 1,417 adjacent pairs, 0 negative gaps (min -0.1 px,
  rounding); D2 trailing-space + CJK de-kern/kinsoku fix in `svglib.py`
- Render under `render.lock.d` tight poll (claimed 2026-12-14T22:39:00Z,
  available 996 MB ≥ 500 MB), rc=0, released; webpdf likewise
  (claimed 22:54:55Z, available 1,466 MB), rc=0, released
- Fonts: Noto Sans/Serif CJK TC only (pdffonts; no SC/JP/KR faces)
- Dates/weekdays verified with `date -d` (Europe/Paris): 21 Mon …
  27 Sun Dec 2026; 12 Dec 2026 Sat; 6 Jan 2027 Wed; 18 Apr / 2 May 2027 Sun
- All 8 cards visually inspected: band heads vs core, seams, right
  edges, badges, 第N版／共8版 footers present every page, no overflow
- TO-FILL markers: 10 in text.md, verbatim from core

## Translation scope

Explanation layer natively in Traditional Chinese (Taiwan usage; never
converted from any Simplified source): furniture, band subtitles, box
titles, bridges, glosses, captions, exercise instructions, answer notes
(French key terms kept), footer/kicker. French core (articles,
headlines, stems, keys, model text, tables, TO-FILL text)
byte-identical; content sources differ from core only in `expl.py`,
`svglib.py` (TC face + de-kern/kinsoku), `render.py` (output name) and
one head-size argument in `content34.py` (25→23, TC gloss width).
Images: core PD/CC0 set only, unchanged. ABSTRACT.txt: single line,
Traditional Chinese, no ASCII double quotes.

Reader-layer checks: no Hong Kong holiday import (25 Dec only, 26 Dec
Alsace-Moselle only, as core), 連假 only as gloss for un pont, amounts
stay in euros (no NT$ conversion), no 八強/HBL or other local-sports
substitution; qualifiers kept in shortened glosses (e.g. 劃線價過去30天
最低價, 排定的節目可能變更, 只有阿爾薩斯-摩澤爾放假).

## TO-FILL (10 printed markers, 8 items, verbatim from core KIT)

1. La Poste parcel-deadline verification (P2) — due 2026-12-20
2. PSG Intercontinental final result (P4) — due 2026-12-16
3. Budget decision follow-up (P6) — due 2026-12-17
4. Handball final result (P4) — due 2026-12-20
5. Coupe de France R32 results + R16 draw (P4) — due 2026-12-20
6. Snow conditions update (P4) — due 2026-12-21
7. Top 14 Boxing Day results (P4, P6, P8 Q111) — due 2026-12-27
8. Cinema opening-weekend box office (P3) — due 2026-12-28

## Build reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-fr-zh-tw
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
# render under render.lock.d tight poll + memory gate (available >= 500 MB):
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-fat> <print-comp>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-comp> La-Lucerna-VOL9-fr-zh-tw.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-fat>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 85 <web-fat> La-Lucerna-VOL9-fr-zh-tw.web.pdf
```

## Proofread

- Round 1 (self, takeover, 2026-12-14): `proofread-round1.md` — full
  text read, 150 keys rechecked against registry/core, gates green.
  NOT FINAL; awaiting independent proofread.
- No insert/commit/push; weekly-direct untouched.
