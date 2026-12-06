# FIX1-LOG — 2026-w50-ru-ko (P-1 修复 + P-2 ABSTRACT.txt)

修复 agent：W50 ru-ko fix1。日期：2026-12-05（UTC）。
范围：只改 ru-ko 版内文件；不改核心、不改其他版；不 commit、不 push、不 lint、
不碰 ledger.md、run-log.md、stash、推循环。
依据：proofread-round1.md（结论：不定稿；P-1 blocking + P-2 待办）。

## 1. 改了什么

### P-1：P7 分隔线穿过读者信韩语披露行（blocking，唯一实质缺陷）

- 来源定位：`content7.py` 末段 `fy = 1816` + `p.hline(MX, RIGHT, fy - 14, OLIVE, 2)`。
  该线生成 P7 SVG `<line x1="88" y1="1802" x2="1862" y2="1802" stroke-width="2">`
  （占 y 1801–1803），横跨整版宽，与右侧读者信框（col3，x 1439.5–1862，
  y 1395.1–1902.6）相交。
- 修复（只改这一处几何关系，不改文字内容、不改其他页）：
  `p.hline(MX, RIGHT, fy - 14, OLIVE, 2)` → `p.hline(MX, RIGHT, fy - 36, OLIVE, 2)`，
  并在源码处加注释说明原因。`fy` 本身（1816）不动——分隔线下方 band 标题
  （`ФРАЗЫ НЕДЕЛИ`，基线 y=1840）与 8 条金句行位置全部不变。
- 不动项（按任务书）：8 处 TO-FILL 与 M4 四处时态切换（P1 副标题、ex 4、ex 55、
  ex 64 «начнётся»→«начался»）是 12 月 7 日生产日待办，本轮未填、未改；
  P6 HEAD TOO WIDE ×2 是 round1 已裁决的假阳性，未动。

### P-2：补 ABSTRACT.txt

- 新建 `ABSTRACT.txt`（单行，韩语，读者母语），格式与同族 ru-en/ru-es/ru-fr
  三版一致：刊名 + 本期真实主题/关键词 + 学习者搜索短语 + 目标语名/A2–B2/150 题。
- 内容（事实只取本期内容）：12월 6일 스파르타크–디나모 더비、12월 10일 세 편의
  첫선、모스크바 스케이트장과 축제、GTA VI와 AI 에이전트；러시아어 원문에 한국어
  해설，수준 A2–B2，연습 문제 150개。

## 2. 量测前后对比（P7 修复区，SVG 实测）

修复前（round1 渲染，2026-12-05 19:10 UTC）：
- 分隔线 `<line x1="88" y1="1802" x2="1862" y2="1802" stroke-width="2">`，占 y 1801–1803。
- 读者信韩语披露行首行基线 y=1818.9，字号 20，墨迹带上缘 ≈1801.3 → 线与
  7 个 token（편집부、알림、실제、편지와、최고의、작문은、마감）墨迹带重叠约 1.7px。
- 俄语披露末行基线 y=1758.34（「на VOL.8.」，无下伸笔画，墨迹底 ≈1758.3）；
  俄韩两披露行之间白空隙约 43px（1758.3–1801.3），线原本贴着韩文行顶。

修复后（fix1 重渲染，2026-12-05 20:01 UTC）：
- 分隔线 `<line x1="88" y1="1780" x2="1862" y2="1780" stroke-width="2">`，占 y 1779–1781
  （`content7.py`: `fy - 14` → `fy - 36`，只动这一行；`fy=1816` 不变，
  band 标题基线 y=1840 与 8 条金句行位置全部不变）。
- 线底 y=1781 距俄语披露墨迹底（≈1758.3）约 20.7px；线顶 y=1779 距韩语披露
  墨迹顶（≈1801.3）约 20.3px。两侧空隙均 ≥20px，远超“数 px”要求。
- 读者信框本身未动：rect (1439.5, 1395.1, 422.5, 507.5)，底端 y=1902.6 不变；
  P7 其余量测不变（pushkin ends 1551.8；a2/b1/b2 ends 1095/1222/1157）。
- 放大裁图目检（`scratch-ru-ko-fix1/p7-fix-crop.png` 2× 放大 + `p7-fix-wide.png`
  全宽带）：线干净地走在俄韩两披露行之间的白空隙正中，不碰任何字顶；
  全宽带上，线与「ФРАЗЫ НЕДЕЛИ」标题、金句行均无接触。
- occlusion audit 自检 OK（6 类 planted 全触发，干净对照静默）→ **0 flags**
  （修复前 7 flags，全为 [LINEX] P7 同一线）。

## 3. 重渲染

- 取锁：1 秒前台紧轮询。首轮 19:40:36–19:54:15 UTC（attempt 797，中间
  ru-ja 渲染占锁 18:55–19:49、zh-tw-sync-a-es7 短暂接手）；取锁后内存门
  1401 MB（≥500）。19:54:20 启动 `run.py`，运行时重启杀掉渲染进程树
  （run.py 已写完 p1–p7 SVG，p8 未写；锁仍属我方 token，未丢）。
- 第二次启动 19:55:41 UTC：`run.py` 在写 p1 SVG 时报
  `OSError: [Errno 122] Disk quota exceeded`，rc=5，锁由 trap 释放。
  按任务书等 90 秒重试、不删任何文件；其间探查发现配额满时连新建空文件
  都失败（`owner.txt` 不存在但 noclobber 建锁失败，报错即 Disk quota exceeded）。
- 第三次取锁 19:57:38–20:00:55 UTC（attempt 183；配额在 20:00:55 恢复可写，
  df 108G→107G）；取锁后内存门 1824 MB。渲染 20:01:03–20:02:41 UTC 全过。
- 五步 rc=0：`run.py` OK（150 题，A2 46 / B1 79 / B2 25，按页
  10/18/18/18/18/18/12/38，范文 89 词，0 FLOW OVERFLOW；HEAD TOO WIDE ×2
  同前，round1 已裁决假阳性）；`render.py` OK（8 卡 1950×2700；
  print PDF 22,850,157 B）；改名 OK；`webpdf.py` OK（8 页，
  3,097,845 B，59,069 text bytes）。
- 产物 SHA（新）：
  - print `Lucerna-VOL7-ru-ko.pdf` 22,850,157 B，sha256
    `66921228330eb8525ccea0ca3f9315552cdacb9ba01875e259f9ea6eb7cbb430`
    （旧 `f5e1718e493f03d1cbb1ff98da7b4ddb0e9879d8a130bcdb2e7b5d67d37ce442`，
    22,850,159 B）
  - web `Lucerna-VOL7-ru-ko-web.pdf` 3,097,845 B，sha256
    `8976e0fb3d5f4d4642c61017d8c47104e692da86213c97e06e98a67da2739586`
    （旧 `2b0a95e64dfd9a931b6e5861b993c3b8755f0a8dde88b0d49a0b0b9d253746df`，
    3,097,857 B）
  - text `2026-w50-ru-ko.text.md` 66,077 B，sha256
    `30af34bdc8bdac74b1745c7ca9784207b0889bb6ef25f6738c025ea34e335112`
    （**不变**——未改任何文字内容；重导出为确定性输出）
- 除 P7 外其余 7 张 SVG 与首轮逐字节同长、7 张卡字节数与首轮相同；
  仅 p7 卡变了（1,311,389 B → 1,311,939 B）。核心指纹未动（freeze baseline
  8/8 byte-identical，见 §4）。

## 4. 门禁重跑结果

`check_edition_ru_A.sh 2026-w50-ru-ko ko Korean`（2026-12-05 20:03–20:06 UTC，
全量输出 `scratch-ru-ko-fix1/check-2026-w50-ru-ko-fix1.log`；另有
`spill_sweep.py`，JSON 在 `scratch-ru-ko-fix1/spill-2026-w50-ru-ko-fix1/`）。
脚本印的 `CHECK rc=0` 不可信（已知 bug，FAIL 标志在 tee 子 shell 丢失）：
实数 FAIL 行 4 条 = **2 个 unique FAIL，均为已知的 `ko` 工具缺口**（与 round1
相同，非回归）：

| # | 门禁项 | 重跑结果 | 定性 |
|---|---|---|---|
| §1 | text.md 导出 | 66,077 B、8 页、答案 1–150 齐全、281 blocks；`Фото:` 0=0、`Картина:` 0=0、`Страница N` 8=8；match-label FAIL（`KeyError: 'ko'`，867 vs 核心 5） | 工具缺口（旧） |
| §2 | freeze baseline | **8/8 SVG byte-identical**，核心 SVG 未被改动 | ✓ 通过 |
| §3 | freeze diff | 逐页 +/− 与首轮完全一致（p1 +113/−82 … p8 +568/−422；CJK +2,712；Latin 63）；裁决 FAIL（`KeyError: 'ko'`） | 工具缺口（旧）；diff 数值不变证明未改文字 |
| §4 | p8 compare | **CLEAN 150/150**，missing=[] extra_count=0 uncertain=[] keydiff=[]；p8 JSON 落盘，status CLEAN | ✓ 通过 |
| §5 | occlusion audit | 自检 OK（6 类阳性全触发、干净对照静默）；**0 flags**（修复前 7 flags） | ✓ 通过，**P-1 已修** |
| §6 | boxtitle check | **0 DEFECT, 0 OBSERVE, 0 marginal**（78 titles, 941 body lines） | ✓ 通过 |
| §7 | print/web 文字层 | print=59,069 B web=59,069 B，plain 与 layout 均 byte-identical；TO-FILL 8 | ✓ 通过 |
| §8 | P8 字号 | min **9.75pt**，max 34.5pt，spans=1335；8 页 max text y 均为 1971.7pt | ✓ 通过 |
| §9 | PDF edge scan | 8 页，**0 TOUCH, 0 NEAR**（最小距 top 54.0pt、bottom 55.8pt、left/right 65.9pt） | ✓ 通过 |
| §10 | hashes | 三产物 SHA 与 §3 一致（print/web 新 SHA，text.md 不变） | ✓ 通过 |
| — | spill sweep（另跑） | **0 SPILL**（245 OBSERVE candidates，均为框外上下/侧边距，非溢出），rc=0 | ✓ 通过 |

- diff JSON 与 p8 JSON 本次均成功落盘（配额已恢复；round1 重跑时曾因配额
  写盘失败）：`scratch-ru-fanout-a/diff-2026-w50-ru-ko.json`（114,394 B，
  可解析）、`p8-2026-w50-ru-ko.json`（2,105 B，status CLEAN）。
- 残留：2 个 `ko` 工具缺口（match-label、diff 裁决）仍待协调员/工具轮补
  `seg_ru50.py` 的 `ko` 表；对本版结论无影响（round1 已手工全量覆盖，
  本轮 diff 数值与 round1 逐项一致 + p8 CLEAN 150/150 佐证）。

## 5. 卡面目检（P1–P8 逐张，2026-12-05 20:03–20:06 UTC 新卡）

| 页 | 目检结果 |
|---|---|
| P1 | 干净。刊头、头条、三 premieres 横幅、数字框、quiz Q7–Q10、红场雪景图+韩语图注、页脚均在位；TO-FILL 3 处在位（生产日待办，未动）。 |
| P2 | 干净。生词框四栏对齐，«КАТКИ: ДАТЫ» 框、「А ВЫ?」框、rink 图+韩语图注在位；练习 A–D 正常。 |
| P3 | 干净。无海报/剧照，「ГЛАВНОЕ — КОРОТКО」「КАК ПРОВЕСТИ ВЕЧЕР」框在位，练习 A–D 正常。 |
| P4 | 干净。16 轮结果表、17 轮赛程表、16 轮后积分榜、1912 球队图+韩语图注、KHL 框在位；TO-FILL 在位。 |
| P5 | 干净。三框（GTA VI: КОРОТКО / ИИ-АГЕНТЫ НЕДЕЛИ / ПЕСНИ ДЕКАБРЯ）在位；69 题题干过去时 «была №1»。 |
| P6 | 干净。两处 HEAD TOO WIDE 头（A «КАЛЕНДАРЬ И ДИАГРАММА　달력과 도표」、C «СОЕДИНИТЕ ПРЕДЛОЖЕНИЯ　문장 합치기」）均单行完整可读、无截断（假阳性再确认）；日历格 7–13（12 淡绿、13 黄）与图例一致；图表 32/28/22/18% 在位。 |
| P7 | **已修复**：分隔线现走在俄韩两披露行之间白空隙正中（2× 放大裁图 + 全宽带目检，见 §2）；其余干净：三级专栏、诊所、«премьера» 词条、普希金像+韩语图注、金句 8 条、下期预告 band、页脚均在位；col3 底端 1902.6 不变。 |
| P8 | 干净。B 式标题 + 右注无重叠；练习 A–H 与答案 1–150 分栏完整；Morozko 图 + 俄语图注在位；范文 89 词在位。 |

8 张卡全部看过。除 P7 一线外，其余 7 页与首轮渲染逐字节内容相同
（SVG 同长、卡字节数相同），目检结果与 round1 §6 一致。

## 6. 文件

- `content7.py`（1 行改动 + 注释）
- `ABSTRACT.txt`（新建）
- `FIX1-LOG.md`（本文件）
- `WEEKLY-KIT.md`（已更新：产品 SHA、修复结论；旧值留括号内并注明补记日期 2026-12-05）
- 日志：`hidden_files/w50/scratch-ru-ko-fix1/`（`take_lock_fix1.sh`、
  `render_one_ru_ko_fix1.sh`、`render-2026-w50-ru-ko-fix1.log`、
  `check-2026-w50-ru-ko-fix1.log`、`spill-2026-w50-ru-ko-fix1/`、
  `p7-fix-crop.png`、`p7-fix-wide.png`）

## 7. 待办（非本轮）

- P-3（生产日 2026-12-07）：8 处 TO-FILL + M4 四处时态切换，填完须重渲染 +
  再校对受影响处。
- 按 SOP §8 规则 4：修复重渲染后须从头再做一轮全量校对（round 2）才算定稿；
  本轮只做修复 + 门禁重跑 + 卡面目检，不代行 round 2。
- P-4 工具缺口：`seg_ru50.py` 补 `ko` 表（协调员/工具轮）。
