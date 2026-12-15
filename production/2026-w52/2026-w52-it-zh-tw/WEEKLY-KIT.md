# La Lucerna — WEEKLY KIT — 2026-w52-it-zh-tw

- Edition: `2026-w52-it-zh-tw` — Italian target, Traditional Chinese reader
  (it family, last edition)
- Volume: VOL.9 — Issue: 2026-12-21 – 2026-12-27
- Source core: `production/2026-w52/core-it/` (four SHA verified against
  dispatch, unchanged; core KIT: round-2 findings fixed, awaiting fresh
  independent proofread — not FINAL)
- Fan-out build: predecessor build 3 (2026-12-14) + takeover fix build 5
  (see SYNC-LOG.md / proofread-round1.md)
- Pages: 8 — Exercises: 150
- By page: P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38
- By level: A2 46 / B1 71 / B2 33
- By type (Traditional Chinese): 完成句子 62, 單選 61, 詞彙配對 12,
  造句 7, 判斷對錯 3, 找錯誤 4, 寫作 1
- Model text (P8 H): 95 words (core count)
- P8 minimum answer font: 9.75 pt (measured, same floor as core)
- P8 deepest answer baseline: 1902.3 pt = 2536.4 SVG units (key 37 line),
  inside the 2552 flow bottom / 2580 footer band

## Files (final, build 5)

| File | Bytes | SHA-256 |
|---|---|---|
| `La-Lucerna-VOL9-it-zh-tw.pdf` (print) | 741,119 | `a37adc90e63ed63e7c18479b0096a02351ed7676d7bddfab6befc89e602c8283` |
| `La-Lucerna-VOL9-it-zh-tw.web.pdf` (web) | 867,717 | `5804736e028aad4ef57f67e5705f5ad33d534ebbf53ef2c7dbba78f7a1e2baad` |
| `2026-w52-it-zh-tw.text.md` | 47,398 | `dbff685246c48535f040d7e2c1ebe69c3ac78a3c942822121438cf518688d705` |
| `ABSTRACT.txt` | 335 | `e85ddb3302b5a0e1ad2399a23c8d432126b854e60b7d915b652c1285d2871adb` |

Core four SHA (verified, untouched): text
`ea4a36942ae634ad2b442d0d15a8a26e2c95fb589307e03daf3531b82a97332b`
47,151 B; print `83c8c4cae54be971976a5b1046be33df8517908ad6e1e517acbc2e14ff1440c4`
428,296 B; web `59f8a14f653346fd7db5ae845ee3247192fb099557a2f8818fde989a9be2d32f`
358,207 B; ABSTRACT `1e8f85c09390575be82e24333fce366715d6af0dec6cf3f1f0833a2de79aed07`
263 B.

Print PDF: fat 3,044,406 B → flate_to_jpeg q80 2,093,781 B → font_dedup
(4 CJK families merged) 741,119 B. Web PDF: fat 1,570,382 B →
flate_to_jpeg q80 867,717 B, real text layer. pdftotext plain
byte-identical fat↔final (both PDFs) and print↔web (48,101 B).
Render diff (100 dpi, mean abs/255): print worst page 0.000044,
web worst page 0.000311 — both ≤ 0.0005 at q80, no q85 needed.

## Page SVGs (final, build 5, first 16 of SHA-256)

p1 `96d20c6484ab5230`, p2 `51acc102a7d75fff`, p3 `966e5b1c1bae9bc8`,
p4 `7f617bbe1f6c56de`, p5 `306887ab93b038ec`, p6 `71a84cbf93b6a7c8`,
p7 `c150f02b1d39bbcf`, p8 `ef22f5ea983ef94b`.

## Gates (all PASS, build 5; logs in scratch-fanout-it-zh-tw)

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE (`build5.log`)
- `head_check.py`: PASS, 0 defects (`headcheck5.log`)
- Freeze baseline (predecessor): 8/8 core SVGs byte-identical
  (`freeze-baseline.log`)
- Freeze diff: added CJK 2,874 chars, added Latin 248 strings — all
  traceable to the translation map (Italian terms cited inside TC notes);
  no core string removed unexplained (`freeze-diff5.log/json`)
- `p8.py compare`: CLEAN — core 150 noted, edition 150 noted,
  missing=[], extra_count=0, uncertain=[], keydiff=[] (`p8-compare5.log`)
- Occlusion audit: 0 flags (selftest OK, 6 planted classes fired)
  (`occlusion5.log`)
- Boxtitle check: 26 titles, 233 body lines, 0 DEFECT/OBSERVE/marginal
  (`boxtitle5.log`)
- Spill sweep: 29 boxes, 103 candidates, 0 SPILL, 103 OBSERVE (`spill5.log`)
- Render under `render.lock.d` (claimed 2026-12-14T19:09:18Z, available
  1,738 MB ≥ 500 MB), released rc=0
- Fonts: Noto Sans/Serif CJK TC only (pdffonts; no SC/JP/KR faces);
  D2 trailing-space + CJK-run advance fix in `svglib.py`; spaced
  cross-script junctions min ink gap 1.197 pt (approx. measure)
- Dates/weekdays verified with `date -d`: 21 Mon … 27 Sun Dec 2026;
  2 Jan 2027 Sat; Sanremo 16–20 Feb 2027
- All 8 cards visually inspected (pre-fix render) + P1/P8 re-inspected
  after fix render; badges and 第N版／共8版 footers present every page
- TO-FILL markers: 11 in text.md, verbatim from core

## Translation scope

Explanation layer natively in Traditional Chinese (Taiwan usage; never
converted from any Simplified source): furniture, band subtitles, box
titles, bridges, glosses, captions+credits, exercise type names and
instructions, answer notes (Italian key terms kept), footer/kicker.
Italian core (articles, headlines, stems, keys, model text, tables,
TO-FILL text) byte-identical. Images: core PD/CC0 set only, unchanged.
ABSTRACT.txt: single line, Traditional Chinese, no ASCII double quotes.

Takeover fixes (build 5): Campioni gloss 參賽歌手 → 成名歌手組 (5 places,
never 冠軍歌手); key 100 entro deadline 日前 → 日止 (inclusive of 31 Dec);
key 75 note restored ancora/最 (書仍是最輕鬆的聖誕禮物).

## TO-FILL (11 printed markers, 7 items, verbatim from core KIT §7)

1. Supercoppa result/scorers/winner (P1) — after 22 Dec evening
2. Dunesday bilancio presenze/incassi (P1+P3) — after 16 Dec opening
3. Serie A MD15 Monday results + standings (P4) — after 14 Dec evening
4. Serie A MD16 results 18–20 Dec (P4) — after 20 Dec
5. Alta Badia (21 Dec) + 3Tre (23 Dec) slalom results (P4)
6. Manovra committee/Camera/Senate vote outcomes (P6) — by 31 Dec
7. Ballando con le Stelle winner, final 19 Dec (P5)

## Proofread

- Round 1 (self, takeover, 2026-12-14): `proofread-round1.md` — 3 fixes
  applied, gates re-run green. NOT FINAL; awaiting independent proofread.
- No insert/commit/push; weekly-direct untouched.
