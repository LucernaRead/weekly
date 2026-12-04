# 校对记录 — 2026-W50 葡萄牙语繁體中文版（pt-zh-tw）第 3 轮

- **版本**：`production/2026-w50/2026-w50-pt-zh-tw/`，刊期 2026-12-07–2026-12-13，VOL.7
- **校对员**：独立校对（第 3 轮），2026-12-01
- **结论：定稿** — 本轮全量校对**零问题**。按 SOP §8 循环规则，一整轮全量校对零问题即算定稿，可交付。
- **工作目录**：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-zh-tw-proof3/`（r3-print/web-p1–p8.txt、r3-page-1–8.png、r3-gates/p8/occlusion/boxtitle/freeze/check-final50/sweep/check-edition 日志、verify_r3*.py）
- **SOP**：本地版 commit 1462daca，全文已读（git fetch 隧道断，以本地版为准）。

## 0. 产物核对（与任务书、KIT §3、FIX2-LOG §6(d) 对照）

| 产物 | 任务书/KIT 值 | 实测 | 结果 |
|---|---|---|---|
| print PDF `A-Lucerna-VOL7.pdf` | 15,427,800 B，SHA `2c34488d…` | 15,427,800 B，`2c34488dfb0bbd2959d061593e9f9c7193205595c2acc250fdde0d5d81b852bc` | ✓ 一致（m1 版） |
| web PDF `2026-w50-pt-zh-tw.web.pdf` | 1,522,079 B，SHA `7a479721…` | 1,522,079 B，`7a479721e8eb522a4fdf42085bb9792ac0db0142b8fe77b04b701f0b8c9a72c5` | ✓ 一致（m1 版） |
| 页数 | 各 8 页 | print/web 各 8 页（PyMuPDF） | ✓ |
| `.text.md` | 37,009 B / 979 行，SHA `f64eeb6d…` | 37,009 B / 979 行，`f64eeb6d52470bd971e57eb18de03cb8b5cab1530e39a1c49e47a2bd9956cbd4` | ✓ 一致（fix4 版） |
| 期号 | VOL.7 | `tables.py vol 2026-w50` → vol 7 | ✓ 与台账一致 |

- print/web 提取文本逐页逐字相同（`cmp` 8 页全同；各 102,658 字节——m1 版较 fix1 版少 16 字节，恰为 m1 一处改动所致）。
- TO-FILL：print/web 各 **12 处**（P1:2 / P4:6 / P5:4），与源码一致，A–G 7 项原样保留，未预写 12-02/06 赛果。
- 只读核查：未改任何版文件，未跑 insert.py，未 commit、未 push，未发 Discord，未重渲染，未取锁；未直接 import 任何 `content*.py`；Python 一律 `tools/venv/bin/python`；临时文件一律在 workspace 下 scratch，未用 /tmp。

## 1. m1 落地验证（round2 唯一问题，ex.112 答案簡析）

三侧核验，全部通过：

| 侧 | 新簡析「«quando» + 虛擬式未來式：levantar」 | 旧措辞「未來式 →」 |
|---|---|---|
| print 文字层（P8） | 1×（`112. B — «quando» + 虛擬式未來式：levantar`） | 0× |
| web 文字层（P8） | 1× | 0× |
| P8 渲染图目检 | 在位，与 109–111 同式 | — |

- 同组四条現为同一写法：109 `«quando» + 虛擬式未來式：chegar`、110 `«se» + 虛擬式未來式：ganhar`、111 `«quem» + 虛擬式未來式：tiver`、112 `«quando» + 虛擬式未來式：levantar`。
- 答案键未变：B `levantar` 正确（A `levanta` 直陈式现在式，C `levante` 虚拟式现在式）；与 P7 B2 栏「Depois de «quando», «se» e «quem», o futuro pede o subjuntivo」一致。
- `.text.md` 不受影响（附錄按设计只给键、无簡析），SHA 仍为 fix4 值，正确未变。

## 2. M6 / M7 / M8 回归——`.text.md` 完整性逐项核查

本轮按任务书要求逐项重查 `.text.md`（不轻信前轮结论），计数全部与 FIX2/FIX3/FIX4-LOG 一致，无回退、无新增丢失：

### M6（fix2）——全部在位

| 子项 | 本轮实测 |
|---|---|
| `O TETRA` | 1×（L143） |
| `a taça` | **12×** |
| `a vela` | **14×** |
| 5 条图注 + 出处行 | 5/5：Luis Dantas（P1）、Gerard van Honthorst（P3，2×——图注行 + 出处行）、Gary Todd（P5）、盧濟塔尼亞人之歌（P7）、Antonio Ferrigno（P8） |
| P7 金句页码标注 | 8 条顺序 **1 / 1 / 2 / 3 / 4 / 5 / 6 / 3**（.text.md 与 P7 SVG 顺序一致；print 文字层因双栏提取顺序为 1/4/1/5/2/6/3/3，系栏序假象，SVG 源序为准，已核实） |
| P4 B 组 4 词 / P8 F 组 4 词 | 齐全（`o rebaixamento / a rodada / o piloto / a taça`；`a taça / o 13º salário / a vela / o rebaixamento`） |

### M7（fix3）——全部在位

| 子项 | 本轮实测 |
|---|---|
| P1 目录 `Pág. N` + 难度徽章 | `Pág. 2`–`Pág. 8` 各 1×；徽章 A2 / A2→B1 / B1 / B1 / B2 / A2→B2 / todos 齐全 |
| P2 日历标签 | `SEG 7` / `TER 8` / `SEX 18` / `DOM 13` 各 1× |
| P4 赛程表 | `Sáb 28.11` 1×、`Libertadores` 12×、`Brasileirão` 5×、`Qua 02.12` 2×、`Sáb 05.12` **1×**（在位）、`Fórmula 1` 6×、`Dom 06.12` 2× |
| P6 时间线 | `31 AGO.` 1×、`4,93%` 3×、`2,3%` 3×、`R$ 120` 7×、`7,4%` 6×、`DEZ.` 1× |
| P6 图表 Fonte 行 | `Fonte: projeto de Orçamento de 2027 (PLN 24/2026), enviado em 31 de agosto de 2026.`；`PLN 24/2026` **1×** |

- 计数差异说明（与 core 版相比，非丢失，均已核对源）：`Libertadores` 12× vs core 13×——差 1 份是 core 独有的 P7 金句 gloss（本版同位置为中文讲解）；`Brasileirão` 5× / `Fórmula 1` 6× vs core 6×/7×——各差 1 份，均为 core 独有行（金句 gloss / 词汇边栏行），本版计数 = 印品文字层 = 源碼字面，齐全。

### M8（fix4）——全部在位

| 子项 | 本轮实测 |
|---|---|
| P1 头条词注行 | L37：`título — 冠軍的獎賞 · taça — 冠軍獎盃 · pênalti — 十二碼 · jogo único — 單場決出冠軍。`（`冠軍的獎賞` / `十二碼` / `單場決出冠軍` 各 1×） |
| P7 A2 栏中文讲解 | L717：`說第十三薪，用 «em» 加日期…` 1× |
| P7 B1 栏中文讲解 | L733：`講蒙特維多決賽用完成過去式…` 1× |
| P7 B2 栏中文讲解 | L749：`«quando」「se」「quem」後面用虛擬式未來式：chegar、ganhar、for、tiver。縮合符 «à» 標時間：«às 21h30»。` 1× |

- 附录 `## Answers`：150 条，1–150 连续无缺重；1–149 与 P8 SVG 答案键逐键比对 **零差异**（`p8.py extract` + 脚本比对）；150 为写作题注 `✓ 範文見本版 H 區（85 詞）`，与 P8 SVG 150 键 `✓` 一致。
- `.text.md` 正文与 print 文字层差异只剩家具（页脚、徽章、填空标签）与 D5 分 run 造成的分词假象，无内容缺失（multiset 差分已逐项核对：仅 `Página` 括号附着、`→` 造词等 token 化差异，内容均在印品中）。
- e.bridge 练习指令头 16 条仍按既有格式排除在外（0×），与 fix4 一致，非丢失。

## 3. 150 题逐题复核（全部正确）

- 题面 × P8 答案区逐题对照：键全部正确，编号 1–150 连续无缺重；配对题显示顺序与键一致（P2 ex.25–28 a/b/c/d、P4 ex.52–55 b/a/d/c、P8 ex.141–144 b/a/c/d）。
- 分级徽章独立重数（SVG 徽章与题号配对计数，共享徽章组 25–28、52–55、141–144 各按 4 题计）：**A2 48 / B1 71 / B2 31**，与 KIT 及 `run.py` TOTAL 一致。
- `tools/p8.py compare` 本轮重跑：**CLEAN**，150/150 noted，missing=[] extra=0 uncertain=[] keydiff=[]。
- 逐题重推要点（每题均对题面、原文、图表再验算）：
  - P1（1–10）：1 `quarta`（12-02 週三）· 2 `52`（Sosa 52 分钟）· 3 `6`（决赛 12-06）· 4 `2`（第 38 轮 12-02）· 5 `81`（佛朗明哥积分）· 6 `57`（圣诞树高度）· 7 A（4 冠）· 8 A（12 月 6 日）· 9 A（週三 2 日）· 10 A（57 米）——全部与正文一致。
  - P2（11–28）：11 A（截止 18 日；20 日是週日，见 §5）· 12 B（半薪）· 13 B（INSS + IR）· 14 B（13 首府）· 15 A（週五 18 日）· 16–20 现在式 `compara / fecham / recebemos / começa / cai` ✓ · 21 `18` · 22 `7,5` · 23 `13` · 24 `2027` · 25–28 配对 a/b/c/d ✓。
  - P3（29–46）：29–33 A/A/A/B/B ✓ · 34–39 `árvore / vela / acender / estreia / inventa / Natal` ✓ · 40–43 过去式 `acendeu / abriu / estreou / acendeu` ✓ · 44–46 造句 `A árvore acendeu no sábado. / A terceira vela é rosa. / O Natal é na sexta, 25 de dezembro.` ✓（46 键为葡语句子，与核心一致）。
  - P4（47–64）：47–51 A/A/A/A/A ✓ · 52–55 配对 b/a/d/c ✓ · 56–59 比较级 `mais / menos / mais / menos`（81>74、24<41、57>55、15<31）✓ · 60–64 过去式 `venceu / marcou / empataram / venceu / terminou` ✓（64：Bortoleto 卡塔尔第 10 名 → `terminou`）。
  - P5（65–82）：65 A · 66 B · 67 A · 68 A · 69 B（Wrapped 尚无官方日期）· 70–75 `vestibular / redação / convocados / vagas / chamada / portões` ✓ · 76–79 未来式 `começará / farão / sairá / sairá` ✓ · 80–82 Verdadeiro / Falso / Falso ✓。
  - P6（83–100）：83 B（2026 最低薪资 1,621）· 84 B（2027 预计 1,741）· 85 A（+120）· 86 B（7.4%）· 87 B（INPC 4.93%）· 88 A（8 月 31 日送交）· 89 A（法令、12 月）· 90 A（退休金与福利）· 91 A（5 千以下不扣 IR）· 92 A（週五 18 日）· 93–96 `prevê / sai / acompanha / decidem` ✓ · 97–100 `previsão / mínimo / decreto / reajuste` ✓。
  - P7（101–112）：101 `em` · 102 `na` · 103 `é` · 104 B（`comparamos`）· 105–107 `venceu / marcou / empataram` · 108 B（`venceram`）· 109–111 虚拟式未来式 `chegar / ganhar / tiver` ✓ · 112 B `levantar`（见 §1 m1）。
  - P8（113–150）：113 A（Fuvest 第二天）· 114 A（两期）· 115 B（81 分）· 116 A（4 冠）· 117 B（57 米）· 118 A（13 日）· 119 A（6 日）· 120 B（6 日）· 121 A · 122 B · 123 B · 124 A · 125 B · 126 A（将临圈 4 支蜡烛）· 127 B（1,741 为 2027 预计值）· 128 C（Honthorst 为画家）· 129–132 Beatriz 阅读 B/B/A/A ✓（住貝洛奧里藏特；12-07 查 Unesp 成绩；12-08 在貝洛奧里藏特放假——该市在 P2 的 13 首府名单内；12-13 参加 Unesp 第二阶段，与 P5「12 月 13–14 日」一致）· 133–136 造句 ✓ · 137 `O Flamengo foi o campeão brasileiro de 2026.` ✓ · 138 `A árvore vai acender no sábado.`（`vai + 不定词`未来式）✓ · 139 `Os jogadores do Palmeiras venceram o Estudiantes.` ✓ · 140 `Em 2027, o mínimo será R$ 1.741.` ✓ · 141–144 配对 b/a/c/d ✓ · 145 A（Mané）· 146 A（6 日）· 147 A（第六冠）· 148 A（798；门票 R$ 189–798 已外部核实，见 §5）· 149 A（obrigado）· 150 写作题。
  - ex.150 范文：从 `.text.md` 原文重数，**85 词**（原始 token 86，扣孤立破折号 `—` 1 个；`×` 计为 1 个 token），在 80–100 区间内，与 KIT 一致 ✓。
  - P8 簡析全扫：无葡语残留（`no presente / no passado / no futuro / fazer a luz começar / a lista dos aprovados` 0 处）；ex.76–79 直陈式未来式、ex.138 `vai + 不定词`、ex.109–112 虚拟式未来式术语各自一致，无混淆。

## 4. 日期与星期（全部用 `date -d` 核实，America/Sao_Paulo）

11-01 週日、11-28 週六、11-29 週日、11-30 週一、12-02 週三、12-03 週四、12-05 週六、12-06 週日、12-07 週一、12-08 週二、12-09 週三、12-10 週四、12-11 週五、12-12 週六、12-13 週日、12-14 週一、12-15 週二、12-16 週三、12-17 週四、12-18 週五、12-20 週日、12-21 週一、12-25 週五、12-26 週六、2027-01-03 週日、2027-01-06 週三、2027-01-26 週二、2027-01-27 週三、2027-02-11 週四——与正文、P1 日程、P7 下期预告（VOL.8）全部一致。

- 将临期四主日：11-29 / 12-06 / 12-13 / 12-20 均为週日 ✓（第一支 11-29、第二支 12-06、第三支粉红 12-13、第四支 12-20）。
- VOL.8 预告逐项核实：12-20 週日第四支蜡烛 ✓；12-21 週一夏至 17h50 ✓（见 §5）；Enem 重考 12-15 週二 / 12-16 週三 ✓（见 §5）；《沙丘3》12-17 週四 ✓（见 §5）；12-26 週六里约圣诞聚会 ✓（见 §5）；12-25 週五圣诞 ✓。
- 数字验算：1621 × 1.0493 × 1.023 = 1740.04 → 1741 ✓；120 / 1621 = 7.40% ✓；12 月 10 日距圣诞 15 天（25 − 10）✓；ex.11 簡析「20 日是週日」✓。

## 5. 事实外部核实（2026-12-01 实测，逐项有来源）

本轮对正文全部可核事实做了外部核实（搜索当日新鲜结果，非凭记忆）：

| 事实（版内写法） | 核实结果 | 来源 |
|---|---|---|
| 解放者盃决赛：11-28 週六 17 时，Centenário，帕梅拉斯 1–0 大学生队，Sosa 52 分钟，第四冠（1999/2020/2021） | ✓ 全符 | Wikipedia「Final da Copa Libertadores 2026」；AP/Goal 等多家赛报（Sosa 52'，Arias 助攻） |
| 巴西盃决赛：12-06 週日 16 时，Mané Garrincha，史上首次单场决赛、38 届首见；格雷米奥争第六冠、帕梅拉斯争第五冠；门票 R$ 189–798 | ✓ 全符 | CBF 公布 + 多家报道（38 届首见单场决赛；Cruzeiro 6 冠、格雷米奥 5、帕梅拉斯 4；票价 189–798） |
| 巴甲第 38 轮：12-02 週三 21h30，十场同开；佛朗明哥 81 分第十冠，帕梅拉斯 74；第 37 轮佛朗明哥 2–2 科里蒂巴（11-29）；积分榜 Inter 41 / 格雷米奥 41 / 博塔弗戈 43 / 米拉索尔 44 / 雷莫 32 / 沙佩科恩斯 24；后两者已降级 | ✓ 全符 | brasileirão.com.br、Sportradar 积分榜（37 轮后）；第 38 轮帕梅拉斯 × 科里蒂巴在 Nubank Parque（Arena do Palmeiras） |
| Fuvest 第二阶段 12-06/07：31,682 人（约 31.7 千）；首日 10 道葡语 + 作文（100 分），次日 12 道专业题（100 分）；校门 12 时开、13 时关，考 4 小时；考场 11-20 公布（可与首阶段不同）；首阶段 11-01（80 道选择题，2027 年由 90 减至 80）；首榜 2027-01-26；首次在 Fortaleza 设考场 | ✓ 全符 | Fuvest 官方日程经多家报道（31,682 人；10+作文/12 题；12h/13h；1 月 26 日首榜） |
| Unesp：65,706 考生 / 5,850 名额；医学 90→105（85 经本考）；首阶段结果 + 第二阶段考场 12-07；第二阶段 12-13/14（36 道论述 + 作文，同 35 城）；终榜 2027-01-27 | ✓ 全符 | g1/Vunesp 日程（65,706；5,850；医学 90→105；12-07；12-13/14；2027-01-27） |
| 伊比拉普埃拉圣诞树：57 米、20 万以上 LED；12-05 週六 19 时点灯，9–10 号门之间，烟花；主题《复仇者：末日浩劫》，可入内参观、超级英雄空间；湖上灯光秀 + 圣诞老人；至 2027-01-03；Villa-Lobos 树 55 米 | ✓ 全符 | Prefeitura de São Paulo「Natal Iluminado 2026」通稿 + 多家报道（57 米/20 万 LED/12-05 19 时/9–10 号门/烟花/复仇者主题/至 1 月 3 日；Villa-Lobos 55 米） |
| Natal Iluminado：11-27 Praça da Sé 开幕，至 2027-01-06；Viaduto do Chá 23 米树；Praça do Patriarca 溜冰场；Viaduto Santa Ifigênia 灯光隧道 | ✓ 全符 | Prefeitura 通稿 + Wikipedia「Decoração de Natal de São Paulo em 2026」（11-27 开幕；23 米树；溜冰场；灯光隧道；至 1 月 6 日） |
| 最低工资 2027：PLN 24/2026，R$ 1,741；现行 1,621；+120、+7.4%；INPC 4.93% + PIB 2025 2.3%；算式 1621×1.0493×1.023=1740.04→1741；8 月 31 日送交国会；正式值待 12 月法令 | ✓ 全符 | 国会预算咨文 Informativo PLOA 2027（PLN 24/2026；1,621→1,741；4.93%+2.3%；7.4%）+ gov.br（8 月 31 日送交；R$ 1.741 为预计值，法令定正式值） |
| 13 薪：首笔 11-30 週一（半薪、无扣款）；第二笔 12-18 週五（20 日为週日，提前至上一工作日）；INSS 7.5%–14%；至 R$ 5 千免 IR 扣缴（Lei 15.270/2025）；INSS 退休者 2026 年 13 薪已于 4–6 月提前发放，5 月后新领者于 11-24 至 12-07 领取 | ✓ 全符 | 多家 2026-11-30 报道（第二笔 12-18 因 20 日为週日；首笔 11-30；INSS 提前 4–6 月、5 月后新领者 11-24–12-07；R$ 5 千免税） |
| 12 月 8 日圣母受孕日：13 首府市级假日（Aracaju、Belém、Belo Horizonte、Boa Vista、Cuiabá、João Pessoa、Macapá、Maceió、Manaus、Recife、Salvador、São Luís、Teresina）；非全国假日；圣保罗首府、巴西利亚、Campo Grande 当日正常 | ✓ 全符（名单逐字一致） | 多家 2026-11-27/30 报道（13 首府名单与版内逐字相同；12-08 为週二） |
| 圣保罗州立学校：末日 12-18 週五；假期 12-19–31；2027-02-11 开学；市立首府至 12-22 | ✓ 全符 | Seduc-SP 2026 校历（末日 12-18；假期 12-19–31；市立 12-22）；开学 2027-02-11 |
| 夏至：12-21 週一 17h50（巴西利亚时间），南半球一年最长日 | ✓ 全符 | timeanddate/JPL DE440（2026-12-21 20:50 UTC = 17:50 Brasília） |
| CCXP26：12-03–06，São Paulo Expo；Elijah Wood +《指环王》25 周年 panel 週五 4 日；Samuel L. Jackson 与 Stallone 週六 5 日；Marta 女足世界杯 panel 週日 6 日；週六票售罄 | ✓ 全符 | Omelete/CCXP 官方日程（12-03–06；Wood 3–4 日；25 周年 panel 週五；Jackson/Stallone 週六；Marta 週日；週六售罄） |
| 《Amadeo e o Hipotético Mundo Novo》：12-03 週四首映；巴西 2D 动画、无 AI、104 分钟；Amadeo 在 19 世纪奴隶制巴西先于欧洲人发明相机；第 50 届圣保罗影展；世界首映 6 月上海电影节 | ✓ 全符 | 多家报道（12-03 首映；2D 无 AI；104 分钟；50ª Mostra；上海 6 月世界首映） |
| F1：阿布扎比 GP 12-06 週日 10 时（巴西利亚时间），Yas Marina，收官战；Antonelli（梅赛德斯）墨西哥夺冠、卡塔尔 11-29 获胜；Bortoleto（奥迪）卡塔尔第 10 名、14 名 15 分；Câmara（哈斯）；车队第 7 名 Haas 31 × Audi 29；车手第 3 名待定；排位赛週六 11 时（巴西利亚时间） | ✓ 全符 | F1 2026 赛季报道（Antonelli 墨西哥夺冠、卡塔尔获胜；Bortoleto 14 名 15 分；Haas 31 × Audi 29；阿布扎比 12-06 10 时；排位赛 14:00 GMT = 11 时 Brasília） |
| Enem 重考：12-15 週二 / 12-16 週三（VOL.8 预告） | ✓ 全符 | Inep 官方（重考 12-15/16） |
| 《沙丘3》巴西上映 12-17 週四（VOL.8 预告） | ✓ 全符 | Warner/多家报道（巴西 12-17；北美 12-18） |
| 里约跨年：12-31 Copacabana，13 个舞台、70 多场演出；12-26 週六「Encontro de Natal」（Zeca Pagodinho、Alcione、Jorge Aragão） | ✓ 全符 | Prefeitura do Rio 报道（13 palcos、70+ atrações；12-26 Encontro de Natal） |
| 图片授权 5 张 | ✓ 全符 | assets/CREDITS.md：Luis Dantas（PD）、Honthorst《朝拜聖嬰》1619–1620（PD）、Gary Todd（CC0）、Camões《盧濟塔尼亞人之歌》初版 1572（PD）、Ferrigno《Rua 25 de Março》1894（PD） |

- 未核实项：Spotify Wrapped 2026 日期——截稿（11-30）时 Spotify 未宣布，版内已明确标注「只是猜测、非宣布」，并列为 TO-FILL F 由填数轮处理；本轮不将其列为问题。模拟器降级概率三数无具名来源（M9）与复仇者上映日（R3-n1）为已知裁决项，见 §9，不复列。
- 模拟器百分数说明：两组模型数（84.9/63.9/39.2/12.0 与 90.5/47.5/45.3）是各队各自的降级概率，不是分布占比，故合计不必为 100；版内已明确标注「是模型的计算，不是事实」，无误导。

## 6. 繁體中文讲解层

- `check_edition.py` 本轮重跑：**PASS**（removed 0 / added 0 字面量；全部 CJK 在表/家具/核心范围内；**zh-tw 简体专用字：none**）。round2 的 FAIL (22) 观察项已解决——翻译表已随 fix1/m1 同步。
- 譯註 25 条（P2–P6 各 5 条）+ P1 桥接句 4 条全部在渲染中存活，词头均真实出现于对应正文；`gates.py` 的 `gloss headwords survive in render: 0 missing` ✓。
- P7 金句 8 条逐字与源文章核对无误，各出现 2 次 + `(Página n)` 标注 + 繁中讲解齐全（见 §2 M6）。
- P7 三段语法小结已译为繁中；`ERROS COMUNS` 四条纠错与正文事实一致（2025→2026、11 月→12 月、週日→週三、週六→週日）；读者园地葡语范文与葡语说明原文逐字保留，繁中标签与说明准确，VOL.8 顺延承诺与 P7 下期预告一致。
- 图注 5 条译为繁體中文（round1 已裁定接受，brief 列入讲解层）：P1/P3/P5/P7/P8 逐条核对无误，人名/作品名译法符合台港习惯，出处行保留原文，图片授权信息完整。
- P7 语法正文三段保留葡萄牙语（round1 已裁定接受，W49 先例）。
- 简繁独立：繁体版无简体专用字；片名《復仇者聯盟：末日浩劫》、球队名 帕梅拉斯/佛朗明哥、週日/盃/十二碼等用语按台港习惯，与简体版各自原生撰写，非转码。
- ABSTRACT.txt：繁體中文单行、无 ASCII 双引号，含刊名、目标语、A2–B2、150 题与本期真实主题（巴西盃决赛、解放者盃第四冠、第 38 轮、Fuvest/Unesp、13 薪、圣诞树、最低薪资 1,741），符合 SOP §9。

## 7. 八版目检（从当前 print PDF 渲染 72 dpi PNG，逐页看）

- P1：头条图片（Mané Garrincha）+ 标题旁置，无重叠；P1 顶部条带与标题间隙正常；目录区 7 条 + 徽章齐全；无溢出、无文字穿线、无页脚侵入。
- P2：13 首府列表 + 日历表 + 13 薪两栏，栏间无重叠；`VOCÊ SABIA?` 框完整；无溢出。
- P3：Honthorst 画 + 图注 + 出处行齐全；三篇文章 + 词汇栏；中部留白为核心版式（短文 + 固定练习起始位），非缺陷。
- P4：赛程表十场 + 积分榜 + 降级概率两组模型，数字无遮挡；图表标签清晰。
- P5：Gary Todd 图 + 图注齐全；Fuvest/Unesp 两栏；中栏跨栏续句（「primeira fase e os locais da segunda fase」）为正常跨栏接续，阅读顺序正确。
- P6：工资图表（2026/2027 两柱，2027 略长）+ Fonte 行 + 时间线，无遮挡；数字标签完整。
- P7：金句 8 条 + 三段语法 + 读者园地 + 下期预告，版面完整；无溢出。
- P8：答案区 1–150 + 簡析 + 写作范文，结束于页脚之上；Ferrigno 图 + 图注齐全。
- 5 张图片 + 全部出处行均在位；无一处溢出、重叠、断行穿字、页脚侵入。

## 8. 机械门禁（本轮独立重跑，全部通过）

| 门禁 | 本轮结果 |
|---|---|
| `gates.py`（版目录） | **17/17 PASS**，FAILURES: none。P1 顶条间隙 278.1 px；P1 标题 34 非空字符（≤56）。 |
| `tools/p8.py compare`（core-pt P8 vs 本版 P8） | **CLEAN**。150/150 noted，missing=[] extra=0 uncertain=[] keydiff=[]。 |
| `tools/occlusion_audit.py` | **0 flags**（自检阳性对照 OK，6 类检测均触发）。 |
| `tools/boxtitle_check.py`（版目录；注意：须传版目录而非 svg 目录） | **0 DEFECT / 0 OBSERVE / 0 marginal**。29 标题，282 正文行。 |
| `tools/freeze.py baseline`（core-pt 重建） | **8/8 SVG 逐字节相同**。 |
| `tools/freeze.py diff`（core-pt vs 本版） | exit 0。新增 CJK **2933**（与 m1-fix2 预期一致：2935 − 2，m1 一处改动所致）；新增拉丁串 299（均为讲解片段，已裁定，非新增葡语正文句）。分頁新增 CJK：P1 196 / P2 168 / P3 223 / P4 155 / P5 179 / P6 137 / P7 344 / P8 1531。 |
| `check_final50.py`（fanout-C 脚本） | **PASS**。词 multiset print == web；TO-FILL 12/12；P8 最小字号 **10.125 pt**（在 SOP §1.1 特许下限 9.75 pt 之上；最大 34.5 pt）。 |
| 溢出扫描（`sweep_r3.py`，proof2 脚本的复本） | **0 flags**。 |
| `check_edition.py`（fanout-C 脚本，版 + zh-tw） | **PASS**（rc=0；removed 0 / added 0 字面量；全部 CJK 在表/家具/核心范围内；zh-tw 简体专用字：none）。round2 的 FAIL (22) 观察项已解决——翻译表已随 fix1/m1 同步，本轮复核通过。 |
| VOL 号 | `tables.py vol 2026-w50` → vol 7，与印品 VOL.7 一致。 |

## 9. 已知裁决项（非阻塞，本轮不复列为问题）

按任务书，这些项由填数轮统一处理，本轮核实后不列入问题清单：

1. **M9**——核心层「另一模拟器」三组降级概率数无具名来源。版内已明确标注「是模型的计算，不是事实」，无误导；填数轮处理。
2. **R3-n1**——《复仇者：末日浩劫》巴西上映日：版内两处写 17 日（P3「O filme estreia em 17 de dezembro」、P7 VOL.8 预告「Quinta, 17: estreiam «Vingadores…»」）。本轮外部核实确认正确日期为 **16 日**（多家巴西影讯日历：16/12《复仇者》、17/12《沙丘3》），即裁决正确；填数轮统一修正，本轮不复列。
3. **core-pt `.text.md` 6 行错配**——核心层遗留问题，与本版无关，由填数轮处理。

## 10. 观察项（非问题，不阻塞定稿）

1. **cards/ 已是当前版**：`cards/` PNG 时间戳 2026-12-01 08:56，与 m1 渲染（print PDF 08:56）一致——非旧版，无需重渲。KIT §3 的「21:23 UTC」为旧文字，未同步新时间戳，仅为台账文字滞后，不影响成品。
2. **assets/CREDITS.md 表头滞后**：文件头仍写「VOL.6 (PT core, W49)」，内容与本版实际使用一致（5 张图 + natal.jpg 的授权信息均与本版相符；「本週未用 natal.jpg」一句指 W49，当时属实）。为构建资产文件、非读者可见内容；建议下轮顺手更新表头，不阻塞定稿。
3. **TO-FILL A–G（7 项）**：按设计待填数轮处理（12-02 赛果、12-06 决赛与 Fuvest 作文题、Unesp 首阶段结果与考场、Spotify Wrapped 日期等），本轮已核对 A–G 均原样保留、未预写。本轮未发现 TO-FILL 之外的缺失信息。
4. **P3/P6 中部留白**：核心版式（短文 + 固定练习起始位），非缺陷（round1/2 同）。
5. **P6 2026/2027 两柱视觉长度接近**：2027 柱确为略长，数值标签清晰，无误导。

## 11. 方法说明

- 本轮从头全量重做，未轻信前轮结论：150 题逐题重推（题面 × 正文 × 图表 × P8 答案区四方对照）；全部日期用 `date -d` 核实星期；全部可核事实当日外部搜索核实（非凭记忆）；8 页逐页渲染目检；9 项机械门禁独立重跑（含每轮必跑的 `boxtitle_check.py`）。
- `.text.md` 完整性按任务书逐项重查（M6/M7/M8 全部计数见 §2），另做 print 文字层与 `.text.md` 正文 multiset 差分逐项核对，无内容缺失。
- 核查范围：渲染成品（print/web PDF、`.text.md`、SVG、cards/）+ KIT + FIX2/FIX3/FIX4-LOG + ABSTRACT.txt。未改任何版文件，未跑 insert.py / lint --write / git 命令，未直接 import `content*.py`。

---

**结论：定稿。** 本轮全量校对零问题；已知裁决项（M9、R3-n1、core-pt `.text.md` 错配）按任务书由填数轮统一处理，不计入问题。版可交付填数轮。
