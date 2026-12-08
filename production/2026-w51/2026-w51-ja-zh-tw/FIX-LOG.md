# FIX-LOG — 2026-w51-ja-zh-tw (fan-out from core-ja, 2026-12-07)

Fan-out builder log. The Japanese core (`core-ja`) is FINAL (round-3
independent proofread, 0 issues); this log records only the fan-out
layer: the Traditional-Chinese explanation layer and the build/render
gates for this edition. No Japanese target-language text was changed
except the two W50 zh-tw precedent labels (see fix 0).

## Fix 0 — W50-precedent label conversions (build-time, by design)

- P1 box title `数字で見る今週　数字看本周` → `數字で見る今週　數字看本週`
  (W50 zh-tw precedent: the Chinese half of the mixed label converts).
- P7 next-issue line `来週　下期预告 (VOL.9)` → `來週　下期預告 (VOL.9)`
  (same precedent). The P3 calendar item `23日（水）天皇杯準々決勝（来週）`
  keeps 来週 — it is a Japanese date item, not a Chinese label.
- Footer `Lucerna　日语周报 VOL.8　LUCERNA JAPANESE WEEKLY` →
  `Lucerna　日語週報 VOL.8　正文日語　講解繁體中文`; page line
  `第{n}版／共{total}版` → `第 {n} 版 / 共 {total} 版`; gloss label
  `译注｜` → `譯註｜`. Masthead centre `每周一期` → `每週一期`.
- Footnote `来源与日期见各篇文章，非精确统计` shortened to
  `來源與日期見各篇文章` (W50 precedent).
- `答案见第8版` → `答案見第 8 版` (spaces around the number, W50
  precedent); `对照第N版` keeps `對照第N版` (no spaces, W50 precedent).
- P7 quote page refs keep the core's `第N面` form (W50's `1面`/`第6版`
  mix is inconsistent, not a convention).

## Round-1 self-proofread fixes (2026-12-07, after first build+render)

Found by reading the rendered `.text.md` + the map against the core
with fresh eyes. All four are the same root cause: the map builder's
"kana ⇒ Japanese" test. Chinese explanation strings that quote Japanese
particles (「て」/「ので」) or carry a Japanese head term were wrongly
kept as Japanese and stayed Simplified. Fixed in `build_map.py`
(bridge_convert drops its kana bail-out; errs-note position decides in
3-tuples) and re-applied; map rebuilt from 208 → 212 entries.

1. **P7 A2 bridge gloss stayed Simplified** — `極大 极大` → `極大 極大`.
   The bridge string carries kana (月明かり/見上げる), so the old
   `bridge_convert` kept the whole string, including the Chinese gloss.
2. **P7 error clinic note 2 stayed Simplified** —
   `两个动作要用「て」形连接。` → `兩個動作要用「て」形連接。`
3. **P7 error clinic note 3 stayed Simplified** —
   `い形容词要用「て」形连接。` → `い形容詞要用「て」形連接。`
   (Head term い形容詞 is Japanese; the rest of the note is Chinese.)
4. **P7 error clinic note 4 stayed Simplified** —
   `表示原因时用「ので」连接。` → `表示原因時用「ので」連接。`

Regression guard added: a leak scan (every core literal containing a
Simplified-only character must not survive unchanged in the edition)
now returns 0, and all 20 kanji-only risky keeps were individually
adjudicated (captions, Japanese ex keys, calendar item, errs/quotes
element-0 Japanese sentences, the 4 翻譯 keys covered by their quotes
entries, the manual （開放題，範文如下） entry, f-string parts).
After the fix: SVGs rebuilt (TOTAL 150, no warnings), all gates
re-run green (see WEEKLY-KIT.md §8).

## Build/render notes

- `run_build.py --steps run` in a scratch copy; only the 8 SVGs copied
  into the edition dir. First build 20:47 UTC, rebuild after the
  round-1 fixes (same procedure).
- Render under the shared render lock (heavy contention: it-fr, ja-it,
  it-es, it-en, it-de, ja-es, cascade-en-nl ahead in the queue; 5 s
  polling; lock never touched while held by another agent).
- Print PDF slimmed with the wired `jpeg_passthrough.py` +
  `font_dedup.py` steps (same as `run_build.py`): fat → passthrough →
  dedup, target <1 MB.
- Web PDF via `tools/webpdf.py` (must carry a real text layer).

## Fix 5 — round-2 defects: P1 caption + P3 watermark (2026-12-08)

- Verdict: round-2 independent proofread NOT FINAL, 1 issue (P1 caption);
  plus a second defect round-2 missed (P3 Kiyomizu watermark, verified on
  disk by the coordinator). Both are fan-out regressions against core-ja
  r5/r6 (core fixed both; this edition carried the pre-fix versions — the
  earlier session note claiming this edition "built from fixed core source"
  was WRONG; verified on disk before fixing). Fixed below; no other
  content changed. Follows the ja-pt Fix 5 precedent exactly.

### Fix 5a — P1 cinema caption misdescribed the photo

- Location: `content12.py:122`, `assets/CREDITS.md:6`, P1 caption.
- Defect: facade (exterior) photo captioned `映画館の客席。` ("cinema
  seats"). Core r4 has `映画館の外観。` (core Fix 3).
- Fix: `客席` → `外観` in `content12.py:122` (character-count neutral);
  `assets/CREDITS.md:6` "Cinema auditorium" → "Cinema facade (exterior)"
  to match core. Rebuilt P1 only.
- Verified: text runs `外観` 1× / `客席` 0× in the new p1 SVG, the
  re-exported `.text.md` (line 147), and both PDF text layers; viewed the
  rendered P1 card at 2× — facade photo with caption
  `映画館の外観。『VIVANT』は、全国443館で公開されました。（1面）`
  underneath.

### Fix 5b — P3 Kiyomizu photo watermark still visible

- Location: `assets/kiyomizu-red-house.jpg`, P3 col 3 photo.
- Defect: placed asset was the pre-fix 960×720 file (191,098 B, SHA
  `651cb3de7ee8dedbf8540521de092b2af7c1ec03111f106bf14b3f55c1836e2e`);
  `REDMI NOTE 13 PRO` + `2026.06.18 06:49` legible on the rendered P3
  card at 2× (round-2 §5 missed this — it says P2–P8 clean). Core r6
  fixed this in Fix 4 (crop bottom 52 px at y=668 → 960×668).
- Fix: replaced the placed asset with the exact core r6 cropped file
  (960×668, 189,926 B, SHA
  `4c0b0aced0fc008934e85a0247b26436d5964127341d8da27adcbc0d7266b7e6`,
  SHA verified after copy). Pre-fix file backed up byte-identical to
  `scratch-fix-ja-zh-tw-cascade/kiyomizu-red-house.PREFIX.jpg`
  (SHA `651cb3de…`, cmp clean). Rebuilt P3 only; placement unchanged
  (x=1439.5 y=200 w=422.5 h=290); P3 text diff vs old SVG (excl. data
  URIs): 0 lines; embedded image bytes now hash to `4c0b0ace…`.
- Verified: viewed the rendered P3 photo at 2× (full photo + bottom
  strip) — no watermark text anywhere; temple composition intact. The
  pre-fix asset's bottom strip is kept in the scratch dir as a control
  ("REDMI NOTE 13 PRO" + "2026.06.18 06:49" clearly legible there).

### Rebuild + gates (all re-run after the fixes)

- Scratch-copy `run.py` (`run_build.py --steps run`): TOTAL 150,
  HEAD/FLOW/BOXTITLE 0; only p1 and p3 SVGs changed (hashes in
  `scratch-fix-ja-zh-tw-cascade/svg-hashes-before.txt` /
  `svg-hashes-after.txt`); P1 text diff is exactly one run
  (客席 → 外観); P3 text diff is 0 lines.
- Render under the render lock (claimed 05:29:03Z, 948 MB available):
  raw print 14,955,225 B → jpeg_passthrough (A4 150 PPI) 9,778,622 B →
  font_dedup 988,564 B (<1 MB); web PDF 2,735,065 B, 49,854 text bytes.
- `.text.md` re-exported from the build sources (same method as the
  shipped file; run against the run_build scratch copy, never in the
  edition dir): 52,063 B — diff vs the shipped file is exactly one line,
  the P1 caption. (An SVG-dump export was tried first and discarded: it
  changes the documented source-export format.)
- Text byte-identical: raw vs slimmed print (plain + layout) and print
  vs web (plain + layout), 49,854 B each.
- Gates (`gates_fix_zh_tw.py`, adapted from the ja-pt fix gates; P8
  baseline now measured from the P8 SVG `<text y>`, NOT PyMuPDF
  line-bbox bottom): 17/17 PASS — run_log_clean, p8_extract 150/150,
  p8_compare CLEAN keydiff=[137,138,139,140], p8_keydist 64
  (A24/B23/C17), freeze_repro 8/8, print_web_text posdiff=0 msdiff=0,
  pdftotext_identical 49,854 B, p8_fontsize min 9.98 pt, p8_chips = core,
  s11_svg, spill 0, occlusion 0 (0 new vs core), boxtitle 0 DEFECT,
  ja_core_checks rc=0, ja_core_bandscan rc=0.
- Freeze diff adjudicated (see `scratch-fix-ja-zh-tw-cascade/gates/`):
  Latin added 0 (unexpected 0); added CJK is the Traditional
  explanation layer only (same adjudication as KIT §8); `客席` 0× in the
  diff.
- P8 true last baseline (SVG `<text y>`, footer y=2624 excluded):
  y=2381.3 (#150), deepest y=2514.9 (keys 38, 115) — identical to the
  round-2 measurement, 45.1 px inside the 2560 guide.
- D2: junction scan re-run, byte-identical to the builder's log
  (2,012 junctions, swallowed spaces 0) — the fix changed no junction.
  D3: 2,367 junctions; 804 AT-RISK + 42 TOUCHING raw model flags,
  0 COLLAPSED-risk (same pessimistic family as ja-pt's 613; top line P7
  y=1292.5 identical); the only fix-related line is P1 y=2252, now
  reading `映画館の外観。『` → `VIVANT` (raqm 1.0 / mid 1.0, same as the
  ja-pt prediction).
- ABSTRACT.txt checked on disk: Traditional Chinese, practice-framed
  ("以150道A2–B2練習讀日語"), 299 B, SHA unchanged
  (`2d0fe442…`) — round-2 §6 confirmed, no rewrite needed.
- Final SHAs: print
  `b7cc5827748aa6992c1c590eec4f295fb6767e0fd936b3e9cbc805281d358118`
  (988,564 B); web
  `22d240f56c34dc6284217fc23904651d341c0cc1910c672d5a75d61b1ec5512c`
  (2,735,065 B); `.text.md`
  `fe7251a6a6fded3d657e7145029aec5cbacefef81501ab9c3250ce7d89550922`
  (52,063 B); ABSTRACT.txt `2d0fe44233d1e66fa65c6afb5bf8ed8e20cba701611bd5de1884f984275c29dd`
  (299 B, unchanged).
- No commit, no push, no git/index.json/covers touched. A fresh
  independent round-3 proofread is still to come.

## Builder self-check (NOT the independent round — builder round, 2026-12-08)

- Read the rebuilt P1 + P3 cards at 2× (crops in
  `scratch-fix-ja-zh-tw-cascade/qc-crops/`): P1 caption 外観 under the
  facade photo, credit line intact; P3 Kiyomizu photo full-frame clean,
  bottom strip watermark-free, placement unchanged.
- Read the rebuilt P1 + P3 SVGs: P1 exactly one text run changed;
  P3 zero text changes, embedded image hash `4c0b0ace…`.
- Gates + SHA table above; ABSTRACT verified Traditional/practice-framed.
- This self-check is the builder's own verification only. It does NOT
  replace the fresh independent round-3 proofread, which the coordinator
  dispatches separately.
