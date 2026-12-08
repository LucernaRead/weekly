# proofread-round4.md — W51 ja-ko (Korean reader edition)

Independent proofread (round 4). I did NOT build, fix, or cascade this
edition. Every claim below was verified by me against the rendered
product, the SVGs, the PDFs, and core-ja r5 — I did not trust the
round-3 report, the FIX-LOG, or the cascade log. Date: 2026-12-07.
Scratch:
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ja-ko-r4-dec07/`.

## 1. SHA / size verification (on disk, measured by me)

| file | SHA-256 | bytes | claim |
|---|---|---|---|
| `Lucerna-VOL8-JA-KO.pdf` (print) | `fefd4f96c87431a01db9dcb24d66bf009f2eaefe76b40d06f74005b6b18164cf` | 870,814 (< 1 MB) | match |
| `Lucerna-VOL8-JA-KO-web.pdf` (web) | `a662f32f7ad0cdcc531871e7a259facf9af73e6ea8b999e71350db44bb40f2c2` | 2,546,898 (< 7 MB) | match |
| `2026-w51-ja-ko.text.md` | `6a44fcb001a088ece9f21d379f27352896c918f4992948cb20f99b556502d979` | 57,030 (6101 lines) | match |
| `ABSTRACT.txt` | `4227d40a002bf4cd63afba0fc14067d03a68c8a30d2b9fb7e88e54f934509e9d` | 241 | unchanged |

Core-ja source verified as the claimed r7 FINAL: print PDF SHA
`1c5d6e60350f0652275f269232ced38d27e68f2ab8e9252f9fb3c641b76c1b2c`
(930,374 B), web PDF SHA `989f5da1…` (2,626,490 B). Core itself
already carries both fixes (core p1 `外観` 1× / `客席` 0×; core
kiyomizu asset 960×668 SHA `4c0b0ace…`), so the cascade source is
consistent with the claimed fixes.

## 2. Fix A — P1 caption, verified on the rendered card

- Viewed the rendered P1 card and a 2× crop of the photo + caption
  region (`p1-caption-2x.png` in scratch): the photo is the pink-stone
  EXTERIOR facade of the Opéra cinema, Reims, and the caption under
  it reads `映画館の外観。『VIVANT』は、全国443館で公開されました。（1面）`
  with credit `写真：Renhour48 — CC0（Wikimedia Commons）`. `外観`
  is correct for this photo; `客席` was wrong.
- Counts measured by me: `外観` 1× / `客席` 0× in `p1-hyoushi.svg`,
  in `.text.md:378`, and in BOTH PDF text layers (print and web).
  `客席` 0× in all 8 SVGs. `content12.py:122` reads
  `映画館の外観。『VIVANT』は、全国443館で公開されました。（1面）`;
  `assets/CREDITS.md` reads "Cinema facade (exterior)".
- (An earlier glance at the small P1 render made the middle column
  look like it read "全国443館で公す" — a 2× crop
  `p1-midcol-2x.png` plus the SVG text confirmed the real text is
  the Geminids paragraph "今夜は、ふたご座流星群の極大です。…";
  the "公す" was the cut edge of the adjacent column. No defect.)

## 3. Fix B — P3 Kiyomizu watermark GONE, verified on the rendered card

- Viewed the rendered P3 card and 2× crops of the photo
  (`p3-photo-2x.png`, full photo; `p3-photo-bottom-2x.png`,
  bottom strip): the vermilion temple building is intact and there
  is NO "REDMI NOTE 13 PRO", NO "2026.06.18 06:49", NO watermark
  remnant anywhere. Bottom edge is clean photo content (pillars,
  lattice, white wall). The small text visible at the very bottom
  of the bottom-strip crop is the photo's caption line below the
  photo, not a watermark.
- Placed asset verified: `assets/kiyomizu-red-house.jpg` 960×668,
  SHA-256
  `4c0b0aced0fc008934e85a0247b26436d5964127341d8da27adcbc0d7266b7e6`
  (matches the claim and the core asset). Placement unchanged
  (x=1439.5 y=200 w=422.5 h=290).
- Print-PDF image check at A4/150 PPI: `pdfimages -list` shows the
  edition print PDF's 4 embedded JPEGs are identical to core's
  (P1 553×369 57.5K, P3 269×187 13.5K, P5 278×184 6063B,
  P8 268×202 13.9K). Rendered both print PDFs at 150 DPI and
  compared the P1 and P3 photo regions pixel-for-pixel against
  core: max abs diff 0, mean 0.0 — zero visible degradation.

## 4. All 8 cards read visually (no issues)

- **P1 表紙**: masthead, VIVANT lead, Geminids box, trend list,
  "数字で見る今週", quiz Q7–Q10, footer `제 1 면 / 총 8 면` —
  clean, no overlap or clipping. Pairing badge visible in footer:
  `Lucerna 일본어 주간지 VOL.8 텍스트는 일본어 해설은 한국어`.
- **P2 くらし**: 年末のお金と宝くじ, 12月のことば boxes, Q11–Q28 —
  clean.
- **P3 ぶんか**: 今年の漢字と紅白, calendar, Q29–Q46, TO-FILL ×2
  left blank — clean; photo verified above.
- **P4 スポーツ**: 高校駅伝とJ1, 卓球, Q47–Q64, TO-FILL ×1 left
  blank — clean.
- **P5 若者・エンタメ**: M-1決勝, マッシュル, Q65–Q82, TO-FILL ×1
  left blank — clean. Microphone photo + caption correct.
- **P6 深読み**: 日銀、利上げへ, chart bars (58億円 / 55.2億円)
  with labels clear of the bars, Q83–Q100, TO-FILL ×1 left
  blank — clean.
- **P7 ことば**: A2/B1/B2 columns, Q101–Q112, まちがい診療所,
  今週のフレーズ, 来週 (VOL.9) — clean. Note: `今週のフレーム`
  (sentence-frame box) and `今週のフレーズ` (phrase section) are
  BOTH in core-ja too (1× each) — two different, intentional
  sections, not a typo.
- **P8 テストと答え**: Q113–Q150, answers 1–150 all present,
  model essay 166字 (counted: 166 chars excluding the `例：`
  label; identical text in core), Tokyo Tower photo + caption —
  clean.
- **P8 true last baseline y=2514.9** (PDF span origin 2514.9 AND
  SVG `<text y>` 2514.9, agreeing exactly; footer at y=2624
  excluded), inside the 2560 guide. Core r5 value: 2514.92.

## 5. Fact check against core-ja r5 (fresh, by me)

- **Weekday/date pairings** — every date+weekday stated in the
  edition checked with `date -d` (Asia/Tokyo): 12/14 月, 12/16 水,
  12/17 木, 12/18 金, 12/19 土, 12/20 日, 12/23 水, 12/24 木,
  12/25 金, 12/31 木, 12/4 金, 12/9 水, 12/12 土, 12/3 木,
  12/7 月, 11/30 月, 12/6 日, 12/1 火, 11/29 日, 11/3 火,
  11/4 水, 11/24 火, 12/27 日, 2027-03-19 金, 2027-01-09 土.
  All correct. Week-chronicle keys Q113–Q120 (A/B/A/B/A/B/A/B)
  match the 2026 calendar.
- **Korean restatements** — spot-checked 60+ answer keys from the
  fresh p8 extract against the articles: Q31 42組 (20+21+1), Q50
  卓球 1-8 C, Q51 J1 10試合 A, Q53 21.0975, Q54 42.195, Q55 29年,
  Q56 12/16, Q60 神戸–横浜FM B, Q61–Q64 ×○○×, Q65–Q69
  C/A/B/C/A, Q70–Q74 3/18時30分/15時/16名/100万, Q75–Q78 ○××,
  Q83–Q87 B/C/A/B/C, Q88–Q92 58/55.2/2.8/193.6/136, Q93 4位,
  Q94 12/6, Q95 11/30, Q96 1.25%, Q97 7月, Q98–Q100 ×○○,
  Q101 A, Q103 A, Q105 C, Q109 B, Q111 C, Q121–Q132 all match.
  Two apparent mismatches on first pass were my own expectation
  errors, verified correct in the edition: Q97 asks the MONTH
  (7月, key `7` — I first expected 24); Q127 asks the POST-hike
  rate (1.5%, key `A` — I first expected the current 1.25%).
- **Fix 1 (P8 E-note `1면 참조`)** — present: print text
  `137. VIVANT는 개봉 3일 만에 흥행 수입 58억 엔을 넘었어요. — 1면 참조`;
  138 `3면 참조`, 139 `4면 참조`, 140 `7면 참조`. All four E
  notes uniform `N면 참조`.
- **Fix 2 (J1 note)** — present: `60. B — J1 20라운드 빅 매치는 고베 대 요코하마 FM이에요`
  and `117. A — J1 20라운드는 12월 19일(토요일)`.
- **Korean layer** — 해설 boxes contain no unexpected Latin
  (checked all 해설 lines; only proper nouns VIVANT/M-1/J1/LA/FM
  and units). Zero Simplified-Chinese residue in `.text.md`
  (这/发/为/说/读 all 0×; the 22 国 hits are normal Japanese
  全国/中国/国会). Explanations are Korean with Japanese term
  glosses, as designed.
- **Freeze diff adjudication (my own run)** — CJK added 3226,
  Latin added 25, same as claimed. All 25 Latin additions are
  expected proper nouns/units already in the Japanese content
  (J1, M-1, VOL.9, km, FM, LA) appearing in Korean answer
  notes. The caption divergence is gone — `客席`/`外観` do not
  appear in the diff.

## 6. Gates (re-run by me, log `gates-r4.log`, script `gates_r4.py`)

`tools/venv/bin/python` only; no re-render, so no render lock was
needed (freeze repro re-runs `run.py` in scratch only).

- run.py TOTAL 150 (A2 48 / B1 75 / B2 27), 0 FLOW OVERFLOW /
  HEAD TOO WIDE / BOX TITLE TOO WIDE.
- freeze repro 8/8; freeze diff CJK 3226 / Latin 25 (adjudicated
  above).
- p8 extract 150/150; p8 compare CLEAN, keydiff [137, 138, 139,
  140] (E translation stems, expected); key distribution 64
  single-letter A24/B23/C17.
- print/web text: 8/8 pages posdiff=0 msdiff=0; pdftotext
  byte-identical, 52,602 B each.
- P8 answer-zone min font 9.98 pt (median 9.98 pt, 850 spans).
- P8 level chips core = edition {A2: 9, B1: 24, B2: 2}.
- §1.1 SVG audit clean (off-palette {}, VOL.8=10 = core,
  paper_fills=8).
- spill 0 SPILL; occlusion 0 flags (core 0, NEW vs core 0);
  boxtitle 0 DEFECT (51 titles, 587 body lines); ja-core-checks
  (8 golden phrases, KINSOKU []) and ja-core-bandscan
  (collisions ok ok) pass.
- OVERALL: ALL PASS.

## 7. Reader-facing checks

- 150 exercises; all 150 answers present in `.text.md` (150
  `N. ` markers, no duplicates) and in the P8 key.
- ABSTRACT.txt is a single Korean line, 241 B, no week number or
  language code; its "Lucerna 일본어 주간지 VOL.8" opening
  matches the ja-en / ja-fr sibling abstracts verbatim in form.
  No frontmatter title file exists in the production dir yet
  (written at insert time); the P1 headline is the VIVANT story,
  no masthead name in it.
- No internal labels / week numbers / language codes in visible
  text (checked all `<text>` contents and the PDF text layer:
  `2026-w51` 0, `ja-ko` 0, `W51` 0, `SOP` 0, `lint` 0; the
  raw-SVG grep hits for W51/SOP were inside base64 JPEG data,
  not text). TO-FILL ×5 is visible text but is the established
  placeholder convention, identical in core-ja r5 (5×) — pending
  content slots (kanji result, Kōhaku songs, ekiden winner,
  M-1 winner, BOJ decision), not a fan-out defect.
- Pairing badge visible on P1 (footer + masthead line).
  Explanations fully in Korean (see §5).

## 8. Issues found (0)

None. Both cascade fixes are verified on the rendered cards, all
8 cards read clean, all gates pass on my independent re-run, and
the fact check against core-ja r5 holds, including the two
first-glance mismatches which turned out to be my own expectation
errors, not edition errors.

**Verdict: FINAL — 0 issues.**
