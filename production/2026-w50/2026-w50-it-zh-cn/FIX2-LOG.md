# FIX2 日志 — 2026-w50 it-zh-cn（round2 唯一问题 P-07；已完成）

- 版：it-zh-cn（目标语意大利语，读者母语简体中文），VOL.7，刊期 2026-12-07–2026-12-13
- 执行：fix2 收尾员；日期 2026-12-05（America/Toronto 2026-12-05 凌晨）
- 范围：只修 P-07（P8 答案附录 137/138/140 补中文简析）；P-05（P4 Nota「il girone」）不动，核心层待 fix9。
- **状态：已完成——源码修完 + SVG/text.md 重导 + 渲染前门禁全绿 + 重渲染 + 渲染后门禁全绿 + 8 卡目检全过。** 三产物已是 FIX2 状态（SHA 见下）。本日志与 WEEKLY-KIT.md 已同步更新。
- 工作目录：版目录 `production/2026-w50/2026-w50-it-zh-cn/` + scratch
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-it-zh-cn-fix2b/`。
  未 commit、未 push、未跑 lint --write、未碰 rebase、未动其他周、未动核心、未动
  `weekly-git/tools/render.lock.d`（只用 goals 侧单锁，未查/取 tools 锁）。
  本轮未运行 dump_reg.py。

## 前情：上一任 fix2 尝试的遗留状态（接手时已存在，本轮逐项核验）

上一任 fix2（2026-12-05 04:52–04:55 UTC）已做：改 `content8.py` 三处、
重跑 `run.py`、重导 `.text.md`、跑完渲染前门禁；随后其 `render-fix2.sh`
在等锁时超时停住（锁主 `zh-cn-render6c5-fr`），渲染未做。
其 scratch 在 `scratch-it-zh-cn-fix2/`（门禁日志、post_render_gates.py、旧版
render-fix2.sh——旧脚本用已废止的双锁协议，本轮未用）。

## 源码改动（只改讲解层，核心意大利语一字未动）

`content8.py` E 组「找错误」三条答案简析，各补一句中文（措辞取 P7 ERRORI
TIPICI 对应处，与 round2 建议逐字一致；上一任已改，本轮核验通过，未再改）：

- 137（`content8.py:69`）：`'«sorteggio» è maschile → il sorteggio。阳性，不是阴性。'`
  （P7 ERRORI TIPICI：`阳性，不是阴性。`，`content7.py:75`）
- 138（`content8.py:71`）：`'«ferie» è femminile plurale → le ferie。阴性复数。'`
  （P7：`阴性复数。`，`content7.py:76`）
- 140（`content8.py:75`）：`'Dopo «se» va il congiuntivo imperfetto → avessi。«se»后面用未完成虚拟式。'`
  （P7 B2 栏：`se + 未完成虚拟式`，`content7.py:51`；round2 建议措辞一致）
- 139 未动（已有中文 `2026年12月13日是周日，不是周六。`）。

核验：P8 SVG 答案附录逐行重建——137/138/140 均已带中文（137 折两行、
140 折两行）；`.text.md:1303/1305/1309` 同文；1329 行不变；文件
43,989 B → 44,073 B（+84 B，逐字节核算：137 加 9 字×3 B、138 加 6 字×3 B、
140 加「。」3 B + «»/se 6 B + 9 字×3 B = 27+18+39）。

## 重导与渲染前门禁（上一任 + 本轮独立重跑，scratch-it-zh-cn-fix2b/ 有日志）

- `run.py` rc=0，150 题（A2 47 / B1 70 / B2 33），0 FLOW OVERFLOW /
  HEAD TOO WIDE；8 SVG 与上一任跑后逐字节相同（`svg-sha-before-run.txt` vs
  `svg-sha-after-run.txt` 无差异），仅 p8 与 FIX1 不同
  （`a896e1d8…` → `522b1977…`，其余 7 页与 FIX1 相同）。
- `.text.md`：本轮未重跑导出脚本（导出器为 it 家族 variant，未在
  scratch-it-zh-cn-fix2/ 内找到；盘上文件即上一任 04:52:29 从已修源码
  重导的结果，SHA `2c29b6d7…`，44,073 B，1329 行；内容已逐项核对与
  当前 SVG 一致）。重派时如找到导出器可重跑验逐字节相同。
- freeze baseline：**8/8 SVG byte-identical，rc=0**（核心 SVG 前后重哈希未动）。
- freeze diff 核心 vs 版：**rc=0**。新增 CJK 2476 字（round1 2450，+26
  恰为 P-07 三句中文；round2 FIX1 后为 2450）、新增拉丁串 247（round1
  246，+1 为 140 行折行拆分所致）；p8 +728/-187（round2 为 +721/-187）。
- p8 extract 150/150（核心与本版各 150）；p8 compare **CLEAN**，
  missing=[]，extra=0，keydiff=[150]（Q150 写作题，无键，信息性）。
- occlusion audit：自检 OK（6 类植入全部触发，干净对照静默）；**0 flags**，
  核心 0，NEW vs core 0。
- boxtitle check：**0 DEFECT**，24 标题，228 正文行，0 OBSERVE，0 marginal。
- spill sweep：**0 SPILL**，29 框，86 候选，86 OBSERVE。

## 渲染：已完成（2026-12-05 07:26–07:28 UTC）

- 锁：仅 goals 侧 `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/render.lock.d`
  （`render-fix2b.sh`，1 秒紧轮询，上限 1200 次 = 20 分钟）。
- 等锁：WAIT-START 07:26:13Z，锁主 `fr-sync-E2-ko-2026-12-05T07:10:22Z-pid27022`；
  101 秒后取到（ACQUIRED 07:27:54Z，token `it-zh-cn-fix2b-2026-12-05T072613Z`）。
- 内存门：available 1136MB（≥500MB，通过）。
- `render.py` rc=0：8 卡重渲 + print PDF 13,335,492 B。
- `tools/webpdf.py` rc=0：8 页，556 distinct chars，web PDF 1,377,586 B，44,759 text bytes。
- 放锁：验自己 token 后释放（`lock released (verified own token)`）；随后锁由
  `zh-cn-render6c6-ru-2026-12-05T07:25:03Z-pid51994` 接手（他人锁，未动）。
- 脚本总 rc=0（`render-fix2b.log`）。

## 渲染后门禁：全绿（`post_render_gates.py`，`post-render-gates.json`）

- print/web 文字层：raw 各 44,759 B，逐字节相同；-layout 各 99,790 B，逐字节相同；
  PyMuPDF 逐页比对 8/8 相同（P1 10,616 字 … P8 20,930 字）。
- P8 最小字号：print 与 web 各 840 spans，最小值均为 **9.75pt**（恰为下限），
  低于 9.75pt 的 span 各 0 个。
- `.text.md` 答案附录：**150 distinct**，missing=[]，extra=[]。
- PDF 文字层抽查三处中文（print.txt / web.txt 各）：`阳性，不是阴性` 各 1 次（137）；
  `阴性复数` 各 2 次（138 + P7 ERRORI TIPICI）；`未完成虚拟式` 各 2 次
  （140 + P7 B2 栏；140 在 print.txt:2492–2493 跨折行 `«se»后 / 面用未完成虚拟式。`）。

## 8 卡目检：全过（`cards/*.png`，本轮逐张看过）

| 页 | 卡片 | SHA 前 8 位 | 目检结果 |
|---|---|---|---|
| P1 | `p1-prima.png` | `33cc45e0`（与 round2 相同） | 通过。刊头、横幅、头条、练习 1–10、快问 7–10、页脚齐全，无溢出/重叠/压字 |
| P2 | `p2-vita.png` | `d8fe8e47`（与 round2 相同） | 通过。18.20 三处一致；E TU? 框中文三行末行句号已依附；第 1 栏末行悬句（O-3，核心沿袭） |
| P3 | `p3-cultura.png` | `77cd6873`（与 round2 相同） | 通过。威尔第像、练习 29–46 齐全，无溢出/重叠/压字 |
| P4 | `p4-sport.png` | `b54859b0`（与 round2 相同） | 通过。积分榜 7 行、第 15 轮赛程表、练习 47–64 齐全，无溢出/重叠/压字 |
| P5 | `p5-giovani.png` | `68f6f7e8`（与 round2 相同） | 通过。米娜像、练习 65–82 齐全；E TU? 框中文单行；练习桥接句单行 |
| P6 | `p6-approfondimento.png` | `ee4c2cbd`（与 round2 相同） | 通过。柱状图比例与分数一致；UEFA 框印 **6ª**；练习 83–100 齐全；中栏译注框下留白（O-8） |
| P7 | `p7-lingua.png` | `3431ed99`（与 round2 相同） | 通过。曼佐尼像、ERRORI TIPICI（含中文纠正）、本周金句 8 条、下期预告齐全，无溢出/重叠/压字 |
| P8 | `p8-valutazione.png` | `a24663e0`（**本轮新**，round2 为 `75a58595`） | 通过。练习 113–150、答案附录 150 条、范文齐全，无截断；**137 折两行**「…阳性，不是 / 阴性。」、**138 单行**「…阴性复数。」、**140 折两行**「…«se»后 / 面用未完成虚拟式。」——三处中文清晰可读，折行处无溢出、无压字、无压框线（`p8-appendix-137-150.png` 放大核对）；139 未变 |

P1–P7 与 round2 逐字节相同（仅 P8 变了），与源码改动范围一致。
8 页页脚配对徽章 "La Lucerna 意大利语周报 VOL.7 正文意大利语 讲解简体中文" 齐全。
Cards 合计 7,254,759 B。

## 三产物指纹（FIX2 状态，已更新；FIX1 旧值见下注）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| 印刷 PDF `La-Lucerna-VOL7-it-zh-cn.pdf` | 13,335,492 B | `5727be9e9ee6284c30d20754e256d1f776e123747dbdb9f63f498c4f667f26b5` |
| 网页 PDF `La-Lucerna-VOL7-it-zh-cn-web.pdf` | 1,377,586 B | `fab51e9e8a0f2d05b1ba0dcf3843c4b5141a9deef090cb394a1dc6b36947a13c` |
| 正文 `2026-w50-it-zh-cn.text.md` | 44,073 B，1329 行 | `2c29b6d7428521501a250813eb85611946e4558e3e906889c4469cff8b8c1c91` |

注：FIX1 旧值——print 13,333,837 B `3b38f0d6…`、web 1,375,925 B `81d2ebba…`、
text.md 43,989 B `2fd04aa8…`（round2 核对基准）。text.md 自上一任重导后未再变
（SHA 仍为 `2c29b6d7…`）。

## 未定稿声明

修完 ≠ 定稿。P-05（核心层 fix9）仍待修；TO-FILL 7 处仍待填数；须另派
独立第 3 轮全量校对，一整轮零问题才算定稿。
