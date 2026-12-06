# 校对报告 — La Lucerna · VOL.7 · 西班牙语扩散版（W50，读者语：法语）· 第 1 轮独立复核（recheck）

- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7
- **校对对象**：`production/2026-w50/2026-w50-es-fr/` — sync-A C-1 同步成品，哈希已验与任务书一致：
  - print `La-Lucerna-VOL7-es-fr.pdf`：2,093,343 B，SHA-256 `d8b113ab304387e9200a985ef68aa025e815454c880525ab2eaeb09494be69c1`
  - web `La-Lucerna-VOL7-es-fr-web.pdf`：398,475 B，SHA-256 `c4afe0e18dd5499e4c7ac8937aa7755480e324295ec1db78f220829ec71fba25`
  - `2026-w50-es-fr.text.md`：47,802 B，SHA-256 `0e100194d85610d6e93663a8471a35ac432077025d8de8cafd1bde39605cd349`
- **校对员**：独立复核校对员（第 1 轮复核，与构建者、同步员、round1/round2 校对员无关；旧 round1/round2 结论未采信，全部从头重做）
- **校对日期**：2026-12-01（UTC；事实以 2026-12-01 公开来源新鲜核实）
- **依据**：SOP 全文（本地版 commit 1462daca；git fetch 隧道断，以本地版为准，尤其 §8 校对闭环、附则一几何审计、§1.1 视觉规范、§5 题量）
- **结论：未定稿。** 阻塞问题 3 项：已知 D3、已知 BREVES 溢出、**新增 D4（RAE 12-01 撤选，见下）**。其余全量核查零新增问题。

---

## 一、结论先写

**未定稿（3 项阻塞，均为核心级，填数轮修）：**

| # | 问题 | 位置 | 状态 |
|---|---|---|---|
| D3 | 《Trinidad》导演归属错（写 Paz Vega，实为 Laura Alvea 与 José F. Ortuño） | P3 正文 | 已知项，本轮重新核实存在 |
| BREVES | P1 BREVES 框末行超框底 +10.40px（spill_sweep 1 SPILL） | P1 右下 | 已知项，本轮重新核实存在 |
| **D4（新增）** | **RAE：Muñoz Machado 已于 2026-12-01 上午宣布不参选连任；P3「¿renueva？需三分之二票」整段与 Q41 答案键 C 均已失实** | P3 正文、P1 BREVES、Q41 | **本轮新发现** |

新增非阻塞观察：0 项。round1 观察 O1–O4 与 round2 观察 O5 均已复核存在，仍为非阻塞（见 §六）。

---

## 二、D4（新增阻塞，核心级）—— RAE 选举：Muñoz Machado 12-01 撤选

**事实（2026-12-01 新鲜核实，多源一致）：** Santiago Muñoz Machado 于 2026-12-01 上午公开宣布不参选连任（«No voy a presentarme a la reelección»），不再是候选人，不接受对其连任的投票；12-03 周四的投票改为在其他候选人之间选出继任者（首轮须绝对多数；无人达标则下周四 12-10 在得票前三者之间再投）。来源：El País（Jorge Morla，2026-12-01，via latinas.media）、EFE 通稿（via horapunta.com，2026-12-01 16:57Z）、enfoquedigital.cl、leer.digital（2026-12-01 16:15Z）。建版时（2026-11-30）该消息尚未发生，故旧结论无错；但本期刊期为 12-07–13，届时选举已有结果，纸面现状已失实。

**受影响处（3 处，均已在渲染成品上核实）：**

1. **P3 正文**（`content34.py` RAE 段；print 文本；P3 卡片目检可见）：«la Real Academia Española celebra el jueves 3 de diciembre una votación secreta para decidir si Santiago Muñoz Machado renueva como director por un tercer mandato. Necesita dos tercios de los votos; si no los logra, se abriría un nuevo proceso, previsiblemente el jueves 10.»——三点均已不成立：12-03 不再表决他是否连任；他不需要任何票数；12-10 的后续程序针对的是继任者选举（首轮绝对多数制），不是「他未达三分之二」的后续。
2. **P1 BREVES「LA RAE」**：«El jueves 3 vota a su director: ¿renueva Muñoz Machado? (Página 3)»——问题已有答案（不参选），以悬问形式印在 12-07 刊期的头版上已过时。
3. **Q41**（P3 练习，B1 选择题；登记表 key C；P8 印 `41. C — Le directeur a besoin des deux tiers des voix`）：题干 «Muñoz Machado necesita... A. la mitad · B. un tercio · C. dos tercios»——他已不是候选人，不需要任何票数；「三分之二」作为规则只适用于「谋求第三任期」的前提，前提已不存在，答案键 C 现为错误。

**不受影响：** Q31 «La RAE vota a su director el jueves 3»（key Verdadero）——12-03 确有一场选主任的投票，答案仍成立；Q45 组句 «la RAE / vota / a su director / el jueves 3»——仅为语法组句，句子本身仍为真；Q37 为词汇题（sillón），不受影响。Grijelmo 12-13 就座无误（elnuevodia.com 2026-11-28）。

**修法（核心级，填数轮在 core-es 修后同步重渲 11 个 es 版）：** 重写 P3 RAE 段与 P1 BREVES 行，改为继任者选举的正确表述（12-03 首轮、绝对多数、12-10 后续）；重出 Q41（改题干或换考点），答案键随之改。

---

## 三、已知项复核（只核实存在，不列为新发现）

| # | 核查 | 本轮验证 | 结论 |
|---|---|---|---|
| D3 | P3 «el wéstern “Trinidad”, de Paz Vega» | 多源新鲜核实：导演为 Laura Alvea 与 José F. Ortuño（cineconn.es `Dirección: Laura Alvea, José F. Ortuño`；lagranilusion.cinesrenoir.com；vanidad.es——Paz Vega 饰母亲 Claudia）；上映日 2026-12-04 周五无误；P3 卡片目检可见该句；Q42（只考上映日，key B）不受影响 | **存在，阻塞** |
| BREVES 溢出 | P1 BREVES 框末行 | `tools/spill_sweep.py` 独立重跑：**恰好 1 SPILL + 81 OBSERVE**——`P1 box=(1439.5,1874.0,422.5,416.0) bottom=2290.0 / BELOW +10.40px x=1461.5 y=2300.4 [SPILL] 'Muñoz Machado? (Página 3)'`；P1 卡片目检可见该行贴在框底边缘 | **存在，阻塞** |
| N1 | P2 框题拉丁部分超框右缘 | `tools/boxtitle_check.py` 独立重跑：31 标题 / 267 正文行，**0 DEFECT，1 OBSERVE**——`P2 [TITLE] observe over=+102.5px (right) core=102.5 | inherited from core | 'EL PUENTE, COMUNIDAD A COMUNIDAD'`；P2 卡片目检无重叠、无碍阅读 | **存在，非阻塞（OBSERVE，核心继承）** |
| C-1 | 「del 15 al 17」两处 | P4 连续 «Los dieciseisavos son del 15 al 17 de diciembre»；P1 断行 «del 15 al / 17»（print 文本行 210–211，SVG 与 print 文字层一致）；`el 16 y el 17` 在 SVG / `.text.md` / 双 PDF 文字层均为 0 命中；国王杯 32 强 12-15–17 已新鲜核实（RFEF/eurosport.es） | **已落地** |
| Q75 | jugar / jugando | P8 印 `75. jugar — dejar de + infinitivo`（print 文本行 2460、`.text.md` 行 1939、SVG、P8 卡片目检均在位）；`jugando` 在 SVG / `.text.md` / 双 PDF 文字层 / `content*.py` 均为 0 命中；P5 桥接句 «Attention : après dejar de, on emploie l'infinitif.» 卡片目检完整在位；登记表 Q75 `{key: jugar, note: dejar de + infinitivo}` | **已落地** |

---

## 四、机械门禁独立重跑（全部只读，日志在 scratch）

| 门禁 | 复跑结果 |
|---|---|
| `tools/freeze.py diff`（核心 SVG vs 本版 SVG） | rc=0；新增拉丁串 427 条（读者语讲解＋答案注释，预期内）；新增 CJK 8 个，全部为 U+3000 表格分隔符；西班牙语正文冻结 |
| `tools/p8.py extract --total 150` | **150/150**，编号 1–150 连续无缺重 |
| `tools/p8.py compare`（vs live 核心 P8 `core-es/svg/p8-ejercicios.svg`） | **CLEAN**：missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]（翻译题注释按读者语重定向，预期差异） |
| `tools/occlusion_audit.py svg/` | 自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** |
| `tools/boxtitle_check.py`（必跑） | rc=0；31 标题 / 267 正文行，**0 DEFECT，1 OBSERVE**（N1，见 §三） |
| `tools/spill_sweep.py`（必跑） | rc=1；29 boxes, 82 candidates, **1 SPILL, 81 OBSERVE**（即 BREVES 溢出，见 §三；其余 OBSERVE 均为框题/栏目标签类设计内偏移，卡片目检无一成真缺陷） |
| print/web PDF `pdftotext` | **逐字节一致**，各 48,827 字节；8 页，1462.5 × 2025 pt |
| `.text.md` vs print 文字层（词多重集比对） | 差异仅为导出件标记（`#`/`##`/页眉标题）与 PDF 每页重复刊头/页脚及断行切分（如 `enfrentar→` vs `enfrentar →`），**无内容词缺失或多余** |
| P8 答案最小字号（PyMuPDF） | **10.125 pt**（≥ SOP §1.1 下限 9.75 pt；低于 11.25 pt 目标，按 §1.1 步骤 4 放行并记录；与核心同值） |
| TO-FILL 残留 | **22 处**，SVG / `.text.md` / print / web 四处一致；分布 P1 7、P4 3、P6 12（`.text.md` grep -c 得 18 系行数，22 处分在 18 行） |
| 文件哈希 | print/web PDF、`.text.md` SHA-256 与任务书逐一一致（见页首） |

门禁日志存档：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-fr-round1-recheck/`（`freeze-diff.log`、`p8-extract.json`、`p8-compare.log`、`occlusion.json`、`occlusion.log`、`boxtitle.log`、`spill.log`、`spill-json/`、`print.txt`、`web.txt`、`reg-run.log`、`registry.json`、`dump_reg.py`、`regcopy/`）。

---

## 五、本轮全量校对覆盖与结果（SOP §8，从头全量）

### 5.1 全部 150 题逐题复核

- **方法**：scratch 副本重跑 `run.py` 复现登记表（不碰版文件）：TOTAL **150**；级别 A2 47 / B1 75 / B2 28；按版 P1 10、P2–P6 各 18、P7 12、P8 38；MODELO 99 词（手工逐词数过，99 词无误）。逐题对题面、原文、图表重推；P8 印刷答案与登记表逐项比对——**149 个答案键在 print 文字层与 `.text.md` 中以「N. key」形式全部逐字命中**（Q150 为写作题，key 为指向范文的指针，属预期模式）；注释除 Q63（`enfrentar → ha enfrentado` 在 P8 印为两行，内容一致）外全部逐字命中。配对题 Q25–28、Q52–55、Q141–144 字母-释义全部与选项定义一致。
- **逐题结论**：除 Q41（D4，见 §二）外，**其余 149 题答案全部正确**。抽查要点：现在完成时 Q16–20、Q60–64、Q101–103 变位全对；比较级 Q56 `más importante`、Q57 `muchísimos`、Q58 `peor`、Q59 `mejor` 全对；Q46 间接疑问句不用问号正确；Q75–78 动名词组（jugar / estudiando / cantando / viajando）对照成立；Q89/Q97 `escrutinio en las mesas` 与 Q86/Q139 `escrutinio general` 术语区分一致；阅读题 Q129–132 与 P8 短文一致（Lucía 周日上午在 Sevilla 投票、Diego 周一 7 日连休、最佳标题 B）；Q133–136 组句、Q137–140 翻译（双向）全部正确；Q145–149 市场对话全部正确；Q150 范文 99 词、内容与各版日期一致。
- **法语讲解层逐项对照正文**：P1–P7 全部注释词均真实出现在正文里；法语释义无错译（抽查：`trasladar` 挪假、`laborable` 工作日、`el décimo` 彩票、`la mayoría absoluta` 绝对多数、`el pleno` sans-faute）；全部法语桥接句、题型名、题干说明、答案简析通读无拼写/性数/变位错误。
- **P7 金句 8 句**逐字核对与 P1–P6 正文一致（每句正文 1 次＋P7 1 次），法语译文准确，页码标注正确；下期预告 VOL.8、读者园地示例信＋双语披露（承诺顺延 VOL.8）与 W49 承诺一致。

### 5.2 日期星期（`date -d`，Europe/Madrid，全部核实）

12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-16 周三、12-17 周四、12-22 周二、12-23 周三、11-19 周四、11-21 周六、11-26 周四、11-27 周五、11-29 周日、11-30 周一、10-25 周日、10-30 周五、11-03 周二、11-18 周三、12-01 周二、12-02 周三、11-14 周六、11-16 周一、2027-01-10 周日、2027-01-06 周三——**纸面全部日期与星期一致**。四天桥 12-05（周六）–12-08（周二）✓；11-29→12-23 共 24 天 ✓；将临期第三支蜡烛 12-13 周日 ✓（将临期主日 11-29、12-06、12-13、12-20）。

### 5.3 事实逐项外部核实（2026-12-01，browser.search 新鲜核实）

- **29-N 选举**：PP 胜选，Sánchez 致电 Feijóo 祝贺（多源：El Español/Infobae/Prensa Mercosur）；18:00 投票率 **68.15%**（纸面 68.2% 为四舍五入），较 2023 同点高约 15 点 ✓；临时席位数各源 132–134 不一——正是席位数留 TO-FILL 的原因；胜者一致性（PP/Feijóo，KIT §6）成立。
- **选举程序**：投票 9:00–20:00 半岛、加那利 19:00 关门；正式计票 12-04–07、 reclamaciones 12-04–08、proclamación 12-08–16、新议会 12-23 周三 10:00 成立（Real Decreto 806/2026，congreso.es 官方）✓；350 席、绝对多数 176 ✓；D'Hondt 按省分配、3% 门槛 ✓。
- **选民数**：纸面三数（38,728,356＝35,958,711＋2,769,645）逐字等于 INE 人口普查（2026-08-01 截止，2026-10-09 发布），算术自洽；Interior 选举日口径 38,616,949 并存（见 O5，非缺陷）。
- **桥假**：九个自治区＋Melilla 放假（Andalucía、Aragón、Asturias、Cantabria、Castilla y León、Extremadura、Madrid、Murcia、La Rioja＋Melilla），工作日清单（Cataluña、Galicia、País Vasco、C. Valenciana、Baleares、Canarias、Castilla-La Mancha、Navarra、Ceuta）与 BOE 日历逐字一致；Navarra 周四 3 日 San Francisco Javier ✓；12-08 Inmaculada 全国放假 ✓。
- **马德里灯饰**：2026-11-21（周六）点亮，1,400 万＋LED、250＋处、Sol 树 37 米、Cibeles 冷杉 22.2 米（diario.madrid.es 官方）✓；Plaza Mayor 市场 11-27–12-31、104 摊 ✓。
- **Belén**：Palacio Real 12-04–01-10；马德里自治区（Real Casa de Correos）11-26–01-06，500＋人物、128 m²（纸面「casi 130 m²」✓）；Cibeles 冰场 12-13–01-06（纸面「la pista abre el 13 de diciembre」✓，diario.madrid.es）。
- **El Gordo 2026**：周二 2026-12-22，Teatro Real 9:00，€2,870M（较 2025 +€98M），205 series，€20 décimo，头奖 €400,000，净得 €328,000（400,000－20%×360,000），100,000 号码，1,807 奖球，全部新球 ✓。
- **DLE 第 24 版**：2026-10-30 发布，99,990 条目、约 209,000 义项（rae.es 官方）；新词 turistificación、basuraleza、influencer ✓。
- **GTA VI**：2026-11-19（周四）发售，Vice City（Rockstar 官方口径）；#gta6 103.8M、#huelga 96.6M、#mercadona 85.3M（Ignix，2026-11-16 那周，逐字一致）；Cocoteo FM 主持 Bad Bunny＋RaiNao，Rosalía «Candy»、Judeline «Besito»、Bb trickz «Malvada」（lavozdelsur.es、elfolio.es 逐字核实）；«GTA 6 Car Wash» 模板 11-14 起（趋势池数据，公开来源无法独立复核，无矛盾发现，不计问题）。
- **年度词**：Cambridge `human` 2026-11-18；Collins `mogging` 2026-11-03；Dictionary.com `maxxing`（纸面 10-25；该站文章本身落款 10-25，部分聚合器记 10-26 为发稿日，纸面日期正确）；Oxford 候选 doomerism / microdrama / post-literate / slopaganda，2026-12-01 公布（纸面只写公布日，未写胜者，无误）；FundéuRAE 2025 年度词 `arancel` 2025-12-17 公布 ✓。
- **LaLiga J16**：10 场时间全对官方赛程（EFE/LALIGA）：周五 11 Elche–Sevilla 21:00；周六 12 Levante–Alavés 14:00、Villarreal–Rayo 16:15、Málaga–Barcelona 18:30、Betis–Racing 21:00；周日 13 Atlético–Valencia 14:00、Deportivo–Athletic 16:15、Real Sociedad–Getafe 18:30、Real Madrid–Osasuna 21:00；周一 14 Espanyol–Celta 21:00；球场名（La Cerámica、Villamarín、Riazor、Anoeta、Bernabéu、Camp Nou）全对。
- **欧冠 MD6**：周二 12-08 Villarreal–Sabah 18:45、Barcelona–Man City 21:00；周三 12-09 Betis–Como 18:45、Arsenal–Real Madrid 21:00、PSV–Atlético 21:00（UEFA 赛程：prodefy/tycsports/eurosport.es 三源一致）✓。**MD5 积分榜**：皇马 15 分唯一全胜第一、巴萨第四 12 分（onefootball/clarosports/365scores 三源一致）✓。
- **国王杯**：第二轮 12-01–03，28 场单场淘汰；Sestao–Villarreal 周三 12-02 21:00（RFEF 官方）；32 强 12-15–17；4 支超级杯队（Real Madrid、Barça、Atlético、Real Sociedad）32 强首秀 ✓。
- **电影**：周五 12-04 Dune＋Dune: Parte Dos 重映、Ray Gunn、Noche de paz 2、Trinidad；周五 12-11 En nombre de otro（Oriol Paulo）、Jasmine & Jambo（abandomoviez/criticasfrikis/vanidad.es）✓。
- **购物数据**：482,90 € / 31% 用 IA 工具（Sensormatic《Navidad 2026》，marketingnews.es 2026-10-26，逐字一致）✓。
- **算术**：176＋174＝350 ✓；35,958,711＋2,769,645＝38,728,356 ✓；400,000－20%×(400,000－40,000)＝328,000 ✓；68.2% 与「约 15 点」一致 ✓。

### 5.4 8 版逐版看图（cards/，1950×2700，8/8）

| 卡 | 结果 |
|---|---|
| P1 portada | 干净；仅 BREVES 末行贴框底（已知 SPILL，目检确认）；C-1「del 15 al 17」可见；插画、五要点、结果框、QUIZ 均正常 |
| P2 vida | 干净；P2 标题右缘出奶油框为核心继承 OBSERVE（N1），无重叠、无碍阅读 |
| P3 cultura | 干净；D3 句「de Paz Vega」与 D4 RAE 段渲染可见；Teatro Real 1853 照片＋PD 署名正常；练习 29–46 齐全 |
| P4 deporte | 干净；10 场赛程表完整；「del 15 al 17」可见；练习 47–64 齐全 |
| P5 juventud | 干净；Q75 桥接句「après dejar de, on emploie l'infinitif」可见；练习 65–82 齐全 |
| P6 afondo | 干净；350 席图（176/174）、1/4/24 天日历图、时间线、结果 TO-FILL 框均正常；练习 83–100 齐全 |
| P7 lengua | 干净；O1 全角括号目检可见；8 金句＋下期预告正常；练习 101–112 齐全 |
| P8 ejercicios | 干净；A–H 各节＋150 条答案全在页内，无压页脚；范文 99 词＋天鹅钢笔图正常；Q75 `jugar` 在位 |

**目检结论**：除已知 BREVES 溢出外，无溢出、无重叠、无压页脚、无错图。

### 5.5 其他核实

- **摘要**：`ABSTRACT.txt` 一行、法语读者版、无 ASCII 双引号，含刊名、目标语名、真实主题（29-N 结果、十二月桥假、El Gordo、欧冠、GTA VI）、A2–B2 分级与 150 题；事实只取本期内容。
- **图片授权**：P3 Teatro Real 1853（Charles Clifford，PD，Commons API 已核）；P7 祈祷书、P8 天鹅钢笔均为复用 PD 图，署名在位；P1 投票箱为编辑部线描，已标注非照片。
- **TO-FILL**：22 处原样保留（P1 7、P4 3、P6 12），正文无任何席位/得票数字；P6 正文胜者表述（Sánchez 致电 Feijóo 祝贺）与 KIT §6 填数一致性要求一致，填数时胜者须为 PP/Feijóo。
- **级别徽章与目录**：P1 目录页码与级别（P2 A2、P3 A2→B1、P4 B1、P5 B1、P6 B2、P7 A2→B2、P8 todos）与各版刊头一致；150 题级别分布 A2 47 / B1 75 / B2 28 与 KIT 一致。

---

## 六、问题清单

### 阻塞问题（3 项，均为核心级，填数轮修）

1. **D3**（已知）：P3 «Trinidad, de Paz Vega»——正确导演为 Laura Alvea 与 José F. Ortuño。修法：将该句改为 `el wéstern «Trinidad», de Laura Alvea y José F. Ortuño`（核心级，填数轮在 core-es 修后同步重渲）。
2. **BREVES 溢出**（已知）：P1 BREVES 框末行 «Muñoz Machado? (Página 3)» 超框底 +10.40px。修法：核心级——缩短信文（或放大 BREVES 框），填数轮在 core-es 修后同步重渲。
3. **D4（新增）**：RAE 选举失实（见 §二）：P3 RAE 段＋P1 BREVES「LA RAE」行＋Q41 答案键 C。修法：核心级——重写 RAE 段与 BREVES 行为继任者选举的正确表述，重出 Q41，填数轮在 core-es 修后同步重渲。

### 非阻塞观察（不构成问题，不改版，留协调员酌定）

- **O1**：P7 读者园地 Marta 段用全角括号 `（ejemplo, escrito por la redacción）`（核心共享模板产物，渲染清晰可读）。
- **O2**：Q69 与 Q81 考同一事实（12 月为考试季），题型不同、答案均无歧义。
- **O3**：P6 D 节桥接句未写 «conjugue si nécessaire»（Q98 需复数 `escaños`），但题干 `sus ___` 已明示复数。
- **O4**：Q11 的 P8 答案注释措辞略松（"Le jour de la Constitution déplacé au lundi 7"），答案数字 7 正确。
- **O5**：选民普查数两官方口径并存（纸面 38,728,356＝INE 人口普查；Interior 选举日 dossier 称 38,616,949），定义与时点不同，纸面数字有 INE 官方来源且非编造，不计为缺陷；建议填数轮以 JEC / Interior 官方结果发布为准复核一次。

---

## 七、结论

**未定稿。** 本轮完整全量校对（150 题逐题重推、法语讲解层逐项对照、8 版逐版看图、全部日期 `date -d` 核实、事实逐项 2026-12-01 新鲜核实、机械门禁独立复跑）发现 **3 项阻塞问题**（D3、BREVES 溢出已知；**D4 新增**），其余零新增问题。C-1 两处「del 15 al 17」与 Q75（jugar，jugando 0 命中）均已落地。D3、BREVES、D4 修完并重渲染后，须再做完整一轮全量校对，一整轮零问题方可定稿；22 处 TO-FILL 仍按 KIT §6 流程待填数后重渲染并再校。

未做：未改任何版文件、未跑 insert.py、未 commit、未 push、未发 Discord、未跑 lint --write、未取渲染锁、未 import 任何 content*.py（登记表复现在 scratch 副本中重跑 `run.py` 完成）。
