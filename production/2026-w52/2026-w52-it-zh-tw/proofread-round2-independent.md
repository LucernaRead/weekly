# FINAL — Independent proofread round 2 — 2026-w52-it-zh-tw — 2026-12-14

Verdict: FINAL (full round, zero findings). Italian target, Traditional
Chinese (zh-tw) reader, VOL.9, issue 2026-12-21–2026-12-27. Read-only
except this report; no files modified, nothing published.

## Four SHA (recomputed, match dispatch and KIT)

- text `2026-w52-it-zh-tw.text.md` 47,398 B
  `dbff685246c48535f040d7e2c1ebe69c3ac78a3c942822121438cf518688d705`
- print `La-Lucerna-VOL9-it-zh-tw.pdf` 741,119 B
  `a37adc90e63ed63e7c18479b0096a02351ed7676d7bddfab6befc89e602c8283`
- web `La-Lucerna-VOL9-it-zh-tw.web.pdf` 867,717 B
  `5804736e028aad4ef57f67e5705f5ad33d534ebbf53ef2c7dbba78f7a1e2baad`
- ABSTRACT `ABSTRACT.txt` 335 B
  `e85ddb3302b5a0e1ad2399a23c8d432126b854e60b7d915b652c1285d2871adb`
- Core frozen text 47,151 B
  `ea4a36942ae634ad2b442d0d15a8a26e2c95fb589307e03daf3531b82a97332b`
  (recomputed, match). TO-FILL: 11 markers, same texts in same order
  as core.

## Scope checked

- Full text diff core vs edition: every removed string is explanation
  layer / furniture / caption / answer note (freeze diff removed set
  inspected page by page); Italian articles, headlines, stems, keys,
  tables, model text (95 words, same word sequence) byte-frozen.
  150 exercises continuous (ranges 25–28/52–55/141–144 inline),
  badge counts identical to core (A2/B1/B2 occurrences 52/78/35).
- Explanation layer native Traditional Chinese throughout; simplified-
  only character scan clean; badges and 第N版／共8版 footers in
  Traditional Chinese on all 8 pages; band subtitles, box titles
  (all core box titles present in text.md), instructions, captions
  and credits translated; cited Italian terms retained as terms.
- Spot semantics: Campioni = 成名歌手組 in exactly 5 places (P1 IN
  BREVE, P3 caption, keys 30/38/118), never 參賽歌手/冠軍歌手;
  Big/Giovani kept as proper category names; entro inclusive —
  key 100「12月31日止未通過」, keys 89/125「最遲在12月31日」,
  key 91「最遲在12月16日」; key 75「書仍是最輕鬆的聖誕禮物」
  (ancora/più preserved). Modal/sequence glosses checked in diff.
- Dates/weekdays via `date -d` Europe/Rome: 21 Mon … 27 Sun Dec 2026,
  31 Dec Thu, 2 Jan 2027 Sat, Sanremo 16–20 Feb 2027 — all as printed.
- ABSTRACT: single line, Traditional Chinese, no ASCII double quotes,
  contains masthead, target language, VOL.9, A2–B2, 150 exercises.
- All 8 cards visually inspected page by page: no overflow, overlap,
  footer intrusion, clipped titles or mismatched captions; images
  and credits present (P1/P2/P3/P4/P5/P7/P8), chart values on P6
  match standings (39/34/34/33/32/27/24).

## Mechanical gates (rerun by proofreader)

- `occlusion_audit.py svg`: 0 flags (selftest planted classes fired).
- `boxtitle_check.py`: 26 titles, 233 body lines, 0 DEFECT/OBSERVE/marginal.
- `spill_sweep.py`: 29 boxes, 103 candidates, 0 SPILL, 103 OBSERVE.
- `p8.py compare`: CLEAN — core 150 noted, edition 150 noted,
  missing=[], extra_count=0, uncertain=[], keydiff=[].
- `freeze.py diff`: added CJK 2,874 chars, added Latin 248 strings
  (cited Italian terms inside TC notes); removed set = explanation
  layer only, inspected.
- PDFs: 8 pages each, 1462.5×2025 pt; pdftotext print vs web
  byte-identical plain (48,101 B) and -layout (102,689 B); web has
  real text layer, images JPEG (q80 pipeline per KIT).
- pdffonts print+web: Noto Sans/Serif CJK TC faces only
  (tc/TC), no SC/JP/KR faces; Newsreader + UnifrakturMaguntia for Latin.
- KIT is edition-owned (build 5 table matches recomputed SHA),
  self-proof `proofread-round1.md` and `SYNC-LOG.md` present.

Zero findings this round. FINAL.
