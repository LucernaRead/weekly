# 校对报告 — La Lucerna · VOL.7 · 西班牙语周报 × 日语读者版（2026-W50）· 第一轮独立校对

- **刊期**：2026-12-07（周一）至 2026-12-13（周日），VOL.7
- **校对对象**：`production/2026-w50/2026-w50-es-ja/` — 8 张渲染卡 `cards/*.png`、print PDF `La-Lucerna-VOL7-es-ja.pdf`（7,267,859 B）、web PDF `La-Lucerna-VOL7-es-ja-web.pdf`（866,427 B）、8 页 SVG `svg/`、文本导出 `2026-w50-es-ja.text.md`（49,159 B）、`ABSTRACT.txt`
- **校对员**：独立校对员（第 1 轮，与构建者无关），本轮只认渲染成品
- **校对日期**：2026-11-30
- **依据**：SOP 全文（本地版 commit 1462daca，尤其 §8 校对闭环、附则一几何审计、§1.1 视觉规范、§5 题量）；核心 KIT 与核心校对 round1/round2 仅作参考，全部结论自行核验；趋势池 `hidden_files/w50/trends/es.md`（T-01…T-16）
- **结论：本轮完整全量校对发现 1 个主要问题（F1，答案键错误，核心级），未达零问题，不能定稿。** 除 F1 外全部核验项通过（见 §三）。按 SOP §8，修复后须重渲染并从头再做一轮全量校对。

---

## 一、机械门禁复跑结果（独立复跑，非轻信构建者输出）

| 门禁 | 复跑结果 | 证据 |
|---|---|---|
| `tools/freeze.py diff`（对照已发核心 SVG） | 通过，exit 0；新增 CJK 3,460 字符，全部为日语讲解层；新增 Latin 字符串 214（重切分残片＋答案区重排，见 §三.2） | 日志 `scratch-es-ja-proof1/freeze-proof1.log`、`freeze-proof1.json` |
| `tools/freeze.py diff`（对照 freeze baseline 复现核心） | 通过，exit 0；结论相同（新增 CJK 3,230；Latin 88） | `freeze-proof1b.log`、`freeze-proof1b.json` |
| `tools/p8.py extract --total 150` | 通过：**150/150**，编号 1–150 连续无缺重 | `p8extract-proof1.log` |
| `tools/p8.py compare`（baseline 核心 P8 vs 本版 P8） | **CLEAN**：missing=[]、extra_count=0、uncertain=[]、keydiff=[137, 138]（翻译题，键即译文句子，日语版写日语句子，属工具说明的 informational 情形） | `p8compare-proof1.log` |
| `tools/occlusion_audit.py svg/` | 通过：自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags** | `occlusion-proof1.log`、`occlusion-proof1.json`（`flag_count: 0`） |
| `sweep_text_overflow.py`（B 组栏头出框扫查） | 通过：**es-ja 0 flags**（right>1890 或 y>2690；同批 pt/nl/ru 亦 0） | `sweep-proof1.log` |
| print/web PDF `pdftotext` | 通过：均为 **50,374 字节**，逐字节一致（`cmp` IDENTICAL）；均为 8 页，1462.5 × 2025 pt | `print.txt`、`web.txt` |
| P8 答案最小字号 | 通过：实测 **10.125 pt**（P8 全部 892 个 span 的最小值），高于 SOP §1.1 下限 9.75 pt | 本轮实测（PyMuPDF） |
| 文件哈希与 KIT §9 核对 | 通过：print `2b965d8b…`、web `a9070764…`、text.md `e9b2117b…`、ABSTRACT `b9095664…` 与 KIT §9 所列实测值**逐个一致** | 本轮实测 |
| TO-FILL 残留 | **22 处**，SVG / PDF 文字层 / 文本导出三处一致；分布 P1 7、P4 3、P6 12 | `grep -o TO-FILL` 逐 SVG 计数 |
| 文本导出与当前 SVG 一致性 | 通过：`extract_text2_fanout.py` 从当前 SVG 重导，除第 1 行标题（脚本硬编码写 `# 2026-w50-es-es`，导出脚本产物）外与已交 `.text.md` 逐字节一致 | `reexport-ja.text.md` |

门禁日志存档：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-ja-proof1/`（`freeze-proof1*.log/.json`、`p8extract-proof1.log`、`p8compare-proof1.log`、`occlusion-proof1.log/.json`、`sweep-proof1.log`、`print.txt`、`web.txt`、`dates.txt`、`reexport-ja.text.md`、P8 局部放大图 `p8-q93-94-zoom.png`）。

**注意（非问题，记一笔）**：KIT §1/§7 称 print/web 文字层为 49,264 字节，本轮 `pdftotext` 实测两文件均为 50,374 字节且逐字节一致——应为计数口径不同，两文件一致即门禁通过，不影响结论。

---

## 二、问题清单

### F1（主要，阻塞）：P5 Q75 答案键错误——`dejar de` 后面必须是不定式，不是动名词

- **位置**：P5 练习 C「EL GERUNDIO」第 1 题（Q75）；答案印在 P8「— 5 ページ —」答案区。
- **题干原文**（P5 卡片、`.text.md` 第 1034 行、print PDF 文字层均一致）：
  > `La gente no deja de ___ a GTA VI. (jugar)`
- **印出的答案键**（P8 卡片、`.text.md` 第 1697 行、print PDF 文字层第 2242 行、P8 SVG、`registry.json` n=75 均一致）：
  > `75. jugando — jugar → jugando`
- **为什么是错的**：`dejar de` 是中断义动词短语（perífrasis de interrupción），后面只接**不定式**，不接动名词。正确填法是 `jugar`：「La gente no deja de jugar a GTA VI」（人们一直在玩 GTA VI，停不下来）。
- **证据**：
  1. **本期自己的正文就是正确用法**（P5 正文末段，卡片与文字层一致）：「El juego no se apaga porque la gente no deja de jugar con él。」——同一期、同一动词短语，正文用 `jugar`，练习答案却印 `jugando`，自相矛盾。
  2. **RAE《Nueva gramática básica》§15.11.2.2**：中断义短语为「`dejar de` + infinitivo」「`cesar de` + infinitivo」「`parar de` + infinitivo」。https://www.rae.es/gramática-básica/el-verbo/las-perífrasis-verbales/perífrasis-de-infinitivo
  3. 同组 Q76–78 无问题，可作对照：Q76 `están estudiando`（estar + 动名词 ✓）、Q77 `está cantando`（estar + 动名词 ✓）、Q78 `están viajando`（estar + 动名词 ✓）——只有 Q75 的动词短语要求不定式。
- **为什么机械门禁没拦住（须记入修复轮）**：`p8.py compare` 只核对本版答案键与核心答案键是否一致，而核心的键本身就是错的（核心 `registry.json` n=75 亦为 `jugando`；核心 print PDF 同样印 `jugando`）。核心校对 round2 第 3.1 节还把「动名词 Q75–78（jugando、estudiando、cantando、viajando）✓」当作已核验通过——该核验是错的。**机械 CLEAN 不能证明答案键正确**，本问题只能由逐题重推发现。
- **级别与范围**：核心级错误，不是本版扩散引入的。本版注册表与核心注册表同错，全部 es 扩散版（各读者语）继承同一错误键。**修复必须在核心做**（改核心 `registry.json`／`content56.py` Q75 与答案 75），重渲染核心后重新扩散全部 es 版，再按 SOP §8 从头重做一轮全量校对；只改本版会造成核心与扩散版答案键不一致。
- **建议修复（二选一，推荐 A）**：
  - **A（推荐，改动最小，保住本节教学点）**：题干改为 `La gente sigue ___ a GTA VI. (jugar)`，答案保持 `jugando`。`seguir + 动名词` 是持续义短语，正合本节「EL GERUNDIO」主题，且与 P5 正文「sigue mandando」呼应。注册表 note 改为 `jugar → jugando（seguir + 动名词）`。
  - **B**：答案改为 `jugar`（`75. jugar — dejar de + 不定式`），并把本节说明「動名詞（-ando / -iendo）で補おう」改为注明「Q75 是例外：`dejar de` 后面用不定式」。B 会让本节标题与 Q75 脱节，不如 A。
  - 无论选 A 或 B，须同步核查核心 round1 F1–F10 之外是否还有同类「动词短语后接形式」陷阱（本轮其余 149 题已逐题重推，无同类问题，见 §三.1）。

---

## 三、本轮全量校对覆盖与结果（SOP §8，第 1 轮从头全量）

除 F1 外，本轮发现 **0 个其他问题**。以下逐项为独立核验记录（非复述 KIT）：

### 3.1 全部 150 题答案逐题复核

150 题逐题对题面、原文、图表重推，**除 Q75 外全部正确**。易错点抽查：

- 选民总数加法 35,958,711＋2,769,645＝38,728,356 ✓；11-29→12-23 共 24 天 ✓；El Gordo 净奖 400,000－20%×(400,000－40,000)＝328,000 ✓；欧冠皇马 5 胜 15 分第一、巴萨 12 分第四 ✓；D'Hondt 3% 门槛、350/176/174 ✓；68.2%（18:00）与「比 2023 年同一时刻高约 15 个百分点」✓。
- 配对题：Q25–28（puente→c、festivo→a、Inmaculada→b、trasladar→d）、Q52–55（jornada→b、fase liga→d、eliminatoria→a、pleno→c）、Q141–144（escrutinio→b、escaño→c、mayoría→d、pacto→a）全部与选项定义一致。
- 现在完成时 Q16–20、Q60–64、Q101–103 变位全部正确（he votado / has viajado / hemos visto / ha encendido / han comprado；ha sumado / ha ganado / ha empezado / ha enfrentado / ha terminado）。比较级/最高级 Q56 más importante、Q57 muchísimos、Q58 peor、Q59 mejor ✓。
- 阅读题 Q129–132 与 P8 短文一致：Lucía 周日上午在 Sevilla 投票、Diego 周一 7 日连休、两人都按日期读结果、最佳标题 B「Dos ciudades, un puente」✓。
- 翻译 Q137–140：日西对照准确（「火曜日は無原罪の御宿りの祝日です」「月曜日、私たちはマドリードで連休にします」「El escrutinio general es del 4 al 7 de diciembre」「Cada escaño tiene que contar」）✓。
- 对话 Q145–149（décimo / 20 欧元 / sorteo 22 日 / mercado / cierra）✓；范文题 Q150 标注 ✓；范文实测 99 词（`len(MODELO.split()) == 99`，与核心一致）。
- 注册表 vs P8 印刷键：经 SVG 文本节点逐条比对（`p8.py extract` 150/150 为准），除 F1（Q75）与翻译题 137/138（键即日语句子）外，注册表键与印刷键逐一一致。

### 3.2 编号、级别、按版题量

- 编号 1–150 连续无缺重（p8 extract 150/150；P8 印刷键 150/150）。
- 按版：P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38，合计 150 ✓。
- 按级别：A2 47 / B1 75 / B2 28，与 KIT 一致（按 8 张卡逐题徽章点数；P8 分布与 `content8.py` 输出一致）。

### 3.3 日期与星期（全部用 `date`，Europe/Madrid 核验）

11-16 周一、11-19 周四、11-21 周六、11-29 周日、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-16 周三、12-17 周四、12-22 周二、12-23 周三；文中全部星期表述与之相符（含：RAE 投票 12-03 周四、新程序 12-10 周四、32 强 12-16–17 周三–周四、El Gordo 12-22 周二、新议会 12-23 周三、Navarra 节日 12-03 周四、灯光点亮 11-21 周六）。

### 3.4 事实抽查（趋势池出处＋公开信源复核）

- 选举时间线：投票 11-29（9:00–20:00 半岛、加那利 19:00 关门）、正式集计 12-04–07、 reclamaciones 12-04–08、proclamación 12-08–16、新议会 12-23 10:00——与趋势池 T-01 一致，并由公开报道证实：Real Decreto 806/2026 第 5 条定 12 月 23 日 10:00 召开制宪会议（https://milladigital.es/politica/que-pasa-despues-29n/ ；https://gacetamedica.com/politica/calendario-nombramiento-nuevo-ministro-sanidad-29n/）。P6 正文「Sánchez 致电 Feijóo 祝贺」与趋势池 T-15 一致（elnuevodia 11-30；prensamercosur 11-30），且与公开报道的 PP 胜选一致——填数轮按 KIT §6 填 PP/Feijóo 为胜者与正文无矛盾。
- 选民总数：INE 口径 38,728,356＝35,958,711＋2,769,645，加法已验；公开信源一致（https://electonomics.com/2026/11/censo-electoral-29n/ ；INE @es_INE 2026-10-09）。
- GTA VI 2026-11-19 发售：Rockstar/Take-Two 公告，多方报道一致（https://decodigo.com/2026/11/gta-vi-lanzamiento.html）。
- DLE 第 24 版：RAE 2026-10-30 发布，99,990 词条、约 209,000 义项（https://www.rae.es/noticia/presentacion-de-la-vigesimocuarta-edicion-del-diccionario-de-la-lengua-espanola）。
- 68.2%（18:00）与「比 2023 年同一时刻高约 15 个百分点」：趋势池 T-15，两处信源（elnuevodia；prensamercosur 68,15%）。
- 其余数字均在趋势池有出处：桥假九个自治区＋梅利利亚（T-02）；马德里灯光 11-21 点亮、1,400 万＋LED、250＋处、Sol 树约 37 米、Cibeles 冷杉 22.2 米；Belén Comunidad de Madrid 11-26–01-06、500＋人物、约 130 m²；Plaza Mayor 市场 11-27–12-31、104 摊；El Gordo 12-22 周二 09:00 Teatro Real、€2,870M、205 系列、每注 €20、Gordo 每注 €400,000；LaLiga J16 与欧冠 J6 全部赛程与时间（T-07，besoccer/EFE 11-23；T-08）；#gta6 103.8M / #huelga 96.6M / #mercadona 85.3M；年度词 Cambridge «human» 11-18、Collins «mogging» 11-03、Dictionary.com «maxxing» 10-25、Oxford 12-01 公布、FundéuRAE 2025 年 «arancel» 12-17（T-12）。
- 正文零席位数字（检索 132/133/134/184/186/187 无命中，仅题号本身）；P1/P6 结果框、P4 赛果一律 TO-FILL，未编造、未拿民调当结果。

### 3.5 西班牙语正文冻结（freeze 差分逐条核查）

- 冻结差分 exit 0（两路对照一致）。删除的长 Latin 字符串逐条核查，全部不是正文丢失：
  - 每页 1 条 `LUCERNA SPANISH WEEKLY`：核心版眉家具（英文），本版按日语家具译为「スペイン語ウィークリー」，属家具翻译，非正文；
  - P1 `Para entender la semana`：栏目副标题家具，译为「今週の五つのポイント　今週を読み解くために」；
  - 其余均为讲解层重切分残片（如 `el escrutinio general `、`· la mayoría absoluta `），对应句子完整保留在本版文本中；
  - P8 两条编号残片（核心已发 P8 SVG 只含 38 条答案、编号 1–38，见 KIT §7 注）：`27. El escrutinio general es del 4 al 7 de diciembre…` 在本版为 `139. El escrutinio general es del 4 al 7 de diciembre…`，纯属重编号，内容完整保留。
- 新增 Latin 字符串 214 条：均为答案区重排（`60. El Barcelona ha sumado… — sumar` 等）与词注重切分（`el escrutinio general = `），无新增西班牙语事实。西班牙语正文冻结。

### 3.6 日语讲解层逐项对照正文

- P1–P7 全部译注/词表逐项核对，注释词均真实出现在正文里（如 P1 el escrutinio general / el voto exterior (CERA) / la proclamación / la mayoría absoluta；P2 el puente / trasladar / laborable / la Inmaculada；P3 la vela / la corona / el belén / el sillón / el estreno；P4 la jornada / la fase liga / el pleno de victorias / la eliminatoria / el modesto；P5 la emisora / la plantilla / el lavado de coches / repasar / el modo estudio；P7 belén / villancico / alumbrado / caseta / pista de hielo、human / mogging / maxxing）。
- 日语为原生表述，无机器翻译腔、无中文残留：全文简体中文特有字扫查仅命中「会」5 处，且全部在合法日语词内（新議会、司会）；`.text.md` CJK 415 种字符；页脚家具「スペイン語週刊 VOL.7」「{n} ページ（全 8 ページ）」、词注前缀「解説 — 」、P7 金句页码注「— {n} ページ —」均正确。
- P7 本周金句 8 句与核心 KIT §3 逐字一致，日语译文准确、页码注正确（1/1/2/2/3/4/5/6 页）。
- ABSTRACT.txt：一行日语摘要，无 ASCII 双引号，含刊名、目标语、A2–B2、150 問与本期真实主题（29-N 正式集計、連休、エル・ゴルド、リーガ第16節、チャンピオンズリーグ、GTA VI），事实只取本期内容。

### 3.7 8 版逐版看图（渲染卡全量目检）

- P1–P8 逐版看过：无溢出、无重叠、无压页脚、无细线穿字、无栏头出框；图片与出处齐全（P1 编辑部线描投票箱、P3 1853 年 Teatro Real 照片 Charles Clifford PD、P7 中世纪祈祷书、P8 天鹅钢笔）；P4 赛程表 10 场对齐、TO-FILL 注完整；P6 图表（350/176/174、1/4/24 天）与正文一致；P8 答案区 150 条完整、范文与图片位置正确。
- 核心 round1 F1–F9 的修复点在本版均已体现：Q63 对手 Villarreal、Q73 exámenes、P2「22,2 metros」、P3 El Gordo 框第三条为新球数据、P5「tres semanas después」、Q62「La segunda ronda de la Copa」、Q60/Q64 为欧冠 J5 已赛事实、Q89「El escrutinio en las mesas」、P8 B 组 8 题。
- F10（P2/P3/P5/P6/P7 中部留白带）仍在，属核心 round1/round2 已接受的非阻塞版式观察，SOP 未规定填满率，本轮不重复计入问题。

### 3.8 跨版引用、目录与页码

- 目录（P1「EN ESTA EDICIÓN」）页码与栏目名与各版一致；P1→P2/P3/P6、P2→P7、P3→P4、P4→P6 的跨版引用均指向正确版面；页脚「La Lucerna　スペイン語週刊 VOL.7　本文はスペイン語　解説は日本語」与「{n} ページ（全 8 ページ）」8 版全部正确；VOL.7 与台账一致。

---

## 四、非阻塞观察（不计入问题，供修复轮顺手斟酌）

1. **P1 刊头标语日译略拗口**：「毎週　スペイン人が読むスペイン語を読む」（对应西语 `EL PERIÓDICO SEMANAL PARA APRENDER — LA VIDA REAL, EN ESPAÑOL, DESDE ESPAÑA`）。意思可懂，但「スペイン人が読むスペイン語を読む」稍显绕；可考虑「スペインの今を、スペイン語で読む」一类更自然的译法。纯属措辞打磨，不阻塞。
2. **KIT 文字层字节数口径**：见 §一附注（49,264 vs 本轮实测 50,374，两文件一致）。建议 KIT 记录实测命令以便后轮复核。

---

## 五、修复后须做的事（给协调员）

1. 在核心修 F1（推荐方案 A：Q75 题干 `no deja de` → `sigue`），同步改核心注册表与答案 75；重渲染核心，重跑核心全部门禁。
2. 重新扩散全部 es 读者版（含本版），重跑各版 freeze / p8 / occlusion / sweep。
3. 对本版（及核心）从头再做一轮全量独立校对（SOP §8 第 4 条），零问题方可定稿；填数轮（TO-FILL 22 处）仍按 KIT §6 流程另行重校。
