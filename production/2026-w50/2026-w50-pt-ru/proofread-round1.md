# 校对第 1 轮报告 — 2026-w50-pt-ru（葡萄牙语目标 · 俄语读者）

**结论：未定稿**

- 新发现 **2 项**：F1（P2 正文事实错误：12 月 8 日“不是州假日”不成立）、F2（P7 几何缺陷：分隔线横穿图片来源行）。
- 已知待填项确认存在（不列为新发现）：TO-FILL 占位 12 处（A–G，事件在 2026-12-02/06/07，填数轮待填）；R3-n1（《复仇者联盟》上映日 17 日→16 日，P3 + P7 预告均需改）；M9（P4 模拟器数字未定）。
- KIT §3/§4 实测值仍为 TBD/过期（见“KIT 不完整”）。
- 门禁：freeze 8/8 通过；p8 对照干净；occlusion 1 项新 LINEX（即 F2）；boxtitle 0 缺陷；spill 0；print/web 文字层完全一致；P8 答案区最小字号 9.750 pt（恰在 ≥9.75 pt 下限，通过）。

校对员：第 1 轮独立校对（新派、怀疑视角），2026-12-01。校对对象：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-pt-ru/`，print `A-Lucerna-VOL7.pdf`、web `2026-w50-pt-ru.web.pdf`、`.text.md`。未改任何版文件，未跑 lint/insert，未取渲染锁。

---

## 一、新发现

### F1 — P2 正文事实错误：12 月 8 日“不是州假日”不成立

**位置：** P2 正文第 5 段末句：

> «Não é feriado nacional nem estadual: em São Paulo, na capital, em Brasília e em Campo Grande, o dia 8 é dia normal.»

**错误：** 12 月 8 日（Nossa Senhora da Conceição）在 **Amazonas（亚马孙州）和 Maranhão（马拉尼昂州）是全州假日**，因此“nem estadual”（也不是州假日）为假。

**证据（2026-12-01 新鲜核实）：**

- Amazonas：Lei Estadual 1.540/1982、Lei 2.363/1995 规定 12 月 8 日为州假日。
- Maranhão：州假日表（feriados.com.br 2026 年表）列 12 月 8 日为州假日；多家媒体同日报道亦确认“Além do Maranhão e Amazonas, em que a data é feriado em todo o estado”（除马拉尼昂和亚马孙两州全州放假外……）。
- 另有较旧来源将 Piauí、Sergipe 也列为州假日；仅 AM + MA 两州已足以证伪该句，无需采信旧表。

**影响范围：**

- P2 右侧“VOCÊ SABIA?”栏只写“mas não é feriado nacional”（未提“州”），该句本身无误，不用改。
- P1 “A SEMANA, DIA A DIA”栏“Ter 8 — feriado da Conceição em 13 capitais”只陈述 13 个首府放假，未断言排他性，无误。
- 练习 14（«O dia 8 de dezembro é feriado... A. em todo o Brasil · B. só em 13 capitais · C. só em São Paulo»）：答案键 B 仍是三选项中最佳答案，练习可答、键不变；但严格说 B 字面亦不精确（除 13 个首府外，AM/MA 全州及数百个非首府城市亦放假）。修法建议：改 P2 正文句（例如“É feriado municipal em 13 capitais — e feriado estadual no Amazonas e no Maranhão”），练习 14 可保留或由修版轮收紧题干措辞。

**修法方向（供修版轮）：** 重写 P2 该句，承认 AM/MA 州假日；核对 13 个首府名单（已核实与官方名单一致：Aracaju, Belo Horizonte, Boa Vista, Belém, Cuiabá, João Pessoa, Macapá, Maceió, Manaus, Recife, Salvador, São Luís, Teresina）。

### F2 — P7 几何缺陷：分隔线横穿图片来源行

**位置：** P7 “FRASES DA SEMANA”上方分隔线，`p7-lingua.svg` 中：

```xml
<line x1="88" y1="1698" x2="1862" y2="1698" stroke="#46581f" stroke-width="2"/>
```

**现象：** Lusíadas 扉页图下的俄语说明文字排成 3 行，把图片来源行 «Domínio público / Wikimedia Commons» 顶到了分隔线高度，橄榄色横线从该行文字正中穿过，肉眼清晰可见（裁图见 scratch 目录 `p7-linex-crop.png`）。核心版 P7 干净，此为本版新增缺陷。

**门禁佐证：** `tools/occlusion_audit.py`（bundle svg vs core）退出码 1，唯一新 flag：`[LINEX] p7-lingua.svg 'Domínio público / Wikimedia Commons' — later line box [87.0, 1697.0, 1863.0, 1699.0] crosses ink`。核心版 0 flag。

**修法方向（供修版轮）：** 移动分隔线或收紧图注行距/字号，使来源行与分隔线分开；修后重渲染、重跑 occlusion_audit、重目检 P7。

---

## 二、已知待填项（确认存在，不列为新发现）

| 项 | 位置 | 内容 |
|---|---|---|
| TO-FILL A–G（12 处） | P1（2 处）、P4（3 处）、P5（3 处）及 `.text.md` 同位置 | Copa 决赛结果、38 轮结果、阿布扎比 GP 结果、Fuvest 作文题、Unesp 一阶段结果 + 二阶段考点、Spotify Wrapped 日期、CCXP26 闭幕亮点。事件日为 2026-12-02/06/07，截至 2026-12-01 尚未发生，属填数轮待填。 |
| R3-n1 | P3 正文、P7 “A PRÓXIMA SEMANA” | «O filme estreia em 17 de dezembro» / «Quinta, 17: estreiam “Vingadores: Doutor Destino” e “Duna: Parte Três”»。已核实：Avengers: Doomsday 巴西上映为 **周三 2026-12-16**（Disney Brasil）；Dune: Part Three 为周四 2026-12-17（Warner Brasil）。两处均需改，P7 预告行需重排（Avengers 移至周三 16 日）。 |
| M9 | P4 正文 | 模拟器数字（Inter 84,9%、Grêmio 63,9%、Botafogo 39,2%、Mirassol 12,0%；另一模拟器 Inter 90,5%、Botafogo 47,5%、Grêmio 45,3%）以“模型预测”表述，未作事实断言，待定。 |
| core-pt `.text.md` 6 行不符 | 核心版文件 | 导出器 bug，已知，不碰核心。 |

---

## 三、KIT 不完整（非版面缺陷，修版轮须补）

`WEEKLY-KIT.md` §3/§4 的实测值仍为 TBD 或过期，与磁盘实测不符：

| 产物 | KIT 所写 | 实测（2026-12-01） |
|---|---|---|
| print `A-Lucerna-VOL7.pdf` | 大小/SHA 均为 TBD | 13,823,197 B；sha256 `37be94695d7e8e244eedce0554e362cf2220fe1945f01918dc7d8bb47c10a004` |
| web `2026-w50-pt-ru.web.pdf` | 大小/SHA 均为 TBD | 1,315,434 B；sha256 `f01f9115d54171a4fb26055bd903545a07a4b74fb83a968ef3c88bf1330f831b` |
| `.text.md` | 40,350 B | 43,396 B；sha256 `e6f43d14aa983121ae125fb9271aa5cf40bbddd519c23955f26ea067c03bf3eb` |
| P8 最小字号 | TBD | 9.750 pt（实测，见门禁） |

两份 PDF 均为 8 页、1462.5×2025 pt，文字层齐全。

---

## 四、机械门禁（独立重跑，日志见 scratch）

日志目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-ru-round1/`。Python：`/home/hatch/workspace/weekly-git/tools/venv/bin/python`。

| 门禁 | 结果 |
|---|---|
| freeze（core-pt/svg vs bundle/svg） | **通过，8/8 页冻结**。每页增减字符串：p1 +80/−19、p2 +42/−24、p3 +80/−33、p4 +37/−27、p5 +63/−31、p6 +33/−23、p7 +108/−44、p8 +1729/−186。已逐项审计全部删除项：均为说明层（指示语、词汇表、图注、家具、P7 引文注），**无核心正文被删**。新增 CJK 仅 42 个 U+3000 表意空格（俄语家具中 «　» 分隔符），属预期。新增拉丁字符串 272 个为 P8 答案注碎片及俄语词汇表中引用的葡语词，属 fan-out 预期，非核心改动。 |
| `tools/p8.py compare`（核心 vs 本版 P8，共 150 题） | **干净**：核心 150 题、本版 150 题，missing=[]、extra_count=0、keydiff=[]。 |
| `tools/occlusion_audit.py` | 自检通过（6 类全触发、干净对照静默）；退出码 1，**1 项新 flag**，即 F2（P7 LINEX）。核心版 0 flag。 |
| `tools/boxtitle_check.py` | 退出码 0：24 个标题、247 行正文，**0 DEFECT、0 OBSERVE、0 边缘**。 |
| `tools/spill_sweep.py` | 退出码 0：31 个框、78 个候选，**0 SPILL、78 OBSERVE**。 |
| print vs web 文字层 | `pdftotext` 简版与排版版均 **0 行差异**，两份 PDF 文字层完全一致。 |
| P8 最小字号（PyMuPDF，web PDF） | p1 11.625、p2 12.750、p3 11.625、p4 12.750、p5 11.625、p6 12.750、p7 11.625、**p8 9.750 pt**（最大 34.500 pt，1070 个 span）。P8 恰在 SOP §1.1 下限 9.75 pt，**通过**（未低于下限）。 |

---

## 五、核实摘要

### 5.1 练习：150 题逐题重推

题号 1–150 完整无缺（脚本核实）。答案键（P8）与题干逐项一致；第 150 题范文 85 词（严格计数；含独立破折号为 86 个 token），与 KIT 宣称一致。抽查重推要点：

- ex. 9 C «domingo, 27» = 2026-12-27 周日 ✓；ex. 30 C «quarta, 30» = 2026-12-30 周三 ✓；ex. 119 B «20» = 2026-12-20 周日 ✓。
- ex. 56–59 比较级（81 vs 74 mais；24 vs 41 menos；57 vs 55 mais；15 vs 31 menos）✓；ex. 83 B（2026 年最低工资 R$ 1.621）✓；ex. 85 A（+R$ 120）✓；ex. 86 B（7,4%）✓。
- ex. 146 A（决赛 6 日）、ex. 148 A（门票 R$ 189–R$ 798）、ex. 149 A（Muito obrigado）均与正文一致。
- P7 “FRASES DA SEMANA”8 条引文逐字核对正文原文及页码归属（P1、P1、P2、P3、P4、P5、P6、P3）全部一致。

### 5.2 日期/星期：全部用 `date -d` 核实（America/Sao_Paulo）

2026-11-28 周六、11-29 周日、11-30 周一、12-02 周三、12-03 周四、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-12 周六、12-13 周日、12-14 周一、12-15 周二、12-16 周三、12-17 周四、12-18 周五、12-20 周日、12-21 周一、12-25 周五、12-26 周六、12-31 周四；2027-01-03 周日、01-06 周三、01-26 周二、01-27 周三、02-11 周四。**全部与版面日-星期配对一致**，含干扰项。

### 5.3 事实：逐项以公开来源新鲜核实（2026-12-01）

- **Copa 决赛**：Grêmio × Palmeiras，周日 2026-12-06 16h，Mané Garrincha（巴西利亚）；38 届以来首个单场决赛。门票 R$ 189–R$ 798（分档价目表核实；另有一家报 R$ 249–R$ 898，为冲突的二手报道，版面采信分档表）。
- **Libertadores**：Palmeiras 1×0 Estudiantes，Sosa 52'，Centenário（蒙得维的亚），周六 2026-11-28 17h；第 4 冠（1999/2020/2021/2026）。
- **巴甲 37 轮后**：Flamengo 81（冠军，第 10 冠）、Palmeiras 74、Mirassol 44、Botafogo 43、Inter 41、Grêmio 41、Remo 32（降级）、Chapecoense 24（降级）；Flamengo 2×2 Coritiba，周日 2026-11-29，Couto Pereira。38 轮：周三 2026-12-02 21:30，10 场同开；Flamengo × Chapecoense（Maracanã）、Palmeiras × Coritiba（Nubank Parque，名称已核实）、Grêmio × Mirassol（Arena do Grêmio）、Cruzeiro × Internacional（Mineirão）。
- **Corinthians 降级**：已查，**不构成发现**——虽有一家将其（44 分）列入受威胁球队，但版面 4 队框架（Inter、Grêmio、Botafogo、Mirassol）与共识一致；Corinthians 除极端净胜球情形外安全。
- **F1**：Antonelli（Mercedes）2026 年总冠军（墨西哥锁定，卡塔尔站周日 2026-11-29 夺冠）；Bortoleto（Audi）第 14 名、15 分，卡塔尔第 10；Rafael Câmara（Haas）；车队 Haas 31 × Audi 29（第 7 对第 8）；阿布扎比 GP 周日 2026-12-06，Yas Marina。排位赛周六 11h / 正赛周日 10h 为巴西利亚时间换算（当地 18:00/17:00 GST），与 P4 赛程表一致。
- **Fuvest**：二阶段周日 2026-12-06 + 周一 12-07；首日 10 道葡语 + 作文（100 分），次日 12 道专业题（100 分）；入场 12h–13h，时长 4h；考点 2026-11-20 公布；约 31,7 千人（31.681 与 31.682 两数并存，版面“cerca de 31,7 mil”已覆盖）；Fortaleza 首次设考点；专项技能考试 2026-12-08–11；首批录取 2027-01-26；一阶段 2026-11-01，80 道选择题。
- **Unesp**：65,706 考生、5,850 名额、137 个专业、35 个城市；医学 90→105（85 经统考）；一阶段 2026-11-22，90 题；结果 + 二阶段考点 2026-12-07；二阶段 2026-12-13–14，36 道论述 + 作文；最终结果 2027-01-27。
- **CCXP26**：2026-12-03–06，São Paulo Expo；《指环王》25 周年专场周五 12-04；Stallone + Samuel L. Jackson 周六 12-05；周六票售罄；Marta 专场周日 12-06 15h15，Palco Thunder，内容含 Avenida Brasil 2 + 2027 女足世界杯 + Marta 传记片——版面“Marta, com o painel da Copa do Mundo Feminina, no domingo, 6”准确。
- **Spotify Wrapped 2026**：截至 2026-12-01 无官方日期；媒体押注周三 2026-12-02；自 2021 年起固定周三发布；统计期 1 月 1 日至 11 月中旬。版面表述准确。
- **2027 最低工资**：PLOA 2027（PLN 24/2026）拟 R$ 1.741，2026-08-31 送交国会；INPC 4.93% × 2025 年 PIB 2.3%，**乘法**正确（1621 × 1.0493 × 1.023 = 1740.04 → R$ 1.741；若相加得 R$ 1.739）；正式值须由总统令确定，通常 12 月发布，2027-01-01 生效。
- **13 薪**：第二期截至周五 2026-12-18（法定截止 12-20 为周日）；第一期周一 2026-11-30，无扣款；第二期扣 INSS 7.5–14%；13 薪 IR 免税至 R$ 5,000（Lei 15.270/2025）；INSS 退休人员预付 2026-04-24–05-08 及 05-25–06-08（“de abril a junho”✓）；4 月后开始领取者一次性发放 2026-11-24–12-07（版面“a partir de maio”与“depois de abril”边界一致）。
- **12 月 8 日首府名单**：13 个首府与官方名单逐字一致（见 F1）；非全国假日；放假城市银行关门。
- **圣保罗学校**：州立网最后上课日周五 2026-12-18，假期 12-19–31，返校周四 2027-02-11（Resolução Seduc 80）；市立首府至 2026-12-22。
- **Ibirapuera 圣诞树**：57 米、20 万+ LED，点灯周六 2026-12-05 19h，入口 9–10 号，展期至 2027-01-03，Marvel Avengers 主题、内部参观；Villa-Lobos 55 米；Natal Iluminado 2026-11-27 开幕（Praça da Sé），Viaduto do Chá 23 米树、Praça do Patriarca 溜冰场、Viaduto Santa Ifigênia 灯光隧道，至 2027-01-06。
- **Amadeo 电影**：周四 2026-12-03，2D，无 AI，104 分钟，第 50 届圣保罗影展，世界首映 2026 年 6 月上海（第 28 届 SIFF），剧情为 Amadeo 比欧洲人更早发明相机。
- **里约跨年**：周四 2026-12-31，Copacabana，13 个舞台、70+ 演出（Riotur，2026-11-19）。
- **Encontro de Natal**：周六 2026-12-26，Palco Rio，Copacabana，免费，Zeca Pagodinho + Alcione + Jorge Aragão，“O Maior Encontro do Samba”巡演（Riotur）。
- **Enem 补考**：周二 2026-12-15 + 周三 12-16（Inep）。
- **夏至**：周一 2026-12-21 17:50（巴西利亚时间），南半球最长白昼。
- **将临期主日**：2026-11-29（第 1）、12-06（第 2）、12-13（第 3，粉红蜡烛）、12-20（第 4）；3 紫 + 1 粉 ✓。

### 5.4 目检：8 页逐版看图

P1–P8 逐版目检（1950×2700 原图缩至 975×1350）。P1、P2、P3、P4、P5、P6、P8 未见溢出/重叠/错位/裁切问题；P3 Honthorst 图裁切正常，P6 柱状图正常，P8 图片（Rua 25 de Março，Antonio Ferrigno 1894）及图注正常。**P7 仅 F2 一处缺陷**（分隔线横穿来源行）。另注：P7 “CARTAS DOS LEITORES”栏明示为编辑部示例（非真实来信），属透明标注，非缺陷。

### 5.5 `.text.md` 与 PDF 文字层逐行对照

- 方法：按页切分 `.text.md`（`## Página N`），与 `pdftotext -raw` 逐页 token 对齐（`-layout` 因多栏交错不适用）；全部 24 处可疑差异逐项裁决。
- 结果：**无真实内容出入**。差异全部属于结构层：家具（刊头/页脚/页码）、栏目标题大小写、级别徽章（A2/B1/B2）、练习旁“Заполни”指示词、P8 答案键的俄语逐条注释排版、序数词提取形式（«13º»→«13o»）、填空下划线。被 flag 的片段（如 P4 匹配选项 «b. a queda para a Série B»、P8 «Em 2027, o mínimo será R$ 1.741»、P7 练习 101–112 题干）均已在 PDF 对应页逐字找回；P8 答案编号 113–150 在文字层中 38 个全在。
- 逐页 token 对齐率（-raw）：P1 0.875、P2 0.923、P3 0.909、P4 0.925、P5 0.936、P6 0.930、P7 0.777、P8 0.656；P7/P8 偏低为顺序/格式伪影（P7 练习与 FRASES 在原始流中的顺序、P8 答案键多栏重排），内容本身无缺失。
- 其余一致性：俄语页脚 «A Lucerna ПОРТУГАЛЬСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.7 ТЕКСТЫ НА ПОРТУГАЛЬСКОМ ОБЪЯСНЕНИЯ НА РУССКОМ» 8 页全有；«Страница N из 8» 1–8 正确；无葡语说明残留（grep «As respostas estão na página 8»/«Complete com o verbo» = 0）；«Пояснение» ×5（P2–P6）；«ты» 称谓 11 处；P8 G 节俄语指示语只出现在答案键、不泄题；ABSTRACT.txt（俄语单行、无 ASCII 双引号，含刊名/目标语/A2–B2/150 题）符合 SOP §9 形态。`tables.py furniture ru --target pt --week 2026-W50` 报错“no established furniture column for native 'ru'”（已建：_note, de, es, fr, it, nl, pt）——工具缺口，字符串为手工推导；`tables.py vol 2026-W50` → vol 7。

---

## 六、修版轮待办（供编排）

1. **F1**：重写 P2 正文“nem estadual”句，承认 AM/MA 州假日；视情况收紧练习 14 题干。
2. **F2**：P7 分隔线/图注避让，修后重渲染、重跑 occlusion_audit、重目检 P7。
3. **填数轮**：TO-FILL A–G（事件 2026-12-02/06/07）；R3-n1 两处改 17 日→16 日（P3 正文 + P7 预告行重排）；M9 模拟器数字。
4. **KIT**：补填 §3/§4 实测值（尺寸、SHA、P8 最小字号 9.750 pt、门禁结果）。
5. 修后须再跑一轮校对（F1/F2 修复 + 填数内容均须复核），本轮结论不变：**未定稿**。
