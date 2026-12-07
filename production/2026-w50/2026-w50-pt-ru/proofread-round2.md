# 校对第 2 轮报告 — 2026-w50-pt-ru（葡萄牙语目标 · 俄语读者）

**结论：未定稿**

- fix1 的 F1 + F2 **四层重验全部通过**（源码 → SVG → .text.md → PDF 文字层），无残留、无漂移。
- 本轮**无新发现**：150 题逐题重推全过，日期全过，事实新鲜核查全过，8 版逐版看图干净，机械门禁全绿，双语层审计全过。
- 仍不能定稿，原因全部是 round1 已列、fix1 未动的已知待办：**R3-n1**（《复仇者联盟》上映日 17 日→16 日，P3 + P7 两处仍错）、**TO-FILL A–G**（12 处占位，事件在 2026-12-02/06/07，截至本轮仍未发生）、**M9**（P4 模拟器数字未定）。三项列于文末“问题清单”。

校对员：第 2 轮独立校对，2026-12-02（02:21–08:00 EST）。校对对象：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-pt-ru/`，fix1 第 7 轮重渲染后的新产物。未改任何版文件，未跑 lint/insert，未取渲染锁，未 import 任何 `content*.py`。日志目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-ru-round2/`。Python：一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`。

---

## 一、三产物 SHA 核实（与任务所给逐项一致）

| 产物 | 大小 | sha256 |
|---|---|---|
| print `A-Lucerna-VOL7.pdf` | 13,823,230 B · 8 页 · 1462.5×2025 pt | `086a5291b669c5103c92ca8c6644550c36bbc2a3ee2b7b92b14556d5cb08f273` |
| web `2026-w50-pt-ru.web.pdf` | 1,315,433 B · 8 页 · 1462.5×2025 pt | `5641a0e1dbe3d325d118b14229886559900d349069fb9faca50d31e617fb4fd8` |
| `.text.md` | 43,449 B · 397 blocks · 150 题 | `0ddf86eb625309fbdfea0d58bd579e7bce1725c0a04e8e70497cbf2e12095c2e` |

KIT §3/§4 所写尺寸与 SHA 与实测一致（print/web/`.text.md`、文字层 56,279 B 均对上）。

---

## 二、fix1 四层重验（全部通过）

### F1 — P2 正文 2 州句（`content12.py:169`）

| 层 | 核实方法 | 结果 |
|---|---|---|
| 源码 | `content12.py:169` | «mas é feriado estadual no Amazonas e no Maranhão.» ✓ |
| SVG | `svg/p2-vida.svg` 文本节点拼接后检索 | 2 州句在；4 州写法（«no Piauí e em Sergipe»）不在 ✓ |
| `.text.md` | 全文检索 | 2 州句在；Piauí/Sergipe 0 提及 ✓ |
| PDF 文字层 | print + web `pdftotext` 空白归一化后检索 | 2 州句在；Piauí/Sergipe 各 0 提及 ✓ |

- 13 个首府名单（Aracaju, Belo Horizonte, Boa Vista, Belém, Cuiabá, João Pessoa, Macapá, Maceió, Manaus, Recife, Salvador, São Luís, Teresina）与多家 2026-12-02 新鲜来源逐字一致；“仅 AM + MA 两州为州假日”亦由新鲜来源确认（financeone：«São dois estados, apenas» — Amazonas 与 Maranhão；另见 §5.3）。
- 练习 14 题干 «Nas capitais, o dia 8 de dezembro é feriado...»（键 B）在源码、SVG、`.text.md`、PDF 四层一致；P8 答案注已同步为俄语 «Среди столиц праздник только в 13 из них; национальным праздником он не является.»（SVG 内检索到）；练习 23（13 首府）未动，仍真。
- Piauí/Sergipe 在**版内**（content*.py、SVG、`.text.md`、两份 PDF）0 提及；仅存于 `FIX1-LOG.md` 与 `proofread-round1.md` 的日志叙述中，非版面内容。

### F2 — P7 分隔线（`content7.py:114`）

| 层 | 核实方法 | 结果 |
|---|---|---|
| 源码 | `content7.py:114` | `fy = max(1760, ly + lh + 36)` ✓ |
| SVG | `svg/p7-lingua.svg` | 分隔线 `y1="1746"`；旧 `y1="1698"` 已无 ✓ |
| 机械门禁 | `tools/occlusion_audit.py`（自检通过） | 0 flags；core 0；NEW vs core: 0 ✓ |
| 目检 | P7 整版（100 dpi）+ 分隔线区 200 dpi 裁图 `p7-divider-crop2.png` | «Domínio público / Wikimedia Commons» 行干净完整，其下留白，分隔线在其下约 36 pt 处，无任何横穿 ✓ |

---

## 三、机械门禁（独立重跑，日志见 scratch）

| 门禁 | 结果 |
|---|---|
| `tools/freeze.py baseline`（core-pt） | **8/8 OK**，core SVG 完整性复核通过（重跑后 core 未变） |
| `tools/freeze.py diff`（core vs 本版） | rc=0；p1 +80/−19、p2 +51/−31、p3 +80/−33、p4 +37/−27、p5 +63/−31、p6 +33/−23、p7 +108/−44、p8 +1733/−186；新增 CJK 42 个（全为 U+3000）；新增拉丁字符串 281；与 fix1 日志数值逐项一致。删除项已逐条审计：全部为家具（刊头/页脚/页码/徽章）、葡语练习指示语、葡语词表（«Nota — …»）、P1/P7 葡语图注与引文注、P8 葡语答案注，以及 F1 句与练习 14 的重排碎片——**无核心正文被删** |
| `tools/p8.py extract --total 150` | **150/150** noted |
| `tools/p8.py compare`（core vs 本版） | **CLEAN**：core 150、本版 150，missing=[]、extra_count=0、keydiff=[] |
| `tools/occlusion_audit.py`（--core） | 自检通过（6 类全触发、干净对照静默）；**0 flags**；core 0；NEW vs core: 0 |
| `tools/boxtitle_check.py` | rc=0：24 标题、247 行正文，**0 DEFECT、0 OBSERVE、0 边缘** |
| `tools/spill_sweep.py` | rc=0：31 框、78 候选，**0 SPILL、78 OBSERVE** |
| print vs web 文字层 | `pdftotext -raw` **0 行差异**，各 56,279 字节；PyMuPDF 字符数各 45,547，一致 |
| P8 最小字号（PyMuPDF，web PDF） | p1 11.625、p2 12.750、p3 11.625、p4 12.750、p5 11.625、p6 12.750、p7 11.625、**p8 9.750 pt**（≥9.75 下限，通过；与 fix1 实测相同） |
| `.text.md` vs PDF 文字层（token 多重集对照） | `.text.md` 独有 token 为 0；PDF 独有 5 个 token 均已解释：4 个来自 TO-FILL 括号内文字（本轮对照脚本已剔除该括号），1 个为 P8 第 75 条注内 «portão»（`.text.md` 答案区只列键 «portões»，属既定缩写格式）——**无内容漂移** |

---

## 四、核实摘要

### 4.1 练习：150 题逐题重推（全过）

- 题号 1–150 连续无缺（脚本核实）；P8 印刷键与 `.text.md` 答案区逐项一致；P8 SVG 答案键首 token 与 `.text.md` 全量比对，仅 150 题（开放题、无键）为例外，属预期。
- 逐题重推要点（抽样列举，全量见正文通读）：
  - ex. 1–10（P1 填空 + 快问）：quarta / 52 / 6 / 2 / 81 / 57；A/A/A/A；干扰项星期均真实（«domingo, 27» = 2026-12-27 周日；«quarta, 30» = 2026-12-30 周三）✓
  - ex. 11–15：A/B/B/B/A ✓（ex. 14 收紧后题干 «Nas capitais...» 使 B 严格为真）；ex. 16–20 现在时：compara/fecham/recebemos/começa/cai ✓；ex. 21–24：18 / 7,5 / 13 / 2027 ✓；ex. 25–28 配对：a/b/c/d ✓
  - ex. 29–33：A/A/A/B/B ✓；ex. 34–39：árvore/vela/acender/estreia/inventa/Natal ✓（«vamos ver a árvore acender» 不定式合法）；ex. 40–43 过去时：acendeu/abriu/estreou/acendeu ✓；ex. 44–46 组句 ✓
  - ex. 47–51：A/A/A/A/A ✓；ex. 52–55：b/a/d/c ✓；ex. 56–59 比较级：mais/menos/mais/menos（81>74、24<41、57>55、15<31）✓；ex. 60–64：venceu/marcou/empataram/venceu/terminou ✓（ex. 64 «terminou em 10º no Catar» 为语法填空，题干自带事实，不依赖正文）
  - ex. 65–69：A/B/A/A/B ✓；ex. 70–75：vestibular/redação/convocados/vagas/chamada/portões ✓；ex. 76–79 将来时：começará/farão/sairá/sairá ✓；ex. 80–82：Verdadeiro/Falso/Falso ✓
  - ex. 83–92：B/B/A/B/B/A/A/A/A/A ✓（ex. 92 «vem até a sexta, 18» 以正文为准；法定截止 12-20 为周日，正文写 18 日到账，题面与正文一致）；ex. 93–96：prevê/sai/acompanha/decidem ✓；ex. 97–100：previsão/mínimo/decreto/reajuste ✓
  - ex. 101–104：em/na/é/B（comparamos）✓；ex. 105–108：venceu/marcou/empataram/B（venceram）✓；ex. 109–112：chegar/ganhar/tiver/B（levantar，futuro do subjuntivo）✓
  - ex. 113–120：A/A/B/A/B/A/A/B ✓；ex. 121–128：A/B/B/A/B/A/B/C ✓；ex. 129–132（Beatriz 读解）：B/B/A/A ✓（Belo Horizonte 在 13 个放假首府内；«em São Paulo» 干扰项正确——圣保罗首府 12 月 8 日不放假）；ex. 133–136 组句 ✓；ex. 137–140 改写：foi / vai acender / venceram / será R$ 1.741 ✓；ex. 141–144：b/a/c/d ✓；ex. 145–149：A/A/A/A/A ✓（门票 R$ 189–R$ 798 见 §4.3）；ex. 150 范文 85 词（空白切分 86 token，含独立破折号 1 个；去破折号后 85 词，与 KIT 宣称一致）
- P7 “FRASES DA SEMANA”8 条引文逐字核对正文原文及页码归属（P1、P1、P2、P3、P4、P5、P6、P3）全部一致。
- P7 三级语言点：A2 «em» + 日期 / «na sexta, 18» / «cair» 用法正确；B1 «vencer é regular no perfeito: eu venci, ele venceu» 正确；B2 «quando/se/quem + futuro do subjuntivo»（chegar/ganhar/for/tiver）与 crase «às 21h30 / às 16h / à meia-noite» 正确；«ERROS COMUNS» 4 条纠正均与正文一致。

### 4.2 日期/星期：全部用 `date -d` 核实（America/Sao_Paulo）

2026-11-28 周六、11-29 周日、11-30 周一、12-02 周三、12-03 周四、12-04 周五、12-05 周六、12-06 周日、12-07 周一、12-08 周二、12-09 周三、12-10 周四、12-11 周五、12-12 周六、12-13 周日、12-14 周一、12-15 周二、12-16 周三、12-17 周四、12-18 周五、12-20 周日、12-21 周一、12-25 周五、12-26 周六、12-27 周日、12-30 周三、12-31 周四；2027-01-03 周日、01-06 周三、01-26 周二、01-27 周三、02-11 周四。**全部与版面日-星期配对一致**，含干扰项（ex. 9/30/33/47 的 «domingo, 27»、«quarta, 30» 等）。

### 4.3 事实：逐项以公开来源新鲜核实（2026-12-02）

- **Libertadores 决赛**：Palmeiras 1×0 Estudiantes，Sosa 52'（下半场第 6 分钟），周六 2026-11-28 17h（巴西利亚时间），Centenário（蒙得维的亚）；第 4 冠（1999/2020/2021/2026）✓
- **巴甲 37 轮后**：Flamengo 81 分冠军（第 10 冠，11 月 22 日第 36 轮 1×1 Palmeiras 后锁定）、Palmeiras 74；Flamengo 2×2 Coritiba，周日 2026-11-29，Couto Pereira；38 轮周三 2026-12-02 21:30，10 场同开；奖杯于 12 月 2 日 Maracanã 颁发 ✓
- **Copa 决赛**：Grêmio × Palmeiras，周日 2026-12-06 16h，Mané Garrincha；38 届以来首个单场决赛；门票 R$ 189–R$ 798（分档价目表核实：Superior Norte/Sul 半价 R$ 189 … Inferior Leste/Oeste 全价 R$ 798；另有一家报 R$ 249–R$ 898，为冲突的二手报道，版面采信分档表，与 round1 结论一致）✓
- **12 月 8 日**：13 个首府名单与多家 2026-12-02 新鲜来源逐字一致；仅 Amazonas 与 Maranhão 两州为州假日（«São dois estados, apenas»）；São Paulo 首府、巴西利亚、Campo Grande 12 月 8 日正常上班 ✓
- **F1**：Antonelli（Mercedes）2026 年总冠军（墨西哥 11 月 1 日锁定，20 岁最年轻冠军），卡塔尔站周日 2026-11-29 夺冠；Bortoleto（Audi）第 14 名、15 分，卡塔尔第 10；Rafael Câmara（Haas）；车队 Haas 31 × Audi 29（第 7 对第 8）；阿布扎比 GP 周日 2026-12-06，Yas Marina；车手第 3 名仍在争（Russell 282、Hamilton 275、Norris 274）；排位赛周六 11h / 正赛周日 10h 为巴西利亚时间换算（当地 18:00/17:00 GST）✓
- **Fuvest**：二阶段周日 2026-12-06 + 周一 12-07；首日 10 道葡语论述 + 作文（100 分），次日 12 道专业题（100 分）；入场 12h–13h，时长 4h；**考点 2026-11-20 公布**（原定 11-23，Fuvest 提前三天公布，Agência SP / g1 证实）；约 31,7 千人（31.681 与 31.682 两数并存，版面“cerca de 31,7 mil”已覆盖）；Fortaleza 首次设考点；专项技能考试 2026-12-08–11；首批录取 2027-01-26；一阶段 2026-11-01，80 道选择题 ✓
- **Unesp**：65,706 考生、5,850 名额、137 个专业、24 个城市（注：版面写“35 个城市”为一阶段考点城市数，与 24 个“有专业的城市”口径不同——round1 已按 35 核实，本轮新鲜来源确认 24 市为另一口径，未构成冲突）；医学 90→105；一阶段 2026-11-22，90 题；结果 + 二阶段考点 2026-12-07；二阶段 2026-12-13–14，36 道论述 + 作文；最终结果 2027-01-27 ✓
- **CCXP26**：2026-12-03–06，São Paulo Expo；《指环王》25 周年专场周五 12-04；Stallone + Samuel L. Jackson 周六 12-05；周六票售罄；Marta 专场周日 12-06；Marvel Day 周四 12-03 ✓
- **Spotify Wrapped 2026**：截至 2026-12-02 仍无官方日期；媒体押注周三 2026-12-02；自 2021 年起固定周三发布；统计期 1 月 1 日至 11 月中旬 ✓
- **2027 最低工资**：PLOA 2027（PLN 24/2026）拟 R$ 1.741，2026-08-31 送交国会；INPC 4.93% × 2025 年 PIB 2.3%，**乘法**正确（1621 × 1.0493 × 1.023 = 1740.04 → 向上取整 R$ 1.741；+R$ 120 = +7.4%）；正式值须由总统令确定，通常 12 月发布，2027-01-01 生效 ✓
- **13 薪**：第二期周五 2026-12-18 到账（法定截止 12-20 为周日）；第一期周一 2026-11-30，无扣款；第二期扣 INSS 7.5–14%；13 薪 IR 免税至 R$ 5,000（Lei 15.270/2025）；INSS 退休人员预付 2026-04–06 月；4 月后开始领取者 2026-11-24–12-07（版面“a partir de maio”与“depois de abril”边界一致）✓
- **圣保罗学校**：州立网最后上课日周五 2026-12-18，假期 12-19–31，返校周四 2027-02-11；市立首府至 2026-12-22 ✓
- **Ibirapuera 圣诞树**：57 米、20 万+ LED，点灯周六 2026-12-05 19h，入口 9–10 号，展期至 2027-01-03，Marvel Avengers 主题、内部参观、湖上灯光秀、圣诞老人；Villa-Lobos 55 米；Natal Iluminado 2026-11-27 开幕（Praça da Sé），Viaduto do Chá 23 米树、Praça do Patriarca 溜冰场、Viaduto Santa Ifigênia 灯光隧道，至 2027-01-06 ✓
- **Amadeo 电影**：周四 2026-12-03，2D，无 AI，104 分钟，第 50 届圣保罗影展，世界首映 2026 年 6 月上海（第 28 届 SIFF），剧情为 Amadeo 比欧洲人更早发明相机 ✓
- **里约跨年**：周四 2026-12-31，Copacabana，13 个舞台、70+ 演出 ✓
- **Encontro de Natal**：周六 2026-12-26，Palco Rio，Copacabana，免费，Zeca Pagodinho + Alcione + Jorge Aragão ✓
- **Enem 补考**：周二 2026-12-15 + 周三 12-16 ✓
- **夏至**：周一 2026-12-21 17:50（巴西利亚时间），南半球最长白昼 ✓
- **将临期主日**：2026-11-29（第 1）、12-06（第 2）、12-13（第 3，粉红蜡烛）、12-20（第 4）；3 紫 + 1 粉 ✓
- **《复仇者联盟：毁灭博士》**：巴西上映为**周三 2026-12-16**（Disney Brasil 11 月 23 日官方通告两次确认；Ingresso.com 售票页同日；美国 12-18）；旧海报曾印 17 日，个别媒体仍沿用旧日——见问题清单 R3-n1。**《沙丘：第三部》为周四 2026-12-17**（Warner；15–16 日有点映场），版面 P7 行中 Duna 的日期无误。

### 4.4 目检：8 页逐版看图（print PDF 导出，100 dpi；P7 分隔线另有 200 dpi 裁图）

P1–P8 逐版目检，无溢出/重叠/压页脚/裁切问题：P1 刊头、头条、Mané Garrincha 图及图注、快问均正常；P2 F1 新句完整、分栏正常；P3 Honthorst 图裁切正常；P4 足球周表正常；P5 图书馆图及图注正常；P6 柱状图正常（2027 柱略长于 2026，比例正确）；P7 分隔线已修清（见 §二）；P8 答案区 150 条、范文、Ferrigno 图及图注正常。P7 “CARTAS DOS LEITORES”栏明示为编辑部示例（非真实来信），属透明标注，非缺陷；其俄语编者注（无真实来信、VOL.6 最佳文本缺失、承诺移至 VOL.8）与 P2 “E você?” 栏的承诺表述一致。

### 4.5 `.text.md` 与 PDF 文字层逐行对照

- 方法：`.text.md` 去 markdown 标记后 token 多重集对照 `pdftotext -raw`；print/web 两份 PDF 文字层已逐字节一致（§三）。
- 结果：**无真实内容出入**（见 §三末行；差异仅 TO-FILL 括号内文字与 P8 第 75 条注的缩写格式，均为结构层）。
- 其余一致性：俄语页脚 «A Lucerna ПОРТУГАЛЬСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.7 ТЕКСТЫ НА ПОРТУГАЛЬСКОМ ОБЪЯСНЕНИЯ НА РУССКОМ» 8 页全有；«Страница N из 8» 1–8 正确；无葡语说明残留（grep «As respostas estão na página 8»/«Complete com o verbo»/«Leia o texto»/«Escolha a resposta»/«Ligue a palavra» = 0；«Escreva» ×5 均为核心葡语正文的 “E você?”  prompts 与 ex. 150 题干，非说明层残留）；«Пояснение» ×5（P2–P6），每条注释的词均真实出现在当页葡语正文（脚本逐项核实）；«ты» 称谓；P8 G 节俄语指示语只出现在答案键、不泄题；ABSTRACT.txt（俄语单行、无 ASCII 双引号，含刊名/目标语/真实主题/A2–B2/150 题）符合 SOP §9 形态；`tables.py vol 2026-W50` → vol 7（round1 已验）。

---

## 五、问题清单（未定稿的全部原因）

### P1 — R3-n1：《复仇者联盟》上映日仍错（round1 已发现，fix1 未动）

**位置（两处）：**

1. P3 正文：«O filme estreia em 17 de dezembro.»（应为 16 日）
2. P7 “A PRÓXIMA SEMANA”：«Quinta, 17: estreiam “Vingadores: Doutor Destino” e “Duna: Parte Três”.»（Avengers 应为周三 16 日；Duna 的 17 日无误）

**证据（2026-12-02 新鲜核实）：** Disney Brasil 11 月 23 日官方通告两次确认巴西上映为 2026-12-16（周三）；Ingresso.com 售票页同日；多家新鲜来源一致（cinepoca、portaltela、cenanauta、querobolsa、partiucinema、ncnews）；美国上映 12-18。旧海报曾印 17 日、个别媒体仍沿用旧日，但官方通告 + 售票为准。

**修法：** P3 改为 «O filme estreia em 16 de dezembro.»；P7 预告行拆开——«Quarta, 16: estreia “Vingadores: Doutor Destino”. Quinta, 17: estreia “Duna: Parte Três”.»（或等效重排）。ex. 31（树主题，键 A）与 P8 ex. 120/146 不受影响，无需动。

### P2 — TO-FILL A–G：12 处占位（round1 已列，fix1 未动；事件截至本轮仍未发生）

| 项 | 位置（`.text.md` 行号） | 内容 | 事件日 |
|---|---|---|---|
| A | P1 §2（行 29）、P4 表（行 327） | Copa 决赛结果（比分 + 进球者） | 周日 12-06 |
| B | P1 §4（行 33）、P4 正文（行 295）、P4 表（行 317、319） | 38 轮结果 + 两支最后降级队 | 周三 12-02 21:30 |
| C | P4 正文（行 297）、P4 表（行 325） | 阿布扎比 GP 结果 | 周日 12-06 10h |
| D | P5 正文（行 391） | Fuvest 二阶段作文题 | 周日 12-06 18h |
| E | P5 正文（行 395） | Unesp 一阶段结果 + 二阶段考点 | 周一 12-07 |
| F | P5 正文（行 399） | Spotify Wrapped 2026 日期（仅 Spotify 宣布才填） | 待宣布（媒体押注周三 12-02） |
| G | P5 正文（行 397） | CCXP26 闭幕亮点 | 周日 12-06 |

截至本轮（2026-12-02 02:21 EST），B 项当晚 21:30 才开赛，其余均在 12-06/07，**均无法提前填写**——占位本身不是错误，但含占位的版不能定稿，须填数轮填完后重校。

### P3 — M9：P4 模拟器数字未定（round1 已列，fix1 未动）

P4 正文：Valor Final 给出 Internacional 84,9%、Grêmio 63,9%、Botafogo 39,2%、Mirassol 12,0%；另一模拟器给出 Internacional 90,5%、Botafogo 47,5%、Grêmio 45,3%。正文已明示 «Os números do rebaixamento são projeções de modelos» 与 «Nenhum número é fato»，未作事实断言；第一组四数之和恰为 200.0%（两支降级名额），内部自洽；但模拟器未具名、数字未定，仍待填数轮定夺。

---

## 六、观察（不构成缺陷，不影响结论）

- P1 “Nesta edição”栏写 «Pág. 7 Frases da semana (A2→B2)》，而 P7 版头为 «LÍNGUA»（«Frases da semana» 只是 P7 的一个栏目）。属核心冻结文本的简称写法，可理解，不列为问题。

---

## 七、修版轮待办（供编排）

1. **R3-n1**：改 P3 «17 de dezembro» → «16 de dezembro»；重排 P7 预告行（Avengers 移至周三 16 日，Duna 留周四 17 日）。
2. **填数轮**：TO-FILL A–G（事件 2026-12-02/06/07）；M9 模拟器数字。
3. 修后须再跑一轮校对（R3-n1 修复 + 填数内容均须复核），本轮结论不变：**未定稿**。
