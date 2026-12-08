# WEEKLY-KIT.md — W51 Japanese (ja) fan-out, Korean reader edition (ja-ko)

## 1. 来源与定稿状态

- 目标语：日语（ja），VOL.8，2026年12月14日（月）〜12月20日（日）。
- 来源核心：`production/2026-w51/core-ja/`（ja core，round-7 独立校对
  FINAL，0 issues；见核心 `proofread-round7.md`，2026-12-07）。
  本版已于 2026-12-07 由固定后核心 r5 级联重扇（见 FIX-LOG.md
  末尾级联节；自校 round3 FINAL — 0 issues）。
- 本版：`production/2026-w51/2026-w51-ja-ko/`。

## 2. 机制（C 组，学 W50 ja-ko 先例 + W51 ja-en 流水线）

- 整棵复制 core-ja（排除 svg/、cards/、__pycache__、WEEKLY-KIT.md、
  ABSTRACT.txt、FIX-LOG.md、PDF、text.md、proofread-round*.md；
  SVG 由构建重跑生成）。
- 目标语日文正文、标题、题干、答案、答案键全部冻结；只换讲解层
  （简体中文 → 韩语原生重写）。
- 翻译来源：`hidden_files/w51/scratch-fanout-ja-ko-dec07/translations.json`
  （250 条：W50 ja-ko TR 复用 75 源 + W51 新写 159 条
  `new_translations.py`，另 16 条经 W50 TR 跨 cat fallback）。
  韩语母语写法，`연하장` / `유행어` / `준결승` / `홍백` / `단풍…쯤`
  沿用 W50 风格；notes 分隔符 ` = `，页码 `N면`，引用句尾
  `이에요/해요`。E 节翻译题键（Q137–Q140）与 P7 引句译文保持一致。
- 替换工具：`scratch-fanout-ja-ko-dec07/apply_fanout_ja_ko.py`
  （AST 位置精确替换，非全局 str.replace；冻结角色
  level/key/body/lefts/rights/keys/title/byline/caption/box-item 永不碰；
  `key` 仅译 P8 E 节翻译题干，与 W50/W51-ja-en 同例）。
  ko 替换结果：replaced=466、missing-role-literals=255（皆冻结日文，
  残留集与 ja-en 逐字相同）、problems=0；残留核验
  （AST 多重集比对）253/253 在位。
- svglib 变体：`variant_fix.py ko` 折入 apply（5 行：`_jp_index`→
  `_kr_index`、`endswith("JP")`→`"KR"`、`_IDX` 调用、serif/sans
  `CJK JP`→`CJK KR`；`$NOTO` 字体名不变）。
- 家具（以 W50 ja-ko 出版版为准，VOL.7→VOL.8；以下为成品 SVG 实测值）：
  页脚 `Lucerna　일본어 주간지 VOL.8　텍스트는 일본어　해설은 한국어`；
  页码行 `제 {n} 면 / 총 {total} 면`；gloss 前缀 `해설 — `；
  P8 分隔符 `— 제 {n} 면 —`；PDF 名 `Lucerna-VOL8-JA-KO.pdf` /
  `Lucerna-VOL8-JA-KO-web.pdf`。顶栏中心
  `毎週、日本語で　매주　日本人が読んでいる日本語を読む`
  （W50 先例：`매주`）。
- ABSTRACT.txt：韩语原生一段，单行、无 ASCII 双引号，241 字节。
- .text.md：`scratch-fanout-ja-ko-dec07/export_textmd.py`
  （与 core 同法：逐页 SVG `<text>` 逐行导出，P8 印刷 Answers 附录
  随 P8 SVG 自动带入）。

## 3. 门禁（全部达标；级联重渲后日志 `scratch-cascade-ja-ko-dec07/gates-cascade-run1.log`；原 build-3 日志 `scratch-fanout-ja-ko-dec07/gates/gates-ja-ko-run1.log`）

| 指标 | 结果 |
|---|---|
| run.py TOTAL 150（A2 48 / B1 75 / B2 27；页 10/18/18/18/18/18/12/38；范文 166 字） | TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE |
| 题型分布 | 빈칸 채우기 50、객관식 51、연결하기 12、문장 만들기 8、참/거짓 11、빈칸 객관식 13、번역 4、작문 1 |
| freeze repro（clean dir 重跑 run.py，8 SVG sha256） | 8/8 |
| freeze diff vs core（CJK added / removed） | added CJK 3226（韩文音节 + U+3000 ×9 + 兴行收入 para 引用 + ±1 重切碎片，见 §5；removed 全是中文讲解层）；Latin added 25（韩语注中 Latin 专名 M-1/J1/FM/LA/VOL.9 + P8 答案行重切碎片，见 §5） |
| p8.py extract 150/150 | 150/150 |
| p8.py compare vs core | CLEAN，keydiff [137, 138, 139, 140]（E 节翻译题，预期；与 W50 一致） |
| 单选键分布（51 三选 + 13 二选） | 64 个单字母键 A24/B23/C17 = 三选 A17/B17/C17 + 二选 A7/B6，未回退 |
| occlusion_audit.py（阳性对照先过；--core 比对） | 0 flags；core 0 flags；NEW vs core 0 |
| boxtitle_check.py | 51 titles、587 body lines，0 DEFECT、0 OBSERVE、0 marginal |
| spill_sweep.py | 0 SPILL，155 OBSERVE（35 盒） |
| web PDF 文字层（pdftotext 字节 print = web，> 0；web < 7MB） | print 52,602 B = web 52,602 B，byte-identical；web 2,559,738 B < 7 MB |
| print/web 文字逐位比对（PyMuPDF 位置排序） | 8/8 页，posdiff=0，msdiff=0（P1 220/220 … P8 952/952） |
| P8 答案区最小字号 | min 9.98 pt，median 9.98 pt，850 spans |
| P8 last baseline y（真基线：PDF span origin 与 SVG `<text y>` 一致，guide 2560） | **2514.9**（核心 r5 值 2514.92） |
| P8 level-chip 计数 vs core | core {A2: 9, B1: 24, B2: 2} = edition {A2: 9, B1: 24, B2: 2} |
| §1.1 SVG 审计 | off-palette={}，gold=False，stroked_rects=0，VOL.8=10（core 10），paper_fills=8，footer_dot=0 |
| print PDF SHA-256 / 字节 | `fefd4f96c87431a01db9dcb24d66bf009f2eaefe76b40d06f74005b6b18164cf` / 870,814 B（原 build-3：`7ab0a0ba42527519e6a7d429d35e79c8145cbe1f6c6b2efc4d30e0ca6ec99707` / 872,561 B） |
| web PDF SHA-256 / 字节 | `a662f32f7ad0cdcc531871e7a259facf9af73e6ea8b999e71350db44bb40f2c2` / 2,546,898 B（原 build-3：`4993d43679e41e417840801622306a7e8720f4fba398f5b294b5ce73d9d1b973` / 2,559,738 B） |
| text.md | `2026-w51-ja-ko.text.md`，57,030 字节、6101 行，SHA-256 `6a44fcb001a088ece9f21d379f27352896c918f4992948cb20f99b556502d979`（级联重导出，仅 P1 caption 行 客席→外観；原 `71c0a22ade4fba460756525461aaf857bbd15737d72c7cd5597683e10d4bbe22`），含 P8 Answers 附录（1–150 全） |
| ABSTRACT.txt | 241 字节，SHA-256 `4227d40a002bf4cd63afba0fc14067d03a68c8a30d2b9fb7e88e54f934509e9d`（未变） |

## 4. 修复记录

- FIX-LOG.md：Fix 1（P8 E 注统一 `1면 참조`，P8-keys 2413→2397
  = 核心值）、Fix 2（J1 注补 `J1`）、P1-geminids 8px 非缺陷（核心同值）。
  构建 3 轮：build1（P8-keys 2413）→ build2（Fix 1）→ build3（Fix 2，
  定稿构建）。渲染记录（锁等约 40 分钟、chain rc=0、print 872,561 B）
  与 post-render 文件恢复（text.md / ABSTRACT.txt）见 FIX-LOG.md 末尾。
- 级联（2026-12-07，FIX-LOG.md 末尾级联节）：核心 r5 两修复（P1
  caption 客席→外観、清水寺水印裁切）重扇本版；仅 content12.py
  caption 行、CREDITS.md 行、kiyomizu 资产、p1/p3 SVG、两 PDF/cards、
  text.md 变化；新 SHA 见 §3；自校 round3 FINAL — 0 issues。
- TO-FILL 5 处（P3 ×2 今年汉字/紅白曲目、P4 ×1 日银决定结果、
  P5 ×1 M-1 優勝者、P6 ×1 駅伝優勝校），皆原样留空，未填任何结果。

## 5. 校对记录

- 自校 round1（2026-12-07，`proofread-round1.md`）：最终渲染的 8 页逐页
  目视 + 150 键逐条重推 + 事实 fresh 复核（VIVANT / 双子座流星雨 /
  日银 / M-1），结论 **FINAL — 0 issues**。
- freeze diff 裁定：新增 CJK 3226 皆可解释——韩文音节（讲解层韩语）；
  U+3000 ×9（页脚/刊头/带分隔符）；興/収 ×1（P1 para 引用的日文词
  `興行収入`，与 ja-en `興行収入 = box-office takings` 同例）；其余
  非韩文 CJK 皆 ±1（换行重切：`ス/テ/ク/げ/の/れ/リ/週/給/減/語/価/振/皇`
  各 1，字符级多重集差分核实为重切碎片，非新增内容）。
  Latin added 25 裁定：全部是韩语注中 Latin 专名（M-1/J1/FM/LA/VOL.9）
  与 P8 答案行重切碎片（`21.0975km` / `42.195km` 为冻结 Latin 键）；
  `—` 净 +15 的来源已核实：`해설 — ` 注前缀（W50 家具）每处贡献
  1 个 em dash + 3 处韩语注内破折号。
  无新增简体中文讲解残留（verify 0 问题；数字逐项核对 12 处皆等价）。
- 自校 round3（2026-12-07，`proofread-round3.md`）：级联重渲后 8 页逐页
  目视 + P3 照片 2× 目视 + 150 键抽查（Q113–120 曜日键 2× 核对、
  Q50/Q51/Q101/Q105/Q121），结论 **FINAL — 0 issues**。两处级联修复
  均在成品卡面上验过：P1 caption `映画館の外観`、P3 水印已除。
- D2（日韩跨脚本接缝，build-3 SVG 重跑，与 build-1 完全一致）：
  2572 接缝，283 spaced，最小 ink gap 2.4 px（`___` 填空线后，核心
  同值）；涉 Hangul 接缝 747 处，其中 spaced 102 处最小 3.7 px；
  spaced 接缝 0 吞空格；COLLAPSED 0。无空格接缝最小 mid −10.2 px
  为冻结日文词干 `（8`（P7 `（8面の作文）`，核心完全相同——
  全角开括号的模型伪影，非重叠；目视确认无重叠）。
- 渲染锁：`render.lock.d` 协议取锁（noclobber，5 秒轮询；本版等锁约
  40 分钟、468 polls，21:21:56Z 取锁时 free=506 MB；TMPDIR 设在
  workspace scratch，未用 /tmp）。渲染后曾报一次磁盘配额
  EDQUOT（~21:30，写 proofread-round1.md 时失败）；45 秒后 df
  自行回落约 1 GB，重写成功——属瞬时峰值，非本版写入所致。

## 6. 复现构建

```sh
cd production/2026-w51/2026-w51-ja-ko
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/ (TOTAL 150)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # -> cards/*.png + Lucerna-VOL8-JA-KO.pdf（须取渲染锁）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/jpeg_passthrough.py Lucerna-VOL8-JA-KO.pdf . Lucerna-VOL8-JA-KO.slim-tmp.pdf  # A4 150 PPI q80（run_build.py 接线默认值）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py Lucerna-VOL8-JA-KO.pdf Lucerna-VOL8-JA-KO.dedup-tmp.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL8-JA-KO-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-ja-ko-dec07/export_textmd.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-ja-ko-dec07/gates_ko.py
```

## 7. round1 校对小结（2026-12-07）

- 结论：**FINAL — 0 issues**（见 `proofread-round1.md`）。
