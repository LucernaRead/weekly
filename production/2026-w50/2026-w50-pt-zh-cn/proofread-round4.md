结论：**未定稿 — 2 个问题**（M8 中等 1 项；M9 轻微 1 项）

# 校对报告 · 第 4 轮 — 2026-w50-pt-zh-cn（葡语目标 × 简体中文读者）

- 版次：VOL.7，刊期 2026-12-07–2026-12-13
- 校对员：第 4 轮独立校对
- 校对日期：2026-12-01
- 结论：**未定稿 — 2 个问题**（M8 中等 1 项：`.text.md` 丢 P1 头条词注栏 + P7 三条中文语法讲解；M9 轻微 1 项：P4“另一模拟器”三数无具名来源、外部未查到）。印品（print/web）零问题；M7 五组与 M6 回归全部通过。

## §0 校对对象与指纹

| 产物 | 大小 | SHA-256 | 时间 |
|---|---|---|---|
| 印品 PDF `A-Lucerna-VOL7.pdf` | 15,370,112 B | `82101c28fbeaddc16dab87a2ac11d1adac573dafa49480e381f05cf2f578962f` | 2026-11-30 21:20 UTC（fix2 后未变） |
| 网页 PDF `2026-w50-pt-zh-cn.web.pdf` | 1,415,084 B | `fa7775f09856cdd2dc32ae994bb41303ac31144d46d168d6c6233716a5587dc9` | 2026-11-30 21:22 UTC（fix2 后未变） |
| `.text.md`（`2026-w50-pt-zh-cn.text.md`） | 36,497 B / 971 行 | `46aebc3fde1fd198f50c208a127992dea1d8cfd057151f3237888d8888a5274a` | fix3 再生（旧 36,097 B / 897 行；diff +74 行、−0 行） |

print/web pdftotext 各 102,679 B，`cmp` 逐字节一致，8 页。TO-FILL 共 12 处（P1 2、P4 6、P5 4），为练习填空题本身，非缺失。工作日志与全部机械门禁日志位于 `hidden_files/w50/scratch-pt-zh-cn-proof4/`（`WORKLOG-proof4.md`）。

## §1 问题清单

共 2 个问题。印品与网页 PDF 零问题；两个问题都在 `.text.md` 导出层（M8）与一处事实来源（M9）。

### M8 — `.text.md` 仍丢两处讲解层内容（与 M6/M7 同一导出器族，fix2/fix3 未修到）

**位置：** `2026-w50-pt-zh-cn.text.md`（印品完整，问题只在导出层）。

**证据：** 印品 SVG 文本节点与 `.text.md` 逐项对照。以下字符串在 `.text.md` 中出现 0 次，印品与卡面均有：

| 子项 | 位置 | 丢失内容 | 印品 |
|---|---|---|---|
| (a) P1 头条词注栏 | 头条正文末尾的词注行 | 4 个词注中的 3 个中文释义：`冠军头衔`（título）、`11 米点球`（pênalti）、`单场决出冠军`（jogo único）；整行原文为 `título — 冠军头衔 · taça — 冠军奖杯 · pênalti — 11 米点球 · jogo único — 单场决出冠军。`（SVG `p1-capa.svg` y=1531–1561） | 卡面 P1 该栏清晰在位；core-pt `.text.md` 含对应葡语栏（`título — o prêmio`、`pênalti — o chute` 各 1×），故为本版导出丢失 |
| (b) P7 三条中文语法讲解 | A2/B1/B2 三栏正文与练习之间 | A2：`说第十三薪，用«em»加日期（«em 18 de dezembro»），说星期几用«na sexta, 18»；动词«cair»和词«parcela»也要会用。`；B1：`讲蒙得维的亚决赛用完成过去时：vencer、marcar、empatar的过去时，单数和复数。`；B2：`«quando」「se」「quem」后面用虚拟式将来时：chegar、ganhar、for、tiver。缩合符«à»标时间：«às 21h30»。`（SVG `p7-lingua.svg` y=627–687） | 卡面 P7 三条均清晰在位 |

**纯信息损失：** (a) 的三个中文释义与 (b) 的三条中文讲解只在印品这两处出现，`.text.md` 别处没有（`a taça = 冠军奖杯` 在 P1“本周生词”框另有一份，不属 (a) 该栏，故不计入损失；P7“本周生词”框底行与 P1 同行重复，亦无新增信息）。

**严重度：中等。** 与 M6/M7 同级：印品无错，但 `.text.md` 是网站正文与搜索引擎所见的版本（lint 规则 9）；P1 词注栏是头条生词教学的一部分，P7 三条中文讲解是三级语法栏的读者语言讲解——丢了它们，网站读者读不到这部分教学内容。按 SOP §8 循环规则，本轮不能定稿。

**修法指向：** 将 fix2/fix3 的导出器修复按同一方式扩展到这两类调用点（P1 头条尾随词注行、P7 三栏中文讲解行）；重生成两版中文 `.text.md`；按 SOP §8 再校一轮（重点复核本 §1 的 M8 两子项 + M7 五组 + M6 回归）。注：共享导出器问题，zh-tw 版大概率同病（FIX3-LOG 对 M7 亦如此记录），由该版校对确认，本轮不碰其他版。

### M9 — P4“另一模拟器”降级概率三数无具名来源、外部未查到

**位置：** P4 正文第二段：`outro simulador dá 90,5% para o Internacional, 47,5% para o Botafogo e 45,3% para o Grêmio`。

**证据：** 2026-12-01 核对同期各模型（第 37 轮后）：Valor Final 84,9/63,9/39,2/12,0（与报纸第一组精确一致，见 §5）；UFMG 88,8/66,4/35,2/9,5；Infobola/Tristão Garcia 约 90/37/31/17（Botafogo 17%）；Opta 约 84/65/39/10。**没有一个模型给出 90,5/47,5/45,3**；且 Botafogo 47,5% > Grêmio 45,3% 的排序与所有 live 模型相反（各模型均为 Grêmio 风险高于 Botafogo）。KIT §5 称降级概率“sempre como projeção de modelo, com fontes”，但未给这第二组具名来源。

**严重度：轻微。** 不是已证实的事实错误：报纸已明确标注两组数字均为模型预测、非事实（`Os números do rebaixamento são projeções de modelos — e os modelos não concordam… Nenhum número é fato: é a conta de um modelo`），且三数本身作为某模型快照并非不可能（各模型按轮次持续更新，排序亦可因球队实力权重而异）。但 SOP §2 要求事实有可核来源——“另一模拟器说”是关于某模拟器输出的事实主张，读者与校对均无法核到。修法：KIT 具名该模拟器与快照时间，或改用已具名的第二模型（如 UFMG 88,8/66,4/35,2/9,5）。

## §2 M7 五组复核：全部通过 ✓

fix3 的 5 组子项，print 侧与新 `.text.md` 双侧逐项核对（计数见工作日志）：

| 子项 | 核对结果 |
|---|---|
| (a) P1 目录 `Pág. 2–8` + 难度徽章 | `.text.md` L81–L121：页码与徽章（A2、A2→B1、B1、B1、B2、A2→B2、todos）7 行齐全，顺序与印品一致；print 文字层 `Pág.` 7× ✓ |
| (b) P2 日历 SEG 7 / TER 8 / SEX 18 / DOM 13 | 双侧各 1×；卡面四格齐全 ✓ |
| (c) P4 赛程表 10 格 | 8 行齐全；`.text.md` L401–L445，`Sáb 28.11` 1×、`Libertadores` 全文 12×、`Brasileirão` 5×、`Qua 02.12` 2×、`Sáb 05.12` 1×、`Fórmula 1` 6×、`Dom 06.12` 2×；print 侧计数完全相同 ✓ |
| (d) P6 时间线 6 标签 | 31 AGO. / 4,93% / 2,3% / R$ 120 / 7,4% / DEZ. 全部在位；全文 4,93% 3×、2,3% 3×、7,4% 6× 双侧一致 ✓ |
| (e) P6 图表 Fonte 行 | `.text.md` L647 `Fonte: projeto de Orçamento de 2027 (PLN 24/2026), enviado em 31 de agosto de 2026.`；`PLN` 全文 1×；print 侧在位 ✓ |

注：`R$ 120` 一项 print pdftotext 读数为 6×、`.text.md` 为 7×，已查明为分栏提取假象——P6 SVG 文本节点实为 7×（正文句 `…: R$ 120 a mais do que os atuais R$ 1.621…` 在位），与 `.text.md` 一致，非真实差异。

## §3 M6 回归：全部通过 ✓

- `O TETRA` 1×（`.text.md` L141；print 1×）✓
- `a taça` 12×、`a vela` 14×，双侧一致 ✓
- 5 图注 + 出处行：`.text.md` L129（Luis Dantas）、L305（Honthorst 1619–1620）、L543（Gary Todd CC0）、L751（Camões 1572）、L947（Ferrigno 1894）；卡面逐版目检图片与出处行齐全 ✓
- P7 金句页码标注：`.text.md` L793/799/805/811/817/823/829/835，顺序 1/1/2/3/4/5/6/3 ✓
- P4 B 组 4 词 / P8 F 组 4 词齐全 ✓
- 附录 150 条（L955 起）与 P8 SVG 逐键一致（`p8.py compare` CLEAN，见 §6）✓

## §4 150 题逐题重推：150/150 ✓

方法：不依赖附录键，先从题干与正文/图表独立推出每题答案，再与附录键逐题比对；另用 `p8.py compare` 机械核对 P8 印刷键。编号连续 1–150（P1 1–10、P2 11–28、P3 29–46、P4 47–64、P5 65–82、P6 83–100、P7 101–112、P8 113–150），**全部与附录键一致，无错键、无缺号**。逐题推导见工作日志 `WORKLOG-proof4.md`；要点抽查：

- P1：1. quarta（tetra=第 4 冠）、2. 52、3. 6、4. 2、5. 81、6. 57、7–10 均为 A。
- P2：现在时填空 16–20（compara/fecham/recebemos/começa/cai）按人称与变位逐项核对；配对 25–28（a/b/c/d）按定义核对。
- P3：36. `vamos ver a árvore acender`（acender 不定式）✓；40–43 过去时（acendeu/abriu/estreou/acendeu）✓。
- P4：配对 52–55（b/a/d/c）✓；比较级 56–59（mais/menos/menos…按 81>74、24<41、57>55、15<31）✓；64. Bortoleto `terminou` em 10º no Catar ✓。
- P5：66. B（10 道葡语论述 + 作文）✓；76–79 将来时（começará/farão/sairá/sairá）✓；80–82 真假判断 ✓。
- P6：数学验算 1621 × 1,0493 × 1,023 = 1740,04 → 1741 ✓；120/1621 = 7,4% ✓。
- P7：104. B（comparamos）、108. B（venceram）、112. B（levantar，quando + 未来虚拟式）✓。
- P8：113–120 填空、121–128 常识、129–132 Beatriz 阅读、133–140 造句/改写（含 é→foi、acendeu→vai acender、venceu→venceram 三处变形）、141–144 配对（b/a/c/d）、145–149（Mané/6/sexto/798/obrigado）、150 开放写作题 ✓。
- 范文词数：H 区范文按不同口径 84–86 词，在题目要求的 80–100 词范围内；标注“85 词”无实质出入。

## §5 其余全量核验

### 5.1 全部日期星期核验 ✓

用 `date -d`（America/Sao_Paulo）独立重跑：2026-11-28 六、11-29 日、11-30 一、12-02 三、12-03 四、12-05 六、12-06 日、12-07 一、12-08 二、12-09 三、12-10 四、12-11 五、12-12 六、12-13 日、12-14 一、12-15 二、12-16 三、12-17 四、12-18 五、12-20 日、12-21 一、12-25 五、12-26 六、12-31 四、2027-01-26 二、2027-01-27 三、2027-02-11 四——**全部与报纸一致**。另：12 月 10 日→圣诞节 = 15 天 ✓；P1 周历 Seg 7–Dom 13 与 P2 金钱日历、P7 下期预告（Ter 15、Qua 16、Qui 17、Sex 25、Sáb 26、Dom 20）星期全部一致 ✓。

### 5.2 事实外部核实 ✓（除 M9 外全部核实无误）

本轮新增独立核实（2026-12-01 实测；其余沿用 round3 §3.3 的核实结论，印品自 fix1 构建后未变）：

| 事实 | 核实结果与来源 |
|---|---|
| Fuvest 2027 一阶段 | 2026-11-01 周日、80 道选择题（由 90 减至 80）、5 小时、Fortaleza 首次设考点——多源一致（vestibulandoweb、Estratégia、estude.org、spacemoney）✓ |
| 38 轮对阵 | Flamengo × Chapecoense（Maracanã）、Palmeiras × Coritiba（Nubank Parque）、Cruzeiro × Internacional（Mineirão）、Grêmio × Mirassol（Arena），12 月 2 日周三 21h30 十场同开；Flamengo 81 分冠军、第 37 轮 Coritiba 2–2 Flamengo、11 月 21 日 1–1 Palmeiras 锁定冠军、交杯仪式在 Maracanã——多源一致（antenadosnofutebol、dsvc、brasileirao.com.br、meutimao）✓ |
| Réveillon Rio | 12 月 31 日周四、13 个舞台、70+ 演出、Palco Rio 18h 起——Riotur 11 月 19 日公布，多源一致 ✓ |
| Encontro de Natal | 12 月 26 日周六、Palco Rio、Zeca Pagodinho + Alcione + Jorge Aragão、免费——Riotur 官网 ✓ |
| Valor Final 降级概率 | Internacional 84,9% / Grêmio 63,9% / Botafogo 39,2% / Mirassol 12,0%，与 valorfinal.com.br 2026-12-01 02:00 更新（第 37 轮后）精确一致；Z4 当下 Inter 41 / Grêmio 41 / Remo 32 / Chapecoense 24 ✓ |
| “另一模拟器”三数 | 见 M9：同期各模型均不符，无具名来源 |

沿用 round3 §3.3 已核实无误的事实（解放者杯决赛、巴甲积分、巴西杯决赛、Fuvest 二阶段、Unesp、2027 最低工资算式、两棵圣诞树、Natal Iluminado、CCXP26、Spotify Wrapped、F1 2026、Amadeo、Enem 补考、冬至、13º 与 IR 新规、INSS 日程、圣保罗校历、12 月 8 日假期），本轮通读未发现与之一致性冲突的新表述。

### 5.3 讲解层对照正文 ✓

- 各版词注栏的葡语词全部真实出现在本版正文中：P2 parcela/desconto/feriado/recesso/verão；P3 árvore/vela/acender/estreia/inventa/Natal；P4 cair/rebaixamento/rodada/piloto/taça；P5 vestibular/redação/convocado/vaga/chamada/portões；P6 mínimo/previsão/decreto/reajuste/inflação；P1 título/taça/pênalti/jogo único。中文释义与葡语词义相符。
- P7 金句 8 条逐字出自本期文章，页码标注 1/1/2/3/4/5/6/3 与文章所在页一致；中文 gloss（头版头条/解放者杯第四冠/十二月的钱/将临期的粉红蜡烛/巴甲最后一轮/12 月 6 日周日有两件大事/2027 年的最低工资/圣保罗最大的圣诞树）与所摘句子相符。
- P7 语法栏正确：em/na 日期用法、pretérito perfeito（vencer/marcar/empatar）、futuro do subjuntivo（chegar/ganhar/for/tiver）、crase（às 21h30、às 16h）。
- P5 数字框三行全葡语（fix1 M4 在位）；读者来信栏 VOL.6→VOL.8 披露在位（fix1 复核项，无回退）。

### 5.4 8 版卡面目检 ✓

`cards/` 8 张整版 PNG 逐版看图：P1–P8 全部干净，无溢出、无重叠、无压页脚、无缺图。P1 目录/词注栏/快讯/闪电问答齐全；P2 日历四格 + 练习 11–28 齐全；P3 Honthorst 画 + 图注齐全；P4 赛程表 8 行齐全；P5 图书馆照片 + 图注齐全；P6 时间线 6 标签 + 柱状图 + Fonte 行齐全（2027 柱长于 2026 柱，round3 已实测比值 1.0740 = 1741/1621）；P7 三栏语法 + 金句 8 条 + 下期预告齐全；P8 150 题 + 答案简析 + 范文 + Ferrigno 画齐全。

## §6 机械门禁：全部通过 ✓

构建者与校对各自跑一遍（本轮独立重跑，日志存档于 `hidden_files/w50/scratch-pt-zh-cn-proof4/`）：

| 门禁 | 工具 / 方法 | 结果 |
|---|---|---|
| 基线复现 | `tools/freeze.py baseline`（core-pt） | 8/8 SVG 逐字节一致；core 完整性复核通过 |
| 冻结差分 | `tools/freeze.py diff`（core vs 本版） | 与 round3 完全一致：新增 CJK 2937、新增拉丁串 299；逐项复核：新增拉丁串全为讲解层碎片/答案键/版式家具，删除串全为被中文讲解层替换的核心葡语指令/注释/家具，无葡语正文增删 |
| P8 印刷注释集合 | `tools/p8.py compare`（core vs 本版）+ `extract` | CLEAN：150/150 noted，missing=[]、extra=0、keydiff=[] |
| 几何遮挡审计 | `tools/occlusion_audit.py`（自测 6 类全触发） | 本版 0 flags |
| 溢出扫查 | `tools/spill_sweep.py` | 31 boxes、98 candidates、0 SPILL、98 OBSERVE |
| 框题墨迹 | `tools/boxtitle_check.py` | 29 titles、282 body lines、0 DEFECT、0 OBSERVE、0 marginal |
| print/web 文字层一致 | pdftotext + `cmp` | 各 102,679 B，逐字节一致；web PDF 带原生文字层 |
| P8 最小字号 | PyMuPDF，print 与 web 各测 | P8 最小 10.125 pt ≥ SOP §1.1 下限 9.75 pt；逐页最小 11.625/12.75/11.625/12.75/11.625/12.75/11.625/10.125 pt |

## §7 已知核心级问题与既有格式（不列为本版问题）

1. **R3-n1 — 复仇者上映日 17→16 日**（任务书裁决）：本版 P3 与 P7 预告两处写 17 日，由填数轮统一修。Dune: Part Three 的 12 月 17 日（P7 预告）核实无误。
2. **core-pt `.text.md` 6 行错配**（任务书裁决）：核心版导出文件自身问题，不列为本版问题。
3. **P8 附录纯键**：附录答案只给键、无简析，按设计如此（rounds 2–3 已裁定）；简析在印品 P8 与 web PDF 文字层中齐全，`p8.py compare` 逐键 CLEAN。
4. **练习题指令头与题号**：`.text.md` 全篇不带题号、练习指令头（填空/造句/回答/改写、“读第 N 版文章…”等）未导出，为既有导出格式（rounds 1–3 同格式）；题干与答案键齐全，练习可做，不另立项。
5. **P7“本周生词”框底行与 P1 同行重复**：`a taça = 冠军奖杯；o campeão = 冠军。`内容已在 P1 出现，无信息损失。

## 结论

**未定稿。** 问题 2 个：**M8（中等）**——`.text.md` 丢失 P1 头条词注栏 3 个中文释义（冠军头衔/11 米点球/单场决出冠军）与 P7 三条中文语法讲解；**M9（轻微）**——P4“另一模拟器”降级概率三数（90,5/47,5/45,3）无具名来源，同期各模型均未查到。印品与网页 PDF 零问题；fix3 的 M7 五组与 fix2 的 M6 回归全部通过；150 题、全部日期星期、本轮新增核实的外部事实、8 版卡面、全部机械门禁均已核实无误。

**修法路径：** 将 fix2/fix3 的导出器修复扩展到 P1 头条词注行与 P7 三栏中文讲解行 → 重生成两版中文 `.text.md` → 按 SOP §8 再校一轮（重点复核 M8 两子项 + M7 五组 + M6 回归）；KIT 具名 M9 的模拟器与快照时间，或改用已具名的第二模型。核心级问题（R3-n1；core-pt `.text.md` 6 行错配）由填数轮统一处理，不在本版修法范围内。
