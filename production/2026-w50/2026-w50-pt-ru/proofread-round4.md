# 校对第 4 轮报告 — 2026-w50-pt-ru（葡萄牙语目标 · 俄语读者）

**結論：未定稿 (NOT FINAL)**

- 本轮**新发现 1 项内容缺陷 R4-1**（fix2 填 B/M9 后新产生的时效问题，fix2 已明确留待本轮裁定）：P4 “E VOCÊ?” 栏仍在请读者预测降级队，而同页正文已写明降级结果。
- 其余全部通过：150 题逐题重推全过；R3-n1、B、F、M9 四项 fix2 改动逐项新鲜核实无误；全部事实重新核对无误；机械门禁全绿；8 版逐版看图干净；P8 答案注（含 ex. 50 的 25 分）核实无误。
- 仍不能定稿的另一原因（已知、非新）：**TO-FILL A/C/D/E/G 共 7 处占位**，事件在 2026-12-06/07，截至本轮（12-06 08:09 UTC）仍未发生，正确地留待填数轮（round5 再校）。
- **core-pt 未填数不是本版缺陷**：freeze diff 与 p8 keydiff 的葡语差异全部来自 core-pt 仍含旧文（12 处 TO-FILL + 17 日 + 81 分），见 §七裁定。

校对员：第 4 轮独立校对，2026-12-06（03:04–08:10 EST）。校对对象：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-pt-ru/`，fix2 第二次渲染产物。未改任何版文件，未跑 lint/insert，未取渲染锁，未 import 任何 `content*.py`。日志目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-ru-round4/`。Python：一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`。

---

## 一、三产物 SHA 核实（与任务书逐项一致）

| 产物 | 大小 | sha256 |
|---|---|---|
| print `A-Lucerna-VOL7.pdf` | 13,822,845 B · 8 页 · 1462.5×2025 pt | `c172eb69fcb946ba38cd3ee8fb6c82443a4ce952e090dc5ec8e5d2f09acd8a60` |
| web `2026-w50-pt-ru.web.pdf` | 1,315,085 B · 8 页 · 1462.5×2025 pt | `98542a54fcf1ba0b486c182e2c5059de16ce518faadfef7949e59e670db18158` |
| `.text.md` | 43,298 B · 797 行 · 150 题 | `7757f61f48f359abe7b42917b0673a8acb4470009093d8df604d207480e0fc6e` |

三项 SHA 与任务书完全一致，大小与 KIT §3 一致。`ABSTRACT.txt`（俄语单行 712 字节、无 ASCII 双引号，含刊名、150 题、A2–B2）存在。

---

## 二、机械门禁（独立重跑，日志见 scratch）

| 门禁 | 结果 |
|---|---|
| `tools/freeze.py baseline`（core-pt） | **8/8 OK**，core SVG 完整性复核通过（core 未变） |
| `tools/freeze.py diff`（core vs 本版） | rc=0；p1 +91/−30、p2 +51/−31、p3 +81/−34、p4 +66/−61、p5 +73/−43、p6 +33/−23、p7 +110/−46、p8 +1727/−187；新增 CJK 42 个（全为 U+3000）；新增拉丁字符串 336；与 fix2 数值逐项一致（见 §七裁定） |
| `tools/p8.py extract --total 150` | **150/150** noted |
| `tools/p8.py compare`（core vs 本版） | **CLEAN**：core 150、本版 150，missing=[]、extra_count=0、**keydiff=[5, 69, 81, 125]**——恰为本轮有意的 4 处键改（见 §三）；ex. 115 键 B 未变（只改选项 74/81→75/82），故不在 keydiff |
| `tools/occlusion_audit.py`（--core） | 自检通过；**0 flags**；core 0；NEW vs core: 0 |
| `tools/boxtitle_check.py` | rc=0：24 标题、247 行正文，**0 DEFECT、0 OBSERVE、0 边缘** |
| `tools/spill_sweep.py` | rc=0：31 框、79 候选，**0 SPILL、79 OBSERVE** |
| `gates_core.py`（17 检查） | **PASS 17/17**，FAILURES: none |
| print vs web 文字层 | `pdftotext -raw` **0 行差异**，各 56,087 字节 |
| P8 最小字号（PyMuPDF，web PDF） | p1 11.625、p2 12.750、p3 11.625、p4 12.750、p5 11.625、p6 12.750、p7 11.625、**p8 9.750 pt**（≥9.75 下限，通过） |
| 题号连续性（脚本） | 题干 1–150 连续无缺；范文 85 词（86 token 含独立破折号 1 个，去破折号后 85 词，与 KIT 宣称一致） |

---

## 三、全文精读（`.text.md` 797 行通读 + print PDF 文字层对照）

- **150 题逐题重推，全过。** 重点复核的 fix2 改动：
  - ex. 5：键 82 ✓（Flamengo 82 分，第 10 冠；P8 答案注 «у него 82 очка» ✓；P1 数字框 «82» ✓）。
  - ex. 69：键 A ✓（«já tem data oficial: 2 de dezembro»；P8 注 «У Wrapped 2026 есть официальная дата: 2 декабря» ✓）。
  - ex. 81：键 Verdadeiro ✓（P8 注 «Верно: Wrapped 2026 вышел 2 декабря» ✓）。
  - ex. 125：键 A ✓（P8 注同 ex. 69 ✓）。
  - ex. 115：选项 (A. 75 · B. 82)，键 B ✓；P8 注 «у него 82 очка» ✓。
  - ex. 56/57 比较：82 mais 75、25 menos 41 ✓；ex. 58/59（57 mais 55、15 menos 31）✓。
  - ex. 50：键 A ✓——赛后四队全降级，但 B 项含未降级的 Grêmio、C 项含未降级的 Mirassol，A 仍唯一正确；P8 答案注 ««Шапекоэнсе» с 25 очками» ✓（print 文字层 «с 25 очками» ×1、«с 24 очками» ×0）。
  - 其余抽样要点：ex. 1–10、14（«Nas capitais» 收紧题干后键 B 严格为真）、64（«terminou em 10º no Catar»，见 §五）、76（«começará às 13h»，Fuvest 13h 开考）、92（«sexta, 18»，见 round3 核实）、120（键 B，6 日）、129–132（Beatriz 读解，Belo Horizonte 12 月 8 日在 13 首府之列 ✓）、137–140（改写）、146–149（票价 R$ 189–798 ✓）均与 round3 结论一致，无新出入。
- R3-n1：print 文字层 «O filme estreia em 16 de dezembro» ×1（P3）、«17 de dezembro» ×0；P7 预告 «Quarta, 16: estreia “Vingadores: Doutor Destino”. Quinta, 17: estreia “Duna: Parte Três”.» ✓。
- «Пояснение» ×5（P2–P6），每条注释的词均真实出现在当页葡语正文；葡语说明残留 grep（«As respostas estão na página 8»/«Complete com o verbo»/«Leia o texto»/«Escolha a resposta»/«Ligue a palavra»）= 0；«ты» 称谓一致。
- P7 “FRASES DA SEMANA” 8 条引文与正文原文及页码归属逐条一致；P7 三级语言点（A2 «em» + 日期、B1 pretérito perfeito、B2 futuro do subjuntivo + crase）正确；«ERROS COMUNS» 4 条纠正均与正文一致。
- `.text.md` 中 5 行 «O PLANO DA FUVEST» 清单项前的 «- » 前缀：渲染页显示为普通编号清单（无残留符号），属 FIX2-LOG 所述的 2026-12-01 生成器既定改动，非 cfg 错误 ✓。
- TO-FILL 标记：`.text.md` 与 print PDF 文字层均为 **7 处**，位置与 FIX2-LOG §四一致（A ×1、C ×2、D ×1、E ×1、G ×1），见 §八。

## 四、日期/星期（`date -d`，America/Sao_Paulo，独立重验）

2026-12-02 周三、12-06 周日、12-07 周一、12-08 周二、12-13 周日、12-15 周二、12-16 周三、12-17 周四、12-20 周日、12-21 周一、12-25 周五、12-26 周六、12-27 周日、12-30 周三。**全部与版面日-星期配对一致**，含干扰项（ex. 9/30/33/47 的 «domingo, 27»、«quarta, 30» 等）与 P7 预告（12-15 周二、12-16 周三、12-17 周四、12-20 周日、12-21 周一、12-25 周五、12-26 周六）。

## 五、事实：逐项新鲜核实（2026-12-06）

### 5.1 fix2 填入内容（本轮独立重验，非照抄 FIX2-LOG）

- **38 轮全部 10 场比分**：四家来源交叉一致（gologlobal、onthenet、meutimao、bolavip/rederonaldo）：Flamengo 0×0 Chapecoense、Palmeiras 1×1 Coritiba、Cruzeiro 3×2 Internacional、RB Bragantino 2×1 Fluminense、Bahia 2×1 Atlético-MG、Athletico-PR 1×1 São Paulo、Santos 4×0 Botafogo、Vasco 3×0 Vitória、Grêmio 1×0 Mirassol、Remo 0×3 Corinthians。版面所列 4 场（P1 §4、P4 正文、P4 表）与之一致 ✓
- **最终积分榜**：Flamengo 82（24 胜 10 平 4 负，第 10 冠）、Palmeiras 75、Cruzeiro 72；Botafogo 43（17º）、Internacional 41（18º）、Remo 32、Chapecoense 25；Grêmio 与 Mirassol 同积 44 分（Grêmio 16º、Mirassol 15º；胜场 11、净胜 −8、进球 42 全部相同）双双保级 ✓。细节：Gustavo Martins 制胜球、Cebolinha 26 分钟内帽子戏法 + Rollheiser、Alerrandro 23' 首开纪录、Santos 第 7（56 分）进解放者杯资格赛——均与来源一致 ✓。附注：个别媒体曾写 Internacional 42 分，CBF 官方表为 41 分，版面用 41 分正确 ✓
- **M9 段落**：预测数字整段删除、改为实际赛果（Grêmio 1×0 保级 44 分；Mirassol 同 44 分保级；Internacional 2×3 负 Cruzeiro 降级 41 分；Botafogo 0×4 负 Santos 降级 43 分；四支降级队 Chapecoense、Remo、Botafogo、Internacional）——与最终积分榜逐项一致 ✓
- **Spotify Wrapped 2026**：12 月 2 日（周三）上线 ✓；全球第一艺人 Bad Bunny（第五次，19.5B 次播放）✓；全球第一单曲 Djo «End of Beginning» ✓；巴西第一艺人 MC Ryan SP（此前两届 Henrique & Juliano）✓；计数窗口 1 月 1 日–11 月 15 日 ✓。版面 P5 段落四项事实全部一致 ✓
- **Avengers / Dune**：巴西上映 Avengers **周三 2026-12-16**（Disney Brasil 11 月 23 日官方通告；多家一致；此前官方材料曾写 17 日、16 日为预映，现以 16 日为准）、Dune: Parte Três **周四 12-17**（提前场 15/16 日）✓。版面 P3 与 P7 两处均正确 ✓
- **“Nubank Parque”**：本轮初查时曾疑为笔误，核实为正确——Allianz 于 2026 年 5 月 4 日结束冠名，Nubank 经球迷投票（Nubank Parque 47.5%）接手，球场自 2026 年 5 月 4 日起正式改名（palmeiras.com.br、pt.wikipedia 均一致）✓。P4 «No Nubank Parque, Palmeiras 1 × 1 Coritiba» 无误

### 5.2 其余事实复核（与 round3 一致，无变化）

- **Libertadores**：Palmeiras 1×0 Estudiantes，Sosa 52'，周六 2026-11-28，Centenário；第 4 冠（1999/2020/2021/2026）✓
- **Copa 决赛**：Grêmio × Palmeiras，周日 2026-12-06 16h，Mané Garrincha；首个单场决赛；门票 R$ 189–R$ 798 ✓
- **F1**：Antonelli 总冠军（墨西哥锁定，卡塔尔站周日 2026-11-29 夺冠）；Bortoleto 卡塔尔第 10 名（本轮重验：grandepremio、vavel、crash.net 均列第 10，15 分；Audi 29 × Haas 31）✓；阿布扎比 GP 周日 2026-12-06 10h（巴西利亚时间）✓；排位赛周六 12-05 11h（巴西利亚时间）与正赛 10h 自洽 ✓
- **Fuvest**：一阶段 2026-11-01（周日），80 道选择题（本轮重验：fuvestibular、aprovatotal、estrategia 均一致）；二阶段周日 2026-12-06 + 周一 12-07；首日 10 道葡语论述 + 作文（100 分），次日 12 道专业题（100 分）；入场 12h–13h，时长 4h；约 31,7 千人；Fortaleza 首次设考点；专项技能考试 2026-12-08–11；首批录取 2027-01-26 ✓
- **Unesp**：65,706 考生、5,850 名额；医学 90→105；一阶段 2026-11-22；结果 + 二阶段考点 2026-12-07；二阶段 2026-12-13–14；最终结果 2027-01-27 ✓
- **CCXP26**：2026-12-03–06，São Paulo Expo；《指环王》25 周年专场周五 12-04；Stallone + Samuel L. Jackson 周六 12-05；周六票售罄；Marta 专场周日 12-06 ✓
- **2027 最低工资**：PLOA 2027 拟 R$ 1.741（1621 × 1.0493 × 1.023 = 1740.04 → 向上取整）；+R$ 120 = +7.4%；正式值须总统令确定 ✓
- **13 薪**：第二期周五 2026-12-18 到账（法定截止 12-20 为周日）；第一期周一 2026-11-30；第二期扣 INSS 7.5–14%；13 薪 IR 免税至 R$ 5,000；INSS 退休人员预付 2026-04–06 月 ✓
- **圣诞树/将临期/Enem 补考/夏至等**：57 米、20 万+ LED，点灯周六 2026-12-05 19h，展期至 2027-01-03；Villa-Lobos 55 米；Natal Iluminado 2026-11-27 开幕至 2027-01-06；将临期主日 11-29/12-06/12-13/12-20；Enem 补考 12-15/16；夏至周一 2026-12-21 17:50 ✓；Réveillon 里约 13  palco、70+ 演出 ✓
- **Amadeo**：周四 2026-12-03，2D，无 AI，104 分钟，第 50 届圣保罗影展，世界首映 2026 年 6 月上海 ✓
- **12 月 8 日**：13 个首府名单完整；仅 Amazonas 与 Maranhão 两州为州假日（round3 已州法核实：Piauí、Sergipe 的 12 月 8 日均为市假日）✓
- **P7 下期预告**：Encontro de Natal（里约 Copacabana，Palco Rio，Zeca Pagodinho / Alcione / Jorge Aragão）周六 2026-12-26 ✓（本轮重验：prefeitura.rio、orlario、planrio 均一致）

## 六、目检：8 页逐版看图（print PDF 导出，100 dpi，`pg-1.png`–`pg-8.png`，本轮自验 SHA 的 PDF 重新导出）

P1–P8 逐版目检，无溢出/重叠/压页脚/裁切问题：P1 刊头、头条、Mané Garrincha 图及图注、数字框 «82»、TO-FILL 标记均正常；P2 13 首府名单完整、分栏正常；P3 Honthorst 图裁切正常，«O filme estreia em 16 de dezembro.» 清晰；P4 两段正文 + 表两行 + «OS NÚMEROS» 框（82/75）+ 比较练习 56/57 全部正常，F1 段与 Dom 06.12 表行 TO-FILL 清晰可见；P5 Spotify 段落完整（Bad Bunny、MC Ryan SP、15 de novembro），D/E/G TO-FILL 均在；P6 柱状图比例正确（2027 柱略长于 2026）；P7 分隔线干净（«Domínio público / Wikimedia Commons» 行完整，其下留白），预告行两行收进深色框内（«Quarta, 16: estreia “Vingadores…” Quinta, 17: estreia “Duna…”»）；P8 答案区 150 条、范文、Ferrigno 图及图注正常，目视核实 5. 82、56. mais、57. menos、69. A、81. Verdadeiro、115. (A. 75 · B. 82)、125. A。P7 “CARTAS DOS LEITORES”栏明示为编辑部示例（非真实来信），属透明标注，非缺陷。

## 七、freeze diff 裁定：与未填数 core-pt 的差异（核心侧依赖，非本版缺陷）

- core-pt 现状（本轮 grep 核实）：仍含 **12 处 TO-FILL**（content12.py 2 处、content34.py 6 处、content56.py 4 处）、P3 «17 de dezembro» 旧文、81 分旧文。core-pt 尚未填数。
- freeze diff 的葡语新增内容经逐页核对，**全部属于两类预期内容**：(a) 俄语讲解层（P8 答案注等）；(b) fix2 填入的葡语正文——P1 的 38 轮结果段（82 分、Inter/Botafogo 降级）、P3 的 «16 de dezembro»、P4 的 B 段落 + M9 替换段 + 表行 + 82/75/25 比较练习、P5 的 Wrapped 段落、P7 的下期预告（Avengers 16 日 / Duna 17 日）。P2 的新增拉丁串为 fix1 的 F1 两州句（core 亦未同步 fix1，属同一核心侧滞后），P6 新增拉丁串为 0（未改动页）。数值与 fix2 逐项一致，无新增漂移。
- p8 keydiff=[5, 69, 81, 125] 即 §三核实的四处有意键改；ex. 115 不在 keydiff（只改选项，键 B 未变）✓。
- **结论**：freeze diff 与 p8 keydiff 均已裁定——待 core-pt 由核心侧按 FIX2-LOG §七逐字同步填入后，diff 恢复为仅讲解层。**不列为本版问题。**

## 八、问题清单（未定稿的全部原因）

### R4-1（新发现）：P4 “E VOCÊ?” 栏提问已过时（fix2 填 B/M9 后产生，fix2 已明确留待本轮裁定）

- 位置：P4 右栏 “E VOCÊ?”（`content34.py:142`）。
- 现状：«E você? Quem cai para a Série B — Internacional, Grêmio, Botafogo ou Mirassol? Escreva duas frases em português e mande para a redação.»
- 问题：该提问请读者**预测**谁降级，但同页正文第二段已写明结果（«Os quatro rebaixados de 2026: Chapecoense, Remo, Botafogo e Internacional»），且刊期（12 月 7–13 日）在 38 轮（12 月 2 日）之后。读者按提问作答只有两种可能：复述纸上已有的答案（Internacional、Botafogo），或写出错误答案（Grêmio、Mirassol 均已保级）。round3 时该提问尚属开放预测（未列为问题）；fix2 填入 B/M9 后它才变成时效错误。
- 修法（供填数轮）：改写为对已定结果的反应，例如 «O que você achou da queda do Internacional e do Botafogo?» 或 «Quem você achava que cairia — e o que achou do resultado?»（或等效重写）。ex. 50 不受影响（见 §三，键 A 仍唯一正确），无需动。

### 待填 TO-FILL A/C/D/E/G：7 处占位（round1 已列，fix2 未动；正确地留待填数轮）

| 项 | 位置 | 内容 | 事件日 | 本轮状态 |
|---|---|---|---|---|
| A | P1 §2、P4 表 | Copa 决赛结果（比分 + 进球者） | 周日 12-06 16h | 仍未发生（本轮 08:09 UTC 时） |
| C | P4 正文、P4 表 | 阿布扎比 GP 结果 | 周日 12-06 10h | 仍未发生 |
| D | P5 正文 | Fuvest 二阶段作文题 | 周日 12-06 18h | 仍未发生 |
| E | P5 正文 | Unesp 一阶段结果 + 二阶段考点 | 周一 12-07 | 仍未发生 |
| G | P5 正文 | CCXP26 闭幕亮点 | 周日 12-06 | 仍未发生 |

填 A 时须同步核对 P1 §2、P4 表、ex. 8/120/146（键不受影响）；填 C 时核对 P4 正文、P4 表、ex. 51/64 相关表述；填 D/E/G 时核对 P5 正文与 ex. 65–82（键不受影响，D 项作文题本身不进练习）。

## 九、观察（不构成缺陷，不影响结论）

- **P5 “E VOCÊ?” 栏时态**：«Vai fazer a Fuvest no domingo — ou vai à CCXP?» 用将来时问 12 月 6 日的事；刊期自 12 月 7 日起，读者读到时两件事均已发生。属读者互动栏的轻微时态滞后（非事实陈述），round1–3 均未列为问题；填数轮如顺手改写 R4-1，可一并改为过去时（«Você fez a Fuvest no domingo — ou foi à CCXP?»），不改亦可接受。
- **Fuvest 二阶段考点公布日**：版面写 «Os locais saíram em 20 de novembro»；次级来源有分歧——fuvestibular 日历表（自述按 5/12 官方通告核对）写 20/11，aprovatotal 日历写 23/11。round3 已按 11-20 核实，本轮不推翻；填数轮如需可再以 Fuvest 官网为准复核一次。
- **FIX1-LOG 与实物不符**（round3 已记，本轮复核仍在）：FIX1-LOG §一称 fix1 把 P2 州句改成了 4 州，但 shipped 产物（`.text.md`、SVG、两份 PDF 文字层）均为 2 州句，且本轮州法核查证实 2 州正确。日志描述的是中间渲染态、未随终版更新——内容无错，但日志会误导后人，填数轮/协调员注意以实物为准。
- P1 “Nesta edição”栏写 «Pág. 7 Frases da semana (A2→B2)»，而 P7 版头为 «LÍNGUA»（«Frases da semana» 只是 P7 的一个栏目）。属核心冻结文本的简称写法，可理解，不列为问题。

## 十、修版轮待办（供编排）

1. **R4-1**：改写 P4 “E VOCÊ?” 栏（见 §八），随 round5 重渲染一并改。
2. **填数轮**：TO-FILL A/C/D/E/G（A/C/D/G 在 12-06、E 在 12-07）；填后须同步核对 §八所列关联练习与表行。
3. **core-pt 同步**：核心侧按 FIX2-LOG §七逐字填入 R3-n1、B、F、M9（含 ex. 5/69/81/125 键与 82/75/25 数字连锁）；同步后 freeze diff 应恢复为仅讲解层、p8 keydiff 应归零。
4. 修后须再跑一轮全量校对（round5：R4-1 修复 + 填数内容均须复核），本轮结论不变：**未定稿**。
