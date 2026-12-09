# WEEKLY KIT — W51 Korean / Japanese reader (VOL.8), issue week 2026-12-14 – 2026-12-20

**Status:** fan-out built, rendered, all gates green; self-proofread round 1
returned **0 findings** (2026-12-08, see `proofread-round1-self.md`); **not
final** — independent proofread follows. No commit, no push, no Discord (per
brief; parent handles those).

Built by fan-out from the Korean core (`../core-ko/`, round-3 FINAL 2026-12-07).
The core itself is the Simplified-Chinese edition; this edition is the
Japanese reader edition, natively written — not a transcode of a zh-cn
edition. Only the explanation layer was translated (see Translation scope);
the core layer (articles, headlines, exercise stems, keys, facts) is
byte-identical, except the one sanctioned core-typo correction in the
explanation layer (see FIX-LOG.md Fix 1).

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green `#37402f`,
  olive `#46581f`, goose-yellow `#f6e08e`; Noto Serif CJK KR (Korean), Newsreader
  (Latin); no gold / red-brown / near-black.
- Masthead: `Lucerna` (UnifrakturMaguntia) — Korean has no article, so no article
  is added (SOP §1).
- 8-page ladder (§4): P1 표지 / P2 생활 / P3 문화 / P4 스포츠 / P5 청년 /
  P6 깊이 읽기 / P7 말 공부 / P8 시험과 답.
- ~150 exercises, unified continuous numbering, P8 answers generated from the
  registry (§5). P8 writing key prints as `150. ✓ …` by design (header:
  "各問題に日本語の短い注つき ✓はモデル文の問題").
- Images: Public Domain / CC0 only (§6), licences verified by the core via the
  Wikimedia Commons API on 2026-12-07 (see `assets/CREDITS.md`, inherited).
- Print PDF: CairoSVG full render. Web PDF: `tools/webpdf.py`, text layer present
  (pdftotext bytes > 0, identical to print).

## Translation scope (fan-out)

- Map: 231 entries (`scratch-fanout-ko-ja-dec08/map.json`), built from an
  inventory of all CJK literals in the core-ko build sources; olds
  longest-first; counts computed by simulation (= counts at application
  time). All 231 new sides eyeball-reviewed (`map-review.txt`).
- Applied by `apply_map.py` (count-verified, two-phase: verify all on a
  scratch copy, then write all; aborts without writing on any mismatch).
  No build source was hand-edited except the two boxtitle fixes (see
  FIX-LOG.md Fix 2).
- Excluded from the map (per its `_note`): `第` / `版` / `版／共` / `字）` /
  `范文见本版 H 区（` (f-string parts, replaced whole), `全部` (valid
  Japanese, kept), the svglib `重阳` docstring (not printed).
- Q150 key `(开放题，范文如下)` IS translated to
  `（自由作文、モデル文は下記のとおり）` — it is explanation layer.
  Consequence: the p8 compare keydiff and the three-way (a) legitimately
  include 150, same pattern as ko-zh-tw.
- The core's D2 fix (trailing-space run advanced by unkerned width in
  `svglib.py` `Page.text()`, 2026-12-07) is already in the copied `svglib.py`;
  no separate port. Verified at both fix sites in the print text layer (see
  FIX-LOG.md).
- The core typo `유예 猝期、暂缓` was fixed in-map to `유예 猶予・延期`
  (map entry; verified in the printed P6 gloss box — see FIX-LOG.md Fix 1).
  The core itself was not touched.

## Per-page contents

Same contents as the core (see `../core-ko/WEEKLY-KIT.md` for the full
per-page record). Differences from the core are the explanation layer only:

- **P1 표지 (A2, 10 ex.)** — Headline 頭條, 數字看本週, 即學即練, 本期目錄,
  本週詞語, 快訊, 閃電問答; gloss `攻撃 · 生産 · 再稼働 · 損害・被害`.
- **P2 生活 (A2, 18 ex.)** — 流感與年末結算; glosses 広がる / 疑似患者 /
  基準 / ワクチン / 接種 / 換気 / 入院 / 頂点・ピーク / 以上 / プレビュー /
  還付 / 控除; date strip 12月の日付; あなたは？.
- **P3 文化 (A2→B1, 18 ex.)** — 燈光節與兩部電影; glosses 開場・オープン /
  加わる / 論争 / 観覧年齢区分 / 通算 / 出品作 / 予備候補 / 冬至 /
  小豆がゆ / 白玉だんご; 12月の文化カレンダー.
- **P4 體育 (B1, 18 ex.)** — 足球，十年首冠; glosses 生み出す / 通算 /
  確定 / 戴冠式 / 観客 / 残留 / 締結; 12月のサッカー日程; relegation-playoff
  placeholder line inherited (TO-FILL #1).
- **P5 青年 (B1, 18 ex.)** — 演唱會與新歌; glosses フィーチャリング /
  デュエット / 発売 / 対決 / 完売 / 編成 / 観覧申込 / 締め切り / 不正行為 /
  逮捕状 / 供述 / 運勢 / 四柱推命; 12月の若者の數字; 來週の予告 (SBS
  歌謡大戦 12 月 24–25 日).
- **P6 深讀 (B2, 18 ex.)** — 電池停了，什麼會停？; glosses 先制中断 /
  サプライチェーン / 分水嶺 / 被害規模 / 通過 · **유예 猶予・延期**
  (core typo fixed — see FIX-LOG.md) · 前年同月 / 二審 / 宣告 / 減刑;
  今週の経済の数字.
- **P7 語言 (A2/B1/B2, 12 ex.)** — 三個級別，三個主題; glosses もし～なら /
  条件 / 予防 / ～する前に / ～したあとで / 順序 / ～のせいで（予想外） /
  原因 / 予想; 易錯診所 (4 items, incl. 「中」はスペースを空ける。);
  今週の型 `~아야/어야 해요`; 讀者園地 with editor's example letter +
  disclosure in Korean and Japanese (no real letter arrived; promise carried
  to VOL.9); 今週の文 8 quotes verbatim from this issue's own articles, each
  with its page attribution in-column, tight to the quote; 來週の予告 (VOL.9).
- **P8 測驗與答案 (all, 38 ex.)** — A 8, B 8, C 4, D 4, E 翻訳 4 (Q137–139
  KO→JA, Q140 JA→KO), F 把詞和釋義配對 4, G 5, H 寫作 1 + model text
  (151 chars). Answers header: 答え — ページごとに並んでいます。番号で探し
  てください; 每題附一句日本語簡析 ✓はモデル文の問題.

## Measured counts (this build, 2026-12-08, render 2)

- TOTAL 150. By page: 1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38.
- By level: A2 50 / B1 73 / B2 27.
- By type (Japanese names): 穴埋め 48, 選択問題 52, 組み合わせ 16, 文型変換 4,
  文を作る 8, 正誤 4, 空所補充 13, 翻訳 4, 作文 1.
- P8 model: 151 chars. P8 answer min font: **9.975pt** (measured on the print
  PDF with PyMuPDF, 869 P8 answer-zone spans; identical to the core).
- Flow ends (identical to the core): P1 headline 1761/1828, P1 weekend
  2094/2290, P1 quiz 2491/2540; P2 feature 1000/1540, P2 ex 2342/2580;
  P3 feature 1081/1560, P3 ex 2234/2580; P4 feature 897/1180, P4 ex 2053/2580;
  P5 feature 1106/1560, P5 ex 2225/2580; P6 feature 948/1180, P6 ex 2282/2580;
  P7 a2 1056, b1/b2 1145 (bottom 1560), col3 1802.84, photo 1631.8,
  teaser 2544.84; P8 ex 531/1252, P8 keys 2457/2540. 0 FLOW OVERFLOW /
  HEAD TOO WIDE warnings in the build log (full log read, not tail only).
- P8 true last baseline (PyMuPDF span origins, print PDF): **1887.41 pt =
  2516.55 px**; footer hline 1935.0 pt — **47.6 pt clear**.
- Print PDF `Lucerna-VOL8.pdf`: 60,178,127 bytes,
  sha256 `5118027a7a481f60aa020ff5933e6ad1160299b1a2ee9125a412ff663f215038`.
- Web PDF `Lucerna-VOL8-web.pdf`: 2,769,958 bytes,
  sha256 `9d053485f65d0bb72b0a5d50756114266850637d8f401c8f2d0b30eab8440969`.
- Text export `2026-w51-ko-ja.text.md`: 1,447 lines, 555 items, pages 1–8,
  53,073 bytes,
  sha256 `7f2115482e9940ee804e1992182a92dfec9ccab24f9419105318aeae45e95033`.
- ABSTRACT.txt: 397 bytes, single line, no ASCII double quotes,
  sha256 `79694d28b8fb5f5ae981820f2960c6364414532cabce9ab9c24fa55a6113306a`
  (Japanese; masthead, target language, A2–B2, 150 exercises, real topics:
  LG cyberattack, flu 48.2, Signal eps 4–5, two films Dec 16, FC Seoul
  title, concerts/new songs).
- Print PDF is 60,178,127 B (all 6 images FlateDecode raw pixels, same as the
  core — the JPEG passthrough runs only through the `run_build.py` wrapper,
  which is not in this build's path; print PDFs are never committed).

## W50 promises honoured (SOP §10)

Inherited from the core — the core honoured all 5 (see `../core-ko/WEEKLY-KIT.md`
§W50 promises). This fan-out changes no facts, so all 5 carry over unchanged.

## TO-FILL (inherited from the core)

1. **Relegation playoff result (Dec 9 / Dec 12)** — P4 box carries the honest
   Korean placeholder line 「승강 플레이오프 결과는 인쇄 시점에 채워요」 (no
   literal TO-FILL marker in print). Fill the result + winner at print time;
   the P4 box and the fixtures diagram stay valid either way.
2. **VOL.9 carry-overs** (not TO-FILL for this issue): SBS Gayo Daejeon results,
   Christmas, Dongji Dec 22, genuine reader letters / best P8 writing.

## Images

Inherited byte-identical from the core (same files, same licences — see
`../core-ko/WEEKLY-KIT.md` §Images and `assets/CREDITS.md`).

## Reproduction

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-ko-ja
# build SVGs (venv python; ~8 min)
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
# registry dump
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
# render (memory + lock gated: free -m ≥500 MB; mkdir tools/render.lock.d,
# write owner.txt, render, remove owner.txt + rmdir immediately after)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
# web PDF + text export
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL8-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python textmd.py . 2026-w51-ko-ja 2026-w51-ko-ja.text.md "Lucerna 韓国語週刊 VOL.8 — LGサイバー攻撃・インフルエンザ・두번째 시그널"
```

Scratch (build logs, gate JSONs, check scripts):
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-ko-ja-dec08/`
(dead builder: `map.json`, `apply_map.py`, `build_map.py`, `map-review.txt`,
`fix_boxtitle.py`, `boxtitle.log`, `boxtitle2.log`, `spill.log`, `spill2.log`,
`freeze-baseline.log`, `freeze-diff.json/.log`, `freeze-diff2.json/.log`,
`p8-compare.json/.log`, `p8-extract.json/.log`, `p8_baseline.py`,
`p8-baseline.log`, `occlusion.log`, `occlusion2.log`, `render_driver.sh`,
`render.log`, `run1.log`, `run2.log`, `textmd.log`, `three_way_check.py`,
`three-way.log`, `registry.json`, `print.txt`, `web.txt`, `webpdf.log`,
`zh-inventory.txt`, `extract_zh.py`, `dedup.py`) and
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-resume-ko-ja-dec08/`
(resume: `run3.log`, `dump_reg.py`, `dump-reg.log`, `registry.json`,
`checks_ko_ja.py`, `checks.log`, `check_gloss_ko_ja.py`, `check_gloss.log`,
`key_in_article.py`, `key-in-article.log`, `freeze-diff.json/.log`,
`p8-extract.json/.log`, `p8-compare.json/.log`, `three_way_check.py`,
`three-way.log`, `occlusion.json/.log`, `boxtitle/`, `boxtitle.log`,
`spill/`, `spill.log`, `p8_baseline.py`, `p8-baseline.log`,
`render_driver.sh`, `render.log`, `textmd.log`, `append_answers.py`,
`append-answers.log`, `print.txt`, `web.txt`, `print-layout.txt`,
`web-layout.txt`).

## Gates (resume build, 2026-12-08 — all on the render-2 artifacts)

- `run.py`: rc=0, 0 warnings; TOTAL 150 (A2 50 / B1 73 / B2 27); model 151.
- Freeze diff (`tools/freeze.py diff`, core vs edition SVGs): per-page
  +21/−24, +40/−36, +30/−26, +25/−23, +44/−39, +27/−28, +58/−54, +222/−212;
  TOTAL added CJK 2,953 (all Japanese explanation layer); added Latin
  strings 15 — all adjudicated re-flow artifacts (see FIX-LOG.md).
  **UNEXPLAINED ADDED 0, UNEXPLAINED REMOVED 0.**
- `tools/p8.py extract`: noted set **150 of 150**. `compare` (this P8 vs core
  P8): **CLEAN** (missing=[], extra_count=0, uncertain=[]),
  keydiff=**[137, 138, 139]** — the three KO→JA translation keys (legitimate;
  Q150 prints as `150. ✓ …` in both).
- 150-item three-way check (`three_way_check.py`): (a) registry keys vs core
  **146/150**, diff=[137, 138, 139, 150] — exactly the legitimate translation
  diffs; (b) registry vs printed keys (p8 extract) **150/150**, mismatch=[];
  Q150 printed as `✓` (by design: writing task); (c) noted set **150/150**.
- Key-in-article (`key_in_article.py`, article body only, token-aware,
  numeric keys not skipped): 84 checked, 2 misses — Q137/Q138, both
  adjudicated translation keys (Korean sources verified in the article body;
  see FIX-LOG.md). Q42 `1000` passes (article `1,000원`, commas normalised).
- `tools/occlusion_audit.py`: **0 flags** (selftest OK: all 6 planted classes
  fired, clean controls silent).
- `boxtitle_check.py`: **101 titles, 1,088 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal** (render-1 had 2 DEFECTs, fixed in-map — see FIX-LOG.md).
- `spill_sweep.py`: **56 boxes, 418 candidates, 0 SPILL, 418 OBSERVE**
  (same pattern as the core run; OBSERVE entries are non-spill candidates).
- Text layer: pdftotext print vs web **byte-identical** (54,725 B raw;
  97,944 B `-layout`). Both > 0.
- `checks_ko_ja.py` (adapted from the core): gloss occurrence fails **0**;
  P7 phrases **8/8 verbatim** (same 8 sentences as the core); orphan scan
  **0** issues; dates all correct weekdays (Dec 14 Mon … Dec 20 Sun, plus
  Dec 6 Sun, Dec 7 Mon, Dec 3 Thu, Dec 2 Wed, Dec 4 Fri, Dec 22 Tue,
  Dec 24 Thu, Dec 25 Fri, Dec 9 Wed, Dec 11 Fri, Dec 31 Thu).
- `check_gloss_ko_ja.py`: **15 fails — all adjudicated false positives**
  (10 instruction sentences the parser mistakes for headwords — same 10 fail
  in the core's own run; 5 real headwords each verified present in prose).
- Old-side sweep on the print text: `韩语周报`, `讲解简体中文`, `损失、受害`,
  `先行中断`, `去年同月`, `猝期` — **0 occurrences each**.
- Visual sweep: all 8 rendered cards read in full in proofread round 1
  (`proofread-round1-self.md`) — 0 findings; P7 B1/B2 columns end 1145 with
  clear space above the rink photo; P8 key block ends 47.6 pt above the
  footer rule.
- **Not done here (per brief): no commit, no push, no fan-out, no Discord.
  Completion ≠ final draft — an independent proofread round follows.**

## Render-lock notes (resume build)

- Lock was held by `fanout-ko-pt-dec08` (pid 1795, claimed 22:20:21Z) then
  `resume-zh-cn-nl-fixF1` (pid 33140, claimed 22:26:43Z) while this build
  waited — never touched either. My lock: claimed 22:30:05Z via `mkdir`
  (5 s tight foreground polling), render.py rc=0 22:34:11Z, webpdf.py rc=0
  22:36:08Z, released cleanly 22:36:08Z. Memory 1,643 MB available at claim
  (≥500 MB gate).
- Render 1 (dead builder, 19:04–19:08Z) is superseded: it predates the two
  boxtitle fixes, and its driver was killed mid-render by the 19:57 UTC
  runtime restart (cards 19:54 written, print PDF never written).
