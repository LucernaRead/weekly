# 校对第 5 轮报告 — 2026-w50-pt-ru（葡萄牙语目标 · 俄语读者）

**结论：未定稿 (NOT FINAL)**

- 本轮**新发现 1 项内容缺陷 R5-1**（fill5 填 C 时产生）：ex. 59 的 “31 pontos” 已失效——Haas 现为 32 分，31 在全刊无处可寻。
- 其余全部通过：R4-1 已改、P5 时态已改、A/C/D/G 四项填数逐项新鲜核实无误、Stallone 勘误落地、旧措辞全刊清零、E 的 TO-FILL 正确保留、机械门禁全绿、P1/P4/P5 目检干净、P4 溢出已修。
- 校对员：第 5 轮独立校对，2026-12-06/07（23:07–23:20 EST）。校对对象：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-pt-ru/`，fill5 终版产物。未改任何版文件，未跑 lint/insert，未取渲染锁，未 import 任何 `content*.py`。日志目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-ru-round5/`。Python：一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`。

## 一、三产物 SHA 核实（与任务书逐项一致）

| 产物 | 大小 | sha256 |
|---|---|---|
| print `A-Lucerna-VOL7.pdf` | 13,823,736 B · 8 页 | `bf0aa60b0c8ca9d513eaa22c66560da06678cd48ac1136a36316d8ed8b6807b7` |
| web `2026-w50-pt-ru.web.pdf` | 1,315,982 B · 8 页 | `cb152d3e29e3e41bde8b76a7f02850f952b0380679c6f211040d61f57e813329` |
| `.text.md` | 43,959 B · 150 题 | `9d7c031e1fc5828753096f4ef42b7fcf11e6e959011724a81883ab5cde41dcd7` |

## 二、机械门禁（独立重跑）

| 门禁 | 结果 |
|---|---|
| `freeze.py baseline`（core-pt） | **8/8 OK**，core 未变 |
| `freeze.py diff`（core vs 本版） | rc=0；p1 +105/−42、p2 +51/−31、p3 +81/−34、p4 +93/−86、p5 +96/−52、p6 +33/−23、p7 +110/−46、p8 +1727/−187；新增 CJK 42（全 U+3000）；新增拉丁 400——与 fill5 逐项一致 |
| `p8.py extract --total 150` | **150/150** noted |
| `p8.py compare`（core vs 本版） | **CLEAN**：missing=[]、extra_count=0、**keydiff=[5, 69, 81, 125]**（fix2 有意键改，本轮未改任何键） |
| `occlusion_audit.py`（--core） | 自检通过；**0 flags**；core 0；NEW vs core: 0 |
| `boxtitle_check.py` | rc=0：24 标题、247 行正文，**0 DEFECT、0 OBSERVE、0 边缘** |
| `spill_sweep.py` | rc=0：31 框、77 候选，**0 SPILL、77 OBSERVE** |
| `gates_core.py`（17 检查） | **PASS 17/17**，FAILURES: none |
| print vs web 文字层 | `pdftotext -raw` **0 行差异**，完全相同 |
| P8 最小字号（PyMuPDF，web PDF） | p1 11.625、p2 12.750、p3 11.625、p4 12.750、p5 11.625、p6 12.750、p7 11.625、**p8 9.750 pt**（≥9.75 下限，通过） |
| TO-FILL | `.text.md` **1 处**（仅 E）、print 文字层 **1 处**（仅 E） |

注：FILL5-LOG 称 p8 compare CLEAN，但其存档 `gates/p8-compare.log` 实际只含一次参数错误的调用（rc=2）；本轮以正确参数独立重跑，确认 CLEAN、keydiff [5, 69, 81, 125]。结论无误，日志记录有误，协调员注意。

## 三、逐项核实（任务书顺序）

1. **R4-1 ✓**：P4 “E VOCÊ?” 已改写为 «O que você achou da queda do Internacional e do Botafogo?»；ex. 50 键 A 仍唯一正确（B 含未降级的 Grêmio、C 含未降级的 Mirassol；P8 注 «с 25 очками» ✓）。P5 “E VOCÊ?” 已改为过去时 «Você fez a Fuvest no domingo — ou foi à CCXP?»。
2. **A ✓（新鲜核实）**：CBF 官网 + VAVEL + Conmebol TV 一致——Palmeiras 2×1 Grêmio，Flaco López 点球（上半场）+ Jhon Arias（上半场），Wallace 下半场扳回；67,072 人（版面写 67 mil ✓）；pentacampeão；首个单场决赛。版面 P1 §1/§2、P4 §4、表行、表注、图注 «принял финал» 全部正确。
3. **C ✓（新鲜核实）**：sportradar/autogear/coffeecorner 一致——Verstappen 胜（1h27m36.635s，58 圈），Piastri 2º（+1.672s），Antonelli 3º（+2.315s）；Bortoleto DNF（36 圈）；Bearman 第 10 得 1 分，Haas 32 × Audi 29 保住第 7；Russell 车手第 3（294 分）。版面 F1 段、“OS NÚMEROS”框（Haas 32 × Audi 29）、表行全部正确。
4. **D ✓（新鲜核实）**：Fuvest 官网 + spesedu + cliquevestibular 一致——二选一：议论文 «O ser humano é mortal, mas suas criações, nem sempre» / 第一人称叙事写 G.H.（《A paixão segundo G.H.》主角外貌）。版面句逐字正确；D 项不进练习。
5. **G ✓（新鲜核实）**：闭幕日 Harry Potter 面板（HBO Max，Nick Frost、Daniel Rigby）+ Percy Jackson S3 预览 + Emicida/Crunchyroll show 均与节目单一致；300 mil 人 + CCXP27 2027-12-02–05 与 Omelete 官方闭幕通稿一致。**Stallone 勘误落地**：版面现为 «Samuel L. Jackson no sábado, 5 — Sylvester Stallone cancelou a viagem na véspera, por causa das gravações da quinta temporada de «Tulsa King», e mandou um recado em vídeo»——取消（12 月 4 日确认，Tulsa King S5 制作）经 ncnews/cinepop/observatoriodatv 等 8 家交叉证实；旧措辞 «Samuel L. Jackson e Sylvester Stallone no sábado, 5» 在 `.text.md`、print 文字层、SVG 源码中均为 **0 处**。
6. **E ✓（仍待公布，TO-FILL 正确保留）**：Vunesp 日历 + 多家来源一致——结果 + 二阶段考点 “a partir de 7 de dezembro”，Unesp 通告明确为 **12 月 7 日 10h（BRT）起公布**；本轮核查时为 12 月 7 日约 02:07 BRT，尚未到公布时间，无任何来源称已公布。TO-FILL 恰好 1 处，正确地留待 12 月 7 日跟进轮填入——按任务书，不阻 FINAL。
7. **现在时赛程句（裁定：非阻塞观察）**：P1 §5 «começa a segunda fase»、P5 Fuvest 段 «os candidatos fazem» / «Os enunciados saem» 仍为现在时。裁定：不构成事实错误——日期（12 月 6–7 日）正确，考试结构描述无误，且作文题已正确用过去时（«O tema da redação foi»）；ex. 76 «começará» 为 futuro do presente 语法练习，键在语法上正确。留作观察，不改亦可。
8. **core-pt 未填数（裁定：核心侧滞后，非本版缺陷）**：grep 核实 core-pt 仍含 **12 处 TO-FILL**（content12.py 2、content34.py 6、content56.py 4）+ 17 日旧文 + 81 分旧文；其 content56.py:20 仍含旧 Stallone 句，属核心侧待同步内容。freeze diff 与 p8 keydiff 的葡语差异全部来自 core-pt 滞后（fix2 的 B/F/M9/R3-n1 + 本轮的 A/C/D/G/R4-1），与 round4 裁定相同。**不列为本版问题。**
9. **P4 溢出修复 ✓**：目检终版 P4——F1 段完整、«Пояснение» 框完整可见无遮挡、表 8 行 + 表注全部正常；occlusion 0 flags。首次渲染的溢出已修好。
10. **全量重校**：print 文字层与 round4 版逐行 diff——差异**恰好**是 fill5 改动集（A/C/D/G/R4-1/P5 时态/Stallone/表注），无其他漂移；受改动影响的练习（8、50、51、64、65–82、120、146）逐题重推，键全部正确；其余练习内容与 round4 逐题重推过的版本无变动。P1/P4/P5 逐版目检干净，无溢出/重叠/裁切。

## 四、问题清单（未定稿的唯一原因）

### R5-1（新发现）：ex. 59 的 “31 pontos” 已失效（fill5 填 C 时漏改）

- 位置：P4 练习 C 比较级，ex. 59：«15 pontos são ___ do que 31 pontos. (mais / menos) (menos)»；P8 答案 «59. menos»。
- 问题：比较练习的数字取自正文数字框（56：82/75、57：25/41、58：57/55 均与正文一致）。59 的 31 是填数前 Haas 的分数；fill5 把数字框改成 «Haas 32 × Audi 29» 后，**31 在全刊无处可寻**（`.text.md` 与 print 文字层中 “31 pontos” 各仅出现 1 次——就是 ex. 59 本身；“Haas 31” 0 处）。读者按题干查正文找不到 31，属填数引入的内部不一致，渲染页 P4 上肉眼可见（数字框写 32，同页 ex. 59 写 31）。
- 键本身仍正确（15 < 31 → menos），P8 答案亦正确；但 proofread-until-zero 下，练习题干引用一个已不存在的数字即为缺陷。
- 修法：ex. 59 题干 «31 pontos» → «32 pontos»，键 «menos» 不变，P8 答案不变。改后重渲染 + round6 复核（仅此一改）。

## 五、修版轮待办

1. **R5-1**：ex. 59 的 31 → 32（content34.py 练习区），重渲染，round6 复核。
2. **E 跟进（12 月 7 日）**：Vunesp 公布（10h BRT 起）后填入 convocados 人数（上限 40,950）与二阶段考点查询方式；填后 round6 一并复核。
3. **core-pt 同步**：核心侧按 FIX2-LOG §七 + FILL5-LOG §二逐字同步（含 ex. 59 的 31→32）；同步后 freeze diff 应恢复为仅讲解层、p8 keydiff 应归零。
