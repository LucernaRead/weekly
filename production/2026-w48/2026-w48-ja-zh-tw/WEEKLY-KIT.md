# WEEKLY-KIT — 2026-W48 ja-zh-tw (Traditional Chinese explanations)

## 1. Identity

- Slug: `2026-w48-ja-zh-tw` — Japanese target text, Traditional Chinese
  explanation layer.
- Issue: 2026-11-23..2026-11-29, VOL.5, 8 pages, 150 exercises.
- Levels: A2 48 / B1 73 / B2 29. Pages: 10/18/18/18/18/18/12/38.
- Types: fill-in 50, multiple choice 51, matching 12, sentence building 8,
  true/false 11, cloze 13, translation 4, writing 1. Model text 172 chars.
- Source: `production/2026-w48/core-ja/` (proofread-final, second independent
  round zero findings). Target-language text frozen; only the explanation
  layer rewritten in Traditional Chinese. Core PDFs verified by SHA before
  starting (print `0b70bd49…`, web `bd44f1cf…`, manuscript `66b7bd89…`).
- Traditional Chinese style (verified against W47 issued ja-zh-tw): Chinese
  gloss segments convert fully to Traditional via OpenCC s2t; Japanese
  headwords keep their Japanese form (勤労感謝, 千秋楽, 波乱, 黄葉, 気温,
  写真); 大之里 keeps 里 (NOT 裡); standard Traditional 為 (not OpenCC's
  variant 爲); P7 golden-phrase glosses keep 星期 (W47 precedent);
  歌川國芳 kept s2t (credit line is explanation layer, not frozen text —
  the frozen P7 caption keeps 歌川国芳). Gloss prefix `譯註｜`.
  Footer `Lucerna　日語週報 VOL.5　正文日語　講解繁體中文`;
  page line `第 {n} 版 / 共 {total} 版`. svglib `_D5_READER = "cjk"`
  (W47 ja-zh-tw precedent). `判断对错` → `判斷對錯` (W47 reuse).

## 2. Build

- Mechanism: `scratch-fanout-ja/classify48.py` + `apply48.py` +
  `map-zh-tw.json` (222 keys: 90 reused from W47 map-zh-tw, 132 fresh) +
  `gates_ja.py` (11 gates).
- All 82 v1-overlap + 6 ADD reuse values verified clean side-by-side vs. en
  (`/tmp/zhtw-reuse.txt`); `第5面` was absent from W47 map-zh-tw,
  translated fresh as `5面`. P8 answers header + `ノミネート 提名` came
  via W47 reuse (both verified correct Traditional — 提名 is the
  Traditional form too). `（开放题，范文如下）` → `（開放題，範文如下）`
  (correct); `写作` → `寫作` (correct); `来源与日期见各篇文章，非精确统计`
  → `來源與日期見各篇文章` (W47 dropped the tail — reuse as-is).
  Disclosure written fresh WITHOUT W47's added invitation sentence
  (`請把你的日語來信寄來！` not carried to W48).
- OVERRIDE_ZH_TW (1): P8 #99 shortened from
  `圖表是根據日本氣象株式會社11月4日預報製作的真實數據，不是練習數據`
  (34 chars, wraps with orphan `數據` on line 2) to
  `圖表是日本氣象株式會社11月4日預報的真實數據，不是練習數據`
  (30 chars, measured 1 line with `svglib.wrap` before applying).
  E key 139 reuse is a full sentence
  (`流行語提名在11月5日發表。`, 14 chars — 1 line, no override needed);
  E key 140 stays a full sentence at 2 lines, no collision.
  Fixed-box strings measured with `svglib.wrap` before applying:
  P1 word-box gloss and all four P2 strip glosses 1 line.
- `run.py` exit 0, zero FLOW OVERFLOW / HEAD TOO WIDE, TOTAL 150,
  P8-keys ends y=2351 (first build).
- Render: `render.py` (print PDF) + `tools/webpdf.py` (web PDF), under the
  W48 render lock; lock released immediately after. Lock acquired
  22:23:37 UTC 2026-11-16 (first attempt; holder before was fanout-en-de);
  owner.txt written in the lock dir at acquisition per the coordinator's
  2026-11-16 rule update; **available memory at render start: 731 MB**
  (new ≥500 MB gate; de/ko measurements behind the rule change).
  NOTE: with owner.txt inside the lock dir, plain `rmdir` fails
  ("Directory not empty") — release is `rm <lock>/owner.txt && rmdir
  <lock>` (own owner.txt only). Lock released 22:24:42 UTC.
- Reproduction: copy `core-ja` whole, run `apply48.py zh-tw`, run `run.py`,
  render under the lock, export `export_textmd48.py`.
- NOTE: re-running `apply48.py` re-copies core-ja over the edition dir and
  deletes `WEEKLY-KIT.md` — rewrite the KIT after the final apply.
- Gate fix during this build: `gates_ja.py` p8_compare expected keydiff
  [137, 138, 139, 140] but zh-tw returned [137, 139, 140]. Verified
  correct, not a defect: E key 138's Traditional translation
  (`黑色星期五是11月27日。`) is character-identical to the Simplified
  core answer because the sentence contains no simplified-only character.
  The gate now expects [137, 139, 140] for zh-tw (all other readers still
  expect [137, 138, 139, 140]).

## 3. Contents (same as core-ja)

- P1 lead: Labour Thanksgiving Day + Black Friday; sumo 4 at 8–1 after day 9;
  leaves moving to Tokyo. P2 Labour Thanksgiving + long weekend. P3 Black
  Friday + harvest. P4 sumo through day 9. P5 30 buzzwords + autumn leaves.
  P6 deep read: leaf season moves to Tokyo (chart 4/6/7/13/21 days).
  P7 language focus (3 levels, 3 themes) + error clinic + readers' corner
  (editor's sample + merged Traditional disclosure, VOL.6 promise).
  P8 test + answers, writing topic 『私の11月の3連休』.
- Trend sources, images, captions: unchanged from core-ja (see core KIT §3, §6).

## 4. Findings fixed during this build (self-check)

1. P8 #99 note wrapped with orphan `數據` on line 2 (see §2 OVERRIDE_ZH_TW).
   Shortened before the build; no other findings — first build was
   otherwise clean: no overflow, no P8 shortening round needed, P2 strip
   clean from the start.

## 5. Gates (final run, zh-tw-gates-final.log) — ALL OK

- occlusion 0 flags, selftest True.
- p8 extract 150/150; p8 compare CLEAN, keydiff exactly [137, 139, 140]
  (zh-tw expectation, see §2 gate fix).
- freeze repro 8/8 (direct sha256); freeze diff CJK added 980
  (7× U+3000 footer-separator artifact + Traditional reader-language text),
  simplified-only violations 0.
- ja checks: golden phrases BARE 2× each (8/8), kinsoku 0, chart rects
  1544/160, 1594/240, 1644/280, 1694/520, 1744/840.
- text layers print/web: 8/8 pages, 2365/2365 words, multiset-diff 0.
- P8 answer-zone min font 9.975pt (spans 811, CJK per-word runs).
- P8 chips core = edition {A2 9, B1 22, B2 4}.
- §1.1 audit: paper #fbfaf6 8×, VOL.5, no old gold/brick, no `·` in footer;
  VOL.4 occurs once, only as the frozen P4 body reference 前号（VOL.4）.
- leftover_zh: 0 marker chars in build sources + text.md.
- Visual: all 8 cards viewed from the print PDF; zero findings.
  P1 word box 1 line (`勤労感謝＝ 11月23日，向勞動者說謝謝的節日。`);
  P2 strip all four glosses 1 line inside their boxes
  (`向勞動者說謝謝`; `週六、週日加假日的三天假期`;
  `美國11月的節日`; `感恩節次日的大減價`); P7 clinic note 2 in
  Traditional (`「ました」後面不要再加「です」。`, 1 line);
  P7 B1 word list `ノミネート 提名` (correct Traditional);
  P8 header in Traditional
  (`答え　參考答案 — 按版面分頁排列，找到題號即可`);
  E keys 137–140 Traditional; 150 ✓ model text.
- Self-read: full `2026-w48-ja-zh-tw.text.md` (4248 lines, CJK per-word
  <text> runs) read; zero remaining findings. All 150 answers present,
  keys 113–150 re-verified via p8 compare CLEAN.
- Residual Chinese sweep: 0 simplified-only markers in text.md and in all
  content files (OpenCC-derived gate set). `提名` occurs 9× in text.md —
  all legitimate Traditional uses (提名 is the Traditional form too:
  P5/P7/P8 `提名30詞`, `提名在11月5日發表`, `提名＝被選為候選`,
  `ノミネート 提名`), NOT leftover simplified text.

## 6. Artifacts

- Print PDF `Lucerna-VOL5-JA-ZH-TW.pdf`: 22,089,358 bytes,
  SHA-256 `6d7082baeb1e68ee728b542cbca725241bd7c25a9231b8285a9ad01f62962077`.
- Web PDF `Lucerna-VOL5-JA-ZH-TW-web.pdf`: 3,564,329 bytes,
  SHA-256 `e6ffc34a603126a25b00244b07d7962c9f95be858de56efc31cc4bdfdd141ae1`.
- Text `2026-w48-ja-zh-tw.text.md`: 48,650 bytes,
  SHA-256 `800add0e8790213d910e4b9ee78ec8fa2e868d67df8109894f211bbb049050bd`.
- ABSTRACT.txt (Traditional Chinese, one line): see file in edition dir.

## 7. Proofread record

- Core-ja: second independent round, zero findings (PROOF-NOTES.md).
- This edition: builder self-check zero findings after fix 1 above.
- Independent proofread: pending coordinator assignment.
