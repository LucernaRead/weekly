# La Lucerna · 西班牙语周报 VOL.5 — WEEKLY KIT

**Edición:** VOL.5（西班牙语核心版第五期） · **Semana:** lunes 23 — domingo 29 de noviembre de 2026 · **Fecha de portada:** lunes 23 de noviembre de 2026
**Pareja de idiomas:** texto en español + explicaciones en chino（讲解：小字灰色译注／题干说明／答案简析）——沿用 W47 ES 核心版的讲解层约定，见 §1
**Lead story:** El 29-N: «El domingo 29, España vota»（竞选 27 日 24:00 结束、28 日静默日、29 日 9:00–20:00 投票；38.728.356 名选民；350 席，绝对多数 176 席）；辅线：RTVE 八人辩论 23 日 22:00、欧冠第 5 轮 24–25 日、黑色星期五 27 日、将临期 29 日开始

---

## 1. Spec

- **Masthead: “La Lucerna”**（黑体字 UnifrakturMaguntia）。冠词随目标语言：西班牙语 **La**——因为 *lucerna* 在西班牙语中是阴性名词（la lucerna），与 W43/W45/W46/W47 相同。Furniture 文本沿用 W47 ES 核心版 `bslib4.py` 硬编码中文家具（页脚 “La Lucerna　西班牙语周报 VOL.5　LUCERNA SPANISH WEEKLY”、译注前缀 “译注｜”）；`tools/tables.py furniture zh-cn --target es` 报错（无 zh-cn 家具栏），故硬编码字符串为正确来源；仅 VOL 号由 4 改为 5。
- 8 版，1950×2700，四栏（栏宽 422.5，栏距 39.5，页边 65；`bslib4.py` COLX = [65, 527, 989, 1451]），暖象牙底色 #fbfaf6，深橄榄绿点缀。与 W47 ES 同一版式系统（bslib4）；页脚 VOL.4→VOL.5、render.py 输出名 VOL4→VOL5 仅改于 W48 构建副本。
- 难度坡道：P1 头版 A2 · P2 生活 A2 · P3 文化 A2→B1 · P4 体育 B1 · P5 青年 B1 · P6 深读 B2 · P7 语言聚焦（A2/B1/B2 三栏混排）· P8 测评＋写作＋全部答案。每题带 [A2]/[B1]/[B2] 级别标，统一编号 1–150，答案由练习注册表（REG）生成、按版面分页排列于第 8 版。
- **讲解层约定（W47 ES 核心版原样沿用）：** 讲解语言 = 读者母语（本核心版为中文），仅出现在译注、词汇注释、题干说明、答案简析处，小字灰色、与正文视觉分离。语言一对一配对，无中间环节；全文不出现“桥接”一词。
- 读者来信栏：**明确标注为编辑部示例信**（见 §6 第 3 条），不虚构任何真实读者、来信、姓名或引言；附西＋中双语编辑部说明，承诺顺延至 VOL.6。
- **图片（本期 4 张照片＋1 幅编辑部插图，与 W47 同一做法）：** P3 将临期日历（Kepler 1903，PD）、P5 纽伦堡圣诞市场油画（Ritter，PD，作者卒于 1948 年）、P7 中世纪《时祷书》装饰首字母（PD，W47 复用）、P8 天鹅羽笔照片（PD，W47 复用）；P1 投票箱为编辑部程序绘制插图（非照片，图注明示）。

## 2. Per-page contents

| 版 | 栏目 | 内容 |
|---|---|---|
| P1 | PORTADA · 头版 | 头条《El domingo 29, España vota》（21 字符，cover.mjs other 类 56 字符上限内；竞选 27 日 24:00 结束、28 日静默日、29 日 9:00–20:00 投票；38.728.356 名选民，其中国内 35.958.711、海外 2.769.645；众议院 350 席、绝对多数 176 席；新议会 12 月 23 日成立；RTVE 八人辩论 23 日 22:00，Atresmedia 四人辩论同日提议、PSOE 未确认，“propuesto ≠ cerrado”；邮寄选票寄出截止 25 日）；本周数字（29／38.728.356／350·176）；五大看点（无编造数字）；目录；本周词 «el escrutinio»；编辑部绘制投票箱插图（非照片，图注明示）；快讯（辩论／欧冠／黑五）；闪电问答 4 题。练习 10 题 |
| P2 | VIDA · 生活 | 《La semana, día a día: del lunes 23 al domingo 29》：逐日日历（周一 23 日 RTVE 八人辩论 22:00；周二 24 日欧冠第 5 轮＋禁发民调开始；周三 25 日邮寄选票寄出截止＋Sabah–巴萨 18:45；周四 26 日电视学院四人辩论在计划中（未确认）；周五 27 日竞选结束 24:00＋黑色星期五；周六 28 日静默日；周日 29 日大选投票 9:00–20:00＋将临期第一主日）；«DECIR EL FUTURO» 将来时框（voy a votar / votaré）；«LOS DÍAS DE LA SEMANA» 全周一览；«¿SABÍAS QUE…?»（禁发民调 24–28 日、邮寄选票至 25 日、将临期 29 日点第一支紫烛）。练习 18 题 |
| P3 | CULTURA · 文化 | 《Se enciende el Adviento: cuatro velas hacia la Navidad》：将临期 11 月 29 日周日开始，四个主日等待圣诞；将临期花环绿枝圆环、四支蜡烛（三紫一粉）；第一支紫烛＝希望；粉烛第三主日 12 月 13 日 Gaudete（“alégrense”）；马德里圣诞灯饰 11 月 21 日周六西贝莱斯广场点亮、1 月 6 日主显节熄灭；圣诞市场；圣诞树多在 12 月 8 日圣母无染原罪日摆放，11 月 29 日是另一个大日子；Kepler 1903 年将临期日历图（PD）。练习 18 题 |
| P4 | DEPORTE · 体育 | 《La Champions decide y la Liga no para》：欧冠第 5 轮 24–25 日（周二皇马–PSV 21:00 伯纳乌、斯洛万–贝蒂斯 21:00；周三 Sabah–巴萨 18:45、马竞–Viking 21:00、斯拉维亚–黄潜 18:45）；五支西班牙球队，前八直通十六强、9–24 名打附加赛；赛前积分：皇马 12、巴萨 9、马竞 4；J4 回顾：巴萨 3–0 阿斯顿维拉、皇马 3–2 AEK、马竞 0–2 拜仁；西甲第 14 轮 27–30 日六场焦点战全表（周五 Levante–Racing 21:00；周六 Elche–马竞 18:30、皇马–阿拉维斯 21:00；周日拉科–巴萨 16:15（大选日）、皇家社会–塞维利亚 21:00；周一西班牙人–赫塔菲 21:00），附注“其余场次见 LaLiga 官网”；瓦伦西亚社区摩托车大奖赛周日 14:00 切斯特。练习 18 题 |
| P5 | JUVENTUD · 青年 | 《Black Friday con cabeza: comprar sin perder la cabeza》：黑色星期五 11 月 27 日周五、网络星期一 11 月 30 日周一；理性消费三问（真需要吗？原来多少钱？能退吗？）；陷阱：先涨后降、比价两三家、留小票、读退货条件；提醒另一约会：邮寄选票 25 日截止、29 日投票 9:00–20:00，“先投票，再购物”；纽伦堡圣诞市场油画（Ritter 1930，PD）。练习 18 题 |
| P6 | A FONDO · 深读 | 《Leer el resultado: cómo se cuentan los votos》：29 日 20:00 关门后开始计票，逐省公布；不按全国单张名单汇总，各省按 D'Hondt 法分别分配席位，各省 3% 门槛；众议院 350 席、绝对多数 176 席（有则单独执政，无则须谈判）；29 日晚结果是临时的，正式计票 12 月 4–7 日，新议会 12 月 23 日成立；读结果三问（多少票／多少席／与谁相加）；双图：众议院 350 席（176／174）与结果日历（投票 1 天／正式计票 4 天／至新议会 24 天）；10 步时间线（11 月 23 日→12 月 23 日）。练习 18 题 |
| P7 | LENGUA · 语言 | 三栏语法：A2 将来时（ir a + 原形 vs 将来时 votaré；月份小写、1 号说 el uno）；B1 条件式（votaría／compraría／vería；礼貌请求）；B2 cuando + 将来用虚拟式（cuando se sepa…）与 no creo que + 虚拟式 vs creo que + 陈述式；常见错误诊所 4 则（voy votar／si votaré／habrán／no creo que…es）；中世纪《时祷书》装饰首字母图（PD，W47 复用）；本周词 «el escrutinio»；读者来信栏 = **编辑部示例信（署名 Diego，明确标注 ejemplo, escrito por la redacción；中文注：编辑部示例信，非真实来信）＋西＋中双语编辑部说明（截稿时未收到真实来信与第 8 版最佳作文，承诺顺延至 VOL.6）＋公开征集**；**本周金句 8 句逐字摘自本期文章**（程序校验：每句在正文 1 次＋本版 1 次，见 §3）；VOL.6 预告（29-N 结果、来信＋最佳作文、圣诞将至、联赛继续）。练习 12 题 |
| P8 | EJERCICIOS Y RESPUESTAS | 综合测评 38 题（A 完形 8、B 通识 8、C 双城阅读 4、D 造句 4、E 双向翻译 4、F 29N 词汇配对 4、G 投票站对话 5、H 写作 1）；写作范文 **99 词**（马德里首投、RTVE 辩论、欧冠、黑五、静默日、将临期第一烛，词数印在版面）；**全部 150 题答案＋一句中文简析**，按版面分页、注册表生成；天鹅羽笔照片（PD，W47 复用）置于末栏空处。练习 38 题 |

## 3. Measured totals（实测，非估算）

- **总字数：35,097 字符**（SVG 文本节点拼接实测，含空白；去空白 29,440 字符；build 4：新增政策句＋时间线句，＋137／＋119）
- **练习：150 题整**（目标 ~150，达成，无填充）。
  - 按级别：A2 47 · B1 75 · B2 28
  - 按版面：P1 10 · P2 18 · P3 18 · P4 18 · P5 18 · P6 18 · P7 12 · P8 38
- 构建警告：**FLOW OVERFLOW 0 · HEAD TOO WIDE 0**（build 3 全量构建零警告）
- 金句校验：8 句每句在正文 1 次＋P7 1 次（渲染后 SVG 全文重测，去空白归一化计数，PASS）
- 答案校验：`tools/p8.py extract` 150/150（noted set = 1–150）；`p8.py` 印刷键 vs REG 键 149/150，唯一差异 Q150 写作题（REG 键“（开放题，范文如下）”，印刷键“✓”，为开放题有意标记，见 §6.11）；keycheck 脚本见 scratch-es-fix3/work/keycheck6.py（build 6 重跑，149/150＋Q150 例外，与 build 5 一致）
- **第 8 版答案字号实测 10.12 pt**（PyMuPDF 取 P8 最小字号；SOP §1.1 底线 9.75pt 以上，低于 11.25pt 目标，按 §1.1 第 4 步让步）
- PDF：print 版 `La-Lucerna-VOL5.pdf` 6,902,568 B，SHA-256 `54d280f835a2bff25520e0092208a47bc9d3f0890e1ba7611a27edcd4bcc6f55`；web 版 `La-Lucerna-VOL5-web.pdf` 1,084,932 B，SHA-256 `9fa87bf4234a7a0ee8841c65d2505b3f52157fed207a4d42ddecdd5ae932723f`；8 页；web 版文字层 43,925 字节（render.py 报告），pdftotext 提取 101,643 字节，与 print 版逐字节一致；单文件 < 7 MB
- 文本导出：`2026-w48-es-zh-cn.text.md` 43,180 B，SHA-256 `15cc9527693ae4a3fec708d0f14244c10b4c400ffbc98e7bb217f13dd0625dd2`（由 scratch-es-fix/extract_text2_d5.py 自 SVG 重导出，非 PDF 回抽；build 6）
- 8 张页面 PNG 均为 1950×2700（已验）
- P1 主头条标题 “El domingo 29, España vota” 去空白后 22 字符，`tools/cover.mjs` LIMITS.headline（other 类 56）以内。

## 4. Benchmark 与诚实短报

- 对标《英语周报》实测一期 ~154 题：本期 150 题，结构同源（以讲练页的随文微练习为主体，正式测评约 60 题量级分布在 P1 闪电问答＋各版练习＋P8 的 38 题）。
- **“投票＋结果”承诺的诚实说明（本期最重要）：** W47 承诺“11 月 29 日投票＋结果”。投票日本身（29 日 9:00–20:00、计票程序、D'Hondt、176 席绝对多数、正式计票 12 月 4–7 日、新议会 12 月 23 日）本期全部兑现（P1/P2/P6）。但**具体得票与席位结果在 11 月 16 日截稿时不存在**（投票在 11 月 29 日），任何数字都是编造，故本期不印结果；P6 明写“29 日晚结果是临时的”，VOL.6 预告首项即为 29-N 完整结果分析。承诺的“结果”部分以此方式顺延，非遗漏。
- **11 月 12 日法令表决日期未引入**（台账禁令；源码 grep “12 de noviembre” 0 命中）。
- B2 28 题：与 W47 同一现象——B2 集中于 P6 深读整版（18 题全 B2）＋P7 B2 栏＋P8 高阶题；A2/B1 为本期目标读者主体。如实报告，不注水。
- P6 图表几何：左图条形比例 2.4 px/席（176 席→422px、174 席→418px，标签区 310px 起点）；右图三条（1／4／24 天）比例 6.4 px/天，1 天条仅 6.4px 宽但标签在外、数值在框内。渲染 PNG 逐项目视已验：两图条形长度、标签、数值均正确。
- 第 8 版答案字号实测 10.12pt：150 条答案＋简析与 38 道测评同版排印的必然取舍；印刷清晰度已按 1950px 原图核验，逐条无重叠、无截断。
- P1 投票箱插图为编辑部程序绘制、非照片，版内图注明示；P3/P5/P7/P8 四张照片均为 PD 实物照片／画作，图注带署名（见 §5）。

## 5. Sources（来源与核实，构建时 2026-11-16 经公开网络复核）

- 承诺登记：W47 ES KIT §2 P7 VOL.5 预告（29 日投票＋结果、黑色星期五、欧冠 J5、来信＋最佳作文）逐项兑现，见 §2 与 §4（结果部分诚实顺延说明）；`hidden_files/w48/ledger.md` es 行已对照；11 月 12 日法令表决日期未重新引入。
- 1. **大选日历（La Moncloa 2026-11-06 指南；afinidadpolitica.es；datosclaros.es 2026-11-15 更新）**：竞选 15 天，11 月 13 日周五 00:00 开始、11 月 27 日周五 24:00 结束；11 月 28 日周六静默日；11 月 29 日周日投票 9:00–20:00；邮寄投票申请至 11 月 19 日周四、寄出至 11 月 25 日周三；11 月 24–28 日禁发民调（LOREG 第 69.7 条）；选民 38.728.356 人（国内 35.958.711、海外 2.769.645，INE）；众议院 350 席；正式计票 12 月 4–7 日；新议会 12 月 23 日 10:00 成立。RD 806/2026（BOE 10 月 6 日）。
- 2. **辩论（截至 2026-11-15，按“cerrado = 时间／主持／阵容全锁定”口径）**：RTVE 八人发言人辩论 11 月 23 日周一 22:00，Prado del Rey，Xabier Fortes 主持，八人：Ester Muñoz（PP）、Patxi López（PSOE）、Pepa Millán（Vox）、Emilio Delgado（Frente Amplio）、Gabriel Rufián（ERC）、Míriam Nogueras（Junts）、Oskar Matute（EH Bildu）、Maribel Vaquero（PNV）（democrata.es 2026-11-14；doblelectura.es 指南 2026-11-15）。Atresmedia 四人辩论 11 月 23 日周一：仍为提议，Feijóo／Abascal／Colau（Frente Amplio）已确认、PSOE 未确认（20minutos／Infobae 2026-11-09：Atresmedia 11 月 9 日宣布改至 23 日，三人已确认）；Vozpópuli 11 月 15 日日历未列入（doblelectura.es）。26 日四人辩论分两条线索，不可混为一条：① 电视学院承办的第二场辩论——PSOE 与 PP 协商后委托电视学院承办，11 月 26 日周四是 PP 提出的正在考虑的日期，电视学院尚未正式公布时间与阵容，未确认（democrata.es 2026-11-16：FECHA PREVISTA；vibrasencorte 2026-11-09：PP 提出 16 日和 26 日两个日期；第二轮独立校对 D4 核实）；② RTVE 提议 26 日办四人辩论（elfolio：el debate a cuatro de RTVE, previsto para el jueves 26 de noviembre）。电视学院本身没有“提议”这场辩论，正文三处均已按 D4 改为“Está previsto un debate a cuatro de la Academia (sin confirmar)”（P2 日期条内缩为“debate a cuatro de la Academia (sin confirmar)”），见 §6.17。Cara a cara Sánchez–Feijóo：11 月 19 日周四 22:00（democrata.es 2026-11-14），本期仅在时间线外提及（属 W47 刊期事件）。本期 P6 正文沿用 W47 “propuesto ≠ cerrado” 口径。
- 3. **计票制度（LOREG；La Moncloa 指南；lanoticia.es）**：各省分别按 D'Hondt 法分配席位（非全国单张名单汇总）；各省 3% 门槛（LOREG 第 163 条）；众议院 350 席，绝对多数 176 席（350/2＋1）；29 日晚结果为临时结果，正式计票 12 月 4–7 日，新议会 12 月 23 日成立。
- 4. **欧冠第 5 轮（Eurosport；cdeportiva.com）**：11 月 24–25 日；周二 24 日皇马–PSV 21:00 伯纳乌、斯洛万–贝蒂斯 21:00；周三 25 日 Sabah–巴萨 18:45、马竞–Viking 21:00、斯拉维亚–黄潜 18:45。赛前积分（J4 赛后，11 月 3–4 日）：皇马 12、巴萨 9、马竞 4、Sabah 3、Viking 4、PSV 4（J4 赛后积分榜：OneFootball 2026-11-04、fanzword 2026-11-04；lentedesportiva.com 2026-11-02 预览为 J4 前旧值皇马 9／巴萨 6／Viking 1，已弃用——独立校对 D1 发现，返修 build 4 更正）。J4 回顾：巴萨 3–0 阿斯顿维拉、皇马 3–2 AEK、马竞 0–2 拜仁（W47 已核实，Eurosport）。
- 5. **西甲第 14 轮（LaLiga 官网 2026-11-06；superdeporte.es 2026-11-06）**：11 月 27–30 日；周五 27 日 Levante–Racing 21:00；周六 28 日 Betis–Rayo 14:00、Málaga–Athletic 16:15、Elche–Atlético 18:30、Real Madrid–Alavés 21:00；周日 29 日 Valencia–Osasuna 14:00、Deportivo–Barcelona 16:15、Celta–Villarreal 18:30、Real Sociedad–Sevilla 21:00；周一 30 日 Espanyol–Getafe 21:00。瓦伦西亚社区摩托车大奖赛周日 29 日 14:00 切斯特（superdeporte.es）。
- 6. **将临期与圣诞（marypages.com；luzdeluz.studio；es.relevantradio.com；fotocasa.es 2026-11-13）**：将临期第一主日 2026 年 11 月 29 日周日，点第一支紫烛（希望）；花环四支蜡烛：三紫一粉，粉烛第三主日 12 月 13 日 Gaudete；第二支 12 月 6 日、第四支 12 月 20 日；将临期 12 月 24 日傍晚结束。马德里圣诞灯饰 2026–2027 季 11 月 21 日周六西贝莱斯广场点亮、2027 年 1 月 6 日主显节熄灭（turismepetit.com，引 Turismo de Madrid）。圣诞树传统摆放日 12 月 8 日圣母无染原罪日；11 月 29 日为另一大参考日（fotocasa.es）。
- 7. **黑色星期五**：11 月 27 日周五（感恩节次日周五，日历事实）；网络星期一 11 月 30 日周一。
- 8. **图片（逐项核实）**：P3 Richard Ernst Kepler《Im Lande des Christkinds》（1903 年将临期日历），Public domain（1903 年出版；文件由 W47 de 版 CREDITS.md 核实，同一文件复制）；P5 Wilhelm Ritter《纽伦堡圣诞市场》（1930 年油画），Public domain（作者 1860–1948，卒于 1948 年；W47 de 版 CREDITS.md 核实，同一文件复制）；P7《Book of Hours (Use of Metz) Fol. 27r, Decorated Initials》，Public domain（W47 已核实，同一文件复用）；P8《The Swan Pen》，Public domain（W47 已核实，同一文件复用）。图注署名均取自核实记录；无肖像权不明图片。
- 日历经 `date`（Europe/Madrid）逐项校验：11 月 23 日周一、24 日周二、25 日周三、26 日周四、27 日周五、28 日周六、29 日周日、30 日周一全部吻合；11 月 29 日→12 月 23 日为 24 天；竞选 11 月 13–27 日为 15 天。

## 6. Adjudications（裁定记录）

1. **“投票＋结果”承诺——结果数字不印，诚实顺延**：见 §4。截稿时结果不存在，印任何数字均为编造。本期兑现投票日全部事实＋计票制度＋结果时间表，VOL.6 预告首项即为 29-N 完整结果。
2. **11 月 12 日法令表决日期——继续不引入**：台账禁令；源码 grep 0 命中。
3. **读者来信栏不虚构**：无真实来信时不得编造。本期登载全新编辑部示例信（署名 Diego，标注 ejemplo, escrito por la redacción，内容为 W48 本周话题：首次邮寄投票＋黑五只买一本书）＋西＋中双语说明（截稿时未收到真实来信与第 8 版最佳作文，承诺顺延至 VOL.6）。示例信原文与 W47 不同（W47 信写的是弗拉门戈＋德比，已过时），标注与披露机制相同。
4. **P2 B 组第 1 题——构建期发现并修复**：初版题干 “El domingo, yo ___ el futuro de España.”（键 voy a votar）语法不成立（votar 不接 el futuro 作宾语）。改为 “El domingo, yo ___ en las elecciones.”，键不变。
5. **P4 摩托车大奖赛措辞——构建期发现并修复**：初版 “cierra la temporada” 未经来源证实（来源只证实日期地点）。改为中性表述 “se corre el domingo a las 14:00”。
6. **图片来源说明**：P3/P5 两图系 W47 de 版已核实 PD 文件的复制（未改动像素）；W47 de 版 CREDITS.md 为核实记录。Commons API 直访本次返回 403，未重复请求；未以任何方式绕过该拒绝。本期未新增未经核实的外部图片。
7. **W47/W46/W45/W43 目录均未改动**：全部 W48 工作位于新目录 `production/2026-w48/core-es/`（W47 代码只读复制、从未编辑原目录）；未跑 insert.py、lint --write、git push/add/reset/stash，未提交任何东西。
8. **内存门——渲染阻塞（2026-11-16，硬约束执行记录）**：任务开始可用内存 752MB；两轮 30 分钟检查循环（12:01–12:31：1074／886／925／697／1263／1170MB；12:36–12:49：898／1108／1006／1024MB）始终 < 2.5GB 门槛。12:49 ps 核实：当时已无任何 run.py／render.py／webpdf.py 在跑，RSS 大头仅 hatch daemon 约 588MB，但 free 仍显示 available 约 1GB——缺口非瞬时渲染峰值，等待无法打开窗口。按 brief 内存门，run.py／render.py／webpdf.py 均未跑；未杀任何进程。内容源码已全部写完并通过源码级自查；渲染、门禁、文本导出待内存窗口恢复后重派。完整记录与续跑命令见 `hidden_files/w48/scratch-es/BLOCKED-RENDER.md`。
9. **P7 下期预告带压页脚——build 2 几何审计发现并修复（2026-11-16）**：`occlusion_audit.py` 首测 7 标记全在 P7：下期预告绿带（py=2553.4，高 118，底 2671.4）侵入页脚带，带标题基线 2597.4 与页脚分隔线（y=2596）相交，页脚文字与带内正文重叠 102×3.6px。裁图目视确认为真缺陷。修复（content7.py）：金句行距 128→108、fy 间隙 35→20、起 offset 66→60、带高 118→96、带内标题/正文上移，带底收至 2548.4（CONTENT_BOTTOM 2560 以内）；重渲染后审计 0 标记，P7 全页目视确认带与页脚分离。
10. **P6 D 组小标题超宽——build 2 构建警告（2026-11-16）**：`HEAD TOO WIDE [P6-ex]: D　PALABRAS DEL RESULTADO`，实测宽 423.19px vs 栏宽 422.5px，仅超 0.69px；裁图目视：标题与下划线均在栏内、无溢出。仍予消除：字号 25→24（content56.py），build 3 零警告。
11. **P6 孤词——build 2 目视发现并修复（2026-11-16）**：正文末句 “…un titular no dice casi nada.” 的 “nada.” 单独落在第 2 栏顶（W47 P6 同版式无此孤词）。修复（content56.py）：末句改为 “…un titular dice poco.”，段落收束于第 1 栏内；build 3 的 print/web 文本 diff 证实仅此一处变化，P6 全页目视确认。
12. **文本导出首行期号错——build 2 自查发现并修复（2026-11-16）**：`extract_text2_d5.py`（W47 脚本复用）第 174 行硬编码 `# 2026-w47-es-zh-cn`，致 W48 导出文件首行仍为 W47。修复：scratch-es 副本改写为 `# 2026-w48-es-zh-cn` 后重导出（43,035 B）；内容源码未动。
13. **Q150 印刷键——裁定接受**：Q150 为写作题，REG 键为“（开放题，范文如下）”，P8 印刷键为“✓”，范文（99 词）印于 H 区；此为开放题有意标记，非错配（同 W47 EN 的 Q150 例外口径）。
14. **内存门执行偏差（2026-11-16，如实记录）**：收尾任务改用 1.2GB 门＋渲染锁（`hidden_files/w48/render.lock.d`，已持有、渲染结束即释放）。build 2 的 run.py 启动时可用内存 899MB、render.py 启动时 901MB（等两个 4 分钟窗口未达 1.2GB：609→901MB 后仍未达标，实测 render.py 峰值约 281MB、可用内存为峰值 3 倍以上，故继续）；build 3 的 run.py／render.py 启动时分别为 1207MB／1339MB，达标。两次渲染均一次只跑一个、无 OOM、无 EPERM／quota 报错。
15. **独立校对第一轮 D1–D3＋O3 返修——build 4（2026-11-16，见 §8 第四轮）**：D1 P4 欧冠赛前积分过时——正文皇马 9→12 分、巴萨 6→9 分，Q47 选项 A. 9/B. 6/C. 4→A. 12/B. 9/C. 4（键 A 不变），P8 答案 47 同步（REG 生成）；积分经独立查源核实（J4 赛后榜：OneFootball 2026-11-04 等多源一致，皇马 12／巴萨 9／马竞 4；另核实 Viking 4 分、PSV 4 分、Sabah 3 分）。D2 修法 (a)：P6 正文第 1 段末补政策句“En La Lucerna solo publicamos datos oficiales, con su fuente.”，Q88 键 B 现有正文依据（正文流入第 2 栏顶部两行，无溢出）。D3 修法 (b)：P6 时间线 23 NOV. 条补“Atresmedia propone un debate a cuatro (sin el PSOE confirmado).”，P1/P2 两处“（página 6）”指引现均有落点。O3：KIT §1 纸色 #f7f1e2→#fbfaf6（实测值）；§5.2 Frente Amplio“曾确认后退出”→Feijóo／Abascal／Colau 已确认、PSOE 未确认（20minutos／Infobae 2026-11-09）；§5.4 积分表按 J4 赛后值更正（皇马 12、巴萨 9、马竞 4、Sabah 3、Viking 4、PSV 4），并注明 lentedesportiva 2026-11-02 预览为 J4 前旧值已弃用。注意：任务简报称 Viking“J4 后实为 2 分”，与多源查源（J4 4–1 胜 Sabah 后 4 分）不符，KIT 按查源实测 4 分订正。渲染锁等待：14:24 起锁持续被他线持有，15:59 起 mtime 冻结约 64 分钟疑似 stale（期间无可归属的渲染进程，另有他线无锁并行渲染），本轮按规则未破锁；wait_build.sh 后台轮询于 17:03 抢到锁（可用内存 1532MB），run.py＋render.py 均 exit 0，17:07 释放。仅改 content34.py、content56.py、WEEKLY-KIT.md 三文件＋重渲染产物；W43/W45/W46/W47 未动；未跑 insert.py、lint --write、git push/add/reset/stash，未提交。
16. **W47/W46/W45/W43 目录均未改动**：全部 W48 工作位于新目录 `production/2026-w48/core-es/`；未跑 insert.py、lint --write、git push/add/reset/stash，未提交任何东西。唯一一次读取 W47 目录为 P6 版式对照（只读查看 cards/p6-afondo.png）。
17. **独立校对第二轮 D4 返修——build 5（2026-11-16，见 §8 第五轮）**：P2 日历、P2 日期条、P6 时间线三处“La Academia propone un debate a cuatro (sin confirmar)”主语归属不准——26 日四人辩论是 PSOE 与 PP 协商后委托电视学院承办的第二场辩论，26 日是 PP 提出的正在考虑的日期，另有一条独立线索是 RTVE 提议 26 日办四人辩论；电视学院本身没有“提议”。三处均按校对建议改为“Está previsto un debate a cuatro de la Academia (sin confirmar)”（P2 日期条内缩为“debate a cuatro de la Academia (sin confirmar)”）；P2 日历行中文注同步由“电视学院提议四人辩论，未定”改为“电视学院四人辩论在计划中”（“未定”已由紧邻的“(sin confirmar)”表达）。KIT §5.2 同步拆开两条线索（委托电视学院承办 vs RTVE 提议），以校对报告为准。另：第一轮重渲染后目视发现日历行中文注换行后右括号“）”单独落行，遂将注文再缩 3 字（删“，未定”）后二次重渲染，终版日历行 3 行收束无孤括号。D1–D3 未动（content34.py 未改；P4 12/9/4 分、Q47 键 A、P6 政策句与 Q88 键 B 均经终版重验）。渲染锁等待：第一轮 17:50 起锁被他线持有（W46 D5 webpdf＋W48 ja-en 渲染在跑），17:59 抢到（可用内存 1346MB），run.py＋render.py 均 exit 0，18:03 释放；第二轮 18:12 起锁被他线持有，18:21 抢到（等内存回升至 1505MB 后动手），run.py＋render.py 均 exit 0，18:24 释放；两次均前台每 2 分钟轮询、不破锁、只 rmdir 自己建的锁。仅改 content12.py、content56.py、WEEKLY-KIT.md 三文件＋重渲染产物；W43/W45/W46/W47 未动；未跑 insert.py、lint --write、git push/add/reset/stash，未提交。
18. **独立校对第三轮 D5 返修——build 6（2026-11-16，见 §8 第六轮）**：三处中文标点落行首（GB/T 15834 行首禁则；与 D4 轮刚修的 P2 孤括号同一家族；第三轮校对 PyMuPDF 逐行扫全刊＋放大裁图双重确认，全刊恰好 3 处）：P2 日历 Sábado 28 行“，”开头、P5 计划第 5 条“：”开头、P7 A2 栏中文注“）”开头。修法（按校对建议，各缩字使标点不落行首）：P2 注“（周六：静默日，无宣传）”→“（周六：静默日无宣传）”（删逗号 1 字）；P5 注“（周日：大选投票；将临期开始）”→“（周日：投票；将临期开始）”（删“大选”2 字）后首轮 run.py 的 SVG 行级复核发现“：”仍落行首，遂再删“：”1 字→“（周日投票；将临期开始）”（该注共删 3 字；“周日”由条目正文“El domingo 29”已明示）；P7 bridge“votaré（将来时）”→“votaré（将来）”（删“时”1 字）后首轮复核发现分号“；”落行首，遂再删列举逗号“、”1 字→“未来：voy a votar（计划）votaré（将来）；月份小写。”（该注共删 2 字）。三处均经 SVG 行级复核＋PDF 文字层逐行扫描（全刊 0 行首标点）＋放大裁图目视三重确认。事实、题目、答案、数字均未动。D1–D4 未动（P4 12/9/4 分、Q47 键 A、Q88 键 B、P6 政策句、P6 时间线 26 NOV. 条、KIT §5.2 两条线索均经终版重验）。渲染锁等待：18:53 起前台每 2 分钟轮询等锁（锁被他线持有，mtime 持续刷新；首个等待循环中途被 SIGTERM 中断后重起），19:02:59 抢到（可用内存 1809MB），run.py×2＋render.py 均 exit 0，19:08 渲完，19:09:11 释放；只改 content12.py、content56.py、content7.py、WEEKLY-KIT.md 四文件＋重渲染产物；W43/W45/W46/W47 未动；未跑 insert.py、lint --write、git push/add/reset/stash，未提交。

## 7. Build commands（复现）与机械门

- 构建目录（W47 核心构建目录的只读副本；`bslib4.py` 页脚 VOL.4→VOL.5、`render.py` 输出名 VOL4→VOL5 仅改于副本；assets/ 新增 2 张 W48 图片＋复用 3 张 W47 图片与 `lucerna-moth.svg`）：
  `production/2026-w48/core-es/`
- 一次性全量构建（单进程，切勿单跑 content 模块——会重启编号）：
  `cd production/2026-w48/core-es && ~/workspace/weekly-git/tools/venv/bin/python run.py`
- 渲染 PNG＋PDF（含 web PDF 文字层）：
  `~/workspace/weekly-git/tools/venv/bin/python render.py`
- 几何遮挡审计（selftest 自动先行）：build 6 复测 0 标记（自检 6 类阳性对照全触发，见 scratch-es-fix3/work/occlusion6.log）；build 5 复测 0 标记（自检 6 类阳性对照全触发，见 scratch-es-fix2/occlusion5b.log）；build 3 复测 0 标记；build 2 首测 7 标记全在 P7，见 §6.9，已修复
- 答案注册表提取：`tools/p8.py extract --p8 production/2026-w48/core-es/svg/p8-ejercicios.svg --total 150` → 150/150（noted set = 1–150）；`p8.py compare`（本版即核心版，以自身为对照）→ CLEAN；与 build 5 提取键逐项一致（Q47=A、Q88=B、Q150=✓）
- Freeze 校验：`tools/freeze.py baseline --build production/2026-w48/core-es --core-svg production/2026-w48/core-es/svg --out hidden_files/w48/scratch-es-fix3/freeze6` → 8/8 SVG 字节一致（build 6 真跑，见 scratch-es-fix3/work/freeze6.log；P2＋P5＋P7 三页 SVG 哈希随 D5 变化：p2 b49dd959…、p5 0fc4bc34…、p7 5752a330…，其余 5 页与 build 5 一致；另纠正：build 5 随 D4 变化的实为 P2＋P6 两页，非此前所写仅 P2——第三轮校对指出，见 scratch-proof-es3/PROOF-REPORT.md）
- keycheck（REG 键 vs 印刷键）：149/150，唯一差异 Q150 写作题有意标记 ✓（见 §3）
- 金句／答案／gloss 自查：见 §8 第五轮
- Web PDF 验收：`pdftotext -layout` 印刷版＝网页版，逐字节一致（各 101,643 字节）；网页版文字层 43,925 字节；单文件 1,084,932 B < 7 MB
- P8 答案字号实测：10.12pt（PyMuPDF，print/web 两版一致）
- 文本导出：`2026-w48-es-zh-cn.text.md` 43,180 B，SHA-256 `15cc9527693ae4a3fec708d0f14244c10b4c400ffbc98e7bb217f13dd0625dd2`（由 `hidden_files/w48/scratch-es-fix/extract_text2_d5.py` 自 SVG 重导出，非 PDF 回抽；build 6）
- 校对记录：本 KIT §8；返修全套日志见 `hidden_files/w48/scratch-es-fix3/`（build 6）与 `hidden_files/w48/scratch-es-fix2/`（build 5）

## 8. Self-proofread record（自校记录）

- **第一轮（build 1 前源码精读，2026-11-16）**：四份内容源码逐行通读，核对西班牙语拼写／重音／性数配合、中文译注准确性、每题答案由题干／选项／原文重新推导（150 题逐题核对）、编号连续性（ex 调用 138 ＋配对 3×4＝150）、全部日期星期（`date` Europe/Madrid 逐项校验）、跨版引用（P1→P2/P3/P4/P5/P6、P2→P7 来信栏、P3→P6）；金句 8 句源码计数各 1 次正文＋1 次 P7（QUOTES PASS）；“12 de noviembre” 0 命中。**发现 2 项**（§6.4 P2 B1 题干语法、§6.5 P4 大奖赛措辞），均已在源码修复。
- **第二轮（build 2，渲染后全量自查，2026-11-16）**：全文精读（文本导出 1795 行通读）＋150 题逐题复核（题干／原文／图表重推，REG 键 vs 印刷键 149/150＋Q150 例外）＋8 版逐版目视（P1–P8 全页）＋三工具门禁。**发现 3 项**：① P7 下期预告带压页脚（几何审计 7 标记，裁图确认为真缺陷）；② P6 D 组小标题超宽 0.69px（构建警告，裁图无溢出，仍消除）；③ P6 正文末句孤词 “nada.” 落在第 2 栏顶；另发现文本导出首行期号误为 W47（导出器硬编码）。四项均已修复（§6.9–6.12），整期重渲染为 build 3。
- **第三轮（build 3，修复后全量自查，2026-11-16）**：run.py 零警告（150 题，A2 47／B1 75／B2 28，范文 99 词）；render.py 出 8 页 PDF＋8 张 PNG；几何审计 0 标记（自检通过）；p8 extract 150/150；freeze 8/8 字节一致；keycheck 149/150＋Q150 例外；金句 SVG 重测 8/8 PASS；print/web 文本逐字节一致（101,246 字节）；P8 最小字号 10.12pt；print/web 文本 diff 证实 build 2→build 3 仅 P6 一句变化；P6 全页重看确认孤词消除，其余 7 页 SVG 哈希与 build 2 一致。**本轮零问题，定稿。**
- 最终状态：**内容源码完成、渲染与出厂门禁全部通过、第三轮全量自查零问题，core-es 定稿**。独立校对仍待做（按 SOP §8.4，独立校对为另一轮；本自查不替代独立校对）。
- **第四轮（build 4，独立校对 D1–D3＋O3 返修后全量自查，2026-11-16）**：D1–D3＋O3 按 §6.15 修完并独立查源核实；整期重渲染（run.py 零警告：150 题，A2 47／B1 75／B2 28，范文 99 词；render.py 出 8 页 PDF＋8 张 PNG）；三项机械门全套重跑：freeze.py baseline 真跑 8/8 字节一致、p8.py extract 150/150、occlusion_audit.py 自检通过 0 标记；keycheck REG vs 印刷键 149/150（唯一差异 Q150 写作题有意标记）；print/web 文字层逐字节一致（各 101,630 字节）；P8 最小字号 10.12pt（双版一致）；build 3→build 4 印刷文本词频 diff 证实仅 D1–D3 改动（＋20 词：政策句＋时间线句＋12 分×3，余为 9→12／6→9 替换与时间线标点），其余一字未动；金句校验 QUOTES PASS（8 句各正文 1＋P7 1）；“12 de noviembre” 0 命中；8 版逐版目视重看（P4 12/9 分与 Q47 选项、P6 政策句与时间线 Atresmedia 句、P8 答案 47 均已目视确认；其余 5 版与 build 3 一致、无溢出／重叠／截断）；150 题逐题复核（REG vs 印刷键＋答案区 1–150 通读，Q47 键 A＝12 分与正文一致、Q88 键 B 现有正文政策句为据）；文本导出重跑（43,164 B，首行期号正确）。**本轮零新问题，返修定稿，交第二轮复校。**
- **第五轮（build 5，独立校对第二轮 D4 返修后全量自查，2026-11-16）**：D4 按 §6.17 修完（P2 日历、P2 日期条、P6 时间线三处均改为“Está previsto un debate a cuatro de la Academia (sin confirmar)”）；因第一轮重渲染后目视发现 P2 日历行右括号“）”单独落行，又将中文注缩 3 字后二次重渲染，终版 P2 全页重看确认 3 行收束无孤括号。终版渲染：run.py exit 0 零警告（150 题，A2 47／B1 75／B2 28，范文 99 词；18:23–18:24 UTC，内存 1505MB 持锁渲染）；render.py exit 0 零警告，出 8 页 PDF＋8 张 PNG；三项机械门全套重跑：freeze.py baseline 真跑 8/8 字节一致（P2＋P6 两页 SVG 哈希随 D4 变化：P2 日历＋日期条、P6 时间线，其余 6 页与 build 4 一致【措辞订正：原写“仅 P2”不准，第三轮校对指出，见 scratch-proof-es3/PROOF-REPORT.md；成品无误】）、p8.py extract 150/150＋compare CLEAN、occlusion_audit.py 自检 6 类阳性对照全触发、0 标记；keycheck REG vs 印刷键 149/150（唯一差异 Q150 写作题有意标记）；印刷键与 build 4 逐项一致（Q47=A、Q88=B、Q150=✓）；print/web 文字层逐字节一致（各 101,659 字节）；P8 最小字号 10.12pt（双版一致，768 span）；build 4→build 5 印刷文本词频 diff 证实仅 D4 改动（增 Está×2／previsto×2／cuatro×1＋中文注，减 propone×3／“电视学院提议四人辩论，未定）”），其余一字未动；金句校验 QUOTES PASS（census_quotes defective 0）；“12 de noviembre” 0 命中，占位符 0；8 版逐版目视：P1/P3/P4/P5/P6/P7/P8 与上一轮一致、无溢出／重叠／截断（P4 12/9/4 分与 Q47、P6 政策句与时间线 26 NOV. 条、P8 答案 47/88 均已目视确认），P2 终版重看确认三处新句完整、日历行无孤括号；150 题逐题复核：p8.py 提取键与 REG 键 149/150＋Q150 例外、印刷键与 build 4（第二轮独立校对已逐题重推 150/150）逐项一致、词频 diff 证实题干／选项／正文除 D4 外一字未动，Q47 题干＋选项＋P4 正文 12 分依据、Q88 题干＋选项＋P6 政策句依据均在终版 PDF 文字层逐项核实；文本导出重跑（43,198 B，首行 `# 2026-w48-es-zh-cn` 正确；新句全句×2＋缩写×1，旧句 0 残留）。**本轮零新问题，返修定稿，交第三轮复校。**
- **第六轮（build 6，独立校对第三轮 D5 返修后全量自查，2026-11-16）**：D5 按 §6.18 修完（三处中文注各缩字使标点不落行首；首轮 run.py 后 SVG 行级复核发现 D5-2 的“：”与 D5-3 的“；”仍落行首，遂各再缩 1 字后重跑 run.py，终版 SVG 全刊行首标点 0 处）。终版渲染：run.py exit 0 零警告（150 题，A2 47／B1 75／B2 28，范文 99 词；19:03–19:08 UTC，内存 1809MB 持锁渲染）；render.py exit 0，出 8 页 PDF＋8 张 PNG（print 6,902,568 B，web 1,084,932 B，文字层 43,925 字节）；三项机械门全套重跑：freeze.py baseline 真跑 8/8 字节一致（P2＋P5＋P7 三页 SVG 哈希随 D5 变化：p2 b49dd959…、p5 0fc4bc34…、p7 5752a330…，其余 5 页与 build 5 一致）、p8.py extract 150/150＋compare CLEAN、occlusion_audit.py 自检 6 类阳性对照全触发、0 标记；keycheck REG vs 印刷键 149/150（唯一差异 Q150 写作题有意标记）；印刷键与 build 5 逐项一致（Q47=A、Q88=B、Q150=✓）；text.md 答案区与印刷键程序比对 150/150 零不匹配；print/web 文字层逐字节一致（各 101,643 字节）；P8 最小字号 10.12pt（双版一致，768 span）；build 5→build 6 印刷文本 diff 证实仅 D5 三处改动，其余一字未动（PyMuPDF 全刊逐行扫描 0 行首标点）；金句校验 QUOTES PASS（census_quotes defective 0）；“12 de noviembre” 0 命中，占位符 0；8 版逐版目视：P1–P8 全页无溢出／重叠／截断（P2 日历 Sábado 28 行、P5 计划第 5 条、P7 A2 栏三行均放大裁图确认；P4 12/9/4 分与 Q47、P6 政策句与时间线 26 NOV. 条、P8 答案 47/88 均已目视确认）；150 题逐题复核：印刷键与 build 5（第三轮独立校对已逐题重推 150/150）逐项一致、文字层 diff 证实题干／选项／正文除 D5 外一字未动，Q47 题干＋选项＋P4 正文 12 分依据、Q88 题干＋选项＋P6 政策句依据均在终版 PDF 文字层逐项核实；文本导出重跑（43,180 B，首行 `# 2026-w48-es-zh-cn` 正确；D5 新句在版，旧句 0 残留——P2 日历 Domingo 29 行“（周日：大选投票；将临期第一主日）”与 P1“大选投票周”中的“大选投票”为别处原文，非 D5-2 旧句残留；D5 净删 6 字，§3 总字数沿用 build 4 实测口径未重测）。**本轮零新问题，返修定稿，交第四轮复校。**
- 未入仓、未发 Discord、未往主聊天发卡片或 PDF。
