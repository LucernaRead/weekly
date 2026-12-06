# W50 es-de 校对报告 — 第 2 轮（独立重做）

**结论：未定稿 — 2 个问题。**

- **问题 1（阻塞，版面溢出）：** P1 BREVES 框最后一行溢出奶油框底边 10.40 px（核心层继承错误，须核心侧修 + 重新 fan-out + 各版重校）。
- **问题 2（已知 D3，核心层事实错误）：** P3 正文 «Trinidad» 导演归属错（Paz Vega 是演员，实际导演 Laura Alvea 与 José F. Ortuño）。已记入 es 核心填数轮修复清单，本版内核实存在即可，**不是版级 fix 任务**。

本轮为从头全量重做，**不采信第 1 轮「定稿，0 问题」结论**（第 1 轮与 C-1 同步均未跑 `spill_sweep.py`，只跑了右缘溢出扫描，故漏检问题 1）。

- 版：es-de（西语目标 × 德语读者），VOL.7，刊期 2026-12-07–2026-12-13
- 校对员：第 2 轮独立校对（只读核查，未改任何版文件）
- 校对日期：2026-12-01
- SOP：本地版 commit 1462daca（git fetch 失败、隧道断，以本地 SOP 为准）
- 产物核对基准：KIT §9 + C-1 SYNC-LOG（`scratch-es-c1-sync-A/SYNC-LOG.md`）

---

## 问题清单

### 1. P1 BREVES 框溢出 — 阻塞（核心层继承）

- **位置：** P1 右上 BREVES 框，LA RAE 简讯最后一行
- **证据：**
  - `tools/spill_sweep.py`（版目录）：**1 SPILL**（29 个框，81 个候选，80 OBSERVE）。框 `(1439.5, 1874.0, 422.5, 416.0)`，底边 y=2290.0；行「Muñoz Machado? (Página 3)」基线 y=2300.4，**超出框底 10.40 px**。
  - 裁图目检（`scratch-es-de-proof2/crop-p1-rae.png` 及 P1 全页卡片）确认：该行骑在奶油框边缘上，一半在奶油底色上、一半在白纸上。
  - 同一扫描在 core-es 上得出**完全相同的 SPILL**（同一框、同一 +10.40 px、同一行）——错误继承自核心，**不是** fan-out 或 C-1 同步引入。
- **建议修法：** 核心侧修（放大 BREVES 框，或缩短 LA RAE 简讯），然后向 11 版重新 fan-out，各版重校。本版在修复并重校之前不能定稿。
- **为何前两轮漏检：** 第 1 轮与 C-1 同步只跑了右缘溢出扫描（`sweep_text_overflow*.py`，仅查右缘 >1890 / y>2690），该扫描看不见奶油框内溢出。本轮 `spill_sweep.py` 为首次在 es-de 上运行。

### 2. D3 — P3 «Trinidad» 导演归属错（已知，核心层，填数轮修）

- **位置：** P3 正文「el wéstern «Trinidad», de Paz Vega」；同题 Q42 及 P8 答案 42 亦提及该片。
- **证据：** 版内存在已核实（`.text.md` 第 454 行）。外部核实：abandomoviez 等来源列导演为 José Ortuño 与 Laura Alvea；Paz Vega 为演员。
- **处理：** 已记入 es 核心填数轮修复清单（填数轮重渲染 core-es 时一并改 + 向 11 版重新 fan-out + 各版重校）。**本报告只核实其在版内存在，不派版级 fix 任务。**

---

## 门禁结果（全部独立重跑）

| 门禁 | 结果 |
|---|---|
| 产物核对（KIT §9 + SYNC-LOG） | **通过** — print PDF 2,097,416 B，SHA-256 `fb657aeff3ee880552d69447621275f8d5a7f33cd06983b27c0d8c6f679ab6b4`，8 页；web PDF 402,588 B，SHA-256 `553244f1741dc52e4009ced24aa2289ba36dcacae55d862d4e5e80ccc803cd9a`，8 页；`.text.md` 47,572 B，SHA-256 `1a8db505daca9d95288c1082f984de11ed94a0602ff69d19884414e9779eed05`；print/web `pdftotext` 输出逐字节一致（各 109,595 B），逐页词数相等（P1 846、P2 920、P3 868、P4 923、P5 745、P6 992、P7 865、P8 2219） |
| C-1 同步核查 | **核实** — 「del 15 al 17」两处落地（P1 折行拆开 + P4 连写）；旧串「el 16 y el 17」在 SVG / `.text.md` / 两 PDF 文本层均为 0 命中；Q75 `jugar` 4 次、`jugando` 0 命中；P8 印「75. jugar — dejar de + infinitivo」；P5 桥接句在位 |
| `freeze.py baseline`（core-es） | **通过** — 8/8 SVG 逐字节一致，核心 SVG 未变 |
| `freeze.py diff`（core-es SVG vs es-de SVG） | **通过**（rc=0）— 新增拉丁字符串 437 条（德语讲解 + 答案注释，符合预期），新增 CJK 14 条（均为 U+3000 表格分隔符）；西语正文冻结 |
| `p8.py extract`（本版 P8） | **通过** — 150/150 |
| `p8.py compare`（vs freeze 基线核心 P8；另 vs 已发核心 P8） | **CLEAN** — missing=[]，extra=0，keydiff=[137, 138]（符合预期：翻译题注释改向德语读者语） |
| `occlusion_audit.py` | **通过** — 自测正常（6 类植入缺陷均触发、干净对照静默），**0 flags** |
| `boxtitle_check.py`（版目录） | **通过** — 0 DEFECT，1 OBSERVE（P2 标题 +102.5 px，核心继承，见观察项），1 边缘；31 个标题，274 行正文 |
| `spill_sweep.py` | **未通过** — 1 SPILL（问题 1），80 OBSERVE |
| 右缘溢出扫描（C-1 同步脚本复刻，参数 `de`） | **通过** — 0 flags（右缘 >1890 或 y>2690） |
| `check_final50.py` | **CHECK_FINAL PASS** — 8/8 页，逐页词数 print==web，全文档词多重集相等，TO-FILL 22/22，P8 最小字号 **10.125 pt**（≥ SOP §1.1 下限 9.75 pt） |
| `gates.py` | 未直接运行——该脚本为 W47-nl 专属（硬编码 W47 / core-nl / VOL4），无法原样运行；已按同法逐项运行上述规范工具 |

门禁日志与裁图见工作目录 `hidden_files/w50/scratch-es-de-proof2/`（`freeze-baseline.log`、`freeze-diff-de.log/.json`、`p8-extract-de.log/.json`、`p8-compare-de.log/.json`、`p8-compare-shipped.log/.json`、`occlusion-de.log/.json`、`boxtitle-de.log`、`spill-de.log`、`spill-core-es.log`、`sweep-de.log`、`check-final50-round2.log`、`crop-p1-rae.png`）。

---

## 全量校对摘要（除上述 2 个问题外，全部通过）

- **150 题逐题重推：** 题面 × 正文 × 图表 × P8 答案区逐题对照，全部一致。编号 1–150 连续，无缺号、无重号（匹配组 25–28、52–55、141–144 按区间处理）。分级徽章计数：**A2 47 / B1 75 / B2 28 = 150**（Q139 为 B1，P8 SVG 徽章在 x=1005.9 y=525.9，位于 "139." 旁）。逐页题数：P1 10、P2–P6 各 18、P7 12、P8 38。匹配组配对核实：Q25–28 c/a/b/d、Q52–55 b/d/a/c、Q141–144 b/c/d/a。
- **8 句金句（P7 FRASES DE LA SEMANA）：** 每句在其正文页 SVG 与 P7 SVG 中各出现恰一次（经 SVG 文本核实；`.text.md` 导出会中途折行，计数不可信）。
- **Q150 模范文：** 手数 99 词，与 KIT 宣称一致。
- **日期：** 全部用 `date -d`（Europe/Madrid）核实星期，全部正确：2026-11-29 周日、11-30 周一、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-16 周三、12-17 周四、12-22 周二、12-23 周三、11-19 周四、11-21 周六、10-30 周五、11-18 周三、11-03 周二、10-25 周日、12-01 周二、12-02 周三。算术核实：38,728,356 = 35,958,711 + 2,769,645；11 月 29 日→12 月 23 日 = 24 天；El Gordo 净额 400,000 − (400,000−40,000)×20% = 328,000。
- **德语讲解层：** print/web 文本层 CJK 字符 0 个；SVG 中唯一 CJK 为嵌入蛾 SVG 的 `<title>Lucerna 三色蛾</title>`（元数据，不渲染）。`.text.md` 中 U+3000 计 108 个，均为表格分隔符（符合预期）。P7 读者来信的「Nota de la redacción」（西语）+ 德语「Anmerkung」为设计的双语披露，非残留。P6「LEER UN RESULTADO」框为西语核心正文，非讲解层。
- **TO-FILL：** 22 处在 SVG / `.text.md` / print / web 四处一致（P1 7、P6 12、P4 3；来源 JEC/内政部、LaLiga、RFEF；填数日期 12 月 4–7 日 / 12 月 1–14 日）。填数轮须重跑全部门禁并重校；P6 正文已写 PP/Feijóo 胜选，填数须与之相符（KIT §6 一致性要求）。
- **ABSTRACT.txt：** 德语单行，212 字节，在位（提及 Lucerna、西语、11 月 29 日、puente、El Gordo、欧冠、GTA VI、150 题 A2–B2）。
- **8 页逐页渲染目检（cards/*.png）：** 除问题 1 外，无溢出、无重叠、无穿字、无页脚侵入。P3：D3 在位；Teatro Real 1853 照片 + 图注正常。P4：C-1「del 15 al 17」连写正文在位，赛程表干净。P5：Q75 桥接句 + 题干在位；页中大段留白为版式空白，非缺陷。P6：结果框 + 350/176/174 图表干净，时间线一致。P7：三级分栏、错题诊所、本周词、读者来信（双语披露 + VOL.8 承诺）、下周预告 VOL.8。P8：150 条答案全部在位且清晰；Q75 行可见；最小字号 10.125 pt。
- **W49 承诺：** 读者来信为编辑部撰写的示例信（标 ejemplo、editorial），附双语披露，承诺顺延至 VOL.8；VOL.8 须兑现。

---

## 事实核实（2026-12-01 当日外部搜索核实，非凭记忆）

全部核实通过（除「未核实」一节所列）：

- **29-N 大选：** PP 胜选（各来源暂计席位 132/133/134 不一——正是本版留 TO-FILL 的原因）；PSOE 116、Vox 52、Frente Amplio 10；Sánchez 致电 Feijóo 祝贺（Prensa Mercosur 2026-11-30、Clarín 直播等）；18:00 投票率 68.15%，比 2023 同期高约 15 个点（内政部）。本版未印任何席位数 ✓。
- **选民总数：** INE 2026-10-09 公布：38,728,356 人，其中西班牙境内 35,958,711、境外 2,769,645（CERA），与版内数字逐字一致。注：内政部另有一组 38,616,949 / 2,663,407 的数字（不同口径/更新）；本版采用 INE 新闻稿数字，内部算术精确，不构成错误。
- **国王杯：** 第 2 轮 12 月 1–3 日，28 场单场淘汰、低级别球队主场；32 强 12 月 15–17 日，4 支超级杯球队加入（Eurosport、Flashscore 等）✓ C-1 确认。Q63「El sorteo enfrenta al Sestao con el Villarreal」✓（Sestao–Villarreal，12 月 2 日周三 21:00，Las Llanas）。
- **LaLiga 第 16 轮：** 10 场对阵 + 时间与官方赛程逐场一致（besoccer、EFE）✓。
- **欧冠第 6 轮：** 5 支西甲球队对阵全部一致（Villarreal–Sabah 12 月 8 日周二 18:45、Barça–Man City 周二 21:00 诺坎普、Betis–Como 12 月 9 日周三 18:45、Arsenal–Real Madrid 周三 21:00、PSV–Atlético 周三 21:00；Prodefy、TyC Sports）✓。第 5 轮后积分：Real Madrid 15 分（5-0-0）唯一全胜；Barça 第 4 名 12 分（FBref、OneFootball、Squawka）✓。「本轮后联赛阶段只剩两个比赛日」✓（8 轮赛制）。
- **El Gordo：** 12 月 22 日周二 9:00，Teatro Real；总奖金 28.7 亿欧元（比 2025 年 +0.98 亿）；205 个 series；每注 20 欧元；头奖 400,000 欧元；净额 328,000 欧元；100,000 个号码 + 1,807 个奖项；全部用新球（betbrothers、casacochecurro、sunclubnetwork）✓。
- **RAE：** 12 月 3 日周四秘密闭门投票；Muñoz Machado 需 2/3 多数连任第三届；若未通过下周（12 月 10 日）启动新程序；Grijelmo 12 月 13 日接任其席位（elnuevodia/EFE、elfolio、diariodia）✓。
- **DLE 第 24 版：** 10 月 30 日周五发布；99,990 条词条、约 209,000 个义项；新词含 turistificación、basuraleza、influencer（rae.es）✓。
- **年度词：** Cambridge「human」11 月 18 日、Collins「mogging」11 月 3 日、Dictionary.com「maxxing」10 月 25 日（themarketingtalker 对照表）；FundéuRAE 2025 年度词「arancel」2025 年 12 月 17 日公布（fundeu.es）；牛津 12 月 1 日在 4 名候选人（doomerism、microdrama、post-literate、slopaganda）中公布——12 月 1 日当日牛津实际宣布胜者为 **slopaganda**（BBC）。本版只列 4 名候选人 + 12 月 1 日日期（11 月 30 日成稿，公布之前），无错误。
- **GTA VI：** 2026 年 11 月 19 日发售；Cocoteo FM 由 Bad Bunny + RaiNao 主持；Rosalía「Candy」、Judeline「Besito」、Bb trickz「Malvada」（elfolio、lado.mx、elcalce）✓。
- **马德里圣诞灯饰：** 11 月 21 日周六点灯；1,400 万+ LED、250+ 点位；Sol 圣诞树约 37 米（35 米 + 星顶 ≈37）；Cibeles 冷杉约 22 米（本版写 22.2 米，一来源称「unos 22 metros」，接受为更精确数字）；Plaza Mayor 市集 104 个摊位至 12 月 31 日（carabanchel.net、viajarporviajar、madridhappypeople）✓。
- **12 月 7 日 puente：** 恰为 9 个自治区 + Melilla 调休（Andalucía、Aragón、Asturias、Cantabria、Castilla y León、Extremadura、Madrid、Murcia、La Rioja + Melilla）；工作日清单（Cataluña、Galicia、País Vasco、Comunidad Valenciana、Baleares、Canarias、Castilla-La Mancha、Navarra、Ceuta）与 BOE 日历一致（elfolio、democrata.es、tiempo.com）✓。Navarra 12 月 3 日 San Francisco Javier ✓；4 天桥 12 月 5–8 日 ✓。
- **Belénes：** Palacio Real 12 月 4 日–1 月 10 日；Comunidad de Madrid（Real Casa de Correos，Sol）11 月 26 日–1 月 6 日，500+ 人物，约 130 m²（来源称 128 m²）（4umadrid、visitmadrid.es、diario.madrid.es）✓。
- **电影：** 12 月 4 日——《Dune》+《Dune: Part Two》重映、Ray Gunn、Noche de paz 2、Trinidad；12 月 11 日——Jasmine & Jambo（cinerama、elseptimoarte、abandomoviez）✓。「En nombre de otro」（Oriol Paulo）为 12 月 11 日 **Netflix** 上线，非院线——本版 P3 写「el viernes 11 llegan «En nombre de otro», de Oriol Paulo」，用「llegan」未宣称院线，无错误。abandomoviez 列 Trinidad 导演为「José Ortuño, Laura Alvea」，佐证 D3。*Vengadores: Doomsday* 日期（17 日 vs 18 日）按 KIT §4 刻意未写——处理正确。
- **新一届议会：** 12 月 23 日周三 10:00 举行国会与参议院成立会议（Real Decreto 806/2026，第 5 条），随后国王开始磋商（elfolio、elfarodelapalma、gacetamedica、diariodia）✓。
- **圣诞消费：** Sensormatic Solutions 报告《Navidad 2026》：西班牙家庭圣诞礼物平均支出 482.90 欧元（+4.5%），31% 消费者预计在圣诞购物中使用 AI 工具（marketingnews.es、tnrnews.es）✓。
- **AEMET 天气：** 12 月首周高压主导、天气稳定、降水稀少、气温正常或略高于常值、内陆清晨浓雾密集持久（EFE/AEMET 发言人 Rubén del Campo，2026-11-30）——与版内「diciembre empieza estable y algo más cálido de lo normal, según AEMET, con nieblas matinales densas」一致 ✓。
- **降临主日：** 11 月 29 日 / 12 月 6 日 / 12 月 13 日经 `date -d` 核实均为周日 ✓。

### 未核实（记为未核实，非错误）

- TikTok 趋势池数据：#gta6 一周 103.8M、#huelga 96.6M、#mercadona 85.3M 观看量，「GTA 6 Car Wash」模板自 11 月 14 日起——无公开来源可查，亦无反证。
- （其余事实均已按上节核实；选民总数与议会日程本轮已补查，不再列为「沿用核心/KIT」。）

---

## 观察项（非问题，不列入问题清单）

- P1 目录行「Pág. 7 Tres niveles, tres herramientas A2→B2」：标题与徽章间距 3.6 px（第 1 轮已注），目检紧凑但无重叠，文字完整清晰。
- P2 框标题「EL PUENTE, COMUNIDAD A COMUNIDAD」高出框顶 +102.5 px（boxtitle OBSERVE，核心继承，无碰撞）。
- KIT 文档注记（非版缺陷）：KIT §6 仍写「文本导出 18 处」，§10 已更正为 22；§6 的拆分（17 个数字槽 + 5 个标记）与实测（18 + 4）不符，总数 22 正确。（第 1 轮已注；KIT 尚未更新。）
- P5 页中大段留白为短文章所致的版式空白，非缺陷。

---

## 后续步骤

1. 核心侧修问题 1（放大 BREVES 框或缩短 LA RAE 简讯），问题 2（Trinidad 导演）随填数轮一并在 core-es 修。
2. 重新 fan-out 至 11 版，各版重校（含本版重校 + 全部门禁重跑）。
3. 填数轮（TO-FILL 22 处）完成后重跑全部门禁并重校。
4. VOL.8 兑现 W49 读者来信承诺。
