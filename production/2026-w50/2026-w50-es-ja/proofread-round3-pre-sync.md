# 校对报告 · 第 3 轮 — W50 es-ja（La Lucerna VOL.7，西班牙语 × 日语读者版）

- **刊期**：2026-W50，2026 年 12 月 7 日（周一）– 12 月 13 日（周日）
- **核对对象**：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-es-ja/`（渲染成品，C-1 同步 B 组产物）
- **校对员**：独立校对员，第 3 轮
- **日期**：2026 年 12 月 1 日
- **依据**：本地 SOP.md（commit 1462daca；git fetch 失败、隧道断，以本地 SOP 为准；§8 校对闭环、附则一几何审计、附则二工具化、§1.1 视觉规范、§5 题量）。VOL 7。
- **方法声明**：第 2 轮报告（`proofread-round2.md`）是 C-1 同步前的旧版结论，本轮未采信其结论，从头全量重做：150 题逐题重推、全部日期星期核实、事实外部核实、8 卡逐张目检、全部机械门禁独立重跑（含 `boxtitle_check.py`，每轮必跑）。只读核查，未改任何版文件，未运行 `insert.py`、`lint --write`，未 `git add/commit/push`，未直接 import 本版 `content*.py`。Python 一律 `tools/venv/bin/python`。

## 结论：未定稿

**发现 3 个问题（D1–D3），按 SOP §8：任何问题 → 改构建源码 → 整期重渲染 → 从头再做一轮全量校对；直到一整轮全量校对零问题才算定稿。**

| 编号 | 位置 | 问题 | 性质 |
|---|---|---|---|
| D1 | P5 TIKTOK EN CIFRAS 框 | 日语注行尾「日）」超出奶油框右缘 +12.4 px，落在白纸上 | 回归（core 为 −18.0 px） |
| D2 | P7 ERRORES TÍPICOS 标题 | 标题末字「い」半个字超出奶油框右缘 +8.7 px | 回归（core 为 −22.0 px） |
| D3 | P3 正文 | 「el wéstern «Trinidad», de Paz Vega」——导演归属错误；实际导演为 Laura Alvea 与 José F. Ortuño，Paz Vega 是演员 | 事实错误（core 文本，见 P3 印刷页） |

## 核对对象（SHA-256 全值，2026-12-01 实测）

| 产物 | SHA-256 | 大小 | 时间 |
|---|---|---|---|
| print PDF `La-Lucerna-VOL7-es-ja.pdf` | `7aa724afd070e00a274fdc62055bfd2f33ba37caa12d7ecf72ec24ccb69aadbf` | 7,268,333 B | 08:32 |
| web PDF `La-Lucerna-VOL7-es-ja-web.pdf` | `859bfd30710c1842c84df7a3488b883597e2f547ae4e741eeafb6a524eeea6e2` | 867,043 B | 08:34 |
| `.text.md` `2026-w50-es-ja.text.md` | `b124e806df6c1310934b3971c08775d00e3e9ba425604322259f0e83efd2cb9f` | 49,340 B | 08:34 |
| `ABSTRACT.txt` | `b90956640241cefc916a65b2d7624da8d6dab5e563f42b31aaee0e1a6f7ede24` | 264 B | 11-30 15:45 |

四者与任务给定值及 KIT §9 完全一致。SYNC-LOG（`hidden_files/w50/scratch-es-c1-sync-B/SYNC-LOG.md`）与 KIT 已更新。

## C-1 同步验证（两处「del 15 al 17」三侧落地）

- 旧串「el 16 y el 17」：8 张 SVG、`.text.md`、`registry.json`、print 与 web 文字层均为 **0 命中**。
- 新串「del 15 al 17」：
  - P4 正文：「Los dieciseisavos son del 15 al 17 de diciembre」——P4 SVG 1 命中、`.text.md` 1 命中、print/web 文字层各 1 命中。
  - P1 BREVES 栏：因换行拆为「del 15 al / 17.」——print 文字层第 219–220 行 "Los dieciseisavos, del 15 al / 17. (Página 4)"，`.text.md` 第 164–165 行，位置与 core fix1 一致。
- TO-FILL：共 22 处，分布 P1 7 / P4 3 / P6 12；SVG、`.text.md`、print 与 web 文字层四侧完全一致。
- print 与 web 的 `pdftotext` 输出逐字节相同（50,416 B/份）；按页多重集比较 8/8 页完全一致（第 2 轮的 50,418 B 为 C-1 同步前数值）。

## Q75 验证（jugar 完好）

- P8 答案「75. jugar — dejar de + 不定詞」：P8 SVG 1 命中、`.text.md` 1 命中、print/web 文字层各 1 命中。
- 「jugando」：8 张 SVG、`.text.md`、`registry.json`、print 与 web 文字层均为 **0 命中**。
- Registry Q75：`{'n': 75, 'page': 5, 'level': 'B1', 'type': '文の完成', 'key': 'jugar', 'note': 'dejar de + 不定詞'}`。
- P5 练习 C 栏桥接提示「ただし dejar de の後は不定詞。」与答案一致。

## 机械门禁（全部独立重跑，日志见 scratch 目录）

工作文件：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-ja-proof3/`

| 门禁 | 工具 / 命令 | 结果 |
|---|---|---|
| freeze diff（版 vs core-es/svg） | `freeze.py diff` | rc=0。新增 CJK 3,240 字（日语讲解层），新增拉丁串 89 条，均与 KIT 一致。≥40 字被删串仅 1 条：P8「57. muchísimos — muchísimos aficionados 」，为重分行片段，完整答案在本版 P8 与 print 文字层中均在。无其他长西语删除。 |
| freeze baseline（core 重建） | `freeze.py baseline` | rc=0，8/8 SVG 逐字节相同，core 完整性未变。 |
| P8 提取 | `p8.py extract --total 150` | **150/150**，题号 1–150 连续，无缺号、无重号。 |
| P8 对比 core vs 本版 | `p8.py compare` | CLEAN，missing=[]、extra_count=0、uncertain=[]；keydiff=[137, 138]（翻译题，key 即译文句本身，工具说明为信息性）。 |
| 几何遮挡审计 | `occlusion_audit.py` | 自检通过（6 类 planted 缺陷全部触发、干净对照全部静默）；**0 flags**。 |
| 框标题检查 | `boxtitle_check.py` | rc=1：**2 DEFECT + 1 OBSERVE**（见 D1、D2、O1）。第 1、2 轮均未跑此工具（两份报告 0 次提及），故漏检。 |
| `.text.md` 重导出 | sync-B `extract_text2_syncB.py`（只读，SVG_DIR → scratch OUT） | 与交付文件逐字节相同（2,200 行）。 |
| Registry vs P8 key | 对照 | 仅 Q150 不同：registry key「（自由記述、模範文は下）」vs P8「✓」，为既定作文题惯例。级别 A2 47 / B1 75 / B2 28；按页 P1 10、P2 18、P3 18、P4 18、P5 18、P6 18、P7 12、P8 38；题型与 KIT 一致。 |
| P8 最小字号 | PyMuPDF，print PDF | 10.125 pt（891 spans），高于 SOP §1.1 下限 9.75 pt。PDF 8 页，1462.5 × 2025 pt。 |
| 页脚 | 全 8 张 SVG | 「スペイン語週刊」8/8；VOL.7 8/8（P1 ×2，其余 ×1）。 |
| print/web 文字层 | PyMuPDF 逐页多重集比较 | 8/8 页完全一致。 |

## 150 题逐题重推（摘要）

全文 `.text.md`（2,200 行）通读，150 题答案全部从正文重新推导，**全部正确**。分层抽查要点：

- P1（Q1–10，A2/B1）：Q1 正式集计 12 月 4–7 日；Q2 新议会 12 月 23 日成立；Q3 当选宣告 12 月 8–16 日；Q4 El Gordo 抽签周二 12 月 22 日；Q5 350 席；Q6 绝对多数 176 席；Q7 正式集计 12 月 4–7 日；Q8 当选宣告 12 月 8 日起；Q9 新议会 12 月 23 日成立；Q10 El Gordo 周二 12 月 22 日。均与正文一致。
- P2（Q11–28，A2/B1）：日期填空（7 日、8 日、3 日、31 日、12 月）与现在完成形（he votado / has viajado / hemos visto / ha encendido / han comprado）均与正文一致；Q21–24 理解题（9 地区 + 梅利利亚休假；8 日全国休假；连休 4 天；马德里灯饰 11 月 21 日点亮）正确；Q25–28 词义配对（puente=连休、festivo=节日、Inmaculada=无原罪节、trasladar=挪动）正确。
- P3（Q29–46，A2/B1）：Q29–33 正误判断（第三支蜡烛 12 月 13 日点亮 ✓；El Gordo 抽签 12 月 13 日 ✗；RAE 12 月 3 日投票 ✓；新词典 12 月 3 日发布 ✗；12 月 8 日多数家庭摆 belén ✓）正确；Q34–38 填空（vela / belén / décimo / sillón / «En nombre de otro»）正确；Q39–40（Teatro Real / 99,990 条）正确；Q41 院长连任需三分之二票（C. dos tercios）正确；**Q42 选项 A. viernes 11 / B. viernes 4 / C. martes 22，key B = viernes 4（12 月 4 日周五），与 P8 注「12月4日（金）に公開」一致**——第 2 轮报告写「《Trinidad》周五 11 日上映」是第 2 轮的笔误，本版无错；Q43–46 造句/改写正确。
- P4（Q47–64，B1）：Q47–51 理解题（J16 12 月 11–14 日；巴萨客战马拉加 18:30；皇马–奥萨苏纳周日 21:00；欧冠 J6 12 月 8–9 日；国王杯 R2 12 月 1–3 日）正确；Q52–55 词义（jornada=节、fase liga=联赛阶段、eliminatoria=淘汰赛、pleno=全胜）正确；Q56 比较级（más importante）正确；Q57–62 现在完成形（muchísimos aficionados / peor / mejor / ha sumado / ha ganado / ha empezado）正确；Q63–64 改写（enfrentar / terminar）正确。
- P5（Q65–82，B1）：Q65–69 理解题（#gta6 一周 103.8M；GTA VI 11 月 19 日发售；Rosalía 唱 «Candy»；Cocoteo FM 由 Bad Bunny 与 RaiNao 推出；12 月是考试季）正确；Q70–78 填空（emisora / canción / plantilla / exámenes / puente / cantando / viajando / estudiar）正确；Q79–82 正误判断（#gta6 西班牙 TikTok 第一 ✓；Judeline 唱 «Candy» ✗；12 月是考试季 ✓；«GTA 6 Car Wash» 是赛车游戏 ✗）正确。**Q75 答案 jugar（dejar de + 不定詞），jugando 0 命中，见上。**
- P6（Q83–100，B2）：Q83–88 图表题（绝对多数 176 席；国会 350 席；无多数须 pactar；正式集计 4 天；11 月 29 日→12 月 23 日 24 天；La Lucerna 只发官方数据）正确；Q89–96 理解题（集计 11 月 29 日 20:00 开始；席位按省分配；进入分配至少 3%；29 日夜结果为 provisional；18:00 投票率 68.2%；比 2023 年高约 15 点；12 月初天气稳定有雾；当选宣告 12 月 8–16 日）正确；Q97–100 填空（escrutinio / escaños / mayoría / pacto）正确。注：Q97 题干「El ___ en las mesas empieza a las 20:00」在 P6 卡片 D 栏清晰可见，key escrutinio。
- P7（Q101–112，A2/B1/B2）：现在完成形（he votado / has viajado / hemos visto / visto）正确；Q105–108 填空（belén / villancico / alumbrado / caseta）正确；Q109–112（human / mogging / arancel / 12 月 1 日）正确。
- P8（Q113–150，A2/B1/B2）：Q113–120 完成时填空、Q121–124 综合选择、Q125–128 选择、Q129–132 阅读理解（Lucía 与 Diego 情境）、Q133–136 造句、Q137–140 翻译、Q141–144 词义配对（escrutinio=集计、escaño=议席、mayoría=多数、pacto=合意）、Q145–149 市场对话、Q150 作文，全部重推正确。Q140「どの議席も数えられなければならない」→「Cada escaño tiene que contar」为可接受的 B2 练习译法（第 1、2 轮已接受，本轮维持）。
- 作文范文：逐词重数 **99 词**，与印刷标注「99語」一致。

## 日期 / 星期核实（TZ Europe/Madrid，`date` 实测）

2026-11-16 周一、11-18 周三、11-19 周四、11-21 周六、11-25 周三、11-26 周四、11-27 周五、11-29 周日、11-30 周一、12-01 周二、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-16 周三、12-17 周四、12-22 周二、12-23 周三。**正文全部星期表述与实测一致。**
算术复核：35,958,711 + 2,769,645 = 38,728,356 ✓；400,000 − 20%×(400,000−40,000) = 328,000 ✓；350 = 176 + 174 ✓；11 月 29 日 → 12 月 23 日 = 24 天 ✓；12 月 4–7 日 = 4 天 ✓；12 月 5–8 日连休 = 4 天 ✓；68.2% ≈ 53.2% + 15 点 ✓。

## 事实外部核实（2026-12-01 网上检索，来源见注）

- **29-N 大选（本期主线）**：11 月 29 日提前大选属实；18:00 投票率 68.15%（Interior 数据；另一报道 68.02%）——正文「68,2%」在四舍五入范围内；「比 2023 年同期高近 15 点」属实（elriu.cat：casi 15 puntos más que en 2023，民主史上 18:00 最高）；Sánchez 致电 Feijóo 祝贺胜利属实（El Español、Okdiario 等多家报道）；PP 约 132–134 席、PSOE 约 115–116 席、Vox 52 席。正文将最终结果留作 TO-FILL（正式集计 12 月 4–7 日），未编造数字，处理正确。人口普查 38,728,356 人（境内 35,958,711 + 境外 2,769,645）与「censo 38,6 millones」一致。
- **GTA VI**：2026 年 11 月 19 日（周四）发售，Rockstar 官方；Cocoteo FM 为 2026 年 10 月 8 日公布的六个电台之一。
- **RAE**：第 24 版《西班牙语词典》2026 年 10 月 30 日（周五）发布，99,990 条目、约 209,000 义项，Muñoz Machado 主持（rae.es）；院长投票 12 月 3 日（周四）闭门全体会议，连任第三任期需三分之二票，未达则下周（12 月 10 日周四）启动新程序；Grijelmo 12 月 13 日就任席位。
- **El Gordo 2026**：12 月 22 日（周二），Teatro Real，奖金总额 2,870M 欧元，205 个 series，décimo 20 欧元，Gordo 400,000 欧元，扣税后 328,000 欧元（40,000 欧元以上部分征 20%），100,000 个号码，1,807 个奖球，全部球为新球。
- **LaLiga J16（12 月 11–14 日）**：10 场比赛及开球时间全部核实——Elche–Sevilla 周五 21:00；Levante–Alavés、Villarreal–Rayo、Málaga–Barcelona 18:30、Betis–Racing 周六；Atlético–Valencia 14:00、Deportivo–Athletic 16:15、Real Sociedad–Getafe 18:30、Real Madrid–Osasuna 21:00 周日；Espanyol–Celta 周一 21:00。
- **欧冠 J6**：Villarreal–Sabah 12 月 8 日（周二）18:45、Barcelona–Man City 周二 21:00、Real Betis–Como 12 月 9 日（周三）18:45、Arsenal–Real Madrid 周三 21:00、PSV–Atlético 周三 21:00（UEFA 官方赛程）；J5 后积分榜：Real Madrid 15 分第一（5 战全胜）、Barcelona 12 分第四——与正文完全一致。
- **国王杯 R2**：12 月 1–3 日，28 场单场淘汰；Sestao River–Villarreal 12 月 2 日（周三）21:00；R32（dieciseisavos）12 月 15–17 日（RFEF 官方）——确认 C-1 修正；四支超级杯球队（Real Madrid、Barcelona、Atlético、Real Sociedad）自 R32 加入。
- **马德里圣诞灯饰**：11 月 21 日（周六）19:00 点亮，Cibeles；Sol 圣诞树约 37 米；Cibeles 冷杉 22.2 米；>1,400 万 LED 灯泡、>250 个地点。
- **Belén 与市场**：Comunidad de Madrid Belén（Real Casa de Correos）11 月 26 日–1 月 6 日，>500 个人物，约 130 m²（实测 128 m²，「casi 130」无误）；Palacio Real Belén 12 月 4 日–1 月 10 日；Plaza Mayor 市场 11 月 27 日–12 月 31 日。
- **年度词汇**：Cambridge「human」11 月 18 日；Collins「mogging」11 月 3 日；Dictionary.com「maxxing」10 月 25 日；Oxford 候选 doomerism / microdrama / post-literate / slopaganda，12 月 1 日公布；FundéuRAE 2025 年度词「arancel」2025 年 12 月 17 日公布。
- **电影**：《Dune》+《Dune: Part Two》重映 12 月 4 日；《Ray Gunn》12 月 4 日；《Noche de paz 2》12 月 4 日；《Trinidad》12 月 4 日；《En nombre de otro》（Oriol Paulo）12 月 11 日；《Jasmine & Jambo》12 月 11 日。——但 **《Trinidad》的导演归属有误，见 D3**。
- **无法独立核实（本刊自有情景 / 趋势池数据）**：TikTok 标签浏览量（#gta6 103.8M、#huelga 96.6M、#mercadona 85.3M）；圣诞消费均值 482.90 欧元、31% 家庭使用 AI 工具。均未发现与可查信息矛盾之处，不作缺陷处理。

## 日语讲解层检查（无西语 / 中文残留）

- 中文独有字「为说这那们吗呢吧啊呀哪怎跟让」：0 命中。
- 共享汉字：学 ×1（「学生はもう勉強モード」）、法 ×3（「接続法」「憲法記念日」×2）——均为普通日语用法，非中文残留。
- 出现在带假名行中的西语词均为正当内容：术语注音（`el puente = 連休`、`trasladar = 振り替える` 等）、例句引用、专有名词（GTA VI、TikTok、Rosalía、Judeline、Bb trickz、mogging、maxxing、arancel）及语法说明（`cuando の後ろの未来は接続法。`、`puente は男性名詞。`）。
- ABSTRACT.txt：一行日语，无 ASCII 双引号，提及刊名、刊期、150 問、A2–B2、连休、El Gordo、LaLiga J16、欧冠、GTA VI，与 KIT §9 一致。

## 8 卡逐张目检（cards/p1–p8，整版）

- **P1**：干净。无溢出、无重叠。BREVES 栏 C-1 修正「del 15 al 17」可见；页脚正确。左栏中部留白为 core 既有版式。
- **P2**：D3 观察项（O1）整版可见；其余干净，Q11–28 无截断。
- **P3**：干净，Teatro Real 1853 年 Charles Clifford 照片 + 公共领域署名正确；**D3 的错误句在印刷页上清晰可见**。
- **P4**：干净。C-1 修正「Los dieciseisavos son del 15 al 17 de diciembre」可见；J16 赛程表对齐；Q50 选项 C「16 y 17」为干扰项（欧冠 J6 为 8 y 9），无误。
- **P5**：**D1 在整版上可见**（TIKTOK EN CIFRAS 框内「日）」出框）；Q75 题干及桥接提示可见；其余干净。
- **P6**：干净。350 席条形图（176/174）、1/4/24 天条形图对齐；时间线框正确；Q97 题干在 D 栏清晰。
- **P7**：**D2 在整版上可见**（ERRORES TÍPICOS 标题末字「い」出框）；8 句「本周金句」与所标页码（1/1/2/2/3/4/5/6）逐句核对原文，一字不差；读者来信（Marta 示例 + 编辑注）完整。
- **P8**：干净。150 题答案全部印出，作文范文 99 词，白天鹅羽毛笔图片 + 公共领域署名正确；Q75 答案可见。

## 问题清单（3 项，全部阻塞定稿）

### D1 — P5 正文框溢出（回归）

- **位置**：P5「TIKTOK EN CIFRAS　数字で見る」奶油框，末条「14 — de noviembre, primera plantilla de «GTA 6 Car Wash»（「GTA 6 Car Wash」の最初のテンプレートは11月14日）」。
- **证据**：`boxtitle_check.py` 判定 DEFECT；框 [538.5, 307.0, 422.5, 482.2]（右缘 961.0），墨迹右缘 973.4，**+12.4 px**。core 同框为 −18.0 px（框内），故为本版回归。目检：`scratch-es-ja-proof3/crop-p5-defect.png`（放大）与 `crop-p5-box.png`（整框）均可见「日）」落在白纸上；P5 整版卡片上亦可见。
- **修复指向**：ja fan-out 映射（P5 该框的日语注过长）——缩短注文或改行，须使墨迹回到框内；修后重渲染全版并重跑 `boxtitle_check.py`。

### D2 — P7 标题溢出（回归）

- **位置**：P7 右栏「ERRORES TÍPICOS　よくある間違い」奶油框标题。
- **证据**：`boxtitle_check.py` 判定 DEFECT；框 [1439.5, 441.4, 422.5, 622.6]（右缘 1862.0），墨迹右缘 1870.7，**+8.7 px**。core 同框为 −22.0 px（框内），故为本版回归。目检：`scratch-es-ja-proof3/crop-p7-defect.png`（放大）与 `crop-p7-box.png`（整框）均可见末字「い」半个字出框；P7 整版卡片上亦可见。
- **修复指向**：ja fan-out 映射（P7 该标题的日语注过长）——缩短标题注文或缩小字号，须使墨迹回到框内；修后重渲染全版并重跑 `boxtitle_check.py`。

### D3 — P3 正文事实错误：«Trinidad» 导演归属

- **位置**：P3 正文第二栏：「Y en el cine, el puente trae estrenos españoles: el viernes 4 se reestrenan «Dune» y «Dune: Parte Dos» y llegan «Ray Gunn», «Noche de paz 2» y el wéstern «Trinidad», de Paz Vega.」
- **证据**：四家独立来源一致——donporque.com、audiovisual451.com、cineconn.es、cinemagavia.es、Kinepolis：**《Trinidad》导演为 Laura Alvea 与 José F. Ortuño；Paz Vega 参演（饰 Trinidad 的母亲）**。12 月 4 日上映日期正确，Q42（key B = viernes 4）不受影响。
- **性质**：core 文本错误——core-es 的 `svg/p3-cultura.svg` 同样含有「Trinidad», de Paz Vega」，且正文用「de + 人名」表导演的用法在同段一致（「«En nombre de otro», de Oriol Paulo」正确），读者必然理解为 Paz Vega 执导。
- **修复指向**：改 **core-es** P3 文本（改为「el wéstern «Trinidad», de Laura Alvea y José F. Ortuño」或删去归属），重渲染 core 后向全部 es 读者版重新 fan-out；本版须随 core 重出。仅改本版而不改 core 会留下同错的其他 es 版。

## 非阻塞观察（不构成定稿障碍）

- **O1 — P2 标题行溢出（继承，非回归）**：标题「EL PUENTE, COMUNIDAD A COMUNIDAD　地域ごとの休み一覧」超出奶油框；西语部分溢出 +102.5 px，core 完全相同（`core_over`=102.5），按 STRADDLE 规则为 OBSERVE。日语注本身整体位于框外（x=1063.9 起，框右缘 961.0），但 core 的中文注「各地放假一览」同样位于框外同一位置（core P2 卡片已核对），属同一继承问题；日语注比 core 中文注向右多延约 50 px（墨迹至 1293.9），未触及页边、未与邻栏（下一框起于 x=1439.5）重叠。`boxtitle_check.py` 未报出它，因其 `inside` 筛选要求元素 x 起点在框内——工具盲点，已用工具自带 `parse_page` 做同行补充扫描确认仅此一处真阳性（另 5 处 P6 命中为邻栏自有框内容，目检确认）。建议 core 侧另行处理 P2 标题行，本版不因此阻塞。
- **O2 — 版面留白**：P1 左栏中部、P2 第 2–3 栏中部、P3 第 2 栏中部、P5 第 2–3 栏中部、P7 第 1–3 栏中部存在较大空白，为 core 既有版式，第 1、2 轮已记录，非缺陷。
- **O3 — 日期表述的两处次要来源分歧**：Cambridge「human」多数来源 11 月 18 日（正文所用），一则次要来源 11 月 17 日；Dictionary.com「maxxing」来源分 10 月 25 日（正文所用）与 10 月 26 日。均属时区/发布时间差，不作缺陷。
- **O4 — Q140 译法**：判断调用，已接受（见 150 题摘要）。
- **O5 — 第 2 轮报告笔误**：第 2 轮将 Q42 写为「《Trinidad》周五 11 日上映」；实际选项为 A. viernes 11 / B. viernes 4 / C. martes 22，key B = viernes 4，P8 注正确。**本版无错**，仅记于此以免后轮沿用。

## 结论

**未定稿。3 个问题：D1（P5 框溢出 +12.4 px）、D2（P7 标题溢出 +8.7 px）、D3（P3 «Trinidad» 导演归属错误）。**

修复路径：D1、D2 改 ja fan-out 映射后重渲染本版；D3 改 core-es P3 文本后重渲染 core 并向全部 es 读者版重新 fan-out。全部修完后整期重渲染，按 SOP §8 从头再做一轮全量校对（含 `boxtitle_check.py` 每轮必跑），一整轮零问题方可定稿。

---
*工作文件（门禁日志、JSON、重导出文本、裁切图）：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-ja-proof3/`*
