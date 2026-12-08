# proofread-round3.md — W51 ja-ko (Korean reader edition)

Self-proofread after the core-fix cascade (caption + Kiyomizu watermark),
done from scratch on the re-rendered product. I read `WEEKLY-KIT.md`,
`FIX-LOG.md`, `proofread-round1.md` and `proofread-round2.md` first, then
verified every claim myself against the rendered cards, SVGs, PDFs and
fresh sources — I did not trust them. Date: 2026-12-07. Scratch:
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-cascade-ja-ko-dec07/`.

## 1. The cascade fixes — both verified on the rendered product

### Fix A — P1 caption: `映画館の客席` → `映画館の外観` (round-2 Issue 1, now fixed)

- Rendered P1 card, viewed: the caption under the lead photo reads
  `映画館の外観。『VIVANT』は、全国443館で公開されました。（1面）`
  with credit `写真：Renhour48 — CC0（Wikimedia Commons）`.
- The photo is the pink-stone EXTERIOR facade of the Opéra cinema,
  Reims (arched windows, balconies, sky) — `外観` is correct, `客席`
  (auditorium seats) was wrong. Caption now matches the photo.
- Text-layer counts (both PDFs, print and web): `映画館の外観` 1×,
  `客席` 0×. All 8 SVGs: `客席` 0×. `content12.py:122` and
  `assets/CREDITS.md` now read "Cinema facade (exterior)".
- `.text.md` line 378 re-exported from the new SVGs and now reads
  `映画館の外観。『` (SHA changed, size unchanged 57,030 B — the
  change is character-count neutral, 客席 → 外観).

### Fix B — P3 Kiyomizu watermark GONE

- Rendered P3 card, viewed at full size and at 2× (photo region
  x=1439.5 y=200 w=422.5 h=290, plus a dedicated 2× bottom-strip
  crop): the vermilion temple building is intact and there is NO
  "REDMI NOTE 13 PRO", NO "2026.06.18 06:49", NO watermark remnant
  anywhere in the photo. Bottom edge is clean photo content
  (pillars, lattice, white wall).
- Placed asset is the cropped version: `assets/kiyomizu-red-house.jpg`
  960×668, SHA-256
  `4c0b0aced0fc008934e85a0247b26436d5964127341d8da27adcbc0d7266b7e6`
  (was 960×720 `651cb3de…`). Placement unchanged (x=1439.5 y=200
  w=422.5 h=290); the p3 SVG text is byte-identical to the old one
  apart from the embedded image bytes.

## 2. All 8 cards read visually (no issues)

- **P1 表紙**: masthead, VIVANT lead, geminids box, trend list,
  "数字で見る今週", quiz Q7–Q10, footer `제 1 면 / 총 8 면` — clean,
  no overlap or clipping.
- **P2 くらし**: 年末のお金と宝くじ, 12月のことば boxes, Q11–Q28 —
  clean.
- **P3 ぶんか**: 今年の漢字と紅白, calendar, Q29–Q46, TO-FILL ×2
  left blank — clean; photo verified above.
- **P4 スポーツ**: 高校駅伝とJ1, 卓球, Q47–Q64, TO-FILL ×1 left
  blank — clean. Spot-check: Q50 卓球決勝 1-8 → C ✓; Q51 J1第20節
  10試合 → A ✓.
- **P5 若者・エンタメ**: M-1決勝, マッシュル, Q65–Q82, TO-FILL ×1
  left blank — clean. Microphone photo + caption correct.
- **P6 深読み**: 日銀、利上げへ, chart bars (58億円 / 55.2億円)
  with labels clear of the bars, Q83–Q100, TO-FILL ×1 left blank —
  clean.
- **P7 ことば**: A2/B1/B2 columns, Q101–Q112, まちがい診療所,
  今週のフレーズ, 来週 (VOL.9) — clean. Spot-check: Q101 流星群 →
  A ✓; Q105 りくりゅう = フィギュアスケートのペア → C ✓.
- **P8 テストと答え**: Q113–Q150, answers 1–150 all present,
  model essay 166字, Tokyo Tower photo + caption — clean.
  Week-chronicle keys spot-checked at 2×: 113 A (12/14 月), 114 B
  (12/16 水), 115 A (12/17 木), 116 B (12/18 金), 117 A (12/19 土),
  118 B (12/20 日) — all match the 2026 calendar (Dec 14 is Monday).
  E-note uniformity (FIX-LOG Fix 1) still holds: 137 `1면 참조`,
  138 `3면 참조`, 139 `4면 참조`, 140 `7면 참조`. J1 note (Fix 2)
  still reads `J1 20라운드 …`.

## 3. SHA / size verification (new build)

| file | SHA-256 | bytes |
|---|---|---|
| `Lucerna-VOL8-JA-KO.pdf` (print) | `fefd4f96c87431a01db9dcb24d66bf009f2eaefe76b40d06f74005b6b18164cf` | 870,814 (< 1 MB ✓) |
| `Lucerna-VOL8-JA-KO-web.pdf` (web) | `a662f32f7ad0cdcc531871e7a259facf9af73e6ea8b999e71350db44bb40f2c2` | 2,546,898 (< 7 MB ✓) |
| `2026-w51-ja-ko.text.md` | `6a44fcb001a088ece9f21d379f27352896c918f4992948cb20f99b556502d979` | 57,030 |
| `ABSTRACT.txt` | `4227d40a002bf4cd63afba0fc14067d03a68c8a30d2b9fb7e88e54f934509e9d` | 241 (unchanged) |

Old → new: print `7ab0a0ba…` 872,561 B → `fefd4f96…` 870,814 B;
web `4993d436…` 2,559,738 B → `a662f32f…` 2,546,898 B.

## 4. Gates (re-run after the cascade re-render, log `scratch-cascade-ja-ko-dec07/gates-cascade-run1.log`)

- run.py TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- freeze repro 8/8; freeze diff vs core unchanged from build-3
  adjudication (CJK added 3226, Latin added 25); the caption
  divergence is gone — `客席`/`外観` no longer appear in the diff.
- p8 extract 150/150; p8 compare CLEAN, keydiff [137, 138, 139, 140]
  (E translation stems, expected); key distribution 64 single-letter
  A24/B23/C17.
- print/web text: 8/8 pages posdiff=0 msdiff=0; pdftotext
  byte-identical, 52,602 B each.
- P8 answer-zone min font 9.98 pt (median 9.98 pt, 850 spans).
- **P8 true last baseline y=2514.9** (PDF span origin 2514.9 AND SVG
  `<text y>` 2514.9, agreeing exactly; footer at y=2624 excluded),
  inside the 2560 guide. (Core r5 value: 2514.92.)
- P8 level chips core = edition {A2: 9, B1: 24, B2: 2}.
- §1.1 SVG audit clean (off-palette {}, VOL.8=10 = core, paper_fills=8).
- spill 0 SPILL; occlusion 0 flags (core 0, NEW vs core 0);
  boxtitle 0 DEFECT (51 titles, 587 body lines); ja-core-checks
  (8 golden phrases, KINSOKU []) and ja-core-bandscan (collisions ok ok) pass.

## 5. Issues found (0)

None. The two cascade fixes are verified on the rendered cards, all
8 cards read clean, all gates pass, and the only changes vs the
round-2 build are the two intended fixes (content12.py caption line,
kiyomizu asset + CREDITS.md line, p1/p3 SVGs, re-rendered PDFs/cards,
re-exported text.md).

**Verdict: FINAL — 0 issues.**
