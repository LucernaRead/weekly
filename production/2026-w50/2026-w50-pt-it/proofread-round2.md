# W50 pt-it 校对报告 — 第 2 轮（定稿轮）

- 版次：W50 pt-it（葡萄牙语目标 × 意大利语读者），VOL.7，刊期 2026 年 12 月 7–13 日
- 校对员：独立校对员，第 2 轮（全量重校，非仅复核 fix1）
- 校对日期：2026 年 12 月 1 日
- 核对对象：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-pt-it/`（print PDF、web PDF、`.text.md`、SVG、渲染卡片）
- 依据：本地 SOP（commit 1462daca；git fetch 失败，以本地 SOP 为准，尤其 §8 校对闭环、附则一几何审计、附则二工具化、§1.1 视觉规范、§5 题量）与 `WEEKLY-KIT.md`、round1 报告 `proofread-round1.md`、fix1 日志 `FIX1-LOG.md`

## 结论：定稿（FINALIZED）

**本轮全量校对零问题。** fix1 三项全部逐项落地；150 题逐题重推无误；8 页逐页目检干净；全部日期星期 `date -d` 核实无误；重点事实本轮重新外部核实通过；意大利语讲解层无残留。按 SOP §8，一整轮全量校对零问题即定稿。

核对对象校验（与 KIT §3 / FIX1-LOG §5 一致）：

| 文件 | 校验 |
|---|---|
| print PDF `A-Lucerna-VOL7.pdf` | 13,534,763 B · 8 页 · sha256 `f1a129ad6877973704e218c9fd9f93120434c47011638a215b2c79ce4de08a9c` |
| web PDF `2026-w50-pt-it.web.pdf` | 1,047,344 B · 8 页 · sha256 `674e6175a044796b8864fd7552ab2df03ca957326bf56907913bbe2022eea8a0` |
| `.text.md` | 40,951 B · 797 行 · sha256 `723a66146fcda3331cc52ea604639a920b34b959587812c51d8f214823588693` |

## fix1 三项逐项复核（全部落地）

| # | round1 问题 | 本轮复核 |
|---|---|---|
| D1 | P1「A SEMANA EM DOIS TEMPOS」框缺失 | **PASS**。`.text.md` L65 `### A semana em dois tempos`，两行正文齐全（`Sábado, 28: a final da Libertadores, Palmeiras × Estudiantes, às 17h, em Montevidéu — o Palmeiras é o tetracampeão.` / `Domingo, 6: a final da Copa, Grêmio × Palmeiras, às 16h, no Mané Garrincha — e a segunda fase da Fuvest, no mesmo dia.`）；print P1 文字层亦有此框（行 217 起）。 |
| D2 | P6「O QUE OS NÚMEROS DIZEM」缺 4 行 | **PASS**。`.text.md` L509 `### O que os números dizem` 下 4 行齐全（`Dizem — o mínimo previsto para 2027.` / `Dizem — o aumento de R$ 120, ou 7,4%.` / `Não dizem — qual será o valor oficial.` / `Não dizem — o que o decreto vai decidir.`）；print P6 文字层行 107–113 逐行一致；P6 渲染卡片上 4 行清晰可见。 |
| D3 | 第 139 题重复片段 | **PASS**。`.text.md` 现为 `139. O Palmeiras venceu o Estudiantes. → Os jogadores do Palmeiras ___ (Os jogadores do Palmeiras venceram o Estudiantes.)`，`Os jogadores do Palmeiras` 在该行仅出现 1 次（题干空 + 附录答案各 1 次）；print P8 题干与附录一致。另核：P8 附录第 139 条意语简析为 `Al plurale, «venceu» diventa «venceram».`（卡片上因换行初看像同义反复，文字层确认正确）。 |

`.text.md` 完整性（`verify_fix1.py` 只读重跑，rc=0，**14/14 ALL PASS**，日志 `scratch-pt-it-round2/verify-fix1-rerun.log`）：附录键 1–150 齐全无重无缺；题干 150/150；`O TETRA` 1 行、`a taça` 11 行、`a vela` 14 行（按行计，与 FIX1-LOG 一致）；5 条图注 + 出处；P7 金句页码 1/1/2/3/4/5/6/3；E1/E2 词多重集残留均为 `{}`。

## 机械门禁（本轮独立重跑，全部绿灯）

| 门禁 | 结果 |
|---|---|
| `gates_core.py` | **17/17 PASS，FAILURES: none，rc=0**。注：KIT 称「18 项检查」，第 18 个计数是源码中 `def check` 行本身（round1 已注，本轮复核相同）。 |
| `tools/freeze.py baseline`（core 重建） | **8/8 SVG 字节一致，rc=0**；core SHA 与 KIT 一致：p1 `7670f52811c34352`、p2 `b3e50a8330c8b701`、p3 `92e63ed12563c9ab`、p4 `3f20c75605f8516f`、p5 `0dd6443ccadc98aa`、p6 `9c6d0c325e59f05b`、p7 `b13ef6c31463bcde`、p8 `4feb47546d1600f0`；core SVG 未被改动。 |
| `tools/freeze.py diff`（core vs 本版） | **PASS，rc=0**：增加 417 个拉丁串（意大利语讲解）+ 42 个 CJK（全部为 U+3000 分隔符）；无葡语正文改动；逐页增减与 KIT 一致。 |
| `tools/p8.py extract --total 150` | **150/150 已注，rc=0**。 |
| `tools/p8.py compare`（core vs 本版 P8） | **CLEAN：missing=[]、extra=0、keydiff=[]，rc=0**。 |
| `tools/occlusion_audit.py`（svg/） | 自测 6 类全触发，**0 flags，rc=0**。 |
| `tools/boxtitle_check.py`（版目录） | 24 标题、226 正文行，**0 DEFECT、0 OBSERVE、0 marginal，rc=0**。 |
| `tools/spill_sweep.py`（版目录） | **0 SPILL（31 框、76 候选、76 OBSERVE），rc=0**。右缘扫描不能替代的 SPILL 计数以此为准。 |
| `tools/style_check.py`（print PDF + svg） | **rc=0**。P8 最小字号 **9.75 pt**（print 与 web 一致，与 KIT 一致；SOP §1.1 让步阶梯第 4 步下限）；其余各页最小 11.62–12.75 pt；徽章 141 个（A2 45 / B1 68 / B2 28），逐页 p1 10、p2 15、p3 18、p4 15、p5 18、p6 18、p7 12、p8 35，**与 core 逐页一致**，无徽章错配；无 VOL.4/5 残留；可见文本 0 个 CJK 字符；palette 外填色仅 P6 图表色（#4D72B4 等）。 |
| `tools/pdf_edge_scan.py` | 8 页，**0 TOUCH、0 NEAR，rc=0**；最小边距 ≥53.6 pt（底）、≥54 pt（顶）。 |
| print/web 文字层逐字节一致 | **8 页逐页 pdftotext 字节数完全一致**（p1 5144、p2 4849、p3 4661、p4 5241、p5 5433、p6 4736、p7 4829、p8 13744），`diff` 0 行；两版 P8 最小字号均为 9.75 pt。 |
| P8 最小字号 | **9.75 pt**（PyMuPDF 直测 print 与 web，n=382 spans），符合 SOP §1.1 阶梯。 |

门禁日志、中间文件在：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-it-round2/`（`gates-round2.log`、`p8-extract-round2.log`、`p8-compare-round2.log`、`occlusion-round2.log`、`boxtitle-round2.log`、`spill-round2.log`、`style-check-round2.log`、`edge-round2.log`、`freeze-diff-round2.log`、`freeze-baseline-round2.log`、`verify-fix1-rerun.log`、`stem-appendix-check.log`、`print_p*.txt`、`web_p*.txt`）。

## 150 题逐题重推（本轮独立重推）

- **题干↔附录程序对照：150/150 一致，0 不匹配**（脚本解析 `.text.md`：题干 150 个无缺号，附录键 150 个无缺无重；配对题 25–28、52–55、141–144 按 `— 字母.` 格式解析；第 150 题附录为 `✓ Vedi il testo modello nella sezione H`，与题干注册注对应）。
- **逐题答案人工重推（题面 × 正文 × 图表 × 附录）**：全部 150 题键重推正确。逐页范围与 KIT 一致：P1 1–10、P2 11–28、P3 29–46、P4 47–64、P5 65–82、P6 83–100、P7 101–112、P8 113–150。重点复核：比较级 56–59（mais/menos/menos… 81>74、24<41、57>55、15<31）；配对 25–28/52–55/141–144 与词表顺序一致；改写 133–140（含 137 过去式 `foi`、138 将来式 `vai acender`、139 复数 `venceram`、140 `será R$ 1.741`）；阅读理解 129–132（Beatriz 住 Belo Horizonte——在 13 首府假期名单内；13 日为 Unesp 二阶段）；动词变位 16–20/40–43/60–64/76–79/93–96/105–112 全对；图表读数 83–88 与 P6 数字框一致。
- **P7 金句 8 条**：每条在全文恰出现 2 次（源文章 + P7 列表），页码标注 1/1/2/3/4/5/6/3 正确。
- **P6 数学**：1621 × 1.0493 × 1.023 = 1740.04 → R$ 1.741 ✓；1741 − 1621 = 120 ✓；120/1621 = 7.4% ✓。
- **P5「OS JOVENS EM NÚMEROS」冻结框**：三行全为葡语原句，未译（协调员裁定），与 round1 一致。
- **P8 答案简析**：本轮抽查 133–140 条简析意语正确（137 `«é» diventa «foi»`、138 `vai + infinitivo`、139 `«venceu» diventa «venceram»`、140 指向项目预见）；round1 已做 core/it 共享串双重验证（0 处未译），本轮 freeze diff 证实 417 新增拉丁串即讲解层，无葡语正文改动。

## 日期（全部用 `date -d` 核实星期，TZ America/Sao_Paulo）

全部正确：2026-11-01 周日、11-20 周五、11-27 周五、11-28 周六、11-29 周日、11-30 周一、12-02 周三、12-03 周四、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-13 周日、12-18 周五、12-20 周日、12-21 周一、12-25 周五；2027-01-26 周二、2027-01-27 周三、2027-02-11 周四。降临期主日 11 月 29 日 / 12 月 6 日 / 13 日 / 20 日均为周日；P8 注释 11「il 20 cade di domenica」正确；P1 日历「Seg 7 … Dom 13」与 12 月 7–13 日星期逐日一致。

## 事实核实（本轮 2026-12-01 重新外部搜索，重点事实簇）

以下六组为本轮当日重新搜索核实（非凭记忆、非只引 round1）；其余事实为冻结 core 文本（freeze diff 证实本版未改动任何葡语正文），沿用 round1 于 2026-12-01 的逐项核实记录。

- **解放者杯决赛**：Palmeiras 1–0 Estudiantes，Sosa 52'（Arias 助攻），Estadio Centenario，Montevidéu，11 月 28 日周六 17h；第 4 冠（1999/2020/2021/2026）。✓（flashscore、conmeboltv、sportradar）
- **巴西杯决赛**：12 月 6 日周日 16h，Mané Garrincha，Brasília；38 届来首次单场决赛；Grêmio 争第 6 冠、Palmeiras 第 5 冠；平局进点球；票价 R$ 189–798（核实第 148 题）。✓（futebolrs/CBF、rd1）
- **Fuvest 2027**：31,682 人进二阶段（「cerca de 31,7 mil」✓）；二阶段 12 月 6–7 日；第一天 10 道葡语论述 + 作文，100 分；第二天 12 道专业题，100 分；入场 12h–13h，考试 4 小时；一阶段 11 月 1 日，80 道选择题，106,169 人报名；考点 11 月 20 日公布；专业技能考试 12 月 8–11 日；首轮录取 2027 年 1 月 26 日；Fortaleza 首次为考点。✓ 另：round1 未核实到独立来源的「Os enunciados saem às 18h de cada dia」，本轮已找到来源确认（sisu.pro.br：「A Fuvest prevê divulgar os enunciados às 18h de cada dia」），现为已核实。✓
- **Unesp 2027**：65,706 名考生、5,850 个名额；一阶段 11 月 22 日（90 题）；结果 12 月 7 日；二阶段 12 月 13–14 日，36 道论述 + 作文，35 个城市；最终结果 2027 年 1 月 27 日；医学 90→105。✓（enem.com.br、g1 转述、aprovatotal）
- **最低工资 2027**：PLOA 2027（PLN 24/2026）预计 R$ 1,741，2026 年 8 月 31 日送交；INPC 4.93% + 实际增长 2.3%（2025 年 GDP）；公式 R$ 1,621 × 1,0493 × 1,023 = R$ 1,740,04 → R$ 1,741；官方值 12 月由法令定。✓（gov.br 规划部、Congresso Informativo、b3）
- **Ibirapuera 圣诞树**：57 米，20 万+ LED，12 月 5 日周六 19h 点灯，9–10 号门之间，烟花，复仇者主题，内部参观 + 超级英雄空间，湖面灯光秀，Papai Noel，展期至 2027 年 1 月 3 日，圣保罗最高；Villa-Lobos 树 55 米。✓（urbiaparques、osaopaulo.org.br、passeioskids）
- **其余事实（沿用 round1 2026-12-01 核实，core 文本冻结未动）**：巴甲第 38 轮（12 月 2 日周三 21h30、10 场同开、Flamengo 81 分第 10 冠、Chapecoense 24 分/Remo 32 分已降级、第 37 轮积分榜逐项一致、O Valor Final 概率与官网一致）；F1 卡塔尔站（11 月 29 日周日、Antonelli 夺冠、Bortoleto 第 10 名、Câmara 第 16 名、Audi 29 分/Haas 31 分争第 7）；13 薪（第二期 12 月 18 日周五、第一期 11 月 30 日周一、INSS 7.5–14%、≤R$ 5,000 免 IR）；Natal Iluminado（11 月 27 日 Praça da Sé、23 米树 Viaduto do Chá）；Amadeo（12 月 3 日周四首映、104 分钟、上海电影节世界首映）；CCXP26（12 月 3–6 日、指环王 25 周年 12 月 4 日、Stallone + Samuel L. Jackson 12 月 5 日、Marta 12 月 6 日、周六票售罄）；Spotify Wrapped（截至 11 月 30 日官方未公布日期、媒体押注 12 月 2 日周三）；夏至 12 月 21 日周一 17h50；12 月 8 日 13 首府假期名单逐项一致；圣保罗州校历（最后一天 12 月 18 日、2027 年 2 月 11 日开学）；Enem 重考 12 月 15–16 日；《沙丘：第三部》巴西 12 月 17 日；Réveillon 里约 12 月 31 日；Honthorst《Adoração do Menino》约 1619–1620、Ferrigno《Rua 25 de Março》1894、Camões《Os Lusíadas》首版 1572 年。

## 意大利语讲解层逐项核查

- 葡语讲解短语残留扫描（SVG 全文）：「As respostas estão na página 8」「Complete com o verbo」「Escolha a alternativa」「Leia o artigo」「Use as palavras」「Marque a」「Assinale」「Preencha」「Consulte as respostas」**全部 0 命中**。
- 意大利语标记齐全：「Leggi l'articolo」「Risposte a pagina 8」（×6）「Una breve nota per risposta」「Soluzioni」「I livelli sono misti」「Parla di te」「La regola」「Errori frequenti」「Le frasi della settimana」「La prossima settimana」「Quiz lampo」「In cifre」「Ora tocca a te」「Questo numero」「In copertina」「IN BREVE」；「Nota —」注释前缀 5 处（P2–P6）。
- 「Verdadeiro ou falso」为冻结葡语题干（P5 §D，第 80–82 题），旁有意大利语标签「Vero o falso?」，属设计；P8 栏目标题印版为葡语属冻结 core，逐题标签为意大利语（「Completa」「Riscrittura」「Abbina」「Costruzione di frasi」）。
- P1 头条 34 个非空格字符（≤56）。ABSTRACT.txt 意大利语单段，内容正确（final、tetra、38ª giornata、Fuvest/Unesp 二阶段、13 薪第二期、Ibirapuera 树、R$ 1.741 最低工资、150 题、A2–B2）。

## 8 页逐页目检（渲染卡片 cards/p1–p8，逐页看过）

无溢出、无重叠、无穿字、无页脚侵入、无标题孤行。P3 与 P7 中部大片留白为有意排版空白（round1 同注）。P1「A SEMANA EM DOIS TEMPOS」框、P6「O QUE OS NÚMEROS DIZEM」4 行、P5「O PLANO DA FUVEST」编号框、P8 答案区与范文均清晰可读；5 张图片 + 图注 + 出处齐全（P1 Garrincha/Luis Dantas、P3 Honthorst、P5 Gary Todd、P7 Camões、P8 Ferrigno）。

## 已知裁决项（已核实到，填数轮统一处理，不计入问题）

- **R3-n1**：版内《复仇者：末日浩劫》（Avengers: Doomsday）巴西上映日写 17 日，正确为 **16 日**。本轮复核：marcaspelomundo.com.br 明确写「a estreia do longa-metragem nos cinemas brasileiros, prevista para 16 de dezembro」；《沙丘：第三部》为 17 日。填数轮统一改。
- **M9**：「另一模拟器」三组降级概率（Inter 90.5%、Botafogo 47.5%、Grêmio 45.3%）无具名来源。具名模型「O Valor Final」的 84.9/63.9/39.2/12.0 已与官网表格逐项核实一致（round1）。
- **core-pt `.text.md` 6 行错配**：core 层问题，非本版。

## TO-FILL A–G（待填，按设计，非缺陷）

- A：巴西杯决赛比分与进球者（12 月 6 日）。B：第 38 轮结果 + 最后两支降级队（12 月 2 日 21h30）。C：阿布扎比站冠军 + Bortoleto/Câmara 名次 + Haas × Audi 第 7 名（12 月 6 日 10h）。D：Fuvest 作文题（12 月 6 日 18h）。E：Unesp 一阶段结果 + 二阶段考点（12 月 7 日）。F：Spotify Wrapped 2026 日期，仅当 Spotify 官宣。G：CCXP26 闭幕亮点（12 月 6 日）。`.text.md` 内 TO-FILL 共 12 处。填数轮须重新跑 `run.py` + 全部门禁。

## 观察（非问题，记录在案）

1. **第 150 题范文词数**：KIT 与 P8 称 85 词；本轮重数：空白分词 86 个 token，其中「×」与「—」各 1 个；两符号均不计为 84，恰其一计为 85（与 round1 观察一致）。计数口径歧义；core 文本相同，属口径说明，非缺陷。
2. **P7 预告「Sábado, 26: o Encontro de Natal no Rio」**：VOL.8 前瞻预告；活动已核实确实存在（Riotur 11 月 19 日公布，12 月 26 日周六）；VOL.8 生产须兑现/再核（SOP §10）。
3. **CCXP Marta 专场**：报纸称「o painel da Copa do Mundo Feminina」（12 月 6 日周日）；来源描述为 TV Globo 关于 Marta 传记片的专场（Marta + Alice Carvalho）。标签宽松，同一事件、同一天——仅观察。
4. **P4 降级框架**：报纸称两个开放 Z-4 名额在 Internacional、Grêmio、Botafogo、Mirassol 四队之间争夺；Corinthians 同为 44 分，但 UFMG 模型仅给其 0.028% 风险，故四队框架为合理编辑简化，且报纸明确标注数字为模型预测而非事实。

## 事实核实来源（本轮新查，原文照录）

- 解放者杯决赛：https://www.flashscore.com.br/noticias/futebol-copa-libertadores-sosa-e-heroi-palmeiras-vence-estudiantes-e-conquista-tetra-da-libertadores/jDsNvDNG/ ；https://conmeboltv.com.br/palmeiras-1-x-0-estudiantes-libertadores-2026/ ；https://sportradar.com/?q=6031519207703495043
- 巴西杯决赛：https://www.futebolrs.com.br/noticia/cbf-confirma-gremio-e-palmeiras-decidem-a-copa-do-brasil-em-jogo-unico-no-dia-6-de-dezembro ；https://rd1.com.br/globo-e-ge-tv-exibem-gremio-x-palmeiras-de-graca-na-primeira-final-unica-da-copa-do-brasil/?utm=firebase&utm=firebase
- Fuvest：https://www.vestibulandoweb.com.br/vestibular/fuvest-2027-segunda-fase/ ；https://www.sisu.pro.br/vestibular/fuvest-2027-segunda-fase.html （含「enunciados às 18h」） ；https://www.fies.pro.br/vestibular/fuvest-2027-segunda-fase.html
- Unesp：https://enem.com.br/2026/11/28/humanas-unesp-segunda-fase-enem/ ；https://aprovatotal.com.br/unesp-2027/
- 最低工资：https://www.gov.br/planejamento/pt-br/assuntos/noticias/2026/agosto/governo-federal-apresenta-projeto-de-orcamento-de-2027-com-previsao-de-superavit-primario-de-r-18-6-bilhoes ；https://borainvestir.b3.com.br/noticias/salario-minimo-2027-proposta-no-orcamento-preve-valor-de-r-1-741-veja-calculo-e-impactos/
- Ibirapuera 树：https://hml.urbiaparques.com.br/noticias/natal-no-ibirapuera-tera-a-maior-arvore-de-sao-paulo-com-57-metros-de-altura ；https://passeioskids.com/natal-iluminado-de-sao-paulo-passeios-kids/ ；https://marcaspelomundo.com.br/anunciantes/keeta-conecta-o-universo-da-marvel-a-arvore-de-natal-do-parque-ibirapuera/ （含复仇者 12 月 16 日上映）
- 其余事实来源见 round1 报告「事实核实来源」一节（2026-12-01 核实，core 文本冻结未动）。
