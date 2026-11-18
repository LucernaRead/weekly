# WEEKLY-KIT — 2026-W48 zh-tw-ja (Japanese explanations)

## 1. Identity

- Slug: `2026-w48-zh-tw-ja` — Traditional Chinese target text, Japanese
  explanation layer.
- Issue: 2026-11-23..2026-11-29, VOL.5, 8 pages, 150 exercises.
- Levels: A2 44 / B1 74 / B2 32. Pages: 10/18/18/18/18/18/12/38.
- Types: 單選 67, 完成句子 54, 配對 16, 完形單選 12, 寫作 1.
  Model text 136 chars.
- Source: `production/2026-w48/core-zh-tw/` (fourth independent proofread
  round, zero findings). Target-language text frozen; only the
  explanation layer rewritten in Japanese. Core PDFs verified by SHA
  before starting (print `3a360a634e…`, web `f151d1016…`,
  manuscript `7b20e5980e…`).

## 2. Build

- Mechanism: `scratch-fanout-zh-tw/build_map.py` + `apply_zhtw.py` +
  `map-ja.json` (246 keys: remainder harvested from W47 zh-tw-ja with
  0 conflicts, 109 fresh in `miss-ja.json`) + `gates48_zhtw.py`
  (11 gates).
- Meta (Japanese): gloss prefix `注釈｜`, page line
  `第{n}ページ／全{total}ページ`, footer
  `Lucerna　繁體中文週報 VOL.5　繁體中文正文　日本語講解`.
  Fonts: Noto Serif/Sans CJK JP (TTC face index 0), per the applier's
  ja switch (`svglib` ru → "ru", ja → JP fonts + "cjk").
- `run.py` exit 0, zero FLOW OVERFLOW / HEAD TOO WIDE, TOTAL 150.
  P7 geometry: A2 flow ends 1378, B1 1510, B2 1476 (bottom 1560);
  col3 ends 1823.52; teaser ends 2561.52 (footer rule 2596, clear by
  34.48px).
- run1 CHECKS FAIL on one false positive (see §4.1); run2 clean.
- Render: `render.py` (print PDF) + `tools/webpdf.py` (web PDF) under
  the W48 render lock; lock 08:09:58Z–~08:11:30Z, available memory
  1106 MB at acquire, 1085 MB re-checked before render, 960 MB before
  webpdf. Render rc=0, webpdf rc=0 (51,508 text bytes). Print PDF is
  15,124,694 B — larger than the Latin editions because the full CJK JP
  fonts are embedded (web PDF is subsetted: 2,398,257 B).
- Reproduction: copy `core-zh-tw` whole, run `apply_zhtw.py ja`, run
  `run.py`, render under the lock, export `export_zhtw_textmd.py`.
- NOTE: re-running `apply_zhtw.py` re-copies core-zh-tw over the edition
  dir and deletes `WEEKLY-KIT.md` — rewrite the KIT after the final apply.
- NOTE: the `cards/` PNGs on disk before this render were byte-identical
  copies of the core cards (stale placeholders, predating the run2 SVGs);
  this render regenerated all 8 cards from the final SVGs.

## 3. Contents (same as core-zh-tw)

- P1 lead: 63rd Golden Horse Awards preview (ceremony Sun Nov 22,
  18:30, Taipei Music Center; NO winner named — full report in VOL.6)
  + Wei Chuan Dragons championship parade. P2 Xiaoxue + Black Friday +
  New Taipei Christmas market. P3 winning films + deTour + musical +
  Kaohsiung steel sculpture festival closing. P4 Dragons parade +
  U-Sport points chart. P5 Hong Kong Christmas + Disneyland + esports
  finals. P6 deep read: one week, five big dates (timeline chart).
  P7 language focus (3 levels, 3 themes) + error clinic + readers'
  corner (editor's sample letter + bilingual deferral disclosure; no
  real letters had arrived). P8 test + answers, writing topic
  『我的一天：11月29日』.
- Trend sources, images, captions: unchanged from core-zh-tw (see core
  KIT §3, §6). No international politics; no Chinese domestic politics
  (target is Chinese).

## 4. Findings fixed during this build (self-check)

1. run1 CHECKS FAIL — `SIMP_ONLY_HITS ['国']`. 国 is Japanese shinjitai
   (中国語, 国際, 王国), not a Simplified leak. The applier strips 国
   from the ja `checks.py` simp_only set; run2 CHECKS PASS. No layout
   defect was involved.
2. Gates `leftover_simplified` first failed on 16 further shinjitai
   (与 体 内 写 参 号 届 属 当 数 昼 来 温 湾 灯 点 画) that the gate's
   ja allowlist did not yet cover. Verified before allowlisting: all 16
   occur 0 times in the core text.md, and every sampled context in the
   ja text.md is Japanese explanation text (写真, 参加, 点灯, 映画祭,
   台湾と香港, 温かい足湯, 今号, 数字で見る, 届きませんでした, etc.) —
   standard Japanese shinjitai, same class as 国, not Simplified leaks
   into the frozen Traditional text. The gate's `ja_shinjitai` set in
   `gates48_zhtw.py` was extended with these 16 chars (commented, dated
   2026-11-17); gates re-run 11/11 ALL PASS. No PDF was re-rendered —
   the artifacts are unchanged, only the gate's allowlist moved.
3. No other defects: no FLOW OVERFLOW, no HEAD TOO WIDE, occlusion 0,
   boxtitle 0 DEFECT with no overrides, P7 flows inside their bottoms,
   teaser clear of the footer rule.

## 5. Gates (final run, ja-gates-final.log) — ALL OK

- checks PASS (run rc=0, TOTAL 150).
- occlusion 0 flags, selftest OK.
- p8 extract 150/150; p8 compare CLEAN, keydiffs=[].
- freeze repro 8/8 (direct sha256).
- text layers print/web: 8/8 pages, posdiff=0, msdiff=0
  (P1 140, P2 219, P3 247, P4 199, P5 236, P6 219, P7 204, P8 860
  text items; print 51,507 B, web 51,508 B).
- P8 full-page min font 9.75pt (print + web).
- P8 chips core = edition {A2 8, B1 20, B2 10}.
- §1.1 audit: off-palette {}, no old gold/brick, stroked_rects 0,
  VOL.5 ×10 (core 10), paper 8 pages.
- leftover_simplified: 0 hits after the §4.2 allowlist fix (OpenCC
  s2t-derived set, 2,606 chars; 30 allowlisted: 13 from core + 17
  shinjitai incl. 国). Frozen Traditional Chinese text identical to
  core (freeze 8/8 + text-layer match).
- leftover_english: 0 map keys remaining, 0 shared ASCII strings.
- boxtitle: 27 titles, 1013 body lines, 0 DEFECT.
- fontTools cmap: all 1,011 unique non-space chars in the ja SVG
  `<text>` elements are covered by the union cmap of Noto Serif/Sans
  CJK JP (face 0, Regular + Bold), Newsreader, DejaVu Sans and
  UnifrakturMaguntia — **0 missing** (`ja-cmap.log`).
- Visual: all 8 cards viewed (contact sheet + P1 and P7 full-res);
  zero findings, **no tofu blocks** on P1 or P7. P1 verified in full:
  masthead, top strip (台湾と香港), lead, boxes, quiz — all Japanese
  glosses render. P7 verified in full: three level columns, error
  clinic, sentence frame, readers' corner with the editor's example
  letter and the deferral disclosure in Traditional Chinese AND
  Japanese, phrases strip, VOL.6 teaser ending clear of the footer.
- Self-read: `2026-w48-zh-tw-ja.text.md` spot-checked against core;
  differences are the Japanese explanation layer, the footer/page lines,
  and line-wrap artifacts only.

## 6. Artifacts

- Print PDF `Lucerna-VOL5-ZH-TW-JA.pdf`: 15,124,411 bytes,
  SHA-256 `37fc80f10889c181ba72419a37d26971f831e91cb0f880ebcd2b20c7f50cd05d`.
- Web PDF `Lucerna-VOL5-ZH-TW-JA-web.pdf`: 2,397,004 bytes,
  SHA-256 `9fe1fa9c8f3c24b92a2122a06db965ee9bf8135e9a7217eff370cbd44bd45bb3`.
- Text `2026-w48-zh-tw-ja.text.md`: 57,586 bytes,
  SHA-256 `bdfe0c044ce66948622c913f971ad01ebf7f220ddb3084beae41fb71f78da3e4`.
- ABSTRACT.txt (Japanese, one line): see file in edition dir.

## 7. Proofread record

- Core-zh-tw: fourth independent round, zero findings.
- This edition: builder self-check zero findings after the fixes in §4.
- Independent proofread: pending coordinator assignment.

## 8. Fix record — D3 (2026-11-17, fix-fanout-zh-tw-it-ja)

- D3: P3 Notes 日语注解 「林鴻玉秀」→「林洪玉秀」. Root cause:
  `content34.py:37` gloss string (main text :36 already 林洪玉秀).
  Fixed the one gloss; `map-ja.json` (builder map) synced the same string.
  Rebuilt under the render lock 09:21–09:25Z (run.py RC=0 TOTAL 150,
  render.py RC=0, webpdf RC=0, export RC=0, freeze 8/8).
- Verified: text.md + SVG + print/web PDF text layer all
  林鴻 0 / 林洪 2 (main text + gloss). P3 gloss crop visually
  confirmed 「85歳の林洪玉秀は金属メッシュの《萬年吉祥花》を出展」.
  Gates re-run (proof48.py): checks PASS, occlusion 0, p8 150/150
  CLEAN keydiff [], print/web text 8/8 posdiff 0 msdiff 0,
  P8 min 9.75pt, boxtitle 0 DEFECT, 8 pages visually clean, no tofu.
  Only remaining frozen diff vs core is D1 (公布×3, core-side) —
  the ja frozen-gate extra flags are all cascade artifacts of that
  single missing 佈 breaking the subsequence alignment, not new defects.
- 待核心 D1 重建：core-zh-tw 已改 公布→公佈（core text.md 公佈×3），
  核心重定稿后本版须随 9 版 fan-out 统一重建一次（D1 不属本次修复）。
  **已完成（2026-11-17，见 §9）：本版已随 9 版统一重建，D1 全清，
  D3（林洪玉秀）保留在位；frozen 门缺 佈条目已消失，剩余 8 条
  ja-add-no-jp-context 旗标与 round 1 相同（既有启发式旗标，非新问题）。**

## 9. Rebuild 2026-11-17 (core D1 fix: 公布→公佈 ×3)

- Core re-settled (print `a6e6fa7336e0`, web `321ac2debb28`, text
  `daf1874a3ea9`); rebuilt from the new core with the same pipeline
  (`apply_zhtw.py ja` + `run.py` + render under lock + `webpdf.py` +
  `export_zhtw_textmd.py`).
- D3 preserved by the map: `map-ja.json` carries 林洪玉秀;
  after apply, `content34.py:37` 林洪玉秀, .py files 林鴻 0 /
  林洪 2 — no re-fix needed.
- Lock 11:09:40Z–11:10:52Z, avail 1072 MB at acquire. run.py rc=0 TOTAL
  150; render rc=0; webpdf rc=0 (2,397,671 B, 51,508 text bytes).
- Gates `ja-gates.log` 11/11 ALL PASS (incl. ja_shinjitai 16 字补集）.
  proof48 self-check: frozen CJK gate still flags 8 unique
  ja-add-no-jp-context items (練習問題/写真/感謝祭/見/次/始/今年/
  場市）— all present identically in round 1, all subsets of round-1
  flags; the round-1 "missing 佈 (1830)" entry is gone and the '布'
  cascade flag is gone; zero missing chars, zero new flags. s2tw 29
  FP / 0 true; cards 8/8 differ from core; watch-A 16 字 PASS.
- text.md diff vs pre-rebuild: exactly 3 lines (P3 正文、題 35、P3
  小表欄); text.md + 8 SVG + print/web PDF text layers all 公布 0 /
  公佈 3, 林鴻 0 / 林洪 2. 150 keys unchanged, p8 150/150 CLEAN.
- New SHA in §6 above. FIX-LOG:
  `hidden_files/w48/scratch-fanout-zh-tw-rebuild/ja-FIX-LOG.md`.
- Independent proof round 2 pending (coordinator assigns; this rebuild
  is self-check only, not a pass claim).

## 10. Fix 2026-11-17 (proof round 2 D1: 入囲→入圍, P8 Q35 annotation)

- Defect: P8 Q35 answer note spelled the tested word in Japanese
  shinjitai — `35. 入圍 — 入囲発表は10月1日だ` (入囲 U+56F2). Found
  in proof round 2; missed in round 1; pre-dated the rebuild (not a
  rebuild regression). Key itself was correct (35. 入圍, answer C).
- Root cause: `content34.py:59` — the `f.ex("A2", "完成句子", "入圍",
  "入囲発表は10月1日だ。", ...)` annotation literal carried 入囲.
  One-char source fix: 入囲→入圍 (`content34.py:59` only). The
  isomorphic Q105/Q132 annotations (`content7.py:44`,
  `content8.py:58`, `ノミネートされることは入圍だ。`) already used
  入圍 and were not touched.
- Pipeline: `run.py` (rc=0, TOTAL 150, 0 overflow) + `render.py`
  (rc=0, print 15,124,411 B) + `tools/webpdf.py` (rc=0, 2,397,004 B,
  51,508 text bytes) + `export_zhtw_textmd.py` (rc=0), under the W48
  render lock 11:30:57Z–11:36:12Z (avail 1069 MB at acquire).
- Counts (measured, pre-fix → post-fix): text.md 入圍 21→22,
  入囲 1→0 (total 22 unchanged); SVG 入圍 22, 入囲 0; `.py` sources
  入圍 22, 入囲 0; whole edition dir (incl. `__pycache__`) 入囲 0.
  NOTE: the task brief said "修前 20 处 + 注解 1 处 = 21 处"; the
  measured pre-fix count is 入圍 21 + 入囲 1 = 22 total — the brief
  undercounted by one; the invariant that holds is total 22 before
  and after, with exactly one char changed.
- `__pycache__/content34.cpython-312.pyc` still held the stale 入囲
  bytes after the rebuild (runpy does not refresh it); deleted and
  recompiled from the fixed source with py_compile — 入囲 0 in all
  pyc files afterwards.
- text.md diff vs pre-fix: exactly one line (line 7516,
  `入囲発表は` → `入圍発表は`).
- Gates `gates.log` 11/11 ALL PASS (checks PASS; occlusion 0; p8
  150/150 CLEAN keydiff []; freeze 8/8; print/web 8/8 pos0 ms0;
  P8 min font 9.75pt; chips 8/20/10; s11 PASS; leftover simplified
  0; leftover english 0; boxtitle 27 titles 0 DEFECT). boxtitle
  also run explicitly (rc=0). First gates run showed freeze 0/8
  because my scratch copy of `gates48_zhtw.py` still hardcoded the
  old scratch path in the freeze OUT rewrite — script-copy artifact,
  not a build failure; fixed the path (+ copied `map-ja.json` in,
  which the script reads from SCRATCH) and re-ran: 11/11 PASS.
- proof48 self-check (`proof48/proof-ja.json`, round-2 script):
  all gates PASS except `frozen_cjk_chars`, whose 8 unique
  ja-add-no-jp-context flags (練習問題/写真/感謝祭/見/次/始/今年/
  場市) are identical to round 1 / the rebuild residual — the
  pre-rebuild '布' cascade entry is still gone, zero new flags.
  The `入囲発表月日` ja-add segment is gone, replaced by
  `入圍発表月日`. s2tw 1559 strings, diffs 29 FP / true 0 (same as
  before). Keys 1–150 continuous.
- Shinjitai-variant scan (`variant_scan.py`: 5,063 core CJK 2–4
  grams × single-char Japanese replacement → 906 variant strings,
  searched in edition text.md + SVG text layer): 19 raw hits, all
  adjudicated legitimate Japanese words in Japanese sentences
  (出発/参加/台湾/国際/天気/広場/数字/深読/王国/節気/十四節気/
  四節気/繁体/読者/金属 + 高雄国際 substrings) — **0 misspelled
  cited Chinese words**. Variant `入囲` itself: 0 occurrences.
- Visual: 8-page contact sheet `contact.png` viewed — clean, no
  overflow/overlap/truncation/tofu. P8 crop `crop-p8-q35.png`
  (SVG y≈2428, 1:1 pixels): `35. 入圍 — 入圍発表は10月1日だ。`
  renders correctly, both 圍 glyphs identical, no tofu.
- New SHA in §6 above. FIX-LOG:
  `hidden_files/w48/scratch-fanout-zh-tw-ja-fix/ja-FIX-LOG.md`.
- Independent proof round 3 (ja only) pending — coordinator assigns;
  this fix is self-check only, not a pass claim.
