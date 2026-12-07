# W50 ja-fr proofread round5 報告

- **刊期**：2026-12-07–2026-12-13，**VOL.7**
- **校对员**：round5 独立校对（subagent，第五轮；与 M1 fix+sync builder 独立）
- **日期**：2026-12-07（UTC 08:0x–08:2x）
- **范围**：`production/2026-w50/2026-w50-ja-fr/` 全量（源码 / SVG / print PDF / web PDF / .text.md），对照 `production/2026-w50/core-ja/`（M1 后）与 M1-FIX-LOG
- **结论：定稿（M1 后全量校对零问题）**

Round 4 的 FINAL 确认随 M1 重渲染作废；本轮为 post-fix 确认，全量重跑、零问题。

## 0. 基线 SHA 复核（先决条件，通过）

M1 基线与实测逐字节一致，未漂移：

| 产物 | 大小 | SHA-256（实测 = 基线） |
|---|---|---|
| print `Lucerna-VOL7-JA-FR.pdf` | 19,435,818 | `8fbfd0750915a812654767b2b85e0da11e81ba1e6285337144887ca47b43b82e` |
| web `Lucerna-VOL7-JA-FR-web.pdf` | 2,368,840 | `fa2d7bcfa0ba353c5f0e92ac642264fdf4296900a47e2cdfc55257d402ff2fa8` |
| text `2026-w50-ja-fr.text.md` | 54,364 | `1b6ce5f4d683fc16eacbcd07b9c0ad805295ace0c2a563bea24e7de752213da6` |

core-ja 亦复核：print `c74bb15531f5ca1a873eb7e51dbb3a0966dfed22c5c1bc9226937a2b30064f6c` / web `6f80eda619e216fc488d04bebbdb39d99a6fb447a4ca5aea1296885f349a878d` / text `a3bc85ac6f34b575eb734bf384cb61e3eef20feb9129e514ece82e6e70889e50`，与任务基线一致。KIT §3 含三行 M1 SHA。

## 1. M1 项逐项验证：14 处全在位，过去时，四层贯通

| # | 位置 | 改后形态 | 源码 / SVG / 双 PDF / text.md |
|---|---|---|---|
| 1 | content12.py:27 封面横幅 | 発表されました | ✓（P1 SVG ×1；print/web ×10 汇总见下） |
| 2 | content12.py:40 P1 para 1 | 発表されました ×3 | ✓ |
| 3 | content12.py:42 P1 para 3 | 発表されました | ✓ |
| 4 | content12.py:54 ex 1 题干（键 1） | 発表されました | ✓；键仍为 1 |
| 5 | content12.py:58 ex 3 题干（键 7） | 発表されました | ✓；键仍为 7 |
| 6 | content12.py:127 P1 mini-feature | 発表されました | ✓ |
| 7 | content12.py:151 Q7（键 A） | 発表されましたか | ✓；键仍为 A |
| 8 | content12.py:76 trend box | 31組が挑んだ | ✓（P1 SVG ×1） |
| 9 | content7.py:33 P7 B1 lead | 発表されました | ✓ |
| 10 | content7.py:116 P7 引句 + 法语 gloss | a été annoncé | ✓（gloss ×1；Q1/Q7 注记 ×2） |
| 11 | content56.py:17 P5 lede | 開かれました / ありました | ✓ |

层间计数（去空白拼接后）：text.md `発表されました` ×10、`挑んだ` ×1、`a été annoncé` ×3；print/web raw 亦为 10/1/3 且逐字节相同。SVG 分页计数吻合：P1 発表されました ×9（横幅 1 + para1 3 + para3 1 + 题干 2 + mini-feature 1 + Q7 1）、P7 ×2、P3 ×1（红白 11/13 旧有过去时）、P8 ×1（Q139 旧有过去时）；P1 挑んだ ×1。另两处源码 past（content34.py:20 红白、content8.py:74 Q139）为 M1 前已有的正确过去时，非 M1 改动。

**Keepers 全数保留未来时，未误改**：content12.py:64（漢字 ex，Dec 14）、:173（slot-6，Dec 10）、content7.py:123（漢字引句）、另 content34.py:21、content56.py:133、content7.py:56 亦为 Dec 10/14 未来时。text.md `発表されます` 恰为 4（Dec 10 ×2、Dec 14 ×2）；法语 `est annoncé` 恰为 4，皆为漢字 keeper（P7 :123 ×1 + P8 答案键 ×3）。

## 2. 时制一致性全版扫查：零新增问题

源码其余未来时动词逐项核对，皆为未到期的正确未来时：冬奖 Dec 10 支給されます（:171/:172/:266、content56.py:133、content7.py:117、content8.py:70）、紅白 Dec 31 放送されます（content34.py:92/93）、GP Dec 10 開幕します/開かれます（content34.py:121/178）、FNS Dec 9 放送されます（content8.py:72）、漢字 Dec 14 決まります（content7.py:48/52）、M-1 敗者復活 Dec 20 決まります（TO-FILL 项，见 §4）。无任何已公布结果仍写未来时。

## 3. 练习全量重推：150/150，键全对

本轮重跑 `ex_audit.py`（`ex-audit-r5-fr.json/.txt`）：**TOTAL 150**，与 round 4 / M1 一致。P8 抽取 150/150；`p8.py compare` vs core **CLEAN**，keydiff 恰为 **[137–140]**（Traduire 法语译句，读者语言预期差异）；self compare CLEAN，keydiff []。M1 改动的三处题干键（1 / 7 / A）与正文一致，未变。

## 4. 未填项：恰为 2

- **slot 6 国家公务员冬奖**：`content12.py:174` TO-FILL 桥仍在；正文只写“12月10日に支給されます”，未编造金额。✓
- **M-1 敗者復活**：`content56.py:20` TO-FILL 桥仍在；P5 正文“敗者復活の1組は、12月20日の敗者復活戦で決まります”未编造组名。✓
- 内容文件 TO-FILL 总计恰为 2；text.md / print / web 内 TO-FILL 亦各为 2。

## 5. 几何门禁（本轮重跑 `gates-fr.log`，`== ALL GATES r5-fr DONE 2026-12-07T08:22:13Z`，27 步 RC=0，0 GATE FAILED）

| 门 | 本轮结果 | 与 M1/round4 比 |
|---|---|---|
| ex_audit | TOTAL 150，RC=0 | 一致 |
| freeze baseline | 8/8 SVG 逐字节一致 | 一致 |
| freeze diff vs core | CJK 14、Latin 421 | 与 M1 log 一致（U+3000×11/語×1/ま×1/す×1） |
| p8 extract/compare | 150/150；vs core CLEAN keydiff [137–140]；self CLEAN | 一致 |
| occlusion | selftest 6 类全触发，audit **0 flags** | 一致 |
| checks.py | BARE 2（golden 短语）、KINSOKU 0、P6 chart rects 在位 | 见注① |
| bandscan | **OK** | 一致 |
| sweep | **0 flags** | 一致 |
| wrap-check R4 | **0 remaining**（28/28） | 一致 |
| lines | 1194（round4 1184，时制改动重排 +10） | 见注② |
| pdf-check | print=web 逐页（total 28657，round4 28638）、P8 spans 787，min 9.975pt，0 below 9.75 | 见注② |
| boxtitle | 44 titles / 526 lines，**0 DEFECT** | 一致 |
| spill | 36 boxes / 125 OBSERVE，**0 SPILL** | 一致 |
| verify_fanout fr | problems=0 | 一致 |
| pdftotext 3 模式 | default 52110 / layout 105101 / raw 51135，print=web 逐字节一致 | 与 M1 log 一致 |
| verify-fill | problems=0 | 一致 |

注①：checks.py 有一行 `BARE 0 流行語の大賞は、1日（火よう日）に発表されます。`——该 golden 短语本身就是 M1 改掉的未来时句（现为発表されました），BARE 0 是 M1 改动的预期后果，非缺陷；其余 golden 短语仍为 BARE 2。门禁 RC=0。
注②：lines +10、pdf total +19、P8 spans 785→787，皆为时制改动（挑む→挑んだ +1 字等）引起的重排，wrap-check 0 remaining、boxtitle/spill/occlusion 全绿佐证无溢出。

**目检**：P1（`p1-r5.png`）、P5（`p5-r5.png`）、P7（`p7-r5.png`）由 SVG 重渲染后逐页看过——横幅、trend box、P1 para、mini-feature、Q1/Q7、P5 lede、P7 B1 段 + 今週のフレーズ（a été annoncé / est annoncé 并列）均无溢出/遮挡/错行；P5 TO-FILL 桥在位。

## 6. 沿用注记（round4 §7 四项，本轮仍成立，未变）

P2 中央值未注总体；P6 人事院月数未逐字核实；P7「merci de」小字提示欠准；「書いて送ってください」顿号不一致——皆无题目考查，**不计问题**。

## 7. 工作目录与证据 / 本轮未改动

- 本轮工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fr-round5-dec06/`——`gates-fr.log`、`run-gates-r5.sh`、`verify-fill.py`、`ex-audit-r5-fr.json/.txt`、`freeze-diff-r5-fr.json`、`p8-extract-r5-fr.json`、`p8-compare-r5-fr.json`、`p8-compare-self-r5-fr.json`、`occlusion-r5-fr.json`、`ja-fr-lines-r5-fr.txt`、`print/web-r5-fr-*.txt`（三模式）、`boxtitle-r5-fr/`、`spill-r5-fr/`、`p1-r5.png` / `p5-r5.png` / `p7-r5.png`（目检渲染）。`freeze-out-r5-fr/`（freeze baseline 重建副本）已按脚本清理。
- 本轮未修改任何源码、SVG、PDF、KIT 或 text.md（本报告除外）；未 commit、未 push、未跑 lint、未碰 render 锁。门禁为 lock-free 全程（`run-gates-r5.sh`，由 M1 版改编），与他轮无冲突。
