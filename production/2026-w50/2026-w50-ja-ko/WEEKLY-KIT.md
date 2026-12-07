# WEEKLY-KIT.md — W50 Japanese (ja) fan-out, Korean reader edition (ja-ko)

## 1. 来源与定稿状态

- 目标语：日语（ja），VOL.7，2026年12月7日（月）〜12月13日（日）。
- 来源核心：`production/2026-w50/core-ja/`（ja-zh-cn，核心已定稿，round4 全量校对零问题，填数前；FIX1 + FIX4 已入核心树）。
- 核心成品 SHA-256（FIX4 后重渲染，2026-12-05 10:51–10:52 UTC 实测）：
  - print `Lucerna-VOL7.pdf`: `66e310110322918f50468e4100cb18fd717ce181b84d557f685a46cae1337beb`（19,560,692 字节）
  - web `Lucerna-VOL7-web.pdf`: `97263bd57550935c575681d138c83bba08a853cc60e8c35c4b90ea2db03f3517`（2,548,653 字节）
  - text.md `2026-w50-ja-zh-cn.text.md`: `a65a7cccc9bac935ef37066f9504b5f0eed43948d8032cdd912ea945f4caccd1`（51,256 字节、4638 行）
- 本版：`production/2026-w50/2026-w50-ja-ko/`。

## 2. 机制（C 组，学 W49 ja-ko 先例，与 ja-zh-tw 同批）

- 整棵复制 core-ja（排除 svg/、cards/、__pycache__、WEEKLY-KIT.md、ABSTRACT.txt、PDF、text.md；SVG 由构建重跑生成）。
- 目标语日文正文、标题、题干、答案、答案键全部冻结；只换讲解层（简体中文 → 韩语原生重写）。
- 翻译来源：`scratch-ja-fanout-C/translations.json`（222 cat-source）。W49 ja-ko 复用 112/219（位置对齐 `reuse_from_w49.py`，777 对、0 冲突）；107 缺口原生新写（`fresh.json`，韩语母语写法，`연하장` / `유행어` / `준결승` / `홍백` / `단풍…쯤`，notes 分隔符 ` = `，页码 `N면`，引用句尾 `이에요/해요`）。陈旧 notes 键 `シリーズポイント＝6场比赛的合计积分 a` 已按核心 FIX1 换成 `シリーズポイント＝2场比赛的合计积分 a`。
- 替换工具：`scratch-ja-fanout-C/apply_fanout_ja.py`（AST 位置精确替换，非全局 str.replace；冻结角色 level/key/body/lefts/rights/keys/title/byline/caption/box-item 永不碰）。ko 替换结果：replaced=467、missing-role-literals=254（冻结日文原文，预期）、problems=0；位置感知复核（`scratch-ja-fanout-C/verify_c.py`）0 问题：无残留 TR 源串、冻结角色逐字节一致、角色序列 1:1。replaced 467（非 A 组 468）是因为核心 FIX1 后源串少 1 条，正确。
- svglib 变体：`variant_fix.py ko`（5 行：`_jp_index`→`_kr_index`、`endswith("JP")`→`"KR"`、`_IDX` 调用、serif/sans `CJK JP`→`CJK KR`；`$NOTO` 字体名不变）。
- 家具（以 W49 ja-ko 出版版为准，VOL.6→VOL.7；以下为成品 SVG 实测值）：页脚 `Lucerna　일본어 주간지 VOL.7　텍스트는 일본어　해설은 한국어`；页码行 `제 {n} 면 / 총 {total} 면`；gloss 前缀 `해설 — `；P8 分隔符 `— 제 {n} 면 —`；PDF 名 `Lucerna-VOL7-JA-KO.pdf` / `Lucerna-VOL7-JA-KO-web.pdf`。
- ABSTRACT.txt：韩语原生一段，单行、无 ASCII 双引号。
- .text.md：`scratch-ja-fanout-C/export-textmd-fanout.py ko`（与 core 同法：逐页 SVG `<text>` 逐行导出，P8 印刷 Answers 附录随 P8 SVG 自动带入）。

## 3. 门禁（收尾独立重跑，全部达标）

**fill-sync（2026-12-06）core-ja 填数同步后全量重渲染 + 全部机械门禁重跑，ALL PASS（日志 `scratch-ja-sync-dec06/render-ko.log`、`gates-ko.log`）；下表产物 SHA 已更新为 fill-sync 新值，门禁指标更新见各行。**

**M1-fix（2026-12-06）12月1日発表/M-1準決勝の未来形→過去形（core-ja 修 + 全版同步，含 trend box :76 `31組が挑んだ`、P1 练习题干 Q1/Q3/Q7 及 P7 フレーズ #1 引句 + 各版母语 gloss/注记时制同步；答案键不变）后全量重渲染 + 全部机械门禁重跑，ALL PASS（日志 `scratch-ja-m1-fix-dec06/render-ko.log`、`gates-ko.log`）；下表产物 SHA 已更新为 M1-fix 新值。**

| 指标 | 结果 |
|---|---|
| run.py TOTAL 150（A2 48 / B1 75 / B2 27；页 10/18/18/18/18/18/12/38；范文 175 字） | TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE |
| 题型分布 | 빈칸 채우기 50、객관식 51、연결하기 12、문장 만들기 8、참/거짓 11、빈칸 객관식 13、번역 4、작문 1 |
| freeze repro（clean dir 重跑 run.py，8 SVG sha256） | 8/8（`gates_post_ja.py ko`，日志 `gates/gates-ja-ko.json`） |
| freeze diff vs core（CJK added / removed） | added CJK 3187（韩文音节 + U+3000 ×11 + 語 ×1 + 片假名 ト/テ/ー/ノ/ミ/ネ，皆可解释，见 §5；填数后 3182→3187，净 +5：填数新增日文 CJK，P7 B1 桥接 gloss 行删除减韩文）；CJK 总量 core 13313 → edition 14028（removed 全是中文讲解层；填数后核心 CJK 13076→13313）；Latin added 40（不变；韩语注中引用的 Latin 专名 FNS/GP/M-1/J1/KFC/Ado/AEON/VOL.8 片段，见 §5） |
| p8.py extract 150/150 | 150/150（parse: lines） |
| p8.py compare vs core | CLEAN，keydiff [137, 138, 139, 140]（E 节翻译题，预期；与 W49 一致） |
| 单选键分布（51 三选 + 13 二选） | 64 个单字母键 A24/B23/C17 = 三选 A17/B17/C17 + 二选 A7/B6，未回退 |
| occlusion_audit.py（阳性对照先过；--core 比对） | 0 flags；core 0 flags；NEW vs core 0 |
| boxtitle_check.py | 54 titles、634 body lines，0 DEFECT、0 OBSERVE、0 marginal（fill-sync 重跑） |
| spill_sweep.py | 0 SPILL，159 OBSERVE（36 盒；fill-sync 重跑） |
| web PDF 文字层（pdftotext 字节 print = web，> 0；web < 7MB） | print = web = 52,131 字节；web 2,550,862 字节 < 7MB（fill-sync 重测；旧值 51,402 字节 / 2,483,710 字节） |
| print/web 文字逐位比对（PyMuPDF 位置排序） | 8/8 页 multiset equal（每页字符数 print=web，总 21971） |
| P8 答案区最小字号 | 9.975 pt（pdf-check：P8 全页 1453 spans，0 个低于 9.75 pt；fill-sync 重测。旧 9.98 pt / 919 spans 为 `p8_fontsize` 答案区口径，非同一计数） |
| P8 level-chip 计数 vs core | A2 9 / B1 24 / B2 2，两边一致 |
| §1.1 SVG 审计 | off-palette 0、无金色、无描边页框、VOL.7 10 处（= core）、纸色 #fbfaf6 在位、页脚无「·」 |
| print PDF SHA-256 / 字节 | `51283eaff7a993ffc21235deb7c3e260ff8ae6b64b432145a7ee4f3bff8d4e8c` / 21,758,442（M1-fix 重渲染，2026-12-06；旧 `47f2eb17…` / 22,144,951） |
| web PDF SHA-256 / 字节 | `bb86012a796c5a9a1c99a2051589f36c5745d1177e1e2351c7488b37dce58078` / 2,526,738（M1-fix 重渲染；旧 `a1162934…` / 2,550,862） |
| text.md | `2026-w50-ja-ko.text.md`，56,760 字节、6244 行，SHA-256 `9f1ff49c52aebc2b12376a8ffbdba60179edcbc6c728640f059f9cbc1741bac7`（M1-fix 重导出；旧 `61f3d54b…` / 56,718），含 P8 Answers 附录（1–150 全） |

## 4. 修复记录

- 首轮新建时无修复，首轮门禁即全绿（SVG 门禁在渲染前已跑：freeze diff / p8 / occlusion / boxtitle / spill 全过，见 §3；PDF 门禁在渲染后补）；后有 FIX1 修复一次（见下）。
- FIX1（2026-12-05，详见 FIX1-LOG.md）：round1 D1（`content8.py:85` 简体残留 → `シリーズポイント = 2경기 합계 포인트 a`）+ D2（`content8.py:73` 残缺句 → 完整句 `유행어 후보는 11월 5일에 발표됐어요。`）；重渲染后三产物 SHA 见 §3（2026-12-05 20:13 UTC 实测），门禁 `gates_post_ja.py ko` 13/13 全绿（日志 `gates/gates-ja-ko.json`），p8 卡面目检通过。**已定稿**（round2 全量校对，2026-12-05 20:31 UTC，结论「定稿，0 问题」，依据 `proofread-round2.md`；p8 keydiff=[137,138,139,140] 按 nl-de/nl-pt 先例裁决 CLEAN；Q51 新题干 `NHK杯で、`在位已记录、不阻塞；旧句「定稿须 round2 全量校对」已过期，留此作历史）。
- 核心 FIX1（`6戦`→`2戦`，见核心 FIX1-LOG.md）与 FIX4（Q51 题干加 `NHK杯で` 比赛限定，见核心 FIX4-LOG.md）均已在复制的核心树里，本版 `content56.py:155`、`content8.py:80` 为 `2戦の合計点`，`content8.py:85` 为 `シリーズポイント = 2경기 합계 포인트 a`（FIX1 已修；旧值 `シリーズポイント＝2场比赛的合计积分 a`），`content34.py:200` 为 `NHK杯で、千葉百音は何位ですか。`。

## 5. 校对记录

- 自校（2026-12-05，收尾）：最终渲染的 8 页逐页目视（print PDF 100 DPI 渲染图，`scratch-ja-fanout-C/qc-ko/p-1–p-8.png`），无溢出、重叠、压页脚；P7 诊所 4 条、句式框、读者来信栏皆收进框内；P8 答案 1–150 与题面逐页分组一致（p8 compare CLEAN）；P6 柱状图五根柱子方向正确；P4 Q51 题干 `NHK杯で、千葉百音は何位ですか。`、P6 `シリーズポイント – 2戦の合計点`、P8 Q143 `2戦の合計点` 均已目视确认。
- freeze diff 裁定：新增 CJK 3182 字皆可解释——韩文音节（讲解层韩语）；U+3000 ×11 为页脚/刊头全角分隔符；語 ×1（P1 `流行語`，韩语注中引用的日文词）；片假名 ト/テ/ー/ノ/ミ/ネ（韩语注中引用的日文词，如 `テスト`）。无新增简体中文讲解残留（verify_c.py 0 问题；新增 CJK 非韩文非片假名者仅 U+3000 与 語）。
- Latin added 40 裁定：全部是韩语注中 Latin 专名（FNS/GP/M-1/J1/KFC/Ado/AEON/VOL.8）的 SVG 文本片段，其中 `AEON` 一处为 W49 复用值（`content56.py:95` 注 `전국 98개 AEON 영화관에서 생중계`，W49 ja-ko 原样保留），无 stray 英文。
- 渲染锁：`render.lock.d` 协议取锁（noclobber，5 秒轮询；本版等锁 26 分钟，第 316 次尝试取到，取锁时可用内存 506 MB，渲染 + webpdf 后释放；webpdf 的 TMPDIR 设在 workspace scratch，未用 /tmp。取锁前锁主曾为已结束代理的孤儿 `sleep 3600` 进程（it-ru-fix 11:42Z、it-ja-fix 12:05Z），本版未动 stale 锁，只等其正常释放/轮换后取到。
- **fill-sync（2026-12-06，core-ja 填数同步：流行語大賞/三省堂新語/M-1 準決勝/J1 第18節/FNS 第1夜）**：仅 5 个 content 文件同步（`sync_ja.py` C 组 fan-out，`backups/ko/` 留底，diff 见 `scratch-ja-sync-dec06/diffs/ko.diff`）；fan-out 覆写了 FIX1 两处，均已在同步内容上重贴并逐层核验：D1 `シリーズポイント = 2경기 합계 포인트 a`（content8.py:85，片假名 `シリーズポイント` + 韩文；旧 `シリーズポイント＝2场比赛的合计积分 a` 已清零）与 D2 `유행어 후보는 11월 5일에 발표됐어요。`（content8.py:73；旧 `유행어 후보: 11월 5일.` 已清零）——源码 ×1、P8 SVG 合并文本层 ×1（D1 为答案 143 `143. a — シリーズポイント = 2경기 합계 포인트 a`）、print PDF（换行去重后 raw）×1、.text.md 词级折行片段在位（韩文渲染器词级拆分所致，整串 grep 不命中，见 FIX1-LOG 同类注记）；verify_c.py 仅报此 2 处已知修复偏差（allowlist 内，余 0 问题）。全量重渲染（等锁约 3 分钟，锁主 ko-fix6 ko-zh-cn；取锁 14:37:19Z、释放 14:39:38Z，取锁时 free 1272MB）+ 全部机械门禁重跑，全绿：freeze baseline 8/8、freeze diff 对填数后核心 CJK 3187 / Latin 40（3182→3187）、p8 extract 150/150、p8 compare vs 核心 CLEAN（keydiff [137–140] 预期；自比对 []）、occlusion 0 flags、boxtitle 0 DEFECT（54 titles / 634 body lines）、spill 0 SPILL（36 boxes / 159 OBSERVE）、sweep 0 flags、wrap-check R4 0 remaining（28/28；MCQ 注册表 0+0 为韩文题型名未入注册表解析，沿用旧例）、verify_c 仅已知修复偏差、pdftotext 三模式 print=web 逐字节一致（52131 / 92239 / 51198）、P8 最小字号 9.975 pt（1453 spans）；fill 十串五层验证全在位，TO-FILL 仅剩 2 处（Slot 6 冬奖平均额、M-1 敗者復活）。三产物新 SHA 见 §3。修完 ≠ 定稿，须另起一整轮全量校对（本版 round2 定稿为填数前状态，已过期）。详见 `scratch-ja-sync-dec06/SYNC-LOG.md`。

- **M1-fix（2026-12-06，见 `scratch-ja-m1-fix-dec06/M1-FIX-LOG.md`）**：core-ja 修 12 处 + trend box :76（`31組が挑む`→`31組が挑んだ`）后同步本版：日文 13 处逐字同步 + 母语层时制同步（P7 フレーズ #1 gloss、P1 练习 Q1/Q3/Q7 注记，仅时制动词有变化者改；无时制片段/中文层不动）；答案键不变；12月10日/12月14日未来形、content56.py:96（98 馆）等均不动。全量重渲染（取锁 08:10:44Z、释放 08:11:47Z）+ 全部机械门禁重跑，全绿：freeze 8/8, freeze diff CJK 3188/Latin 40, p8 150/150 CLEAN keydiff [137-140], occlusion 0, boxtitle 0 DEFECT, spill 0 SPILL, sweep 0, verify_c 7 known deviations only (5 M1 + D1 + D2, tolerated), verify-fill 0, pdftotext 3-mode print=web；三产物新 SHA 见 §3。修完 ≠ 定稿，须另起一整轮全量校对。

## 6. 复现构建

```sh
cd production/2026-w50/2026-w50-ja-ko
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/ (TOTAL 150)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # -> cards/*.png + Lucerna-VOL7-JA-KO.pdf（须取渲染锁）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL7-JA-KO-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-C/export-textmd-fanout.py ko
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-C/gates_post_ja.py ko
```

## 7. round2 校对小结（2026-12-05，定稿）

- 结论：**定稿，0 问题**（`proofread-round2.md`，2026-12-05 20:31 UTC；校对 20:20–21:00 UTC，独立第 2 轮全量重做，未采信 round1 / FIX1-LOG 结论，只用其作核对清单）。
- D1/D2 修复落地：源码 + SVG + print PDF + text.md 四层逐项核实通过（D1 `content8.py:85` 韩文附注 `シリーズポイント = 2경기 합계 포인트 a`；D2 `content8.py:73` 完整句 `유행어 후보는 11월 5일에 발표됐어요。`；核心 FIX1 字符串 P6 `2戦の合計点`、P8 F-143 选项 a 亦在位）。`scan_svg.py` 的 NO 结论为假阴性（渲染器词级拆分所致），不采信。
- 门禁 13/13 全绿（本轮独立重跑，日志 `scratch-ja-ko-round2/gates-ko-r2.log`）：run_log_clean（TOTAL 150）/ p8_extract 150/150 / p8_compare CLEAN / p8_keydist A24/B23/C17 / freeze_repro 8/8 / print_web_text 8/8 / pdftotext_identical 51,402 B / p8_fontsize 9.98 pt / p8_chips A2 9/B1 24/B2 2 / s11_svg / spill 0 / occlusion 0 / boxtitle 0 DEFECT。
- p8 keydiff=[137,138,139,140]（E 节翻译题模范译文，预期差异）按 nl-de/nl-pt 先例裁决 CLEAN，签字通过；其余 146 键逐字一致。
- Q51 新题干 `NHK杯で、千葉百音は何位ですか。`四层在位（源码 `content34.py:200` / SVG / PDF / text.md），答案键仍为 A（2 位）；已记录，不阻塞定稿。
- TO-FILL 6 处（P1×2、P2×1、P3×1、P4×1、P5×1）只记录、不阻塞；填数后须再走一轮全量校对，方为最终定稿。
