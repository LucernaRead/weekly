# Self-proofread — W51 zh-tw-ko build 7 (冬至 fix)

Date: 2026-12-08. Fix agent: fix-zh-tw-ko-dongzhi-dec08-completion.
Scope: build 7 = build 6 + the single P7 teaser date fix
(`content7.py:141`: 冬至12月21日 → 冬至12月22日). Only the P7 SVG
changed (p7 `fa6611d7…` → `17badd9b…`); all other SVGs byte-identical
to build 6. No other source touched. A FRESH independent proofread
follows — this self-proofread does NOT self-certify FINAL.

## The fix, verified in the rendered product

- Source: `content7.py:141` reads
  「下週：冬至12月22日、平安夜8年最大滿月12月24日、HBL複賽後續，
  還有你們的來信和第8版最佳作文。下週見！」
- P7 card (viewed): the VOL.9 teaser strip at the foot of the page
  renders 「下週：冬至12月22日、平安夜8年最大滿月12月24日、
  HBL複賽後續，還有你們的來信和第8版最佳作文。下週見！」 —
  correct date, no overflow, no overlap, footer clear.
- Print PDF text layer (`pdftotext -layout`): 冬至12月22日 ×1,
  冬至12月21日 ×0, 平安夜…12月24日 ×1 (line 718).
  Web PDF text layer: identical counts. Print/web text byte-identical
  (98,932 bytes each).
- Text export: the teaser is stored per-character in the SVG, so the
  export lists the nodes in order — 下週：冬至 / 12 / 月 / 22 /
  日、平安夜 / 8 / 年最大滿月 / 12 / 月 / 24 — date 22, and
  12月21日 ×0 anywhere in the file. The joined string cannot appear
  in the export by construction; this is the export format, not a
  defect.
- P7 SVG joined text: 冬至12月22日 ×1, 冬至12月21日 ×0,
  平安夜8年最大滿月12月24日 ×1.

## All 8 cards viewed (build-7 render, `cards/*.png`)

- P1: masthead, lead, rail boxes, Q1–10 — in frame, no overflow.
- P2: warm-winter / LINE / 健康幣 / 50嵐 articles, rain photo,
  weather box still （待補） (TO-FILL, pending CWA forecast),
  Q11–28 — clean.
- P3: Dune/Avengers, Monet (caption now reads Art Institute of
  Chicago, not Fubon), concerts, Q29–46 — clean.
- P4: marathon, basketball, HBL, WTT, timeline chart (dots exact),
  Q47–64 — clean. The「到27日也在新竹。」line at the top of col 3
  is the HBL paragraph continuing from col 2, not a defect.
- P5: Wrapped / blueberry / anime / 工展會 / lucky bag — 福袋
  12月9日開賣 and 孤獨搖滾 11月13日起 both correct (cascade fix
  intact), Q65–82 — clean.
- P6: deep read, timeline chart, Q83–100 — clean.
- P7: see above — 0 issues. Error clinic, sentence frame, readers'
  corner, 8 quotes all render as in build 6.
- P8: all 150 questions + keys in page order, writing strip +
  140-char model answer, notes photo — clean, no footer intrusion.
  Key 52 re-verified at glyph level in BOTH PDFs: `WTT 홍콩` ×1,
  `WTT홍콩` ×0, gap 2.37 pt (T ink ends 463.2 pt, 홍 starts
  465.6 pt) — the D2 fix holds in build 7.

## Result

**0 issues.** Build 7 is ready for independent proofread round 3.
