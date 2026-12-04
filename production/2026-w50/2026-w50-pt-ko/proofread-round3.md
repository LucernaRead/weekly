# 独立校对报告 — 2026-W50 pt-ko（第 3 轮，SOP §8；round3，本轮重写）

- 版次：`2026-w50-pt-ko`（pt × ko），核心 `core-pt` VOL.7，刊期 2026-12-07–2026-12-13
- 校对时间：2026-12-01（本轮独立全量重做；前任 round3 员只留门禁日志、无报告——其日志可复用参考，但本轮全部核查均为独立重跑，非抄结论）
- 校对对象：fix2 后成品 —— print PDF `A-Lucerna-VOL7.pdf` 15,901,304 B，SHA-256 `3f173a68aaf8bb6292cb51af07bc9f1524bdbe82abc7bc134d91fc22b6d848f9`；web PDF `2026-w50-pt-ko.web.pdf` 1,349,106 B，SHA-256 `8636e6c1da2ae117d174797a270276ffd38a2ca0c4e4dad890f4ca1764765b72`；均为 8 页；`.text.md` 1047 行、42,016 B，SHA-256 `db4f3f5fe06b9457de70e5a0b2c44e298d6ea385cdbd4487561bb37fbd72b3e2`（与任务书一致）
- 结论：**定稿 — 本版零新问题。**（SOP §8： 一整轮零问题才算定稿。R3-n1 见下「已知裁决项」，为核心级填数轮事项，不列为本版问题、不阻定稿。）

## fix2 修复验证（全部在渲染成品上确认）

| 项 | 修复内容 | 验证结果 |
|---|---|---|
| R2-M1 | P8 简析 8 处漏译补译（ex.20/36/40/41/43/74/76/95） | ✓ 通过。渲染 P8 卡片目检 + SVG 文本：20 `cai — cair, 현재형(ele): cai`；36 `acender — acender = 빛을 켜다`；40/43 `acendeu — acender, 과거형(ela): acendeu`；41 `abriu — abrir, 과거형(ele): abriu`；74 `chamada — chamada = 합격자 명단`；76 `começará — começar, 미래형: começará`；95 `acompanha — acompanhar, 현재형: acompanha`。另独立重跑 `check_p8_korean.py`：`P8 answer lines: 139; without Hangul: 0`，rc=0。 |
| R2-M2 | `.text.md` 配对题 6 处与渲染版一致（ex.52/53/54/55/141/142） | ✓ 通过。渲染 P4 卡片目检：52. o rebaixamento / 53. a rodada / 54. o piloto / 55. a taça，对应 a. os jogos de uma semana do campeonato；b. a queda para a Série B；c. o troféu do campeão；d. quem dirige o carro de Fórmula 1；与 `.text.md` 逐字一致；141 b / 142 a 同。 |
| R2-n1 | P1 gloss `pênalti` 释义 | ✓ 通过。P1 卡片目检：`pênalti: 11미터 지점에서 차는 킥`；SVG 与 `.text.md` 全文 `차는 공` 出现 0 次。 |
| m2 | Q148 票价 798 的裁定证据 | ✓ 属实。`798` 只在 Q148 自身出现，版内无其他票价来源。按 round2 裁定，仍为已知轻微局限，不列为失败项。 |

## 新发现的问题

**无。** 本轮全量校对（150 题重推、日期星期、事实新鲜核实、8 页逐版看图、.text.md 与 PDF 文字层对照、机械门禁独立重跑）未发现本版新问题。

## 全量精读（P1–P8 可见文本逐版对照，韩语讲解层逐项对葡语正文）

- 150 题逐题独立重推：**150/150 答案键正确**，编号 1–150 连续无重号。含动词组不定式/词干一致性核查（P2 现在时 16–20、P3 过去时 40–43、P4 过去时 60–64、P5 未来时 76–79、P6 现在时 93–96、P7 过去时 105–107、未来虚拟式 109–111）与配对题键（52 b、53 a、54 d、55 c；141 b、142 a、143 c、144 d）。ex.46 为韩文整句答案（预期 keydiff）、ex.150 为开放写作题（✓ 模范短文 85 词），均属预期。
- 韩语讲解层：注释词头均真实出现在正文里；P7「FRASES DA SEMANA」8 条引文逐字核对原文、页码标签正确；P1 gloss 行、P2–P6 各 gloss 框、P7 三栏语法讲解的韩文桥接句均与葡文正文对应。
- 算术复核：1621 × 1.0493 × 1.023 = 1740.04 → 1741；120/1621 = 7.4%；13 个首都名单实数 13 个。
- 日期星期：`date -d`（America/Sao_Paulo）逐一核验，纸面全部星期配对正确（11 月 1 日周日、20 日周五、27 日周五、28 日周六、29 日周日、30 日周一；12 月 2 日周三、3 日周四、4 日周五、5 日周六、6 日周日、7 日周一、8 日周二、9 日周三、10 日周四、11 日周五、12 日周六、13 日周日、14 日周一、15 日周二、16 日周三、17 日周四、18 日周五、20 日周日、21 日周一、25 日周五、26 日周六、27 日周日、31 日周四；2027 年 1 月 3 日周日、6 日周三、26 日周二、27 日周三、2 月 11 日周四）。另核：P1 日历 Seg 7–Dom 13 ✓；「Qui 10 — faltam 15 dias para o Natal」（12 月 25 日 − 12 月 10 日 = 15）✓；Advent 周日 11 月 29 日 / 12 月 6/13/20 日 ✓；Q9 干扰项「domingo, 27」——12 月 27 日确为周日（干扰项设计正确）✓。
- 事实核查（2026-12-01 联网查证，官方/权威来源）：
  - Libertadores 决赛：Palmeiras 1–0 Estudiantes，11 月 28 日周六，Centenário（Montevidéu），Sosa 52'（下半场第 6 分钟），第 4 冠（1999/2020/2021/2026）✓。
  - 巴甲：Flamengo 81 分第 10 冠；Palmeiras 74 分；11 月 29 日 Flamengo 2–2 Coritiba（第 37 轮，Couto Pereira）；Remo 32 / Chapecoense 24 降级；Botafogo 43、Internacional 41、Grêmio 41、Mirassol 44；第 38 轮 12 月 2 日 21h30，Flamengo × Chapecoense（Maracanã）、Palmeiras × Coritiba（Nubank Parque）✓。
  - F1 卡塔尔站 11 月 29 日周日：Antonelli（Mercedes）夺冠；Bortoleto（Audi）第 10 名（+1 分，15 分总分/车手第 14 名自洽）；Câmara（Haas）第 16 名；阿布扎比站 12 月 6 日周日 10h（巴西利亚）；车队第 7 名之争 Haas 31 × Audi 29 自洽（Audi 28+1）✓。
  - Fuvest 2027：第二阶段 12 月 6–7 日；首日 10 道葡语论述 + 作文（各 100 分）、次日 12 道专业题（100 分）；12h 开门、13h 关门、4 小时、18h 出题；31,682 人 ≈「31,7 mil」；考场 11 月 20 日公布（可与第一阶段不同）；专业技能考试 12 月 8–11 日；首榜 2027 年 1 月 26 日；第一阶段 11 月 1 日 **80 道选择题（由 90 减至 80）**；**Fortaleza 首次设考场**（1,640 考生，圣保罗州外唯一城市）✓。
  - Unesp 2027：65,706 考生 / 5,850 名额；医学 90→105；第一阶段结果 + 第二阶段考场 12 月 7 日；第二阶段 12 月 13–14 日（36 道论述 + 作文，同 35 城）；最终结果 2027 年 1 月 27 日；第一阶段 11 月 22 日 90 题 ✓。
  - CCXP26：12 月 3–6 日，São Paulo Expo；Elijah Wood + 指环王 25 周年 panel 周五 12 月 4 日；Stallone + Samuel L. Jackson 周六 12 月 5 日；Marta panel 周日 12 月 6 日；周六票售罄 ✓。
  - Ibirapuera 圣诞树：57 米、20 万+ LED、12 月 5 日周六 19h、9–10 号门、烟花、复仇者主题（内部参观 + 超级英雄区）、至 2027 年 1 月 3 日；Villa-Lobos 树 55 米；Natal Iluminado 11 月 27 日开幕（Praça da Sé）、至 2027 年 1 月 6 日 ✓。
  - «Amadeo e o Hipotético Mundo Novo» 为真实影片：Brenda Lígia 导演、传统 2D、无 AI、104 分钟、19 世纪奴隶制巴西的非洲青年发明照相机；6 月上海电影节（第 28 届）全球首映、第 50 届圣保罗电影展、12 月 3 日周四全国上映 ✓。
  - 最低工资 2027：PLOA 2027（PLN 24/2026，8 月 31 日送交）：R$ 1,621 → R$ 1,741，+R$ 120、+7.4%；公式 1621 × 1.0493 × 1.023 = 1740.04 → 1741；INPC 预测 4.93% + GDP 实际增长 2.3%（2025 年）；官方值 12 月总统令；自 2027 年 1 月 1 日起 ✓。
  - Spotify Wrapped 2026：截至 11 月 30 日无官方日期；自 2021 年起每年 11 月 29 日–12 月 4 日间的周三（2021 年 12 月 1 日、2022 年 11 月 30 日、2023 年 11 月 29 日、2024 年 12 月 4 日、2025 年 12 月 3 日）；媒体押注 12 月 2 日周三——纸面正确表述为押注而非官宣；统计期 1 月 1 日至 11 月中旬 ✓。
  - 12 月 8 日假日：Nossa Senhora da Conceição，恰为纸面所列的 13 个首都的市级假日（Aracaju、Belo Horizonte、Boa Vista、Belém、Cuiabá、João Pessoa、Macapá、Maceió、Manaus、Recife、Salvador、São Luís、Teresina）；非全国假日；圣保罗市 / 巴西利亚 / Campo Grande 当天正常 ✓。
  - 圣保罗州校历：州立网最后上课日 12 月 18 日周五，假期 12 月 19–31 日，2027 年 2 月 11 日周四开学；市立首府至 12 月 22 日 ✓。
  - INSS 退休人员 13º：2026 年提前发放 4–6 月（首期 4 月 24 日–5 月 8 日、次期 5 月 25 日–6 月 8 日）；5 月起开始领钱者单期发放 11 月 24 日–12 月 7 日——与纸面 P2 逐字吻合 ✓。
  - 夏至：2026 年 12 月 21 日周一 17h50（巴西利亚），南半球最长日 ✓。
  - 里约跨年：12 月 31 日 Copacabana，13 个舞台、全市 70+ 演出（Riotur 11 月 19 日公告）；「Encontro de Natal」12 月 26 日周六 Palco Rio ✓。
  - Enem 补考：2026 年 12 月 15–16 日（周二/周三），Inep 11 月 27 日公布 ✓。
  - 巴西杯决赛：CBF 官方——12 月 6 日周日 16h，Mané Garrincha（巴西利亚）；38 届来首次单场决赛；平局 → 点球；Palmeiras 4 冠（1998/2012/2015/2020）争第 5 冠；Grêmio 5 冠（1989/1994/1997/2001/2016）争第 6 冠 ✓。
  - 13º：首期 11 月 30 日周一前（无扣款、半薪）；次期 12 月 18 日周五前（法定 20 日为周日）；INSS 7.5–14% 累进 + IR 在次期扣；13º 最高 R$ 5,000 免 IR（Lei 15.270/2025）✓。
  - Honthorst《Adoration of the Child》约 1619–1620 年（Uffizi 标 1619–1620 c.；维基 1619–1621），布面油画，Uffizi 馆藏——纸面 1619–1620 ✓。
  - Ferrigno《Rua 25 de Março》1894 年，油画，Pinacoteca de São Paulo 馆藏（另有 MASP 版与私人收藏版）——纸面 P8 图注 ✓。
  - «Os Lusíadas» 首版里斯本 1572 年 ✓（纸面「450+ 年」✓）。
  - «Duna: Parte Três» 巴西上映 12 月 17 日（多方一致）✓。

## 机械门禁（本轮独立重跑，全部通过）

| 门禁 | 结果 |
|---|---|
| `gates.py`（17 项） | ✓ 17/17 PASS，`FAILURES: none`（日志 `r3b/gates-r3b.log`） |
| `freeze.py diff`（core-pt vs 本版 SVG） | ✓ rc=0。removed 清单 334 条逐条裁定（`r3b/freeze-removed-r3b.txt`）：P1–P7 全部为解说层葡文（gloss 释义、练习指令、版式家具、图片说明）或 P8 葡文简析（被韩文简析替换）；0 条含韩文；无核心葡文正文丢失。新增 CJK 3457、新增拉丁串 284（被引用的葡文词/答案键）。 |
| `p8.py compare`（core vs 本版 P8，150 题） | ✓ `status: CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[46]`——46 为预期（韩文整句答案）。 |
| `occlusion_audit.py`（本版 `svg/`） | ✓ `0 flags`；自检 planted classes 全触发。 |
| `spill_sweep.py` | ✓ `31 boxes, 134 candidates, 0 SPILL, 134 OBSERVE`。 |
| `boxtitle_check.py` | ✓ `48 titles, 413 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal`。 |
| 溢出扫描（`sweep-pt-ko.py`，右缘 >1890 或 y >2690） | ✓ `0 flags`。 |
| print/web 文字层 | ✓ `pdftotext -layout` 各 106,142 B，diff 0 行——两版文字层完全一致。 |
| P8 字号 / TO-FILL（PyMuPDF，`r3b/check-final-r3b.log`） | ✓ 各 8 页；逐页词数 print/web 完全相等（860/832/751/871/904/825/718/1682）；TO-FILL 每页 [2,0,0,6,4,0,0,0] = 各 12；P8 最小字号 10.125 pt（≥ SOP §1.1 下限 9.75 pt）。 |
| `.text.md` | ✓ 1047 行；`## Answers` 附录 150 条，与渲染 P8 答案键逐条一致（含 46 韩文整句、150 ✓ 模范短文注）；配对题 6 处正确（见上）；图片说明 5/5（`Foto:`/`Pintura:` 4 处 + P7 无前缀 credit 行）；TO-FILL 12 处。 |
| `check_p8_korean.py` | ✓ `P8 answer lines: 139; without Hangul: 0`，rc=0。 |

## 卡片目检（8/8）

`cards/p1–p8*.png` 逐张目检：无溢出、无重叠、无压页脚、无细线穿字、无栏头出框。

- P1：pênalti gloss 已正；照片 + 韩文说明 + 署名完整；TO-FILL 2 处可见。
- P2：「PARA NÃO ERRAR」框单行在框；gloss 框韩文完整；练习 11–28 齐全。
- P3：Honthorst 画作 + 韩文说明 + 署名完整；中栏下半留白为版式原样，非缺陷。
- P4：足球日程表 8 行完整；配对题 52–55 定义列表顺序与 `.text.md` 一致；TO-FILL 6 处可见。
- P5：「OS JOVENS EM NÚMEROS」三句葡文在版；图书馆照片 + 韩文说明 + 署名完整。
- P6：最低工资条形图标签无遮挡（2026 R$ 1.621 / 2027 R$ 1.741，2027 柱略长，比例正确）；练习 83–100 齐全。
- P7：三栏语法讲解 + 韩文桥接句；«Os Lusíadas» 扉页 + 韩文说明完整；读者来信葡文示例 + 韩文标签；8 条本周金句 + 页码标签；下周预告条完整（内含 R3-n1 的已知错误日期，见下）。
- P8：8 处 fix2 简析全部韩文在版（逐条见上）；150 条答案齐全、四栏布局无溢出；Ferrigno 画作 + 韩文说明 + 署名完整；模范短文 85 词在 H 栏下方。

## 已知裁决项（非本版问题，不阻定稿）

- **R3-n1（已知核心级填数轮事项）**：«Vingadores: Doutor Destino» 上映日。纸面两处写 12 月 17 日，实为 **12 月 16 日周三**（迪士尼巴西官方日期；多方一致；首场 12 月 16 日 00h01）。两处均在核心正文：P3「O filme estreia em 17 de dezembro.」；P7 下周预告「Quinta, 17: estreiam «Vingadores: Doutor Destino» e «Duna: Parte Três».」。«Duna: Parte Três» 12 月 17 日正确，修时只改复仇者一边，P7 预告条须按日拆开（复仇者周三 16 日、沙丘周四 17 日）。无任何练习题依赖该日期（Q31 问的是主题，答案是片名）。按任务书指示：此为核心级事项，12-02/06 填数轮统一修，**不列为本版问题、不阻定稿**，特此注明。
- ex.46 keydiff：渲染 P8 与核心的答案键不同是预期的（韩文整句答案），`p8.py` 与 `.text.md` 附录均一致。
- ex.150 开放写作题：P8 标 ✓，模范短文 85 词在 H 栏下方，`.text.md` 附录同注。
- P8 简析中 `미래형:` 后的空格是 SVG 分开的 `<text>` 元素造成的拼接假象，非缺陷。
- m2（Q148 票价 798）：版内无其他票价来源，已裁定为已知轻微局限，不列为失败项（见 fix2 验证表）。
- KIT §8 TO-FILL A–G（Copa 决赛结果、第 38 轮结果、阿布扎比站、Fuvest 作文题、Unesp 第一阶段结果、Wrapped 日期如官宣、CCXP 闭幕亮点）——全部仍开放、正确标为 TO-FILL，共 12 处。
- 先前轮次已裁定的项目（5 条图片说明用韩文、P7 读者来信、P2「VOCÊ SABIA?」/ P6 数字框用葡文、P7 语法栏用葡文）未变，不再重列。

## 备注

- 工作日志与本轮重跑的全部日志：`hidden_files/w50/scratch-pt-ko-round3/r3b/`（`gates-r3b.log`、`freeze-diff-r3b.json`、`freeze-diff-r3b.log`、`freeze-removed-r3b.txt`、`p8-compare-r3b.log`、`occlusion-r3b.log`、`p8-korean-r3b.log`、`spill-r3b.log`、`boxtitle-r3b.log`、`sweep-r3b.log`、`check-final-r3b.log`、`dates-r3b.log`、`KO-svg.txt`、`CORE-svg.txt`、`KO-print.txt`、`KO-web.txt`、`print-web-diff.txt`）。
- 前任 round3 员的门禁日志在 `hidden_files/w50/scratch-pt-ko-round3/` 根目录（仅作参考；本轮结论全部出自独立重跑与目检）。
- 本轮未改动任何版文件，未 import 任何 `content*.py`，未跑 lint、未 commit、未 push、未取渲染锁。
