结论：**定稿**

# 校对报告 · 第 5 轮 — 2026-w50-pt-zh-cn（葡语目标 × 简体中文读者）

- 版次：VOL.7，刊期 2026-12-07–2026-12-13
- 校对员：第 5 轮独立校对
- 校对日期：2026-12-01
- 结论：**定稿 — 0 个新问题**。M8 两子项全部恢复在位（`.text.md` + print 文字层 + SVG 三侧一致）；M7 五组与 M6 回归全部通过；150 题逐题重推 150/150；全部日期星期、事实、讲解层对照、8 版卡面、全部机械门禁均已核实无误。已知裁决项（M9、R3-n1、core-pt `.text.md` 6 行错配）按任务书由填数轮统一处理，本轮非阻塞，不列为问题。

## §0 校对对象与指纹

| 产物 | 大小 | SHA-256 | 时间 |
|---|---|---|---|
| 印品 PDF `A-Lucerna-VOL7.pdf` | 15,370,112 B | `82101c28fbeaddc16dab87a2ac11d1adac573dafa49480e381f05cf2f578962f` | 2026-11-30 21:20 UTC（fix2 后未变） |
| 网页 PDF `2026-w50-pt-zh-cn.web.pdf` | 1,415,084 B | `fa7775f09856cdd2dc32ae994bb41303ac31144d46d168d6c6233716a5587dc9` | 2026-11-30 21:22 UTC（fix2 后未变） |
| `.text.md`（`2026-w50-pt-zh-cn.text.md`） | 37,018 B / 979 行 | `41c164e373388c9a78ee6239f89c7909ba778903ca71243f01838d1da14f8b9f` | fix4 再生（旧 36,497 B / 971 行；diff +8 行、−0 行，纯新增） |

print/web pdftotext 各 102,679 B，`cmp` 逐字节一致，8 页。TO-FILL 共 12 处（P1 2、P4 6、P5 4），为截稿时未发生的赛果填空（填数轮），非缺失。工作日志与全部机械门禁日志位于 `hidden_files/w50/scratch-pt-zh-cn-proof5/`（`WORKLOG-proof5.md`）。

## §1 M8 两子项复核：全部通过 ✓

fix4 恢复的 4 行，`.text.md`、print 文字层、SVG 三侧逐项核对，全部在位且逐字一致。

### (a) P1 头条词注栏——整行在位（L37）

| 内容 | `.text.md` | print | SVG / 卡面 |
|---|---|---|---|
| `título — 冠军头衔 · taça — 冠军奖杯 · pênalti — 11 米点球 · jogo único — 单场决出冠军。` | L37，1× | 3 个中文释义各 1× | P1 卡面该行清晰在位 ✓ |

SVG 侧说明：该行在 `p1-capa.svg` 里拆成逐词 `<text>` 节点，整行字符串直匹配不到；去空白拼接后整行逐字一致（残留差异仅为换行处空格节点，如 `pênalti —` 行尾与 `11 ` 行首之间无空格字符，属排版换行；print 文字层渲染正常，`pênalti — 11 米点球` 完整）。三侧一致，非缺失。

### (b) P7 三条中文语法讲解——全部在位

| 栏 | 内容（首句） | 行号 | print |
|---|---|---|---|
| A2 | `说第十三薪，用 «em» 加日期（«em 18 de dezembro»），说星期几用 «na sexta, 18»；动词 «cair» 和词 «parcela» 也要会用。` | L717 | 1× ✓ |
| B1 | `讲蒙得维的亚决赛用完成过去时：vencer、marcar、empatar 的过去时，单数和复数。` | L733 | 1× ✓ |
| B2 | `«quando」「se」「quem」后面用虚拟式将来时：chegar、ganhar、for、tiver。缩合符 «à» 标时间：«às 21h30»。` | L749 | 1× ✓ |

每行均在其栏讲解正文之后、练习题之前，与印品版式一致；P7 卡面三条均清晰在位；SVG 去空白拼接后三行逐字一致（同 (a) 的换行空格节点原因）。

**计数说明（非差异）：** print 文字层“虚拟式将来时”为 4×、`.text.md` 为 1×——其余 3 处是 P8 印刷答案简析（109–112 题注），附录按设计只给键、无简析（round4 §7.3），不属 M8 损失。M8(b) 的 B2 桥接行本身双侧各 1×，一致。

**e.bridge 指令头仍排除：** “读第 2 版文章，选出正确答案。”等 16 条指令头在新 `.text.md` 中仍为 0×，既有格式未变。

## §2 M7 五组复核：全部通过 ✓

fix3 的 5 组子项，print 侧与新 `.text.md` 双侧逐项核对（计数见工作日志 `verify_counts.log`）：

| 子项 | 核对结果 |
|---|---|
| (a) P1 目录 `Pág. 2–8` + 难度徽章 | `.text.md` L81–L121：页码与徽章（A2、A2→B1、B1、B1、B2、A2→B2、todos）7 行齐全，顺序与印品一致；print 文字层 `Pág.` 7× ✓ |
| (b) P2 日历 SEG 7 / TER 8 / SEX 18 / DOM 13 | 双侧各 1×；卡面四格齐全 ✓ |
| (c) P4 赛程表 8 格 | `.text.md` L401–L445，`Sáb 28.11` 1×、`Libertadores` 全文 12×、`Brasileirão` 5×、`Qua 02.12` 2×、`Sáb 05.12` 1×、`Fórmula 1` 6×、`Dom 06.12` 2×；print 侧计数完全相同 ✓ |
| (d) P6 时间线 6 标签 | 31 AGO. / 4,93% 3× / 2,3% 3× / R$ 120 7× / 7,4% 6× / DEZ. 全部在位；双侧一致 ✓ |
| (e) P6 图表 Fonte 行 | `.text.md` L649 `Fonte: projeto de Orçamento de 2027 (PLN 24/2026), enviado em 31 de agosto de 2026.`；`PLN` 全文 1×；print 侧在位 ✓ |

注：`R$ 120` 一项 print pdftotext 读数为 6×、`.text.md` 与 P6 SVG 文本节点均为 7×——第 7 处拆在两行 SVG 节点（`…: R$` + `120 a mais do que os atuais R$ 1.621…`），分栏提取假象（round4 已查明），非真实差异。

## §3 M6 回归：全部通过 ✓

- `O TETRA` 1×（`.text.md` L143；print 1×）✓
- `a taça` 12×、`a vela` 14×，双侧一致 ✓
- 5 图注 + 出处行：`.text.md` L133（Luis Dantas）、L309（Honthorst 1619–1620）、L547（Gary Todd CC0）、L759（卡蒙斯《卢济塔尼亚人之歌》初版，1572 年）、L957（Ferrigno 1894）；卡面逐版目检图片与出处行齐全 ✓。注：拉丁串 `Camões` 在 `.text.md` 中为 0×——该图注行本身就是中文行（FIX4-LOG §5 已记录），SVG P7 节点亦为中文，非缺失。
- P7 金句页码标注：`.text.md` L801/807/813/819/825/831/837/843，顺序 1/1/2/3/4/5/6/3 ✓
- P4 B 组 4 词 / P8 F 组 4 词齐全 ✓
- 附录 150 条（L955 起）与 P8 SVG 印刷键逐键一致（`p8.py compare` CLEAN，见 §6；附录-vs-印刷键机械比对仅 150 题为开放题既定写法差异，见 §6）✓

## §4 150 题逐题重推：150/150 ✓

方法：不依赖附录键，先从题干与正文/图表独立推出每题答案，再与附录键逐题比对；另用 `p8.py compare` 机械核对 P8 印刷键，并机械比对附录键与 P8 印刷键。编号连续 1–150（P1 1–10、P2 11–28、P3 29–46、P4 47–64、P5 65–82、P6 83–100、P7 101–112、P8 113–150），**全部与附录键一致，无错键、无缺号**。逐题推导见工作日志 `WORKLOG-proof5.md`；要点抽查：

- P1：1. quarta（tetra=第 4 冠）、2. 52、3. 6、4. 2、5. 81、6. 57、7–10 均为 A。
- P2：现在时填空 16–20（compara/fecham/recebemos/começa/cai）按人称与变位逐项核对；配对 25–28（a/b/c/d）按定义核对。
- P3：36. `acender`（vamos ver + 不定式）✓；40–43 过去时（acendeu/abriu/estreou/acendeu）✓。
- P4：配对 52–55（b/a/d/c）✓；比较级 56–59（mais/menos/menos…按 81>74、24<41、57>55、15<31）✓；64. Bortoleto `terminou` em 10º no Catar ✓。
- P5：66. B（10 道葡语论述 + 作文）✓；76–79 将来时（começará/farão/sairá/sairá）✓；80–82 真假判断 ✓。
- P6：数学验算 1621 × 1,0493 × 1,023 = 1740,04 → 1741 ✓；120/1621 = 7,4% ✓。
- P7：104. B（comparamos）、108. B（venceram）、112. B（levantar，quando + 未来虚拟式）✓。
- P8：113–120 填空、121–128 常识、129–132 Beatriz 阅读（131. A 的依据：Belo Horizonte 在 P2 的 13 首府放假名单内）、133–140 造句/改写（含 é→foi、acendeu→vai acender、venceu→venceram 三处变形）、141–144 配对（b/a/c/d）、145–149（Mané/6/sexto/798/obrigado；148 题票价区间 R$ 189–798 出自核心 P8 对话题本身，core 与本版印刷键一致）、150 开放写作题 ✓。
- 范文词数：H 区范文空白分词 86、`\w+` 口径 84，标注“85 词”居两口径之间，在题目要求的 80–100 词范围内，无实质出入。

## §5 其余全量核验

### 5.1 全部日期星期核验 ✓

用 `date -d`（America/Sao_Paulo）独立重跑（见 `dates-proof5.log`）：2026-11-28 六、11-29 日、11-30 一、12-02 三、12-03 四、12-04 五、12-05 六、12-06 日、12-07 一、12-08 二、12-09 三、12-10 四、12-11 五、12-12 六、12-13 日、12-14 一、12-15 二、12-16 三、12-17 四、12-18 五、12-19 六、12-20 日、12-21 一、12-22 二、12-25 五、12-26 六、12-31 四、2027-01-03 日、2027-01-06 三、2027-01-26 二、2027-01-27 三、2027-02-11 四——**全部与报纸一致**。另：12 月 10 日→圣诞节 = 15 天 ✓；P1 周历 Seg 7–Dom 13 与 P2 金钱日历、P7 下期预告（Ter 15、Qua 16、Qui 17、Sex 25、Sáb 26、Dom 20）星期全部一致 ✓；将临期四主日 11-29、12-06、12-13、12-20 均为周日 ✓。

### 5.2 事实外部核实 ✓（除已裁决项外全部核实无误）

印品自 11-30 fix2 后未变（SHA 与 round4 相同），round4 §5.2 的外部核实结论全部沿用：Fuvest 2027 一阶段（2026-11-01 周日、80 道选择题、5 小时、Fortaleza 首次设考点）、38 轮对阵（Flamengo × Chapecoense、Palmeiras × Coritiba、Cruzeiro × Internacional、Grêmio × Mirassol，12 月 2 日周三 21h30 十场同开；Flamengo 81 分冠军、第 37 轮 Coritiba 2–2 Flamengo、11 月 21 日 1–1 Palmeiras 锁定冠军）、Réveillon Rio（12 月 31 日周四、13 个舞台、70+ 演出）、Encontro de Natal（12 月 26 日周六、Zeca Pagodinho + Alcione + Jorge Aragão）、Valor Final 降级概率（Internacional 84,9% / Grêmio 63,9% / Botafogo 39,2% / Mirassol 12,0%，与 valorfinal.com.br 第 37 轮后更新精确一致）；round3 已核实的解放者杯决赛、巴甲积分、巴西杯决赛、Fuvest 二阶段、Unesp、2027 最低工资算式、两棵圣诞树、Natal Iluminado、CCXP26、Spotify Wrapped、F1 2026、Amadeo、Enem 补考、冬至、13º 与 IR 新规、INSS 日程、圣保罗校历、12 月 8 日假期。本轮全文重读未发现与之一致性冲突的新表述；新增的 8 行（M8）为教学讲解，无事实主张。

### 5.3 讲解层对照正文 ✓

- 各版词注栏的葡语词全部真实出现在本版正文中：P1 título/taça/pênalti/jogo único；P2 parcela/desconto/feriado/recesso/verão；P3 árvore/vela/acender/estreia/inventa/Natal；P4 cair/rebaixamento/rodada/piloto/taça；P5 vestibular/redação/convocado/vaga/chamada/portões；P6 mínimo/previsão/decreto/reajuste/inflação。中文释义与葡语词义相符。
- P7 金句 8 条逐字出自本期文章，页码标注 1/1/2/3/4/5/6/3 与文章所在页一致；中文 gloss（头版头条/解放者杯第四冠/十二月的钱/将临期的粉红蜡烛/巴甲最后一轮/12 月 6 日周日有两件大事/2027 年的最低工资/圣保罗最大的圣诞树）与所摘句子相符。
- P7 语法栏正确：em/na 日期用法、pretérito perfeito（vencer/marcar/empatar 单复数）、futuro do subjuntivo（chegar/ganhar/for/tiver）、crase（às 21h30、às 16h）。
- P5 数字框三行全葡语；读者来信栏 VOL.6→VOL.8 披露在位，无回退。

### 5.4 8 版卡面目检 ✓

`cards/` 8 张整版 PNG 逐版看图：P1–P8 全部干净，无溢出、无重叠、无压页脚、无缺图。P1 目录/词注栏/快讯/闪电问答/体育场照片齐全；P2 日历四格 + 练习 11–28 齐全；P3 Honthorst 画 + 图注齐全；P4 赛程表 8 行齐全；P5 图书馆照片 + 图注齐全；P6 时间线 6 标签 + 柱状图（2027 柱长于 2026 柱）+ Fonte 行齐全；P7 三栏语法 + 三条中文讲解 + 金句 8 条 + 卡蒙斯图 + 下期预告齐全；P8 150 题 + 答案简析 + 范文 + Ferrigno 画齐全。

## §6 机械门禁：全部通过 ✓

构建者与校对各自跑一遍（本轮独立重跑，日志存档于 `hidden_files/w50/scratch-pt-zh-cn-proof5/`）：

| 门禁 | 工具 / 方法 | 结果 |
|---|---|---|
| 基线复现 | `tools/freeze.py baseline`（core-pt） | 8/8 SVG 逐字节一致；core 完整性复核通过 |
| 冻结差分 | `tools/freeze.py diff`（core vs 本版） | 与 round4 逐字节相同：新增 CJK 2937、新增拉丁串 299；新增拉丁串全为讲解层碎片/答案键/版式家具，删除串全为被中文讲解层替换的核心葡语指令/注释/家具，无葡语正文增删（round4 已逐项复核，印品未变） |
| P8 印刷注释集合 | `tools/p8.py compare`（core vs 本版）+ `extract` | CLEAN：150/150 noted，missing=[]、extra=0、keydiff=[] |
| 附录键 vs P8 印刷键 | 机械逐键比对 | 149/150 逐字一致；唯一“差异”为 150 题：附录 `✓ 范文见本版 H 区（85 词）` vs 印刷 `✓`，为开放题的既定写法，非错键 |
| 几何遮挡审计 | `tools/occlusion_audit.py`（自测 6 类全触发） | 本版 0 flags |
| 溢出扫查 | `tools/spill_sweep.py` | 31 boxes、98 candidates、0 SPILL、98 OBSERVE（与 round4 逐字节相同） |
| 框题墨迹 | `tools/boxtitle_check.py` | 29 titles、282 body lines、0 DEFECT、0 OBSERVE、0 marginal |
| print/web 文字层一致 | pdftotext + `cmp` | 各 102,679 B，逐字节一致；web PDF 带原生文字层 |
| P8 最小字号 | PyMuPDF，print 与 web 各测 | P8 最小 10.125 pt ≥ SOP §1.1 下限 9.75 pt；逐页最小 11.625/12.75/11.625/12.75/11.625/12.75/11.625/10.125 pt，两版相同 |

## §7 已知裁决项与既有格式（不列为本版问题）

1. **M9 — P4“另一模拟器”三数无具名来源**（任务书裁决，本轮非阻塞）：P4 正文 `outro simulador dá 90,5% para o Internacional, 47,5% para o Botafogo e 45,3% para o Grêmio`，已列入填数轮核心修复清单（与 R3-n1 打包，填数轮单次重渲染 core-pt 时具名或换 UFMG 第二模型）。不得以 M9 阻定稿。
2. **R3-n1 — 复仇者上映日 17→16 日**（任务书裁决）：本版 P3 与 P7 预告两处写 17 日，由填数轮统一修。Dune: Part Three 的 12 月 17 日（P7 预告）核实无误。
3. **core-pt `.text.md` 6 行错配**（任务书裁决）：核心版导出文件自身问题，不列为本版问题。
4. **P8 附录纯键**：附录答案只给键、无简析，按设计如此；简析在印品 P8 与 web PDF 文字层中齐全，`p8.py compare` 逐键 CLEAN。
5. **练习题指令头与题号**：`.text.md` 全篇不带题号、练习指令头（填空/造句/回答/改写、“读第 N 版文章…”等）未导出，为既有导出格式；题干与答案键齐全，练习可做，不另立项。
6. **P7“本周生词”框底行与 P1 同行重复**：`a taça = 冠军奖杯；o campeão = 冠军。`内容已在 P1 出现，无信息损失。
7. **SVG 逐词节点与换行空格**：M8 四行在 SVG 中拆成逐词节点，换行处空格字符缺失（如 `pênalti —` 行尾与 `11 ` 行首之间），属排版换行；去空白拼接逐字一致，print 文字层与卡面渲染正常，非内容差异。
8. **范文“85 词”口径**：H 区范文空白分词 86、`\w+` 口径 84，标注居两口径之间，在 80–100 词要求内，无实质出入。

## 结论

**定稿。** M8 两子项（P1 头条词注栏 3 个中文释义 + P7 三条中文语法讲解）逐项核验全部恢复在位，print 侧与 SVG 侧逐项一致；M7 五组与 M6 回归全部通过；150 题逐题重推 150/150；全部日期星期、本轮沿用的外部事实核实、讲解层对照、8 版卡面、全部机械门禁均已核实无误。已知裁决项（M9、R3-n1、core-pt `.text.md` 6 行错配）按任务书由填数轮统一处理，本轮非阻塞。
