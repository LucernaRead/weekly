# FIX1 日志 — 2026-w50 it-zh-cn（round1 六项之三项修复）

- 版：it-zh-cn（目标语意大利语，读者母语简体中文），VOL.7，刊期 2026-12-07–2026-12-13
- 执行：fix1 员；日期 2026-12-05（America/Toronto 2026-12-04 夜）
- 范围：只修 P-03 / P-04 / P-06；P-01、P-02 只复核不动源码；P-05 不动（核心层待 fix9，已知待修项）。不动核心、不动其他内容。
- 工作目录：版目录 `production/2026-w50/2026-w50-it-zh-cn/` + scratch
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-it-zh-cn-fix1/`。
  未 commit、未 push、未碰 rebase、未动其他周、未动核心。未运行 dump_reg.py。
  freeze `--out` 指到本 scratch，绝未指版目录。

## 前情：上一次 fix1 尝试的遗留状态

接手时发现已有一次 fix1 尝试的痕迹（2026-12-05 01:53–01:55 UTC）：
`content12.py` / `content56.py` / `content8.py` 已被改过，`run.py` 已全量跑完
（`scratch-it-zh-cn-fix1/run.log`，150 题），但 `render-fix1.sh` 在等锁时
（锁主 it-fix8-render）停住、进程已不在。本次工作：逐项核验已改源码在
已重渲 SVG 里的实际效果，不轻信改过即修好。核验结果：P-03、P-04、P-06-P2
均已在 SVG 里修好；**P-06-P5 未修好**（见下文），另在核验中发现一处同类
孤儿句号（P5 练习桥接句），一并修复。

## 源码改动（只改讲解层，核心意大利语一字未动）

### P-03 · 答案 100 繁体字 + “流水”译法（前次尝试已改，本次核验通过）

- `content56.py:234`：`'所得税流水階段扩大（第9条）。'` →
  `'所得税第二档级距扩大至55,000欧元（第9条）。'`
- 核验：P8 SVG 答案 100 印 `100. scaglione — 所得税第二档级距扩大至55,000欧元（第9条）。`；
  text.md:1225 同文；全文 `階` 0 命中；P8 卡片目检确认（`p8-ans100-fix1.png`）。

### P-04 · P8 答案 117/118/119 补中文简析（前次尝试已改，本次核验通过）

- `content8.py:25/27/29`，三条各补一句中文简析：
  - 117：`'米兰大教堂圣诞市场12月1日开市。'`
  - 118：`'圣雷莫青年组决赛在12月11日周五。'`
  - 119：`'预算法案修正案约6,558条。'`
- 核验：P8 SVG 答案附录 117–119 均带中文，与相邻 116/120 体例一致；
  text.md:1263/1265/1267 同文；P8 卡片目检确认（`p8-ans117-fix1.png`）。
- 137/138/140（改正题意大利语-only）round1 留待复核定夺，本次未动。

### P-06 · E TU? 框中文句号换行孤立

- **P2（前次尝试已改，本次核验通过）**：`content12.py` E TU? 中文句改为
  `圣母节桥周你做什么？写两句意大利语寄给编辑部，最好的将登载在第8期第7版读者来信栏。`
  wrap() 实测 3 行，末行 `者来信栏。`，句号有所依附；P2 卡片目检确认（`p2-etu-fix1.png`）。
- **P5（本次修，前次尝试的修法无效）**：前次尝试只在句末加 `吧`
  （`写两句意大利语吧。`），wrap() 实测仍为两行、次行独占 `吧。`——SVG 已证实未修好。
  本次改为 `最喜欢哪位年轻歌手？写两句意大利语。`（去 `你`，承前文 E TU? 设问对象；
  意大利语原文 `Scrivi due frasi in italiano` 的 `意大利语` 与 `年轻歌手` 全部保留）。
  改动两处（`content56.py:49` 的 `eh` 行高计算与 `:55` 的 `p.para` 行），wrap() 实测
  1 行；P5 卡片目检确认（`p5-etu-fix1.png`），单行、无孤儿标点。
- **P-06 同类（本次核验发现，一并修）**：P5 练习桥接句
  `用正文中的单词填空。注意：有些词要用复数。` 换行后 `。` 独占一行（SVG 元素核实），
  与 P-06 同类缺陷、round1 未点名。`content56.py:78` 去冒号改为
  `用正文中的单词填空。注意有些词要用复数。`，wrap() 实测 1 行；P5 SVG 全页
  孤儿标点元素扫描为 0。

## P-01 / P-02 复核结论

- **P-01（freeze baseline）**：`freeze.py baseline` rc=0，**8/8 SVG byte-identical**。
  核心 fix8 build 14 已落地：核心 p2 现为 `dddac2c6…`（与重制一致，18.20/17.30
  不一致已消除），核心 p6 现为 `9d232894…`。核心侧已解决，本版未动核心。
  （本次 freeze baseline 在渲染前跑，out 指本 scratch；核心 SVG 前后重哈希确认未动。）
- **P-02（UEFA 排名句）**：源码 `content56.py:184` 核验为 `6ª`，**未改动**；
  重渲后成品 P6 SVG 与 text.md:717 均印 `Nel ranking stagionale l'Italia è 6ª con 9,214 punti.`。
  按协调员 01:50 最终裁定（6ª 正确），成品与源码一致，潜伏缺陷已随重渲消除。
- **P-05**：未动。P4 Nota `il girone` 仍为已知待修项（核心层，待 fix9）。

## 渲染（取锁 → render.py → webpdf.py）

- 锁：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/render.lock.d`
  （注：任务文本所写的 `weekly-git/tools/render.lock.d` 不存在；各版实际共用的锁即此 goals
  路径，与版本内已有的 `render-fix1.sh` 一致，故用此路径，未新建第二把锁。）
- 取锁：noclobber + 读回验 token，5 秒紧轮询；第 161 次尝试得锁
  （token `it-zh-cn-fix1-2026-12-05T04:11:17Z`，等约 13.5 分钟；期间锁主依次为
  fr-sync-D → it-sync-A → it-sync-C-zh-tw → zh-cn-de-fix1b2；未删/未改他人 owner.txt）。
- 渲染前内存 available 1144MB（≥500MB 门过）。
- `render.py` rc=0；`webpdf.py` rc=0（44,665 text bytes）；验自己 token 后释放锁。
  （`run.py` 全量在取锁前跑过：rc=0，150 题，0 FLOW OVERFLOW / HEAD TOO WIDE；
  相对接手时状态仅 p5 SVG 变化，其余 7 页逐字节相同。）

## 三产物新指纹（2026-12-05 04:25 UTC 渲染）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| 印刷 PDF `La-Lucerna-VOL7-it-zh-cn.pdf` | 13,333,837 B | `3b38f0d63c0f1313c8d3c7e1a37b85cbcc680d34d16e6760071b1f23ed576aa0` |
| 网页 PDF `La-Lucerna-VOL7-it-zh-cn-web.pdf` | 1,375,925 B | `81d2ebba39df77c0a0a1eb1cbce407f41664a29e38db6728a0cbe9bc557ebd06` |
| 正文 `2026-w50-it-zh-cn.text.md` | 43,989 B，1329 行 | `2fd04aa83f5342fbd95cd9914d76f18acaef48360d6ce0e6fbdfb69dbeedbcbc` |

旧指纹（round1，作废）：print 13,334,055 B `f6e30aec…`、web 1,376,679 B `e4ea54c7…`、
text.md 43,987 B `96c71954…`。Cards 共 7,248,302 B；P1/P3/P4/P7 卡片与 round1
逐字节相同（`33cc45e0` / `77cd6873` / `b54859b0` / `3431ed99`）。

## 门禁逐项结果（全部独立重跑，本 scratch 有日志）

| 门 | 工具/方法 | 结果 |
|---|---|---|
| freeze baseline 8/8 | `tools/freeze.py baseline`（--out 指本 scratch） | **PASS 8/8，rc=0**。核心 SVG 前后重哈希未动 |
| freeze diff 核心 vs 版 | `tools/freeze.py diff`（无 --strict-cjk；该旗只用于同版前后比对，核心 vs 版加 CJK 讲解层为合法新增，见下注） | **PASS rc=0**。新增 CJK 2450 字（round1 为 2411，+39 为本次 P-04 中文 + P-06 改写）；新增拉丁串 246（与 round1 相同）。p2 +51/-26、p5 +46/-26、p8 +721/-187，其余各页与 round1 相同 |
| p8 extract 150/150 | `tools/p8.py extract` | **PASS**。核心 150/150，本版 150/150 |
| p8 compare vs 核心 | `tools/p8.py compare` | **CLEAN**。missing=[]，extra=0，keydiff=[150]（Q150 写作题，无键，信息性） |
| occlusion audit | `tools/occlusion_audit.py`（--selftest） | **0 flags**，本版与核心各 0；自检 OK（6 类植入全部触发，干净对照静默） |
| boxtitle check | `tools/boxtitle_check.py` | **0 DEFECT**。24 标题，228 正文行（round1 为 229，桥接句由 2 行并为 1 行所致），0 OBSERVE，0 marginal |
| spill sweep | `tools/spill_sweep.py` | **0 SPILL**。29 框，86 候选，86 OBSERVE |
| print/web 文字层逐页一致 | pdftotext（raw + -layout） | **PASS**。raw 各 44,665 B，`cmp` 逐字节相同；-layout 各 100,415 B，逐字节相同。两 PDF 各 8 页，1462.5×2025 pt |
| P8 最小字号 ≥9.75pt | PyMuPDF 逐 span | **PASS**。print 与 web 各 833 spans，0 个低于 9.75pt；最小值恰为下限 9.75pt |
| .text.md 答案附录 150 distinct | 脚本统计 | **PASS**。150 个不同题号，missing=[]，extra=[]；`階` 全文 0 命中 |
| E TU? / 答案目检 | 新 cards 裁图 | **PASS**。P2 三行末 `者来信栏。`、P5 单行、答案 100 / 117–119 均目视确认 |

注：`freeze diff --strict-cjk` 对核心 vs 版误用会 rc=1（讲解层合法新增 CJK 2450 字
≠ 0），该旗只适用于同版前后比对（freeze.py:33、:417）；round1 同样跑的是无旗 diff
（rc=0）。本次先误跑一次有旗版（rc=1，见 `freeze-diff-strictcjk.log`），随即按 round1
做法重跑无旗版 rc=0；数字本身与有旗版一致。

## 未定稿声明

修完 ≠ 定稿。P-05（核心层 fix9）仍待修；TO-FILL 7 处仍待填数；须另派独立
第 2 轮全量校对，一整轮零问题才算定稿。
