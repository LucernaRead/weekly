# W50 pt-it 校对报告 — 第 1 轮

- 版次：W50 pt-it（葡萄牙语目标 × 意大利语读者），VOL 7，刊期 2026 年 12 月 7–13 日
- 校对员：独立校对员，第 1 轮
- 校对日期：2026 年 12 月 1 日
- 核对对象：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-pt-it/`（print PDF、web PDF、`.text.md`、SVG 渲染成品）
- 依据：本地 SOP（commit 1462daca；git fetch 失败、隧道断，以本地 SOP 为准，尤其 §8 校对闭环、附则一几何审计、附则二工具化、§1.1 视觉规范、§5 题量）与 `WEEKLY-KIT.md`

## 结论：未定稿（NOT FINALIZED）

**3 个问题，全部在 `.text.md` 导出层；print PDF 本身正确。**按 SOP §8，定稿须一整轮校对零问题，因此本版现阶段不能定稿。修好 `.text.md` 导出后，须再跑一轮（至少复核 `.text.md`）才能定稿。

机械门禁全部绿灯；150 题、全部日期、全部可核事实均已核实通过；P5 冻结框、P8 答案简析、P7 金句、意大利语讲解层均合规（详见下文）。

---

## 问题清单（3 项）

### 问题 1 — `.text.md` P1：整框「A SEMANA EM DOIS TEMPOS」缺失

- **位置**：`2026-w50-pt-it.text.md` P1 节（print PDF P1 第 112 行起有此框）。
- **证据**：print P1 有该框，两条内容为：
  > Sábado, 28: a final da Libertadores, Palmeiras × Estudiantes, às 17h, em Montevidéu — o Palmeiras é o tetracampeão.
  > Domingo, 6: a final da Copa, Grêmio × Palmeiras, às 16h, no Mané Garrincha — e a segunda fase da Fuvest, no mesmo dia.
  
  `.text.md` 中 grep `dois tempos` / `17h, em` 均为 0 命中；P1 节从标题后直接跳到「EM POUCAS PALAVRAS / IN BREVE」。
- **建议修法**：从 print 产物把该框补回 `.text.md` 导出（与 M6 导出丢内容同类问题）。

### 问题 2 — `.text.md` P6：「O QUE OS NÚMEROS DIZEM」缺 4 行正文

- **位置**：`2026-w50-pt-it.text.md` 第 431 行。
- **证据**：print P6 第 73–76 行有 4 行：
  > Dizem — o mínimo previsto para 2027.
  > Dizem — o aumento de R$ 120, ou 7,4%.
  > Não dizem — qual será o valor oficial.
  > Não dizem — o que o decreto vai decidir.
  
  `.text.md` 第 431 行只剩标题 + Fonte 行：
  > O que os números dizem: Fonte: projeto de Orçamento de 2027 — o valor oficial sai por decreto, em dezembro.
  
  `.text.md` 中 grep `Dizem` / `Não dizem` 均为 0 命中。框内其余内容（「De R$ 1.621 a R$ 1.741」数字行、Fonte 行）在 `.text.md` 中存在。
- **建议修法**：把上述 4 行补回 `.text.md` 导出。

### 问题 3 — `.text.md` P8：第 139 题重复片段

- **位置**：`2026-w50-pt-it.text.md` 第 637 行。
- **证据**：`.text.md` 写的是：
  > 139. O Palmeiras venceu o Estudiantes. → Os jogadores do Palmeiras Os jogadores do Palmeiras venceram o Estudiantes.
  
  「Os jogadores do Palmeiras」连续出现两次。print P8 题干为「O Palmeiras venceu o Estudiantes. → Os jogadores do Palmeiras ___」，正确答案（P8 答案附录第 687 行）为「Os jogadores do Palmeiras venceram o Estudiantes.」（仅一次）。
- **建议修法**：删去重复的一处「Os jogadores do Palmeiras 」。

---

## 机械门禁（逐项，全部独立重跑）

| 门禁 | 结果 |
|---|---|
| 产物核对 vs KIT §3 | **PASS**。print PDF `A-Lucerna-VOL7.pdf`：13,534,763 B、8 页、sha256 `f1a129ad6877973704e218c9fd9f93120434c47011638a215b2c79ce4de08a9c`；web PDF `2026-w50-pt-it.web.pdf`：1,047,344 B、8 页、sha256 `674e6175a044796b8864fd7552ab2df03ca957326bf56907913bbe2022eea8a0`；`.text.md`：38,552 B、sha256 `8771735531f0358186764571d087b1dfdd6e710f3238d90c64a5df2b12328b87`。print 与 web 逐页提取文本字节数一致（4887/4586/4373/4917/5144/4441/4475/12764）。 |
| `gates.py`（core） | **17/17 PASS，FAILURES: none**。注：KIT 称「18 项检查」，第 18 个计数是源码中 `def check` 行本身，无失败项。 |
| `tools/p8.py extract --total 150` | **150/150 已注**。 |
| `tools/p8.py compare`（core vs 本版 P8） | **CLEAN**：missing=[]、extra=0、keydiff=[]。 |
| `tools/occlusion_audit.py`（svg/） | 自测 6 类全触发，**0 flags**。 |
| `tools/boxtitle_check.py`（传版目录） | 24 标题、226 正文行，**0 DEFECT、0 OBSERVE、0 marginal**。 |
| `tools/style_check.py`（print PDF + svg） | P8 最小字号 **9.75 pt**（与 KIT 一致；core P8 为 10.12 pt）；徽章 141 个（A2 45 / B1 68 / B2 28），逐页 p1 10、p2 15、p3 18、p4 15、p5 18、p6 18、p7 12、p8 35，**与 core 逐页一致**，无徽章错配；无 VOL.4/5 残留；可见文本 0 个 CJK 字符；palette 外填色为 P6 图表色（#4D72B4 等）；rc=0。 |
| `tools/pdf_edge_scan.py` | 8 页，**0 TOUCH、0 NEAR**；最小边距 ≥53.6 pt（底）、≥54 pt（顶）。 |
| `tools/freeze.py diff`（core vs 本版） | 增加 417 个拉丁串 + 42 个 CJK（全部为 U+3000 分隔符）；逐页增减与 KIT 一致。 |
| `tools/freeze.py baseline`（core 在 scratch 副本重建） | **8/8 SVG 字节一致**；core SVG 未被改动。core SHA：p1 `7670f52811c34352`、p2 `b3e50a8330c8b701`、p3 `92e63ed12563c9ab`、p4 `3f20c75605f8516f`、p5 `0dd6443ccadc98aa`、p6 `9c6d0c325e59f05b`、p7 `b13ef6c31463bcde`、p8 `4feb47546d1600f0`。 |
| `check_final50` | **仓库中不存在**（`tools/`、`production/2026-w50/core-pt/`、`production/notes/` 均搜过），不适用。 |
| `check_edition.py` | 仅存在于 `production/2026-w46/`，为韩语专用（Hangul 孤字扫描、P7 韩语短语），不适用于本版。 |
| 8 页渲染目检 | 8 张卡片逐页看过，无溢出、无重叠、无穿字、无页脚侵入。P3、P7 中部大片留白为有意排版空白，非缺陷。 |

门禁日志、裁图与中间文件在：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-it-proof1/`（`gates_core.log`、`p8-extract.log`、`p8-compare.log`、`occlusion.log`、`boxtitle.log`、`style_check.log`、`edge.log`、`freeze-diff.log`、`freeze-baseline.log` 等）。

---

## 内容核对（已验证通过）

### 150 题逐题重推
- 全部 150 题的键均已重推正确（题面 × 正文 × 图表 × P8 答案区对照）；编号连续 1–150，无缺号、无重号。
- 逐页范围：P1 1–10、P2 11–28、P3 29–46、P4 47–64、P5 65–82、P6 83–100、P7 101–112、P8 113–150。
- 分级徽章逐页计数与 core 一致（见上表 style_check）。

### 日期（全部用 `date -d` 核实星期，TZ America/Sao_Paulo）
全部正确，关键日期：2026-11-01 周日、11-20 周五、11-27 周五、11-28 周六、11-29 周日、11-30 周一、12-02 周三、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-15 周二、12-16 周三、12-17 周四、12-18 周五、12-20 周日、12-21 周一、12-25 周五、12-26 周六；2027-01-26 周二、2027-01-27 周三、2027-02-11 周四。降临期主日 11 月 29 日 / 12 月 6 日 / 13 日 / 20 日均为周日；P8 注释 11「il 20 cade di domenica」正确。

### P5「OS JOVENS EM NÚMEROS」冻结框：合规
三行在所有版中均须留葡语原句（协调员 18:33 裁定），本版三行全为葡语原句，未译：
> A Fuvest tem cerca de 31,7 mil convocados para a 2ª fase.
> A Unesp tem 65.706 candidatos para 5.850 vagas.
> A CCXP26 foi de quinta, 3, a domingo, 6.
框标题无意大利语注释，与其他冻结数字框（P4「OS NÚMEROS」、P6 图表）一致，属设计。

### P8 答案简析：0 处未译
双重验证：(a) core-P8 与 it-P8 共享串分析——156 个共享串全部为冻结 core 文本（题干、范文、栏目标题、「— Página N —」分隔符、数字），无任何答案简析串被共享；(b) freeze-diff 增加串列表含全部 150 条意大利语简析。

### 意大利语讲解层：无葡语残留
全版 IT SVG 扫描葡语讲解短语（「As respostas estão」「Complete com o verbo」「Escolha a alternativa」「Leia o artigo」「Use as palavras」「Marque a」「Assinale」「Preencha」「Consulte as respostas」等）全部无命中。「Verdadeiro ou falso」为冻结葡语题干（P5 §D，第 80–82 题），旁有意大利语标签「Vero o falso?」，属设计。P8 栏目标题印版为葡语（「COMPLETE AS FRASES」「PERGUNTAS GERAIS」等）属冻结 core；逐题标签为意大利语（「Completa」「Riscrittura」「Abbina」「Costruzione di frasi」）。意大利语标记齐全：「Leggi l'articolo」「Risposte a pagina 8」「Una breve nota per risposta」「Soluzioni」「I livelli sono misti」「Parla di te」「La regola」「Errori frequenti」「Le frasi della settimana」「La prossima settimana」「Quiz lampo」「In cifre」「Ora tocca a te」「Questo numero」「In copertina」「IN BREVE」（大写）。「Nota —」注释前缀 5 处（P2–P6）。

### P1 头条与 P7 金句
- P1 头条 34 个非空格字符（≤56）。
- P7 金句 8 条均已逐字核对源文章、页码标注正确：
  1. «Grêmio × Palmeiras: a final em jogo único»（P1 头条）
  2. «o Palmeiras venceu o Estudiantes por 1 a 0»（P1）
  3. «a segunda parcela do 13º chega na sexta, 18»（P2）
  4. «no domingo, 13, acende-se a terceira vela»（P3）
  5. «dez jogos, uma taça e duas vagas no Z-4»（P4 头条）
  6. «a final e a Fuvest no mesmo dia»（P5）
  7. «o mínimo previsto é de R$ 1.741»（P6）
  8. «A árvore do Ibirapuera tem 57 metros»（P3）
  门禁亦确认每条出现 2 次。

### P6 数学复核
1621 × 1.0493 × 1.023 = 1740.04 → R$ 1.741 ✓；1741 − 1621 = 120 ✓；120/1621 = 7.4% ✓。

### `.text.md` 已验证含有（非问题）
- 全部 150 题 Answers 附录（8 个「Página N」组，1–150 齐全）；
- 5 条图注 + 出处行（P1 Garrincha/Luis Dantas、P3 Honthorst、P5 Gary Todd、P7 Camões、P8 Ferrigno）；
- 「O TETRA」1×；「a taça」11×；「a vela」14×；P7 金句页码标注 27×「Página N」。
- 注：句级 print-vs-`.text.md` diff 因题干/标题/页脚重排而噪声过大，未采用；上述三项问题均由精确短语 grep 确认，非出自该噪声 diff。

### ABSTRACT.txt
意大利语单段摘要，内容正确（final、tetra、38ª giornata、Fuvest/Unesp 二阶段、13 薪第二期、Ibirapuera 树、R$ 1.741 最低工资、150 题、A2–B2）。

---

## 事实核实（2026-12-01 外部搜索，全部通过）

除注明外，全部事实均于 2026 年 12 月 1 日当日外部搜索核实，非凭记忆。

- **解放者杯决赛**：Palmeiras 1–0 Estudiantes，Sosa 52'（Arias 助攻），Estadio Centenario，Montevidéu，11 月 28 日周六 17h；第 4 冠（1999/2020/2021 之后）。✓
- **巴西杯决赛**：12 月 6 日周日 16h，Mané Garrincha，Brasília；38 届来首次单场决赛；Grêmio 争第 6 冠、Palmeiras 第 5 冠；票价 R$ 189–798（核实第 148 题）；Palmeiras × Coritiba 在第 38 轮，12 月 2 日周三 21h30。✓
- **巴甲第 38 轮**：12 月 2 日周三 21h30，10 场同时开球；Flamengo 81 分冠军、第 10 冠，Maracanã 对 Chapecoense 领奖；Palmeiras 74 分；Chapecoense 24 分、Remo 32 分已降级。第 37 轮后积分榜与报纸 P4 数字逐项一致：Inter 41、Grêmio 41、Botafogo 43、Mirassol 44、Corinthians 44、Vitória 44；赛程：Grêmio × Mirassol（Arena）、Cruzeiro × Internacional（Mineirão）；Flamengo 第 37 轮 2–2 Coritiba（11 月 29 日周日）。「O Valor Final」概率（84.9/63.9/39.2/12.0）与 valorfinal.com.br 表格逐项一致。✓
- **F1 卡塔尔站**（11 月 29 日周日）：Antonelli（Mercedes）夺冠，本季第 10 胜，已在墨西哥提前锁定总冠军；Bortoleto（Audi）第 10 名得 1 分（核实第 64 题）；Câmara（Haas）第 16 名；Audi 29 分、Haas 31 分，争第 7 名；阿布扎比站 12 月 6 日周日 10h（BRT），排位赛 12 月 5 日周六 11h。✓
- **Fuvest 2027**：31,682 人进二阶段（「cerca de 31,7 mil」✓）；二阶段 12 月 6–7 日；第一天 10 道葡语论述 + 作文，100 分；第二天 12 道专业题，100 分；入场 12h–13h，考试 4 小时；一阶段 11 月 1 日，80 道选择题，106,169 人报名；考点 11 月 20 日公布；专业技能考试 12 月 8–11 日；首轮录取 2027 年 1 月 26 日；Fortaleza 首次为考点（1,640 人报名）。✓
- **Unesp 2027**：65,706 名考生、5,850 个名额，医学 90→105（85 个经统考）；一阶段 11 月 22 日（90 题）；结果 12 月 7 日；二阶段 12 月 13–14 日，36 道论述 + 作文，35 个城市；最终结果 2027 年 1 月 27 日。✓
- **13 薪**：第二期提前至 12 月 18 日周五（法定截止 12 月 20 日为周日）；第一期 11 月 30 日周一前，半薪、无扣款；INSS 7.5–14% + IR 落在第二期；13 薪总额 ≤ R$ 5,000 免 IR（Lei 15.270/2025）。INSS 退休人员 13 薪 2026 年 4–6 月提前发放；5 月起开始领钱者随 11 月工资发放，11 月 24 日–12 月 7 日。✓
- **最低工资 2027**：PLOA 2027（PLN 24/2026）预计 R$ 1,741，2026 年 8 月 31 日送交；INPC 4.93%（截至 11 月 12 个月）+ 实际增长 2.3%（2025 年 GDP）；公式 R$ 1,621 × 1.0493 × 1.023 = R$ 1,740.04 → R$ 1,741；官方值 12 月由法令定。✓
- **Ibirapuera 圣诞树**：57 米，20 万+ LED，12 月 5 日周六 19h 点灯，9–10 号门之间，烟花，复仇者主题，内部参观 + 超级英雄空间，湖面灯光秀，Papai Noel，展期至 2027 年 1 月 3 日，圣保罗最高。Villa-Lobos 树 55 米。✓
- **Natal Iluminado**：11 月 27 日在 Praça da Sé 开幕，展期至 2027 年 1 月 6 日；23 米树在 Viaduto do Chá（市政府大楼前）；Praça do Patriarca 溜冰场；Viaduto Santa Ifigênia 灯光隧道。✓
- **Amadeo 电影**：《Amadeo e o Hipotético Mundo Novo》，巴西 2D 动画，无 AI，104 分钟，全国首映 12 月 3 日周四；世界首映 6 月第 28 届上海电影节；入选第 50 届圣保罗电影展；Amadeo 为年轻非洲人，在欧洲人之前发明相机，背景为 19 世纪奴隶制巴西。✓
- **CCXP26**：12 月 3–6 日，São Paulo Expo；指环王 25 周年「Fellowship Forever」专场 12 月 4 日周五；Elijah Wood、Christopher Lloyd；Stallone + Samuel L. Jackson 12 月 5 日周六（Paramount+）；Marta + Alice Carvalho 12 月 6 日周日（Marta 传记片专场）；周六票售罄。✓
- **Spotify Wrapped 2026**：截至 11 月 30 日官方未公布日期（Spotify X 预告「2026 Wrapped drops soon」）；媒体押注 12 月 2 日周三；2021 年以来总在周三，11 月 29 日–12 月 4 日之间（2025 年 12 月 3 日、2024 年 12 月 4 日、2023 年 11 月 29 日）；统计 1 月 1 日至 11 月中旬。✓
- **夏至**：12 月 21 日周一 17h50 Brasília（20h50 UTC），南半球最长白昼。✓
- **12 月 8 日 Nossa Senhora da Conceição**：13 个首府放假，与报纸所列逐项一致（Aracaju、Belém、Belo Horizonte、Boa Vista、Cuiabá、João Pessoa、Macapá、Maceió、Manaus、Recife、Salvador、São Luís、Teresina）；圣保罗首府 / Brasília / Campo Grande 不在放假名单内。✓
- **圣保罗州校历**：最后一天 12 月 18 日周五，假期 12 月 19–31 日，2027 年 2 月 11 日周四开学；市立网至 12 月 22 日。✓
- **Enem 重考**：12 月 15 日周二、16 日周三。✓
- **《沙丘：第三部》**：巴西 12 月 17 日上映，15–16 日提前场。✓
- **Réveillon 里约**：12 月 31 日周四 Copacabana，13 个舞台、70+ 演出（Riotur 11 月 19 日公布）；Palco Rio 18h 起（Djavan、Simone Mendes、Pedro Sampaio、Xande de Pilares + Revelação、Unidos do Viradouro、DJ JP）；12 月 26 日周六「Encontro de Natal」（Zeca Pagodinho、Alcione、Jorge Aragão）——核实 P7 下周预告「Sábado, 26: o Encontro de Natal no Rio」。✓
- **画作与文学**：Honthorst《Adoração do Menino》约 1619–1620，Uffizi 收藏 ✓；Ferrigno《Rua 25 de Março》1894，Pinacoteca 收藏 ✓；Camões《Os Lusíadas》首版 1572 年里斯本（António Gonçalves 印）✓。
- **未核实到独立来源**：Fuvest「Os enunciados saem às 18h de cada dia」——未找到独立来源确认，属常规做法表述，列为未核实，非问题；填数轮可再核。

---

## 已知裁决项（已核实到，填数轮统一处理，不计入问题）

- **R3-n1**：版内《复仇者：末日浩劫》（Avengers: Doomsday）巴西上映日写 17 日，正确为 **16 日**（Disney Brasil 11 月 23 日通告、Partiu Cinema 等多家来源确认；《沙丘：第三部》为 17 日，Omelete 一处把两者写成同日为该来源笔误）。填数轮统一改。
- **M9**：「另一模拟器」三组降级概率（Inter 90.5%、Botafogo 47.5%、Grêmio 45.3%）无具名来源。具名模型「O Valor Final」的 84.9/63.9/39.2/12.0 已与官网表格逐项核实一致。
- **core-pt `.text.md` 6 行错配**：core 层问题，非本版。

## TO-FILL A–G（待填，按设计，非缺陷）

- A：巴西杯决赛比分与进球者（12 月 6 日）。
- B：第 38 轮结果 + 最后两支降级队（12 月 2 日 21h30）。
- C：阿布扎比站冠军 + Bortoleto/Câmara 名次 + Haas × Audi 第 7 名（12 月 6 日 10h）。
- D：Fuvest 作文题（12 月 6 日 18h）。
- E：Unesp 一阶段结果 + 二阶段考点（12 月 7 日）。
- F：Spotify Wrapped 2026 日期，仅当 Spotify 官宣（媒体押注 12 月 2 日周三）。
- G：CCXP26 闭幕亮点（12 月 6 日）。

填数轮须重新跑 `run.py` + 全部门禁。

---

## 观察（非问题，记录在案）

1. **第 150 题范文词数**：KIT 与 P8 称 85 词；空白分词计数为 86（「×」与「—」均不计为 84；恰其一计为 85）。计数口径歧义；core 文本相同，属口径说明，非缺陷。
2. **P7 预告「Sábado, 26: o Encontro de Natal no Rio」**：为 VOL.8 前瞻预告，现已核实活动确实存在（Riotur 11 月 19 日公布，12 月 26 日周六）；VOL.8 生产须兑现/再核（SOP §10）。
3. **CCXP Marta 专场**：报纸称「o painel da Copa do Mundo Feminina」（12 月 6 日周日）；来源描述为 TV Globo 关于 Marta 传记片的专场（Marta + Alice Carvalho）。标签宽松，同一事件、同一天——仅观察。
4. **P4 降级框架**：报纸称两个开放 Z-4 名额在 Internacional、Grêmio、Botafogo、Mirassol 四队之间争夺；Corinthians 同为 44 分，但 UFMG 模型仅给其 0.028% 风险，故四队框架为合理编辑简化，且报纸明确标注数字为模型预测而非事实。
5. **来源笔误对照**：jpnewsmanaus 一处把 Mirassol 写成 45 分，与官方表（44 分）及多家来源不符——报纸的 44 分正确，该来源有误；Omelete 一处把《沙丘：第三部》与《复仇者：末日浩劫》写成同日（17 日），后者正确为 16 日——报纸的 R3-n1 已知问题与此一致。

---

## 事实核实来源

### 本轮搜索取得的完整 URL（原文照录）
- 12 月 8 日假期：https://noticio.com.br/noticia/813/feriado-dia-8-de-dezembro-veja-as-13-capitais-que-tem-folga-na-terca ；https://seucreditodigital.com.br/feriado-8-de-dezembro-cidades-com-folga/ ；https://concursosnobrasil.com/noticia/2026/11/27/parte-do-brasil-tera-feriado-no-dia-8-de-dezembro-veja-onde/
- Enem 重考 / Dune：https://revistadavila.com.br/enem-2026-resultado-de-pedidos-de-reaplicacao-ja-esta-disponivel/ ；https://recortelirico.com.br/2026/rafaalexander/duna-parte-tres-o-que-ver-antes-elenco-estreia-cinemas/ ；https://partiucinema.com.br/noticias/2026/estreias-dezembro-janeiro-cinemas-2026-2027 ；https://www.omelete.com.br/filmes/duna-parte-3-novo-teaser-dilema-paul-atreides
- 圣保罗校历：https://atendimento.educacao.sp.gov.br/knowledgebase/article/SED-08404/pt-br ；https://www.educacao.sp.gov.br/calendario-2026-educacao-sp-define-para-2-de-fevereiro-inicio-proximo-ano-letivo/ ；https://prefeitura.sp.gov.br/w/ano-letivo-na-rede-municipal-da-capital-come%C3%A7a-em-4-de-fevereiro-veja-o-calend%C3%A1rio-de-2026 ；https://ouviram.com.br/brasil/volta-as-aulas-2027-calendario-escolar-por-estado
- INSS 13 薪：https://www.santander.com.br/blog/educacao-financeira/calendario-decimo-terceiro-inss?ic=blog-decimo-terceiro-para-aposentados ；https://rankia.com.br/13-salario-inss-novembro-2026-quem-recebe-valor-datas/ ；https://www.rotajuridica.com.br/13o-do-inss-quais-aposentados-recebem-em-novembro-e-quem-so-recebe-em-dezembro/
- Natal Iluminado / 圣诞树：https://passeioskids.com/natal-iluminado-de-sao-paulo-passeios-kids/ ；https://casacor.com.br/en-US/noticias/cidades/5-passeios-para-apreciar-a-decoracao-de-natal-em-sao-paulo-em-2026 ；https://pt.wikipedia.org/wiki/Decora%C3%A7%C3%A3o_de_Natal_de_S%C3%A3o_Paulo_em_2026 ；https://osaopaulo.org.br/sao-paulo/sao-paulo-embarca-no-espirito-de-natal-com-um-espetaculo-de-luzes-e-atracoes-por-toda-a-cidade/
- Réveillon 里约：https://riowithlocals.com/copacabana-new-years-eve/ ；https://velabrasil.com/pt/reveillon-copacabana/ ；https://ouviram.com.br/agenda/reveillon-em-copacabana
- 画作 / 文学：https://art.wiki/it/artwork/adoration-of-the-child-gerard-van-honthorst ；https://portugaltravelguide.com/portuguese-literature/ ；https://bibliografia.bnportugal.gov.pt/bnp/bnp.exe/registo.iso2709?1936836&isis=y
- F1 阿布扎比 / 积分榜：https://motoreseacao.com/formula-1-2026-calendario-classificacao-horarios/ ；https://racermedia.com.br/proxima-corrida-da-f1-2026-veja-data-do-gp-de-abu-dhabi/ ；https://cassinoez.com/materias/classificacao-f1-2026/
- Ferrigno：https://pt.wikipedia.org/wiki/Lista_de_pinturas_de_Antonio_Ferrigno ；https://econtents.sbu.unicamp.br/eventos/index.php/eha/article/download/4675/4479
- 巴甲第 37/38 轮 / 积分榜：https://www.futebolrs.com.br/noticia/gremio-e-inter-encaram-a-ultima-rodada-do-brasileirao-com-a-tabela-na-cabeca-e-o-rebaixamento-na-porta ；https://www.brasileirao.com.br/corinthians-visita-rebaixado-e-gremio-encara-o-mirassol-na-rodada-final ；https://tv7.com.br/esportes/futebol/brasileirao/brasileirao-veja-os-resultados-da-37a-rodada-e-a-classificacao/ ；https://www.futebolstats.com.br/noticias-de-futebol/tabela-brasileirao-libertadores-rebaixamento-37-rodada-30-11-2026/ ；https://valorfinal.com.br/tabela-brasileirao-serie-a

### 2026-12-01 上午已核实批次（工作记录中的来源域名与文章，完整 URL 未留存原文照录，故只列域名/出处，不编造链接）
- 解放者杯决赛：https://pt.wikipedia.org/wiki/Final_da_Copa_Libertadores_da_América_de_2026 ；sportradar；AP（via lasemanadelsur）；the-race / devdiscourse。
- 巴西杯决赛：futebolrs.com.br（CBF 确认）；portaldopalestra.com.br。
- 巴甲第 38 轮：sportradar 积分榜；brasileirao.com.br；fiibrasil.com（UFMG 概率）。
- F1 卡塔尔站：f1i.com；the-race.com；flashscore.com.br；vavel.com。
- Fuvest：fuvest.br；agenciasp.sp.gov.br；estude.org；vestibulandoweb.com.br。
- Unesp：recifes.net（转 g1）；enem.com.br；encontrapiracicaba.com.br。
- 13 薪：ecarts.com.br；superfinancas.com.br；ags.cnt.br。
- 最低工资：gov.br（Ministério do Planejamento，PLOA 2027 说明）；congressonacional.leg.br（Informativo）；borainvestir.b3.com.br。
- Ibirapuera 树：osaopaulo.org.br / Prefeitura SP；passeioskids.com；marcaspelomundo.com.br；parquevillalobos.net。
- Amadeo：semanapop.com.br；telaviva.com.br；guairanews.com。
- CCXP26：nerdwho.com.br；blog.mobifacil.com.br；doisminutos.com；4gqtv.com。
- Spotify Wrapped：quenty.com.br；gadgets.beebom.com；antihype.com.br。
- 夏至：ocalendario.com.br；jornalbits.com.br；timeanddate（via timejones.com）。
- 复仇者上映日（R3-n1 佐证）：marcaspelomundo.com.br（16 日）。
