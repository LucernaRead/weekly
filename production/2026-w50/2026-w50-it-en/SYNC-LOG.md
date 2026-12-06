# SYNC-LOG — 2026-w50-it-en（意大利语周报 VOL.7 · 英语讲解版）7ª→6ª 同步

- 日期：2026-12-02（UTC）；执行：it-sync-A（W50 it 同步 A 组员）。
- 同步依据：core-it round6 16:26 裁定——it-* 11 版现为 build 11 状态，**18.20 是正确的，只改 7ª→6ª，绝不把 18.20 改成 17.30**。fix7 把两处都改错了方向；fix8 正在并行修核心（content56.py:183 7ª→6ª、content12.py 三处 17.30→18.20）。本同步只改各扩散版，不碰 core-it。
- 过程注记：19:05 首次渲染成功（run.py rc=0、TOTAL 150、render.py rc=0、export rc=0），但自写核验脚本用 `grep -c` 行数计 `18.20`（SVG 三处同在一行，行数=1）误判失败 rc=5；已改成 `grep -o`  occurrence 计数并验证通过。19:21–19:23 重新全量渲染（同源确定性重跑），以下产物与门禁均为 19:23 渲染的结果。锁 `it-sync-A-2026-12-02T19:12:38Z pid=37916`（111 次 5 秒轮询取到），渲染前内存 1107MB 可用；释放前验 owner 一致。

## 一、改动清单（仅一处）

| # | 位置 | 改前 | 改后 |
|---|---|---|---|
| 1 | `content56.py:183`（P6 UEFA 排名盒） | `Nel ranking stagionale l'Italia è 7ª con 9,214 punti.` | `Nel ranking stagionale l'Italia è 6ª con 9,214 punti.` |

- 讲解层译文检查：全版 `.py` 检索 `7ª` 仅此一处，无讲解层译文引用该排名句（`SETTIMA EDIZIONE` 为 VOL.7 刊头，与排名无关，未动）；`9,214` 分数未动。
- **18.20 三处一字未动**：`content12.py:171`（`alle 18.20, si accende l'albero…`）、`:190`（`7 dicembre, ore 18.20: Gubbio accende…`）、`:213`（`Lunedì 7 dicembre, ore 18.20`）。`17.30` 全版 0 处。
- 改后与核心版关系：核心快照（本同步门禁所用，见 §三）仍为 fix7 态 build 13（p6 `7ª`、p2 `17.30`×3）；fix8 落地后核心将为 `6ª` + `18.20`×3，与本版逐字一致。

## 二、同步前后 SHA

| 产物 | 同步前（fan-out A 态） | 同步后（2026-12-02 19:23） |
|---|---|---|
| 印刷版 `La-Lucerna-VOL7-it-en.pdf`（8 页） | 12,072,230 字节，`e170f5935ac27ef36ee8e872a42264e26438d9fb18c64a1e2db56ba7c469a6dc` | **12,072,229 字节，`600017047919bcbfa82ca84ee779254cb0444baab649aa7918ea2f56020deda2`** |
| 网页版 `La-Lucerna-VOL7-it-en-web.pdf`（8 页） | 1,072,841 字节，`bf07889dfde15acb83d203a9954b8de69c12ac2e6fd9e0a4410bf5ccf31c6e4e` | **1,072,841 字节，`fc97c6d7e3b683adef1dd1b048bd80abc7df267e07088e2b679bc92a17283ab6`** |
| `.text.md` `2026-w50-it-en.text.md` | 44,091 字节，1323 行，`f8092306aa17a657fdfd52e3bb0301e46c6f4c4f7cb1626bfd2985839c731708` | **44,091 字节，1323 行，`51a34e94efe58d295322f0bac95ebdf4e27627a41e869dbb2dc8a95f44ad270c`** |
| SVG `p6-approfondimento.svg` | `83e6628e03446029be7db9141a6074575918f51a7ca1ae05063e3d7c1f546d9f` | **`9c87763591d3c0e4d705d7cb19e822f9e9abba917e00381df69d4b445eb73819`** |
| SVG 其余 7 页 | p1 `acee2063…`、p2 `291c9efd…`、p3 `e016888c…`、p4 `ec77ea61…`、p5 `86b47f10…`、p7 `f393447f…`、p8 `d783e9ee…` | 与同步前逐字节相同 |
| Cards `cards/` P1–P8 PNG | 合计 6,876,517 B | 合计 6,876,737 B（仅 p6 卡变） |

- print −1 B、web ±0 B、text.md ±0 B：`7ª`→`6ª` 等长替换，PDF 字节差为压缩/元数据波动；SHA 已变，内容确已变（§三核验）。
- `.text.md` 行 711 为新句 `Nel ranking stagionale l'Italia è 6ª con 9,214 punti.`；`7ª` 全文 0 处；`18.20` 3 处。

## 三、核验结果（源码 + SVG + print/web PDF 文字层 + `.text.md`）

- `6ª con 9,214`：源码 1 处、p6 SVG 1 处、`.text.md` 1 处（行 711）；print/web 文字层各 1 处。
- `7ª`：源码/SVG/print/web/`.text.md` **全 0**。
- `18.20`：源码 3 处、p2 SVG 3 处、`.text.md` 3 处；print/web 文字层各 3 处。`17.30` 五层全 0。
- 冻结裁决：仅 p6 SVG 变，其余 7 张逐字节同前（§二）。

## 四、门禁结果（同步后独立重跑，全绿）

解释器一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`；日志在 `hidden_files/w50/scratch-it-sync-A/`（`*en*`）。

| 门禁 | 结果 |
|---|---|
| `tools/freeze.py baseline`（本版自复现） | **8/8 SVG byte-identical**（`freeze-baseline-en.json`，ok=8；shipped SVG 未动） |
| `tools/freeze.py diff`（核心快照 vs 本版） | rc=0；新增 CJK 44 字（全为 U+3000 全角空格，与同步前 KIT 值相同）、新增 Latin 串 374（同步前 370；**+4 为预期**：快照核心为 fix7 态 build 13，三处 `17.30` + 一处 `7ª` 与本版 `18.20`×3 + `6ª` 逐字不同，fix8 落地后核心与本版一致，该差即消失） |
| `tools/p8.py extract --total 150` | 印出注记集 **150/150** |
| `tools/p8.py compare`（对核心快照 P8） | **CLEAN**，missing=[]，extra=[]，keydiff=[45, 134, 150]（与同步前 KIT 相同，信息性） |
| `tools/occlusion_audit.py` | 自检 OK（6 类 planted 全触发，干净对照静默）；**0 flags**，核心 0 flags，NEW vs core 0 |
| `tools/boxtitle_check.py` | **0 DEFECT**，24 titles，208 body lines |
| `tools/spill_sweep.py` | **0 SPILL**，29 boxes，62 candidates，62 OBSERVE |
| Print/Web 文字层 | 各 8 页，PyMuPDF 逐页 identical；`pdftotext` 各 **44,719 B，逐字节相同** |
| P8 最小字号（PyMuPDF 实测） | print 与 web 均为 **9.75pt**（keys 区与整页最小值同为 9.75pt，恰为下限，与核心同） |
| `.text.md` 答案 | distinct 150，missing=[]，extra=[] |

## 五、文件与日志

- 本日志：`production/2026-w50/2026-w50-it-en/SYNC-LOG.md`。
- KIT 已同步更新：`WEEKLY-KIT.md` §交付物（新 PDF SHA/大小、cards 合计）与新增「同步记录」一节。
- 门禁与核验日志：`hidden_files/w50/scratch-it-sync-A/`（`sync-en.log`、`render-en.log`、`freeze-baseline-en.json/.log`、`freeze-diff-en.json`、`p8-extract-en.json`、`p8-compare-en.json`、`occlusion-en.json`、`boxtitle-en/`、`spill-en/`、`gates-en.json/.log`、`presync-svg-en.txt`、`postsync-svg-en.txt`、`core-svg-snap-en/`、`mytoken.txt`）。
- 未动：核心版 `core-it`（只读快照核对）、`FIX1-LOG.md`（无此文件）、历史校对记录；未跑 `lint --write` / `insert.py`，未 commit，未 push，未发 Discord，未直接 import 任何 `content*.py`。
- 收尾不等于定稿：独立全量校对另派。

## 六、7ª 复核同步——12-02「6ª 正确」裁定撤销（2026-12-05）

- 协调员裁定（2026-12-05 01:30 UTC）：**7ª 正确，6ª 错误**，12-02
  16:26「6ª 正确」裁定撤销。依据：原句「ranking stagionale」指
  赛季系数表；2026-11-26 周四欧联/欧协联之后赛季表为英格兰
  10,708、葡萄牙 9,900、比利时 9,725、德国 9,571、土耳其 9,500、
  西班牙 9,281、**意大利 9,214 第 7**（六个独立来源一致）；
  「第 6」的表（意大利 9,214、西班牙 9,125）是五年系数欧冠附加
  名额表，是另一张表，不能作「第 6」的依据。it-ru round1 R1-1
  的举证成立。本节以上内容全部作废，执行 6ª→7ª 复原。
- 改动（仅一处）：`content56.py:183`
  `Nel ranking stagionale l'Italia è 6ª con 9,214 punti.` →
  `… è 7ª con 9,214 punti.`；`content12.py` 的 `18.20` 三处一字未动；
  `La 6ª giornata di Champions…` 原句保留。改后全版 `6ª con 9,214`
  零残留。
- 渲染：取锁 `it-sync-B-en`（约 01:39:53Z 取到）、`run.py` rc=0 /
  TOTAL 150、`render.py` + `export_it_A.py` rc=0；渲染
  01:40:16–01:44:35Z。仅 p6 SVG 变化（`9c877635…` → `83e6628e…`，
  即 6ª 同步前原值），其余 7 张逐字节相同；三产物 SHA 全部回到
  6ª 同步前数值（确定性重建的旁证）。
- 门禁（复原后全部独立重跑，核心 SVG 已为 fix8 build 14：
  7ª + 18.20，与本版一致，故 freeze diff 核心修正串为 0）：
  freeze baseline **8/8**；freeze diff rc=0（新增 CJK 44、Latin
  370，与 6ª 同步前 KIT 值相同）；adjudicate_it_A **PASS**；p8
  extract **150/150**、p8 compare **CLEAN**（keydiff=[45, 134, 150]，
  与前同）；occlusion **0 flags**；boxtitle **0 DEFECT**（24 titles，
  208 body lines）；spill **0 SPILL**（29 boxes，62 candidates，
  62 OBSERVE）；溢出扫查 0 flags；print/web 文字层各 **44,719 B**
  逐字节相同；P8 最小字号 **9.75pt**；`.text.md` 答案 distinct 150。
  8 卡逐张目检（P6 UEFA 框 `7ª` 在位，无溢出）。
- 新产物：print `La-Lucerna-VOL7-it-en.pdf` 12,072,230 B，
  sha256 `e170f5935ac27ef36ee8e872a42264e26438d9fb18c64a1e2db56ba7c469a6dc`；
  web 1,072,846 B，
  `c55fe52a6784b8125991adc96fd67bb15a6beaccee9988e1125304860d0f3e8b`；
  text.md 44,091 B，1323 行，
  `f8092306aa17a657fdfd52e3bb0301e46c6f4c4f7cb1626bfd2985839c731708`；
  cards 合计 6,876,517 B。详见 `SYNC-LOG.md` 本节与 KIT「同步记录」。
- 本版仍**未定稿**；本轮未跑 insert.py，未 commit，未 push，未发
  Discord；未跑 `node lint.mjs --write`，未手改 index.json。

## 七、6ª 再同步——core-it fix8 build 14 落地后重渲染（2026-12-05）

- 背景：协调员最终裁定（2026-12-05 01:50 UTC）：**6ª 正确**，
  01:30 的「7ª 正确」裁定撤销（UEFA 官网 EPS 官方表：意大利
  9,214 第 6）。core-it fix8 build 14 已于 01:53–01:54 渲染落地
  （print 12,066,158 B `b9bfeab4…`、web 1,066,915 B `ec381be1…`；
  `content56.py:183` 为 6ª，Gubbio 三处 18.20）。it 家 11 版源码
  04:0x 实测全部为 6ª；本版源码已是 6ª，**本轮未改源码**。
- 同步前盘上状态：print PDF 仍为 01:40 的 7ª 渲染（12,072,230 B，
  `e170f593…`，印 `è 7ª con 9,214`）；源码 `content56.py:183`
  为 6ª、`content12.py:171/:190/:213` 为 18.20×3。另注：
  `content12.py`、`content34.py`、`content8.py` 的 mtime 为
  01:58:55（01:59 it-en-fix1 员被 cron 取消前重写），故 p2/p8
  SVG 字节与 12-02 19:23 态不同（见下），内容经门禁验证无误。
- 取锁：`it-sync-A-2026-12-05T04:07:50Z pid=13681`，133 次 5 秒
  轮询后约 04:18:35 取到。轮询初锁主为过期锁
  `it-en-fix1-2026-12-05T01:59:14Z`（该员 01:59:14 取锁、
  01:59:21 被 cron 超时整树取消，未释放；无存活进程、无文件
  活动；其 `scratch-it-en-fix1/lock-token.txt` 与 owner.txt
  内容一致）。**本员未删/未改他人 owner.txt**，过期锁由他方
  清除后轮询自然取到。渲染前内存 1082MB 可用；释放前验 owner
  一致，04:20:16 释放。
- 渲染：04:19:04–04:19:59；`run.py` rc=0、TOTAL 150（A2 47 /
  B1 70 / B2 33，model words 91）、`render.py` rc=0、
  `export_it_A.py` rc=0（44,155 B，150 题，660 recorded
  strings）；无 FLOW OVERFLOW / TOO WIDE 警告。
- 核验：源码/SVG/print/web/`.text.md` 五层一致——`6ª con 9,214`
  各 1 处（`.text.md` 行 711）、`7ª` 全 0、`18.20` 各 3 处、
  `17.30` 全 0。print PDF 文字层实测 `è 6ª con 9,214` 1 处、
  `è 7ª con 9,214` 0 处、`18.20` 3 处；`La 6ª giornata` 原句
  保留。Basilicata 在 P2 名单与 `.text.md` 各 1 处（fix4 R4-1
  未丢）。
- SVG 变化（vs 01:40 的 7ª 渲染）：p6 `83e6628e…` →
  `9c877635…`（6ª 值，与 12-02 6ª 同步态相同）；p2
  `291c9efd…` → `1f4bdc04…`、p8 `d783e9ee…` →
  `34277c31…`（01:58:55 源码重写所致，文本内容经门禁核对无
  误）；其余 5 张逐字节相同。
- 门禁（全部独立重跑，全绿；核心快照为 fix8 build 14 态
  6ª + 18.20，与本版一致）：freeze baseline **8/8**；
  freeze diff rc=0（新增 CJK 44、Latin 372；与 12-02 的 374
  之差为核心已纠回 6ª/18.20，修正串消失）；p8 extract
  **150/150**、p8 compare **CLEAN**（missing=[]、extra=[]、
  keydiff=[15, 150]；12-02 为 [45, 134, 150]，核心 P8 键随
  fix8 变化，信息性）；occlusion **0 flags**；boxtitle
  **0 DEFECT**（24 titles，208 body lines）；spill **0 SPILL**
  （29 boxes，62 candidates，62 OBSERVE）；print/web 文字层各
  **44,784 B** 逐字节相同；P8 最小字号 **9.75pt**；`.text.md`
  答案 distinct 150。
- 新产物：print `La-Lucerna-VOL7-it-en.pdf` 12,072,251 B，
  sha256 `8787a6230219177dd04347f9fefbcc7a2a8e5643a8e28299172e438b1f450f3d`；
  web 1,072,860 B，
  `f1e55750730501f6e44243afaf401e202e752ed618b156c4e170542fc4e98a8b`；
  text.md 44,155 B，1323 行，
  `15aeb365e683f3b7e876b5e2bf2f5dbcc52ad577c174d8d368291599d06d9be5`；
  cards 合计 6,885,131 B。
- 本版仍**未定稿**；本轮未跑 insert.py，未 commit，未 push，未发
  Discord；未跑 `node lint.mjs --write`，未手改 index.json。
  日志：`hidden_files/w50/scratch-it-sync-A/`（`sync-en.log`、
  `render-en.log`、`freeze-baseline-en.json/.log`、
  `freeze-diff-en.json`、`p8-extract-en.json`、`p8-compare-en.json`、
  `occlusion-en.json`、`boxtitle-en/`、`spill-en/`、
  `gates-en.json/.log`、`postsync-svg-en.txt`、
  `core-svg-snap-en/`；12-02 旧日志另存为 `*-20261202.bak*`）。
- 补记（04:33）：it-en-fix1b 员持锁重渲染本版（print 04:33:32、
  web 04:33:46、text.md 04:33:48；源码一字未动，mtime 仍为
  01:58:55）。现盘 print 与 text.md 与本轮逐字节相同
  （`8787a623…` / `15aeb365…`）；web 为 1,072,866 B
  `3e26d624…`（本轮 1,072,860 B `f1e55750…`，差 6 B，webpdf
  输出非确定性字节差）；print/web 文字层仍各 44,784 B 逐字节
  相同，`è 6ª con 9,214` 1 处。KIT 交付物已按现盘更新。

## 八、fix9+fix10 同步——core-it build 15/16 落地后重渲染（2026-12-05）

- 任务：it-sync-A（A 组 en/de/fr/es），把 core-it fix9（build 15：
  P2 `il presepe`、P4 `il pareggio`/`la rimonta`/`il girone`、P6
  `la copertura` 五词补入正文）+ fix10（build 16：Q18 题干加
  `(andare)`，`content12.py:243`，键 `andiamo` 不变）同步进本版。
  核心已于 2026-12-05 10:09 UTC round8 零问题定稿（build 16）。
- 源码改动（6 处，与核心逐字一致；讲解层未动）：`content12.py:170`
  presepe 句、`content12.py:243` 题干 `(andare)`、`content34.py:123`
  pareggi 句、`content34.py:125` rimonta 句、`content34.py:126`
  girone 句、`content56.py:125` copertura 句。改后逐行与核心核对，
  5 句正文 + 题干均与核心 build 16 逐字节相同，键 `andiamo` 不变。
- 渲染：10:30:56–10:31:43 UTC（锁 `hidden_files/w50/render.lock.d`，
  token `it-sync-A-2026-12-05T10:25:51Z pid=28123`，四版同一持有内
  串行；等锁时另有 it-sync-B（fix9fix10）与 zh-cn-sync-B 持有，
  未清锁）。run.py rc=0（TOTAL 150）、render.py rc=0、export rc=0；
  内存 1,769 MB。核验（空白归一化后计数）：6 串在 SVG 与 text.md
  各 ×1，旧裸题干 ×0；p8 SVG 与同步前逐字节相同
  （`34277c31…`）。SVG 仅 p2/p4/p6 变，p1/p3/p5/p7/p8 字节不变。
- 门禁（全部独立重跑，全绿；核心快照为 build 16）：freeze
  baseline **8/8**；freeze diff rc=0（新增 CJK 44、Latin 372）；
  p8 extract **150/150**、p8 compare **CLEAN**（missing=[]、
  extra=[]、keydiff=[15, 150]，与 fix8 轮相同）；occlusion
  **0 flags**；boxtitle **0 DEFECT**（24 titles，208 body lines）；
  spill **0 SPILL**（29 boxes，64 candidates，64 OBSERVE）；
  print/web 文字层各 **45,162 B** 逐字节相同；P8 最小字号
  **9.75pt**；`.text.md` 答案 distinct 150。头条溢出扫查 0 flags。
- 目检（8 卡全看过，本轮）：p2 presepe 句 + Q18 `(andare)` 在位；
  p4 三句在位；p6 copertura 句在位；p1/p3/p5/p7/p8 无变化、无
  溢出、无遮挡。P8 答案 18 仍为 `andiamo`。
- 新产物：print `La-Lucerna-VOL7-it-en.pdf` 12,072,464 B，
  sha256 `86336798ef105645b60521db70dff747a64310118f8c51859a074feb2fc936c3`；
  web 1,073,077 B，
  `4b0344bbdc4761253ba6149159df08dcac2d3b254f61e5f2f3de0ab9b3d6500a`；
  text.md 44,516 B，1323 行，
  `0e017bb4e163da5fe0d55e894d003762b64bfe693d3f824bc49c08b398b8004e`；
  cards 合计 6,938,678 B。
- 本版仍**未定稿**；本轮未跑 insert.py，未 commit，未 push，未发
  Discord；未跑 `node lint.mjs --write`，未手改 index.json。
  日志：`hidden_files/w50/scratch-it-sync-A/`（`sync-fix910-all.log`、
  `render-fix910-en.log`、`freeze-baseline-fix910-en.json/.log`、
  `freeze-diff-en.json`、`p8-extract-en.json`、`p8-compare-en.json`、
  `occlusion-en.json`、`boxtitle-en/`、`spill-en/`、`gates-fix910-en.json/.log`、
  `postsync-fix910-svg-en.txt`、`core-svg-snap-en/`、
  `sweep-fix910.log`、`normgrep.py`）。
- 附记：首轮驱动 10:11:18 拿锁后在核心快照核验处误退（SVG 换行
  导致 `due pareggi senza gol` 原串 grep 为 0，实为跨 `<text>` 行
  折行）；核验改为去标签+空白归一化后重跑通过。另 zh-cn-sync-B
  的锁 token 为紧凑格式 `20261205T1015Z`，锁脚本时间解析已补
  该格式（仅本员副本 `take_lock_fix910.sh`）。

## fix2 — Q15 还原 13 → 14（2026-12-05 13:49 UTC 重渲染）

- 裁定：Q15 正确键是 14，不是 13。F3（FIX1-LOG）误把 13 当正确，是误读教育部汇总表
  所致；Molise 大区决议 DGR 124/2026 证明 Molise 12 月 7 日停课，所以 14 正确。
- 源码：`content12.py:172` 段落 `sospese in 13` → `sospese in 14 tra regioni e province
  autonome`、开放名单删 Molise（剩 Emilia-Romagna, Lazio, Lombardia, Marche, Sardegna,
  Toscana, Basilicata 共 7 个）；`content12.py:233` Q15 键 13 → 14 + note 13 → 14。
  核验：Q15 语境 `14 tra regioni` 在位、`13` 零残留、全版 `Molise` ×0。核心 core-it
  一字未动；其他 it 版未动。
- 锁：token `it-en-fix2 2026-12-05T13:27:36Z pid=2296`，双锁；13:27:36 取 lock1、
  13:48:33 取 lock2；渲染前内存 1336MB；释放前逐字复核 token 一致。本次等锁历经
  两次 40 分钟上限超时、一次取锁后内存门拦截（269MB < 500MB，拒绝渲染）、两次
  服务重启杀死等待脚本，均按规矩释放重取，未删任何他人锁。
- 渲染：run.py rc=0（TOTAL 150；OVERFLOW / TOO WIDE 0 处）、render.py rc=0、
  export_it_A.py en rc=0。SVG 仅 p2/p8 变，其余 6 张逐字节相同。
- 门禁（全部独立重跑；日志 `hidden_files/w50/scratch-it-fix1-q45/`）：核心快照与
  fix910 一致；freeze baseline 8/8；freeze diff rc=0（新增 CJK 44、Latin 370）；
  p8 extract 150/150、p8 compare CLEAN（missing=[]、extra=[]、keydiff=[150]，
  Q15 的 keydiff 已消失）；occlusion 0 flags；boxtitle 0 DEFECT（24 titles，
  208 body lines）；spill 0 SPILL（29 boxes，64 candidates，64 OBSERVE）；print/web
  文字层各 45,154 B 逐字节相同；P8 最小字号 9.75pt；`.text.md` 答案 distinct
  150；adjudicate_it_A.py en FAIL `['content12.py']`——唯一差异为 F3a 另加的
  Sicily 复课附加句（`, tranne in Sicilia dove si rientra venerdì 8 gennaio`，
  核心无此句），本次按裁定范围未动，删留待协调员定夺。详见 `FIX2-LOG.md` §六。
- 新产物：print `La-Lucerna-VOL7-it-en.pdf` 12,072,460 B，
  sha256 `f1edbdd3228169d5ed96c0dfa0ee72d5b799072f4ecdd82a6e0ce30afc0fca9f`；
  web 1,073,078 B，
  `412108eb692eb814b4215e9f099de6766883ddb091838c479195140a9ff9c1c9`；
  text.md 44,508 B，1323 行，
  `7187401ffbcee893b790b0fe2a84bcbc9710d2638cf7faca2ac9910c4f60a94d`；
  cards 合计 6,937,902 B。
- 本版仍**未定稿**（须另派 round2 独立全量校对一整轮零问题）；本轮未跑 insert.py，
  未 commit，未 push，未发 Discord；未跑 `node lint.mjs --write`，未手改 index.json。
