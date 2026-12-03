# FIX4-LOG — 2026-w50-pt-zh-cn（M8：`.text.md` 导出丢 P1 头条词注栏 + P7 三条中文语法讲解）

- 版：`2026-w50-pt-zh-cn`（pt 核心 × 简体中文读者），VOL.7，刊期 2026-12-07–2026-12-13
- 修复员：pt-zh-cn fix4，2026-12-01 UTC
- 依据：`proofread-round4.md` §1 M8（中等 1 项，2 处子项）。印刷成品（print/web PDF）round4 零问题，问题只在交付物 `.text.md`；本次未动印品、未重渲染
- 红线遵守：只在 `production/2026-w50/` 与 `hidden_files/w50/scratch-pt-zh-cn-fix4/` 内工作；未重渲染、未改 `.text.md` 以外任何版文件、未跑 insert.py、未 commit、未 push、未发 Discord、未跑 lint --write、未手改 index.json、未取渲染锁；未直接 import 任何 `content*.py`（regeneration 走 fix3 同款 `export_textmd_fix4.py`，`runpy` 执行版内 content 文件对 stub bslib4）；未碰 M9（P4「另一模拟器」三数）与 R3-n1、core-pt `.text.md` 6 行错配；工作日志均在 `hidden_files/w50/scratch-pt-zh-cn-fix4/`，未用 /tmp
- zh-tw 版同修：见 §6（两版新旧 SHA/字节数/行数/diff）与 §3 各表末行；zh-tw 版目录另存一份内容相同的 `FIX4-LOG.md`（仅版名、SHA、图注文字为繁體）

## 1. 根因（已核实，同一导出器，`Flow.bridge` 调用点未列入白名单）

共享导出工具 `production/2026-w50/core-ko/textmd.py`（fix3 版）。M8 的 4 行全部是 `Flow.bridge(s)` 调用——`bslib4.py:156` 的 `bridge` 直接委托 `self.para`，即已印出的灰色桥接行，但导出器的 `CALL_ARGS` 白名单里没有任何 `bridge` 条目：

| 调用点 | 源码 | 印品 |
|---|---|---|
| P1 头条尾随词注行 | `content12.py:42` `f.bridge("título — 冠军头衔 · taça — 冠军奖杯 · pênalti — 11 米点球 · jogo único — 单场决出冠军。")` | `p1-capa.svg` y=1531–1561 在位；print 文字层 3 个中文释义各 1× |
| P7 A2 栏中文讲解 | `content7.py:19` `a.bridge("说第十三薪，用 «em» 加日期…")` | `p7-lingua.svg` y=627–687 在位；print 文字层 1× |
| P7 B1 栏中文讲解 | `content7.py:36` `b.bridge("讲蒙得维的亚决赛用完成过去时…")` | 同上；print 文字层 1× |
| P7 B2 栏中文讲解 | `content7.py:52` `c.bridge("«quando」「se」「quem」后面用虚拟式将来时…")` | 同上；print 文字层 1× |

与 M6/M7 同族（fix2 的 `caption`/练习项、fix3 的模块级行格子，都是“已印出但白名单漏列”的调用点），但调用点不同：前两轮修的是 `caption` 函数与模块级列表行，本轮是 `Flow.bridge` 方法。

**未修的同名调用（有意保留）：** `e.bridge`（16 处，`content12/34/56.py` 的练习指令头，如“读第 2 版文章，选出正确答案。”）**不**列入白名单——练习指令头不导出是既有导出格式（proofread-round4 §7.4），新 `.text.md` 核验 0×（见 §3 末）。`content8.py:108` 的 `f.bridge(f"…{NWORDS}…")` 是 f-string，AST 收集器取不到常量，本次不动（不属 M8；改动 JoinedStr 收集会扩大影响面）。

## 2. 修法（修共享工具本身，非手工贴补）

改 `production/2026-w50/core-ko/textmd.py`（fix2/fix3 的修复保留未动）：

- **`CALL_ARGS` 新增**：`("f", "bridge"): [0]`、`("a", "bridge"): [0]`、`("b", "bridge"): [0]`、`("c", "bridge"): [0]`。按 F8 先例逐 receiver 列出，不按方法名统收——`("e", "bridge")` 仍排除在外，`("af", "bridge")` 不存在。`bridge` 字符串含 CJK，走 `is_prose` 的 CJK 分支准入；`is_prose` 的路径/代码守卫照旧。
- **影响面核查**：新增的 4 个调用点在两版中文版里各对应恰好 4 行常量（P1 词注行 + P7 三栏讲解行；f-string 那行不产常量）。干跑 body diff 先验：相对 fix3 版 body 恰为 **+8 行（4 行内容 + 4 行空行）、−0 行**，无其他新增。
- 再生脚本 `scratch-pt-zh-cn-fix4/export_textmd_fix4.py`（fix3 脚本原样复制，仅改头注）：正文走修好的共享导出器 + `## Answers` 附录走练习登记表（与 fix2/fix3 同款流程）。两版再生命令与参数见 §6。

## 3. M8 逐项核验（`verify_fix4.py` → `verify_fix4.log`，两版各 68 PASS / 0 FAIL）

新 `.text.md` 两版均为 **979 行**（旧 971 行；diff **+8 行、−0 行**，纯新增 = 4 行恢复内容 + 4 行空行；无删行、无重复行）。以下行号两版相同（两版正文结构一致，仅讲解层字形不同）。

### (a) P1 头条词注栏——整行恢复（L37）

| 内容 | 行号 | print |
|---|---|---|
| `título — 冠军头衔 · taça — 冠军奖杯 · pênalti — 11 米点球 · jogo único — 单场决出冠军。` | L37 | 3 个中文释义各 1× ✓ |
| `冠军头衔` / `11 米点球` / `单场决出冠军` | 各 1× | ✓ |

位置在头条正文末尾、“A SEMANA EM NÚMEROS”之前，与印品版式一致。zh-tw 同行：`título — 冠軍的獎賞 · taça — 冠軍獎盃 · pênalti — 十二碼 · jogo único — 單場決出冠軍。`（`冠軍的獎賞` / `十二碼` / `單場決出冠軍` 各 1×；print 文字层各 1×）。

### (b) P7 三条中文语法讲解——全部恢复

| 栏 | 内容（首句） | 行号 | print |
|---|---|---|---|
| A2 | `说第十三薪，用 «em» 加日期（«em 18 de dezembro»），说星期几用 «na sexta, 18»；动词 «cair» 和词 «parcela» 也要会用。` | L717 | 1× ✓ |
| B1 | `讲蒙得维的亚决赛用完成过去时：vencer、marcar、empatar 的过去时，单数和复数。` | L733 | 1× ✓ |
| B2 | `«quando」「se」「quem」后面用虚拟式将来时：chegar、ganhar、for、tiver。缩合符 «à» 标时间：«às 21h30»。` | L749 | 1× ✓ |

每行均在其栏讲解正文之后、练习题之前，与印品版式一致。zh-tw 同行：A2 `說第十三薪，用 «em» 加日期…`（L717）、B1 `講蒙特維多決賽用完成過去式…`（L733）、B2 `«quando」「se」「quem」後面用虛擬式未來式…`（L749）；print 文字层各 1×。

**计数说明（非差异）：** print 文字层“虚拟式将来时”为 4×、`.text.md` 为 1×——其余 3 处是 P8 印刷答案简析（109–112 题注），附录按设计只给键、无简析（proofread-round4 §7.3），不属 M8 损失。M8(b) 的 B2 桥接行本身双侧各 1×，一致。

**e.bridge 指令头仍排除：** “读第 2 版文章，选出正确答案。”等 16 条指令头在新 `.text.md` 中仍为 0×（zh-tw“讀第 2 版文章…”同），既有格式未变。

## 4. M7 回归核验（全部在位，计数与 FIX3-LOG 一致，行号按插入点后移）

| 子项 | 新行号/计数 | FIX3-LOG 旧值 |
|---|---|---|
| (a) P1 目录 `Pág. 2–8` + 难度徽章 | `Pág. N` 各 1×（L81–L121 区间不变，P1 词注行在其后）；徽章 A2/A2→B1/B1/B1/B2/A2→B2/todos 齐全 | 同 |
| (b) P2 日历 SEG 7 / TER 8 / SEX 18 / DOM 13 | 各 1×（L209/213/217/221 区间，+2 行后移） | 同 |
| (c) P4 赛程表 | `Sáb 28.11` 1×、`Libertadores` 12×、`Brasileirão` 5×、`Qua 02.12` 2×、`Sáb 05.12` 1×、`Fórmula 1` 6×、`Dom 06.12` 2× | 同 |
| (d) P6 时间线 | `31 AGO.` / `4,93%` 3× / `2,3%` 3× / `R$ 120` 7× / `7,4%` 6× / `DEZ.` | 同 |
| (e) P6 图表 Fonte 行 | L649（fix3 L647，P1 词注行 +2 行后移）：`Fonte: projeto de Orçamento de 2027 (PLN 24/2026), enviado em 31 de agosto de 2026.`；`PLN` 1× | L647 |

## 5. M6 回归核验（全部在位，计数与 FIX2/FIX3-LOG 一致）

| 子项 | 新行号/计数 | FIX3-LOG 旧值 |
|---|---|---|
| `O TETRA` | L143，1×（P1 词注行 +2 行后移） | L141，1× |
| `a taça` | 12× | 12× |
| `a vela` | 14× | 14× |
| 5 图注 + 出处行 | L133（Luis Dantas）、L309（Honthorst）、L547（Gary Todd）、L759（卡蒙斯《卢济塔尼亚人之歌》初版，1572 年）、L957（Ferrigno） | L131、307、545、751、949（注：FIX3-LOG“Camões 1572”指中文图注行本身，拉丁串 `Camões` 从未在 .text.md 出现过；新旧两版该行逐字一致） |
| P7 金句页码标注 | 8 条顺序 1/1/2/3/4/5/6/3（L801、807、813、819、825、831、837、843） | L793–835，同顺序 |
| P4 B 组 4 词 / P8 F 组 4 词 | 齐全 | 齐全 |
| 附录 Answers | 150 条（1–150 连续有序，逐号解析验证通过），1–149 与 P8 SVG 答案键逐键一致（fix3 已验，本次附录由同一登记表流程重建，编号断言 1–150 通过） | 同 |

## 6. 产物 SHA（fix4 未动印刷成品，print/web 与 FIX2/FIX3-LOG 一致）

再生命令（`export_textmd_fix4.py`，`tools/venv/bin/python`）：

- cn：`export_textmd_fix4.py /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-pt-zh-cn 2026-w50-pt-zh-cn "写作" "A Lucerna 葡萄牙语周报 VOL.7（2026-W50，2026年12月7–13日）"`
- tw：`export_textmd_fix4.py /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-pt-zh-tw 2026-w50-pt-zh-tw "寫作" "A Lucerna 葡萄牙語週報 VOL.7（2026-W50，2026年12月7–13日）"`

再生前旧版已备份至 `hidden_files/w50/scratch-pt-zh-cn-fix4/2026-w50-pt-zh-{cn,tw}.text.md.orig`。

| 文件 | 尺寸 | 行数 | SHA-256 |
|---|---|---|---|
| cn print `A-Lucerna-VOL7.pdf`（未变） | 15,370,112 B | — | `82101c28fbeaddc16dab87a2ac11d1adac573dafa49480e381f05cf2f578962f` |
| cn web `2026-w50-pt-zh-cn.web.pdf`（未变） | 1,415,084 B | — | `fa7775f09856cdd2dc32ae994bb41303ac31144d46d168d6c6233716a5587dc9` |
| cn `.text.md`（旧，fix3） | 36,497 B | 971 | `46aebc3fde1fd198f50c208a127992dea1d8cfd057151f3237888d8888a5274a` |
| cn `.text.md`（新，fix4） | 37,018 B | 979 | `41c164e373388c9a78ee6239f89c7909ba778903ca71243f01838d1da14f8b9f` |
| tw print `A-Lucerna-VOL7.pdf`（未变） | 15,427,810 B | — | `1688529fcbb7c35c1b4154760dc187d813e80d9a16f4b4bbf39f39dac3d57676` |
| tw web `2026-w50-pt-zh-tw.web.pdf`（未变） | 1,522,091 B | — | `c26e98223066dc262e467c60eb7e1ae826817a398c61ac331ebbf79742f8002a` |
| tw `.text.md`（旧，fix3） | 36,491 B | 971 | `0a14101d41365a3f8d5e0c8a381765702e026b80ba6d845d6bd1bccd34623c47` |
| tw `.text.md`（新，fix4） | 37,009 B | 979 | `f64eeb6d52470bd971e57eb18de03cb8b5cab1530e39a1c49e47a2bd9956cbd4` |

两版 diff 均为 **+8 行、−0 行**（纯新增）；新增内容逐行核对见 §3–§5，无删行、无重复行。zh-tw 版 M8 两子项恢复行号与简体版完全相同（§3 各表；verify 日志两版各 68 PASS）。

## 7. 未修项

- **M9**（P4“另一模拟器”三数无具名来源，核心层正文）：按任务书不修，已列入填数轮核心修复清单，与 R3-n1 打包。本次未动。
- **R3-n1**（复仇者上映日 17→16 日）与 **core-pt `.text.md` 6 行错配**：核心级问题，由填数轮统一处理，本次未动。
- `content8.py:108` 的 f-string `f.bridge`（P8 写作题注）本次未修（见 §1）；其内容不在 M8 之列。

## 8. 结论

M8 两子项（P1 头条词注栏 3 个中文释义 + P7 三条中文语法讲解）逐项核验全部恢复在位，print 侧逐项一致；M7 五组与 M6 全部回归无回退；附录 150 条连续有序；印刷成品未动。fix4 完成，待协调员按 SOP §8 安排第 5 轮全量校对（重点复核本日志 §3 的 M8 两子项 + M7 五组 + M6 回归）。
