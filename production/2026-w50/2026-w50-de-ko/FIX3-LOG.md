# FIX3-LOG — 2026-W50 · Deutsch × 한국어 (2026-w50-de-ko)

- **修复对象**：round4 唯一问题 R4-1：P5 UND SIE 写作提示框缺韩语翻译
  （`content56.py:56–62` 只有德语原文段，无译文段；P2 fix2 已补、P3/P4 在位）。
  成因：attempt4 为修 P5 末题溢出 88px 删了该译文段，fix2 只补了 P2，
  round1–3 均漏查。
- **修复员**：de-ko fix3（源码核验 + SVG 重建 + 重渲染 + 门禁重跑 + 8 卡目检
  + FIX3-LOG/KIT）。
- **状态（截至本文件最后更新）**：见 §0。

## §0 状态总览

- [x] 源码改动在位：`content56.py:56–62` 翻译段落 + 框高公式（§1）
- [x] `run.py` 全量重建 SVG：rc=0，TOTAL 150，零 FLOW OVERFLOW / TOO WIDE（§2）
- [x] `.text.md` 已重导出（2026-12-05 04:28 UTC），含翻译句（§4）
- [x] 渲染已完成：print 2026-12-05 04:26:57、web 2026-12-05 04:27:26
  （各 attempt 1 成功），04:27:26 验 token 释放双锁（§3）
- [x] 机械门禁全绿：freeze 8/8、occlusion 0、p8 extract 150/150、p8 compare
  CLEAN、boxtitle 0 DEFECT、spill 0 SPILL、sweep 0 flags、print/web 文字层
  一致（105,686 B）、P8 最小字号 9.75pt；冻结裁决工具 FAIL、人工 PASS（§5）
- [x] 五层核查通过：源码 / SVG / print / web / `.text.md`（§6）
- [x] 8 卡目检通过：重点 P5 框内德语提示 + 韩语三行齐全、框底留白约 33px，
  其余 7 页干净（§7）
- [x] KIT 已更新（§3 三产物新 SHA + fix3 小节）

**修完 ≠ 定稿**：本修复只清 R4-1（P5 译文遗漏）；按 SOP §8.4，修复后须从头
再做一轮全量校对（round5，协调员另派），零问题方可定稿。

## §1 源码改动（`content56.py:56–62`，仅此一处；与 fix2 P2 同构）

- 新增翻译段落（20pt sans，GREY，紧跟德语原文之后）：
  `2026년에 가장 많이 들은 가수는 누구예요? Top 5에는 뭐가 있어요? 두 문장을 써서 보내 주세요.`
  （round4 建议句意直译，以本修复员定稿为准；与 zh-cn 兄弟版
  `你2026年最常听的歌手是谁？你的前五名里有什么？写两句话发给我们。`
  句意逐句对应。）
- 框高公式改为按两段文字计（与 fix2 的 P2 公式逐字同构，仅翻译句不同）：
  `eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44)) + 12 + len(wrap("2026년에 가장 많이 들은 가수는 누구예요? Top 5에는 뭐가 있어요? 두 문장을 써서 보내 주세요.", "sans", False, 20, CW - 44)) * 29 + 20 - 60`
  注释：`-60` 与 fix2 同款（多预留约 93px 修正为框底留白约 33px，
  同时给 P5 练习区腾空间；zh-cn 版用 `+20` 无 `-60`，框底留白更大）。
- 框题同步为 `UND SIE?　당신은요?`（原已有韩语框题，未改）。
- 零其他文字改动：`content12/34/7/8.py` 未动；core-de 未动。
- 溯源：源码改动由上一任 fix3 尝试于 2026-12-05 01:36:52 写入
  （`content56.py` mtime），其 `run.py`（01:38）与 `.text.md` 重导出
  （01:39）均已完成；其渲染脚本 `render_fix3.sh`（120 秒轮询、120 分钟 cap）
  自 01:44:54 起等 w50 锁至 03:45 超时退出，未渲染出任何新 PDF。
  本修复员接手后核验源码与 SVG 几何无误（§2、§6），复用该源码改动，
  按本次任务书重走全流程（双锁 + 5 秒轮询 + 20 分钟 cap + 重渲染 +
  重导出 + 全部门禁 + 目检）；未改源码一字。

## §2 SVG 重建（run.py，本修复员，2026-12-05 04:26:07 UTC）

- 命令：`tools/venv/bin/python run.py`（日志
  `scratch-de-ko-fix3/ko-render-fix3b.log`）；rc=0；
  **零 FLOW OVERFLOW / TOO WIDE**；TOTAL 150（P5 exercises so far: 82
  之后不变）。
- 8 个 SVG 全部 04:26 重建；SHA 与上一任 01:38 重建逐字节相同
  （`new-svg-sha.txt` 全 8 项一致，确定性复现），其中仅 p5 与 fix2 版不同
  （`7859158e…` vs `fee65872…`），其余 7 页与 fix2 版相同。
- P5 几何（实测 `svg/p5-jugend.svg`）：UND SIE 框 `#f0eee5` x=1439.5、
  y=1127.48、h=321.12（底 1448.6）；德语提示行基线 1216.48–1308.07；
  韩语译文三行基线 1358.6 / 1387.0 / 1415.4，全部在框内，
  末行基线距框底 33.2px，与 `-60` 设计一致；下图 christkind 自 y=1474.6
  起，间距 26px——无溢出、无压框。
- P5 末题防溢出复核（attempt4 成因）：`flow[P5-ex] ended col 3/3 y=2459
  （bottom 2560）`，余量 101px；P5 col3 image ends 1837.7；attempt4 的
  88px 溢出没有回来。`spill_sweep` 亦 0 SPILL（§5）。

## §3 渲染经过（本修复员，`render_fix3b.sh`）

- 锁协议：双锁并行——任务书指定锁
  `/home/hatch/workspace/weekly-git/tools/render.lock.d` + 现场通用锁
  `hidden_files/w50/render.lock.d`（fix2 及各版渲染脚本实际所用；
  两锁由不同人群持有，同时只取一把仍可能与另一人群并行渲染）。
  两把均为 noclobber 原子取锁 + 读回验证；5 秒轮询；共享 20 分钟 cap；
  每步 6 次重试、间隔 15 秒；渲染前测内存 ≥500MB；日志直接写
  workspace scratch，不经 /tmp。
- 等锁经过：04:14:14 启动；tools 锁先后由 `it-ja-fix1b`（04:13:23）、
  `it-sync-B-es`（04:14:10）、`es-core-fix2`（04:16:20）持有，
  04:19:0x 取锁成功（tag `de-ko-fix3b 2026-12-05T04:14:14Z pid-20886`）；
  随后等 w50 锁（`fr-sync-D` → `it-sync-A` → `it-sync-C-zh-tw` →
  `zh-cn-de-fix1b2` → `it-zh-cn-fix1` 轮转），04:25:5x 取锁成功；
  取锁时可用内存 1466MB。20 分钟 cap 未触发（总等待约 11.5 分钟）。
- 渲染：`render_serial.py` p1–p8 逐页全部 attempt 1 exit=0
  （04:26:11–04:26:38）；pdf 合并 **04:26:57** exit=0；
  `webpdf.py` attempt 1 于 **04:27:26** 成功（无 EDQUOT 重试）。
  注：按 fix2 成例用 `render_serial.py`（单页单进程、低内存）而非
  `render.py`（单进程全量）；两者对同一 SVG 的 CairoSVG 调用相同，
  产物等价。
- **04:27:26 验 owner.txt 仍是本 tag 后释放双锁**；未删他人锁、未动他人
  owner.txt。释放后两锁旋即被他人取走（正常轮转）。
- 三产物新 SHA（全文）：
  - print `Die-Lucerna-VOL7-de-ko.pdf`：16,542,727 B，SHA-256 `ca19ca4fb9344a0d203b1839d858f11bc112309bf3f5571be36ec698e9a1c812`
  - web `Die-Lucerna-VOL7-de-ko-web.pdf`：1,957,992 B，SHA-256 `603d28749e14386e3d1b635e5f4059cb750bdbfd8048286f3a74fe04cd3c9b94`
  - `.text.md` `2026-w50-de-ko.text.md`：47,888 B，SHA-256 `afeb43ae0b8c549279cdb41ac3d990fe8d1fb1073a32a2aeceb51a4ad1c8234a`
- 旧版 SHA（fix2，已取代，仅备查）：print 16,541,488 B `12b58c35b79a0931c760b8a8a5b65423a2a22d369e98ba6e15e928405a591a18`；web 1,956,649 B `2f23dc35b145f7bc00a93aeaa10f5ab1c85698942cbb166faecee14883a6bf8a`；`.text.md` 47,762 B `95d2584da56e5f9b4d6f9261bf0e9b440aa47f68ffd45ca8d8609a1ea1d43dc8`。
- 增量说明：print +1,239 B、web +1,343 B、`.text.md` +126 B / +2 行，
  均与新增译文段落一致；其余 7 页 SVG 与 fix2 版逐字节相同。

## §4 `.text.md` 重导出（2026-12-05 04:28 UTC，本修复员）

- 工具：`scratch-de-ko-fix3/export_text_edition.py`（复用 fix2 同款导出器），
  参数 `"<edition-dir>" "Korean"`；rc=0；150 exercises，596 recorded
  strings；登记表页分布 {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}。
- 含翻译句 `2026년에 가장 많이 들은 가수는 누구예요? Top 5에는 뭐가 있어요? 두 문장을 써서 보내 주세요.`（L617，grep 命中 1 次）。
- 47,888 B，1195 行（旧版 47,762 B / 1193 行，+126 B / +2 行）；
  与上一任 01:39 导出逐字节相同（SHA `afeb43ae…` 一致，确定性复现）。

## §5 机械门禁（本修复员独立重跑，`scratch-de-ko-fix3/gates_fix3.py`，
## 日志 `scratch-de-ko-fix3/gates/` + `gates-ko.json`）

| 门禁 | 结果 |
|---|---|
| freeze baseline（本版重跑） | **8/8 SVG 逐字节一致**，rc=0（`--out` 指本 scratch，未指版目录） |
| freeze diff（core-de SVG vs 本版 SVG） | rc=0；新增 CJK 2511 字（round4 为 2478，**+33 字 = 本次 P5 译文**，逐字核对：`년에 가장 많이 들은 가수는 누구예요 에는 뭐가 있어요 두 문장을 써서 보내 주세요` 计 33 音节字）；新增 Latin 串 224；旧德语串 0 残留 |
| p8 extract | **150/150 keys**，rc=0（noted 149，见注） |
| p8 compare | **CLEAN**，missing=[] extra=[] keydiff=[]，rc=0 |
| occlusion_audit | 自检 PASS（6 类 planted 全触发，干净对照静默）；**0 flags**，rc=0 |
| boxtitle_check | 43 titles，467 body lines（round4 为 448，+19 行 = P5 译文折行），**0 DEFECT，0 OBSERVE**，rc=0 |
| spill_sweep | 32 boxes，116 candidates，**0 SPILL，116 OBSERVE**，rc=0 |
| sweep_text_overflow_de | **0 flags**（right>1890 或 y>2690），rc=0 |
| print/web 文字层 | pdftotext -layout 各 **105,686 B**，多重集字符差 **0**，均非空（逐字节相同） |
| P8 最小字号（PyMuPDF） | print **9.75pt**、web **9.75pt**，各 8 页 |
| 冻结裁决 adjudicate_fix3 | 工具 **FAIL**（rc=1），人工 **PASS**（见下） |

注：p8 noted 149（非 150）与 fix2/round4 相同，是 `p8.py` 对第 150 题
开放题（`150. offene Aufgabe`）的 join 边界抖动；missing/keydiff 均为 []，
门禁口径（CLEAN）满足，非内容缺陷。

冻结裁决人工裁定（本次用**新鲜** freeze JSON 审定；round4 审定时读的是
round3 的旧 freeze JSON，见注）：
- Layer B 未解释渲染串：REMOVED **0**、ADDED **0**。
- Layer A 未解释源字面：删 3、增 6，全部是有意的新译文——删
  `560,92 ist nicht der Beschluss.` / `Der Termin steht fest` /
  `der Wurfpfeil`（三项均为 sync-C 既有替换，分别对应增
  `560,92는 결정이 아니에요.` / `날짜 확정` / `다트`）；增
  `die Kerze = 양초`（sync-C 既有）+ `도이칠란트티켓이 있어요? …`
  （fix2 P2 既有）+ **`2026년에 가장 많이 들은 가수는 누구예요? …
  두 문장을 써서 보내 주세요.`（本次 fix3 新增，恰为 R4-1 修复本身）**。
- CODE-DIFF 8 项为 fanout-C 既有项（PDF 文件名 2 处、KR/SC 字体名 6 处），
  非本次引入。
- 结论：人工 PASS。工具 FAIL 仅因这些有意译文字面不在其 SEG/FURN 池内，
  与 round4 的裁定模式相同。
- 注：round4 报告所引 adjudicate 读的是 `scratch-de-ko-round3/freeze-c-ko.json`
  （2026-12-02 13:41，fix2 渲染前旧数据）；本次把 adjudicate 复制为
  `adjudicate_fix3.py`，仅将其 freeze JSON 路径改指本 scratch 的新鲜
  `freeze-c-ko.json`（04:28 生成），furniture/TR 池仍引 round3，结论不变。

## §6 五层核查（P5 翻译句逐层实测，本修复员）

| 层 | 证据 |
|---|---|
| ① 源码 | `content56.py:57–62` 翻译段落 + 框高公式在位（与 fix2 P2 同构） |
| ② SVG | `svg/p5-jugend.svg` 去标签后含完整翻译句；译文三行基线 1358.6/1387.0/1415.4，均在 UND SIE 框内（框底 1448.6） |
| ③ print PDF | `pdftotext -layout -f 5 -l 5` 命中 1 次（修复前 0 次） |
| ④ web PDF | `pdftotext -layout -f 5 -l 5` 命中 1 次（修复前 0 次） |
| ⑤ `.text.md` | L617 命中 1 次 |

## §7 卡目检（`cards/*.png`，2026-12-05 04:26 重渲染）

- **P5（重点）：UND SIE 框内德语提示 4 行 + 韩语翻译 3 行齐全，框底留白
  约 33px，与下图 christkind 间距 26px；Wochenplan 7 行、练习 65–82、
  JUGENDWÖRTER、1903 年降临节日历图 + 韩语图说均在位，无溢出、无遮挡、
  无压线。修复前后对照见 §8。**
- P1：头版干净，VOL.7、刊期、图片与韩语图说、Blitzquiz 7–10 齐全。
- P2：etvous 框德语提示 + 韩语三行齐全（fix2 成果未动）；练习 11–28 完整。
- P3：UND SIE 框有韩语译文；银烛台图 + 韩语图说在位；练习 29–46 完整。
- P4：UND SIE 框有韩语译文；赛程表 11 行完整；头球图 + 韩语图说在位；
  练习 47–64 完整。
- P6：DIE ZAHLEN 数字框与价格走势条形图标签齐全；练习 83–100 完整。
- P7：工具箱、8 条金句、错误诊所 4 组、读者园地、下期预告均在位；
  国会图书馆阅览室图 + 韩语图说在位。
- P8：练习 113–150、范文（100 词）、答案区完整；页脚无侵入。
- 8 卡全部干净，无新缺陷。

## §8 P5 框修复前后对照

| 项 | 修复前（fix2 版，round4 实测） | 修复后（fix3 版，本次实测） |
|---|---|---|
| 框内内容 | 仅德语提示 4 行，无韩语译文；框底直接收束 | 德语提示 4 行 + 韩语译文 3 行 |
| 框几何（SVG） | 框高按一段计（attempt4 删除后） | x=1439.5、y=1127.48、h=321.12、底 1448.6 |
| 译文末行基线 | — | 1415.4，距框底 33.2px |
| P5 练习区末行 | y=2459（fix2 版同） | y=2459，余量 101px（bottom 2560） |
| print P5 文字层命中 | `2026년에 가장 많이` 0 次 | 1 次 |
| web P5 文字层命中 | `2026년에 가장 많이` 0 次 | 1 次 |
| `.text.md` | 无该译文行 | L617 有该译文行 |
| 练习总数 | 150 | 150（不变） |

## 附注：其他 de 家族版同款排查（任务书点名项，只回告、不跨版改）

- 本版只修本版。本次未改任何其他版；以下为只读排查结果，供协调员定夺：
- round4 报告指出 zh-cn / zh-tw 的 `content56.py:56–63` 均有 P5 读者语翻译
  段落在位（zh-cn：`你2026年最常听的歌手是谁？…`；zh-tw 同款繁体），
  两版 web PDF 文字层中该译文各命中 1 次——**zh-cn 与 zh-tw 的 P5 框
  无同款缺失**（round4 已核验，本次未重验，仅引述）。
- 其余 de 家族 fanout 版（de-en / de-fr / de-es / de-it / de-pt / de-nl /
  de-ru / de-ja）的 P5 UND SIE 框是否同样被 attempt4 删除，**本次未排查**
  （任务书限定只修本版；attempt4 的删除记录只点名 ko P5 与 P2 三版，
  其他版的 P5 框状态须另派排查）。
