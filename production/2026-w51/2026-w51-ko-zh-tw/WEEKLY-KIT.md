# WEEKLY KIT — W51 Korean / Traditional-Chinese reader (VOL.8), issue week 2026-12-14 – 2026-12-20

**Status:** fan-out built, rendered, all gates green; self-proofread round 1
returned **0 findings** (2026-12-08, see `proofread-round1-self.md`); **not final**
— independent proofread follows. No commit, no push, no Discord (per brief;
parent handles those).

Built by fan-out from the Korean core (`../core-ko/`, round-3 FINAL 2026-12-07).
The core itself is the Simplified-Chinese edition; this edition is the
Traditional-Chinese reader edition, natively written — not a transcode of a
zh-cn edition. Only the explanation layer was translated (see Translation
scope); the core layer (articles, headlines, exercise stems, keys, facts) is
byte-identical.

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
  "帶 ✓ 的為範文題").
- Images: Public Domain / CC0 only (§6), licences verified by the core via the
  Wikimedia Commons API on 2026-12-07 (see `assets/CREDITS.md`, inherited).
- Print PDF: CairoSVG full render. Web PDF: `tools/webpdf.py`, text layer present
  (pdftotext bytes > 0, identical to print).

## Translation scope (fan-out)

- Map: 233 entries (`scratch-fanout-ko-zh-tw-dec08/map.json`), built from the
  sibling ko-en build's map (its old sides are exactly the core's Chinese
  literals), each old side s2t-converted with OpenCC, order kept
  (longer-before-substring), apply-time counts verified. Taiwan-form overrides:
  `版`→`頁` in all page senses (every occurrence verified to mean "page"),
  `簡體中文`→`繁體中文`, `裏`→`裡`, `平臺`→`平台`, `爲`→`為`, `喫`→`吃`, `祕`→`秘`.
  All 233 new sides eyeball-reviewed (`build_map.log`).
- Applied by `apply_map.py` (count-verified, two-phase: verify all on a scratch
  copy, then write all; aborts without writing on any mismatch): "applied 233
  map entries to 7 files" (`content12/34/56/7/8.py`, `bslib4.py`,
  `render.py` repoint only). No build source was hand-edited.
- Inventory check: AST extraction of all CJK literals from the edition sources
  (467 literals, 237 distinct values) — every value covered by the map except
  the f-string parts (`第`, `版／共`, `版`, `第版／共版`, covered by the whole
  f-string entry), `(开放题，范文如下)` (Q150 key, map idx 232) and the f-string
  part of `范文见本版 H 区（{NCHARS}字）` (covered by the prefix entry).
- Two no-op entries needed apply-time count 2, not 1 (their old side reappears
  inside an earlier entry's Traditional new side): idx 40 `全部`, idx 95
  `冬至12月22日`. Both new == old. This is the known s2t collision hazard; only
  these two pairs existed.
- Q150 key `(开放题，范文如下)` IS translated to `(開放題，範文如下)` — it is
  explanation layer (the ko-en build froze it because it is not English).
  Consequence: the p8 compare keydiff and the three-way (a) legitimately
  include 150, same pattern as en-zh-tw.
- The core's D2 fix (trailing-space run advanced by unkerned width in
  `svglib.py` `Page.text()`, 2026-12-07) is already in the copied `svglib.py`;
  no separate port. Verified at both fix sites in the SVG and visually at 3×
  (see FIX-LOG.md).

## Per-page contents

Same contents as the core (see `../core-ko/WEEKLY-KIT.md` for the full
per-page record). Differences from the core are the explanation layer only:

- **P1 표지 (A2, 10 ex.)** — Headline 頭條, 數字看本週, 即學即練, 本期目錄,
  本週詞語, 快訊, 閃電問答; gloss `攻擊 · 生產 · 重新開工 · 損失、受害`.
- **P2 生活 (A2, 18 ex.)** — 流感與年末結算; glosses 蔓延、擴散 / 疑似患者 /
  標準 / 住院 / 頂點、高峰 / 以上 / 疫苗 / 接種 / 通風 / 預覽 / 退稅 / 扣除;
  date strip 12月的日子; 說說你自己.
- **P3 文化 (A2→B1, 18 ex.)** — 燈光節與兩部電影; glosses 開始營業 / 加入 /
  爭論 / 觀影年齡分級 / 累計、歷屆 / 參賽作品 / 入圍候選 / 冬至 / 紅豆粥 /
  糯米小圓子; 12月文化日曆.
- **P4 體育 (B1, 18 ex.)** — 足球，十年首冠; glosses 湧現、產生 / 累計、歷屆 /
  確定 / 加冕儀式 / 觀眾 / 留隊 / 簽訂; 12月足球日程; relegation-playoff
  placeholder line inherited (TO-FILL #1).
- **P5 青年 (B1, 18 ex.)** — 演唱會與新歌; glosses 伴唱、合作演唱 / 二重唱 /
  發行 / 大戰、對決 / 售罄 / 安排 / 旁聽申請 / 截止 / 作弊行為 / 逮捕令 /
  供述 / 運勢 / 生辰八字; 12月青年數字; 下期預告 (SBS 歌謠大戰 12 月 24–25 日).
- **P6 深讀 (B2, 18 ex.)** — 電池停了，什麼會停？; glosses 先行中斷 / 供應鏈 /
  分水嶺 / 損失規模 / 通過 · **유예 延期、暫緩** (core typo fixed — see
  FIX-LOG.md) · 去年同月 / 二審 / 宣判 / 減刑; 本週經濟數字.
- **P7 語言 (A2/B1/B2, 12 ex.)** — 三個級別，三個主題; glosses 如果 / 條件 /
  預防 / 在……之前 / 在……之後 / 順序 / 因為……(出乎意料) / 原因 / 預計;
  易錯診所 (4 items, incl. 「中」要留空格); 本週句式 `~아야/어야 해요`;
  讀者園地 with editor's example letter + disclosure in Korean and
  Traditional Chinese (no real letter arrived; promise carried to VOL.9);
  本週金句 8 quotes verbatim from this issue's own articles, each with its
  page attribution in-column, tight to the quote; 下期預告 (VOL.9).
- **P8 測驗與答案 (all, 38 ex.)** — A 8, B 8, C 4, D 4, E 翻譯 4 (Q137–139
  KO→ZH, Q140 ZH→KO), F 把詞和釋義配對 4, G 5, H 寫作 1 + model text
  (151 chars). Answers header: 參考答案 — 按頁面分頁排列，找到題號即可;
  每題附一句中文簡析 帶 ✓ 的為範文題.

## Measured counts (this build, 2026-12-08)

- TOTAL 150. By page: 1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38.
- By level: A2 50 / B1 73 / B2 27.
- By type (Traditional names): 完成句子 48, 單選 52, 詞彙配對 16, 句型轉換 4,
  造句 8, 判斷 4, 完形單選 13, 翻譯 4, 寫作 1.
- P8 model: 151 chars. P8 answer min font: **9.975pt** (measured on the print
  PDF with PyMuPDF, all 1,339 P8 spans; identical to the core).
- Flow ends (identical to the core): P1 headline 1761/1828, P1 weekend
  2094/2290, P1 quiz 2491/2540; P2 feature 716/1540, P2 ex 2342/2580;
  P3 feature 1081/1560, P3 ex 2234/2580; P4 feature 897/1180, P4 ex 2053/2580;
  P5 feature 1106/1560, P5 ex 2225/2580; P6 feature 948/1180, P6 ex 2282/2580;
  P7 a2 1056, b1/b2 1145 (bottom 1560), col3 1718.32, photo 1631.8,
  teaser 2460.32; P8 ex 531/1252, P8 keys 2351/2540. 0 FLOW OVERFLOW /
  HEAD TOO WIDE warnings in the build log (full log read, not tail only).
- P8 true last baseline (SVG `<text y>`, excluding footer): **y=2514.92** (key
  row `38. 22 — 冬至奧斯卡短名單當地時間日公佈`); footer rule y=2580, footer
  text y=2624 — **65.08 px clear** of the rule.
- Print PDF `Lucerna-VOL8.pdf`: 55,119,113 bytes,
  sha256 `5ea418cb3aa0a6af6b4fc5b3c3f9c3aeb33632808e20d0d4aab066057b4b9265`.
- Web PDF `Lucerna-VOL8-web.pdf`: 2,695,507 bytes,
  sha256 `0c8b0c939782b2d8f1280ce43299db0a961eb75729c7bc9e2cb0c6f3cf85b0c5`.
- Text export `2026-w51-ko-zh-tw.text.md`: 1,129 lines, 555 items, pages 1–8,
  39,859 bytes,
  sha256 `7dacb6823b56b0af593e55c9b1e55d33bb9a90395d3f8d110d0fae916397ec17`.
- ABSTRACT.txt: 377 bytes, single line, no ASCII double quotes,
  sha256 `abd5ea3285fe8a3b5452a92ceb3298f22d73173a0139512a695d15cafffae69e`
  (Traditional Chinese; masthead, target language, A2–B2, 150 exercises,
  real topics: LG cyberattack, flu 48.2, Signal eps 4–5, two films Dec 16,
  FC Seoul title, concerts/new songs).
- Print PDF is 55,119,113 B (all 6 images FlateDecode raw pixels, same as the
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
cd /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-ko-zh-tw
# build SVGs (venv python; ~8 min)
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
# registry dump
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
# render (memory + lock gated: free -m ≥500 MB; mkdir tools/render.lock.d,
# write owner.txt, render, remove owner.txt + rmdir immediately after)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
# web PDF + text export
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL8-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python textmd.py . 2026-w51-ko-zh-tw 2026-w51-ko-zh-tw.text.md "Lucerna 韓語週報 VOL.8 — LG 사이버 공격 · 독감 · 두번째 시그널"
```

Scratch (build logs, gate JSONs, check scripts):
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-ko-zh-tw-dec08/`
(`map.json`, `apply_map.py` + `apply_map.log`, `build_map.py` + `build_map.log`,
`extract_cjk.py`, `cjk-literals.json`, `build.log`, `dump-reg.log`,
`registry.json`, `export.log`, `freeze-baseline.log`, `freeze-diff.json/.log`,
`adjudicate_freeze.py`, `render_driver.sh`, `render.log`, `p8-extract.json/.log`,
`p8-compare.json/.log`, `occlusion.log`, `boxtitle.log`, `spill.log`,
`print.txt`, `web.txt`, `print-layout.txt`, `web-layout.txt`,
`d2_scan.py`, `d2_scan2.py`, `d2_scan.log`, `d2_scan2.log`, `d2_small.json`,
`d2_crops.py`, `d2_crops.png`, `d2-spot-p3-munhwa.png`,
`d2-spot-p5-cheongnyeon.png`, `checks_ko_en.py`, `checks.log`,
`check_gloss_ko_en.py`, `check_gloss.log`, `three_way_check.py`,
`three_way.log`, `freeze-base/`).

## Gates (this build, 2026-12-08 — all on the rebuilt artifacts)

- `tools/freeze.py baseline`: **8/8** SVGs byte-identical to the core's shipped
  SVGs (core integrity intact). Core SVG hashes match the core KIT (p1
  `4e7d08a03c43cd75`, p2 `f5cf1c3c2c1bddb9`, p3 `cbecb01837d50171`, p4
  `be58f05faf13ba1e`, p5 `2f6c09f4b6779949`, p6 `b9587b1add706ce9`, p7
  `c93ea30aab69b5f3`, p8 `383464e8d6210b96`).
- Freeze diff + adjudication: per-page added/removed strings exactly symmetric
  (p1 +20/−20, p2 +29/−29, p3 +24/−24, p4 +23/−23, p5 +24/−24, p6 +22/−22,
  p7 +33/−33, p8 +224/−224); CJK counts identical per page (e.g. p1 1458→1458);
  TOTAL added CJK 838, added Latin strings 0. **UNEXPLAINED ADDED 0,
  UNEXPLAINED REMOVED 0**, added CJK chars not in any map new side: [].
  **PASS.**
- `tools/p8.py extract`: noted set **150 of 150**. `compare` (this P8 vs core
  P8): **CLEAN** (missing=[], extra_count=0, uncertain=[]),
  keydiff=**[138, 139]** — the two KO→ZH translation keys, now Traditional
  Chinese (legitimate; Q137's key is unchanged — shared characters; Q150
  prints as `150. ✓ …` in both, so it does not appear in the printed-key diff).
- 150-item three-way check (`three_way_check.py`): (a) registry keys vs core
  **147/150**, diff=[138, 139, 150] — exactly the legitimate translation diffs;
  (b) printed keys in PDF answers block **149/149** (excl. Q150), missing=[];
  Q150 printed as `150. ✓ 範文見本頁 H 區（151字）`; (c) key-in-article 149
  checked, missing=[(42, '1000')] — **check artifact, adjudicated** (see
  FIX-LOG.md): the article writes the fee as `1,000원` (with comma), the key
  is bare `1000`; the identical check run against the core gives the identical
  miss [(42, '1000')]. Not a content defect.
- Registry full diff (notes/types included): all 150 keys identical except
  138/139/150; all notes are the Traditional translations of the core notes;
  types translated (单选→單選 etc.). Observation: the core's scratch registry
  (`scratch-core-ko-dec07/reg.json`) shows Q100's note as `��审23年，一审30年`
  (U+FFFD mojibake) while this registry has `二審23年，一審30年` — the core
  reg.json file itself appears to carry replacement characters; it does not
  affect the (a) comparison (page/level/key only) and the core's own printed
  key is unaffected. Mentioned here, not "fixed" (the core's scratch file is
  not mine to touch).
- `tools/occlusion_audit.py`: **0 flags** (selftest OK: all 6 planted classes
  fired, clean controls silent).
- `boxtitle_check.py` (this edition + core): **101 titles, 1073 body lines,
  0 DEFECT, 0 OBSERVE, 0 marginal** — identical to the core's own run.
- `spill_sweep.py`: **56 boxes, 406 candidates, 0 SPILL, 406 OBSERVE**
  (ko-en's final run was 0 SPILL / 413 OBSERVE — same pattern; OBSERVE entries
  are non-spill candidates).
- Text layer: pdftotext print vs web **byte-identical**, 51,185 B raw and
  92,509 B `-layout` (exactly the core's byte counts). Both > 0.
- D2 scan: `d2_scan.py` 574 junctions; `d2_scan2.py` (tighter band) 542
  junctions, 26 gap=0, 4 gap=1, 41 gap=2. All gap≤2 rows adjudicated (see
  FIX-LOG.md): dark section bands, footer U+3000 separators, and by-design
  no-space punctuation adjacency — 0 real defects. The two true D2 sites
  verified in SVG and visually at 3×, matching the core FIX-LOG values exactly.
- `checks_ko_en.py` (adapted from ko-en; gloss prefix `譯註`): gloss occurrence
  fails **0**; P7 phrases **8/8 verbatim** (same 8 sentences as the core);
  orphan scan **0** issues; dates all correct weekdays (Dec 14 Mon … Dec 20
  Sun, plus Dec 6 Sun, Dec 7 Mon, Dec 3 Thu, Dec 2 Wed, Dec 4 Fri, Dec 22 Tue,
  Dec 24 Thu, Dec 25 Fri, Dec 9 Wed, Dec 11 Fri, Dec 31 Thu).
- `check_gloss_ko_en.py`: **8 fails — all adjudicated false positives** in the
  same three classes the core KIT documented (16 misses there): dictionary
  form ×1 (`배출하다` — prose has `배출했어요`, independently verified);
  wrap-split ×7 (`방청 신청`, `선제 중단`, `피해 규모`, `전년 동월`, `-기 전에`,
  `-은 후에`, `-는 바람에` — each independently verified present as a
  contiguous sequence in reading order on its page). No other misses.
- Text.md comparison vs core: 1,129 lines both, 164 changed lines; every
  changed line traces to the map; **0 map old sides remain** in this edition's
  `.text.md` or in the print text layer.
- Visual sweep: all 8 rendered cards read in full in proofread round 1
  (`proofread-round1-self.md`) — 0 findings; P7 attribution lines checked
  in-column and tight to their quotes; P8 key block ends 65.08 px above the
  footer rule.
- **Not done here (per brief): no commit, no push, no fan-out, no Discord.
  Completion ≠ final draft — an independent proofread round follows.**

## Render-lock notes (this build)

- Render lock was held by `fanout-ko-de-dec08` (pid 2033, claimed
  2026-12-08T20:23:11Z) while this build waited — never touched it.
  My lock: claimed 2026-12-08T21:13:35Z via `mkdir` (5 s tight foreground
  polling after 2-min polling failed to win it), render.py rc=0 21:19:14Z,
  webpdf.py rc=0 21:22:47Z, released cleanly 21:22:47Z. Memory 810 MB
  available at claim (≥500 MB gate).
