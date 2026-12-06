# 校对报告 Round 3 — 2026-w50-es-zh-cn（西班牙语 × 简体中文）

- 刊期：2026-12-07–2026-12-13；VOL.7
- 校对日期：2026-12-01
- 校对员：round3 独立全量校对（只读；未改任何版文件）
- 依据：SOP 全文（本地 commit 1462daca；git fetch 已失败，以本地为准）；对照核心 core-es（round2 零问题定稿）

## 校对对象（哈希已核验，与任务所述一致）

| 文件 | 大小 | SHA-256 |
|---|---|---|
| print `La-Lucerna-VOL7-es-zh-cn.pdf` | 3,880,104 B | `9c0ccddda7b27154f8b2ada7abd424d94d30cf3e6b3534ef6c8f7aec2c3cbaf5` |
| web `La-Lucerna-VOL7-es-zh-cn-web.pdf` | 755,813 B | `babd4624c29f9f231b129a6e0d49d3cc3b4192334ad330e0cec380ae22d1dc9c` |
| `2026-w50-es-zh-cn.text.md` | 45,635 B，1,891 行 | `e643b323bb1a23c5cd36591e5338d7c0dc9af4343d21786eb62923f0ddfbd752` |

`.text.md` 首行 `# 2026-w50-es-zh-cn` ✓（本版 slug）。

## 结论：未定稿

**问题 3 项，全部为核心级（core-es 同源），填数轮修：D3、BREVES 溢出（已知 2 项）+ 新增 N1（P2 框标题出框）。**

除此 3 项外零新增问题：150 题逐题重推 150/150 全对；8 页逐页精读 + 逐卡目检；全部日期星期 `date -d` 核实无误；事实逐项外部核实；简体中文讲解层逐项核查通过；全部机械门禁只读重跑通过（见下表）。

**round2 的「0 问题定稿（填数前）」结论已被本轮推翻**——N1 在核心 round2 中从未被查过（核心 proofread-round2.md 未跑 `boxtitle_check.py`，全文无该工具记录）。填数轮修完 D3 + BREVES 溢出 + N1 后，须重渲染并再做完整一轮全量校对（round4），方可定稿。

## 机械门禁（只读重跑，2026-12-01 本轮实测）

| 门禁 | 结果 |
|---|---|
| `freeze.py diff`（核心已发 SVG vs 本版） | rc=0；P1–P7 **0 差异**；P8 +2/−1 串，唯一差异即 Q75 注释语言（新增 CJK 仅「不定式」3 字，新增拉丁串 1 条） |
| `freeze.py baseline`（核心代码重跑） | **8/8 SVGs byte-identical**，核心 8 文件重哈希确认未被改动 |
| `p8.py extract --total 150` | **150/150**，编号 1–150 连续无缺重 |
| `p8.py compare`（vs 核心 P8） | **CLEAN**（missing=[]、extra_count=0、uncertain=[]、keydiff=[]） |
| `occlusion_audit.py` | 自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** |
| `boxtitle_check.py` | 0 DEFECT；1 OBSERVE：P2 标题 `EL PUENTE, COMUNIDAD A COMUNIDAD` over +102.5px——**本轮目检确认属实，升级为新增问题 N1**（见下） |
| `spill_sweep.py` | **1 SPILL**（= 已知 BREVES 溢出），111 OBSERVE；以其 SPILL 计数为准 |
| print/web PDF 文字层 | `pdftotext` 各 **46,497 字节，逐字节一致**，各 8 页 |
| P8 答案最小字号 | PyMuPDF 实测 **10.125 pt**（≥ SOP §1.1 下限 9.75 pt） |
| TO-FILL 计数 | **22 处**，SVG / `.text.md` / print / web 四处一致；分版 P1 7、P4 3、P6 12 |
| PDF 越界 span | 8 页均为 0 |

门禁日志与中间文件：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-zh-cn-round3/`（`freeze-diff.json`、`p8-extract.json`、`p8-compare.json`、`occlusion.json`、`2026-w50-es-zh-cn.json`、`gates-part1.log`、`gates-part2.log`、`print-plain.txt`、`web-plain.txt`、`p8-svg-dump.txt`、`p2-title-crop.png`、`p1-breves-crop.png`）。

## 问题清单（3 项，全部核心级，填数轮修）

### D3（已知，核心级）——P3《Trinidad》导演归属错

- **页码**：P3 正文
- **源码**：`svg/p3-cultura.svg` L1，`<text x="538.5" y="586.32">wéstern «Trinidad», de Paz Vega. El</text>`；`.text.md` 第 439 行同句。
- **证据**：cineconn.es / donporque.com / elseptimoarte.net / Europa Press（2026-11-25）一致——《Trinidad》导演为 **Laura Alvea 与 José F. Ortuño**（编剧同二人）；Paz Vega 为演员（饰主角 Trinidad 的母亲；演员表：Gabriela Andrada、Karla Sofía Gascón、Paz Vega…）；2026-12-04 上映。纸面「de Paz Vega」属实为错。
- **修法**：改为「el wéstern «Trinidad», de Laura Alvea y José F. Ortuño」。Q42（12 月 4 日周五上映）不受影响，答案仍为 B。
- **备注**：核心同源（freeze P3 0 差异），修在核心，填数轮。

### BREVES 溢出（已知，核心级）——P1 BREVES 框末行出框

- **页码**：P1 右下 BREVES 框，LA RAE 简讯
- **源码**：`svg/p1-portada.svg` L1，`<text x="1461.5" y="2300.4">Muñoz Machado? (Página 3)</text>`；奶油框 rect `(1439.5, 1874, 422.5 × 416)`，框底 y=2290.0。
- **证据**：`spill_sweep.py` 报唯一 SPILL（P1, BELOW, distance **10.4**, y=2300.4, box_bottom=2290.0）；卡片 `cards/p1-portada.png` 目检确认：末行贴在奶油框底缘、基线已出框（见 scratch `p1-breves-crop.png` 放大图）。文字仍在页内、可读，属框内溢出而非裁切。
- **修法**：LA RAE 简讯缩短一行，或加深该框 / 调小字号，使末行基线回到框内。修在核心，填数轮。

### N1（新增，核心级）——P2 框标题出框

- **页码**：P2 中栏顶部奶油框
- **源码**：`svg/p2-vida.svg` L1。框 rect `(538.5, 200, 422.5 × 596.4)`，右缘 x=961.0。标题两串：`<text x="556.5" y="237">EL PUENTE, COMUNIDAD A COMUNIDAD</text>` 与 `<text x="1063.9" y="237">　各地放假一览</text>`。
- **证据**：
  - `boxtitle_check.py` 量得标题拉丁部分墨迹止于 x=1063.5，**超出框右缘 +102.5px**；中文 gloss 起于 x=1063.9，整标题止于约 x≈1200（约 +240px）。
  - 卡片 `cards/p2-vida.png` 目检确认：标题后半「各地放假一览」印在奶油框外的白纸上（见 scratch `p2-title-crop.png` 放大图）。
  - 同源于核心：freeze P2 0 差异；核心 proofread-round2.md 全文无 `boxtitle_check.py` 记录——核心 round2 根本没跑该工具，N1 从未被裁定过，故本轮将其由工具的 OBSERVE（STRADDLE 规则：与核心相同溢出不计为本版回归）升级为问题：读者看到的本版页面上，标题确实一半在框内、一半在框外。
- **修法**：缩短标题（如去掉重复的「COMUNIDAD A COMUNIDAD」或将中文 gloss 换行）或加宽该框；修在核心，填数轮。

## 150 题逐题独立重推：150/150，全与 P8 印刷答案键一致

`.text.md` 全文 1,891 行已通读；P1–P8 逐版精读；8 张卡片逐版目检（见下节）。按版题量 P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38，合计 150 ✓。

- P8 导出文本为多栏交错，题号与题干易错位；已用 P8 SVG 逐元素坐标转储（scratch `p8-svg-dump.txt`，810 行）核实易错位题：Q113 A / Q114 B / Q115 A / Q116 B / Q126 C（Q114「El escrutinio general ___ del 4 al 7 de diciembre. (A. termina · B. es)」→ B；Q115「La segunda ronda de la Copa ___ el 1 de diciembre. (A. empieza · B. termina)」→ A；Q116「La Inmaculada es el ___. (A. domingo · B. martes)」→ B；Q126「La mayoría absoluta son... A. 350 · B. 174 · C. 176」→ C），与 round2 一致，无新问题。
- Q42 答案 B（《Trinidad》12 月 4 日周五上映）与外部核实一致；Q62 键跨行续行「— empezar → ha empezado」为已知排版现象，键文本正确。
- Q145–149 对话五题答案全为 A（décimo / cuesta / 22 / mercado / cierra），答案本身全对；见观察 O3。
- Q75 五处一致：题干 `.text.md` 第 1014 行「La gente no deja de ___ a GTA VI. (jugar)」；答案键第 1890 行「75. jugar — dejar de + 不定式」；P5 SVG、P8 SVG、print/web 文字层均同。**`jugando` 全版 0 命中**（本轮独立复核：`.text.md` / P5 SVG / P8 SVG / print 文字层 / web 文字层各 0 次）。
- Q150 范文逐词数过：**99 词**，与纸面标注「99 词」一致。
- C-1 已同步落地：旧串「el 16 y el 17」在 `.text.md` 与全部 8 页 SVG 均为 0 命中；新串「del 15 al 17」P4 整串在位（`.text.md` 第 686 行）、P1 跨行折行在位（第 143 行「del 15 al」+ 次行「17.」）。

## 8 张卡片逐版目检（`cards/*.png`，1950×2700）

- **P1**：版式干净；BREVES 溢出目视确认（见 BREVES 溢出）；其余无溢出/重叠/压页脚。Q7–10 完整。
- **P2**：框标题出框目视确认（见 N1）；中栏下方大面积留白为核心布局（见观察 O4），非缺陷；其余无溢出/重叠。
- **P3**：D3 段落目视确认（「de Paz Vega」在版）；Teatro Real 1853 年 Charles Clifford 照片图注完整（「Fotografía: Charles Clifford, 1853 – dominio público (Wikimedia Commons)」）；无溢出/重叠。
- **P4**：十场赛程表与正文一致；C-1 句「Los dieciseisavos son del 15 al 17 de diciembre」在版；无溢出/重叠。
- **P5**：Q75 题干在版；桥接句跨栏换行正常；右栏下方留白为核心布局；无溢出/重叠。
- **P6**：时间线框「DEL 29N AL 23D」与选举日历一致；两张图表（350 席 / 1 天·4 天·24 天）数字正确；无溢出/重叠。
- **P7**：中世纪祈祷书图片图注完整；「FRASES DE LA SEMANA」8 句与正文逐字一致、页码标注正确（P1/P1/P2/P2/P3/P4/P5/P6）；读者来信已标明为编辑部示例并附说明；无溢出/重叠。
- **P8**：150 题全在版，答案区完整；抽查答案 75/113/114/115/116/126/127/128/145–149 与键一致；无溢出/重叠/压页脚。

## 日期星期核实（全部 `date -d`，Europe/Madrid）

无误：2026-10-25 周日、10-30 周五、11-14 周六、11-16 周一、11-18 周三、11-19 周四、11-21 周六、11-29 周日、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-16 周三、12-17 周四、12-22 周二、12-23 周三；2025-12-17 周三（FundéuRAE 2025 年度词公布日）。

算术复核无误：35,958,711＋2,769,645＝38,728,356；176＋174＝350；11-29→12-23 共 24 天；正式计票 12-04→12-07 共 4 天；El Gordo 净奖 400,000－20%×(400,000－40,000)＝328,000；68.2% 比 2023 年同一时刻（53.2%）高约 15 个百分点。

## 外部事实核实（2026-12-01 本轮 browser.search，全部有公开来源）

- **29-N 大选（真实事件）**：PP 胜选，Feijóo；PP 132–134 席（计票进行中各源数字浮动，纸面留 TO-FILL 是正确做法）、PSOE 116、Vox 52、Frente Amplio 10、Podemos 出局；PP+Vox 186＞176 绝对多数；Sánchez 致电 Feijóo 祝贺（多源）；18:00 投票率 68.15%（纸面 68,2% 为四舍五入 ✓），约比 2023 年同一时刻高 15 个百分点；选民总数 38,728,356（境内 35,958,711＋境外 2,769,645≈2.8M）✓；新议会 2026-12-23（周三）10:00 成立（Real Decreto 806/2026）✓，其后国王开启磋商 ✓。
- **选举日历**：正式计票 12-04–07（含 CERA 海外票）、申诉 12-04–08、地方选举委员会 12-09 前裁决、宣布当选 12-08–16、新议会 12-23 成立——与纸面 P6 时间线逐项一致（democrata.es / articulo14.es / opositoresinvencibles.com）。
- **十二月连休**：9 个自治区（Andalucía、Aragón、Asturias、Cantabria、Castilla y León、Extremadura、Madrid、Murcia、La Rioja）＋Melilla 周一 12-07 放假；其余（Baleares、Canarias、Castilla-La Mancha、Cataluña、Comunidad Valenciana、Galicia、Navarra、País Vasco、Ceuta）周一上班；周二 12-08 全国放假；Navarra 周四 12-03 San Francisco Javier ✓——与纸面 P2 完全一致。
- **欧冠 J6（12-08/09）**：Villarreal–Sabah 周二 17:45 UTC=18:45 CET、Barcelona–Man City 周二 20:00 UTC=21:00 CET（Camp Nou）、Betis–Como 周三 17:45 UTC=18:45 CET（La Cartuja）、Arsenal–Real Madrid 周三 20:00 UTC=21:00 CET、PSV–Atlético 周三 20:00 UTC=21:00 CET——与纸面五场完全一致。
- **西甲 J16（12-11–14）**：10 场日期/时间/球场全部与 EFE/besoccer/minutonoventa 一致（Elche–Sevilla 周五 21:00；Levante–Alavés 周六 14:00；Villarreal–Rayo 16:15 La Cerámica；Málaga–Barcelona 18:30；Betis–Racing 21:00 Villamarín；Atlético–Valencia 周日 14:00；Deportivo–Athletic 16:15 Riazor；Real Sociedad–Getafe 18:30 Anoeta；Real Madrid–Osasuna 21:00 Bernabéu；Espanyol–Celta 周一 21:00）。欧冠 J5 后积分：Real Madrid 15 分（5 胜）第一、Barcelona 12 分第四 ✓。
- **国王杯**：第二轮 12-01–03，28 场单场淘汰，抽签 11-23（RFEF 因延期从 11-16 推迟）；Sestao–Villarreal 周三 12-02 21:00 ✓（Q63）；四支 Supercopa 球队（Barcelona 联赛冠军、Real Sociedad 杯赛冠军、Real Madrid、Atlético）直至 16 强；16 强 12-16 左右（纸面 C-1 句「del 15 al 17」为核心已裁定窗口）。
- **GTA VI**：2026-11-19（周四）全球发售；Cocoteo FM 由 Bad Bunny（El Martillo）与 RaiNao（La Gata）主持；Rosalía「Candy」、Judeline「Besito」、Bb trickz「Malvada」均在该台 ✓。
- **年度词 2026**：Cambridge「human」11-18、Collins「mogging」11-03、Dictionary.com「maxxing」、Oxford 12-01 公布、短名单 doomerism / microdrama / post-literate / slopaganda ✓；FundéuRAE 2025「arancel」2025-12-17 公布 ✓（见观察 O1、O2 的 1 天分歧注）。
- **DLE 24 版**：RAE 官网——2026-10-30（周五）发布，99,990 词条、约 209,000 义项；「turistificación」「basuraleza」「influencer」均为新收词 ✓。
- **RAE 院长选举**：2026-12-03（周四）秘密投票，Muñoz Machado 连任第三任期须三分之二票；若未达标下周（12-10）启动新程序 ✓；Grijelmo 就任 sillón "o" 定于 2026-12-13 ✓。
- **El Gordo 2026**：周二 12-22、Teatro Real、2,870M、205 系列、100,000 个号码、1,807 个奖球且全部为新球、décimo 20€、400,000€ 毛奖、328,000€ 净奖 ✓。
- **马德里圣诞**：灯光 11-21（周六）19:00 点亮、1,400 万+ LED、250+ 点位、Sol 树约 37 米、Cibeles 冷杉 22.2 米 ✓；Plaza Mayor 市场 11-27–12-31 ✓；Sol Belén 11-26–01-06、500+ 人物、128 m²（纸面「近 130 m²」✓）；Palacio Real Belén 12-04–01-10 ✓；**Cibeles 冰场 12-13 开放**（Ayuntamiento de Madrid，diario.madrid.es；多源一致）✓——纸面 P7「la pista abre el 13 de diciembre」正确。
- **圣诞消费**：Sensormatic Solutions 报告——户均 482.90€、31% 将用 AI 工具 ✓。
- **电影上映**：12-04《Dune》《Dune: Parte Dos》重映、Ray Gunn、Noche de paz 2、Trinidad ✓；12-11《En nombre de otro》（Oriol Paulo，Netflix）、《Jasmine & Jambo》（Sílvia Cortés，动画）✓。Doomsday 为 12-17，纸面未写 ✓（round2 已记）。

## 简体中文讲解层核查

- 繁體探针字符 **0 命中**（探针集：學國會廣東臺灣鳳龍龜為無實對應關開門問聞聽說讀寫語話車馬鳥魚黃黑紅綠藍裏後長發頭體個麼）。
- 内部词 **0 命中**：TODO / FIXME / Lorem / placeholder / SOP；ASCII 双引号 `"` **0 个**。
- 译注词逐项对照正文（通读中完成）：el escrutinio general 正式计票、el voto exterior (CERA) 海外选票、la proclamación 宣布当选、la mayoría absoluta 绝对多数、el puente 连休、trasladar 挪假、laborable 工作日、la Inmaculada 圣母无染原罪节、la vela 蜡烛、la corona（将临期）花环、el belén 耶稣诞生场景、el sillón 院士席位、el estreno 首映、la jornada 轮次、la fase liga 联赛阶段、el pleno de victorias 全胜、la eliminatoria 淘汰赛、el modesto 低级别球队、la emisora 电台、la plantilla 模板、el lavado de coches 洗车、repasar 复习、el modo estudio 备考模式、belén / villancico / alumbrado / caseta / pista de hielo、décimo 彩票（十分之一张）等，全部与正文对应、无错译、无繁体、无他语残留。
- `ABSTRACT.txt`：一行、简体中文、无 ASCII 双引号，含刊名/目标语/主题/150 题/A2–B2——「La Lucerna 西班牙语周报：11 月 29 日大选官方结果、十二月连休、圣诞彩票 El Gordo、欧冠与 GTA VI，150 道 A2–B2 练习题，附全部答案。」✓
- 金句 8/8：逐字核对正文与 P7 引用一致，页码标注正确（P1/P1/P2/P2/P3/P4/P5/P6）。

## 观察（非问题）

- **O1**：Dictionary.com「maxxing」公布日期：纸面 P7 写「el 25 de octubre」。Dictionary.com 官网文章页显示日期 October 25, 2026，但元数据 Published 为 2026-10-26T00:00:31Z；IXL/PR Newswire 通稿日期为 October 26, 2026；聚合源分歧（25 日：thewordfinder、intersub、Know Your Meme；26 日：theworlddata、wordlyplay、thewowinfo）。属 1 天时区/发布时间差，纸面用的是 Dictionary.com 自身页面显示的日期，不计问题。
- **O2**：Cambridge「human」公布日期：纸面写 11-18；多数源称 11-18，thewordfinder 一家称 11-17。同样为 1 天分歧，不计问题。
- **O3**：Q145–149 对话五题答案全为 A（round2 已记，建议未来打乱选项顺序），不计问题。
- **O4**：P2/P5/P7 中栏下方大面积留白——核心布局，继承自核心，非缺陷。
- **O5**：TikTok 标签数（#gta6 103.8M、#huelga 96.6M、#mercadona 85.3M、#gta6 一周榜首、11-14 首个洗车模板）为趋势池数据，未独立外部核实；报告中如实注明来源。
- **O6**：Q62 答案键跨行续行「— empezar → ha empezado」，排版现象，键文本正确。
- **O7**：`boxtitle_check.py` 对 N1 的 adjudication 为 OBSERVE（STRADDLE 规则）；本轮因核心 round2 未跑该工具而升级为问题，理由见 N1。

## 附件

- 本报告：版目录内 `proofread-round3.md` + scratch 备份（同名文件，见下）。
- scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-zh-cn-round3/`（门禁日志、P8 坐标转储、P1/P2 放大裁图、本报告备份）。
