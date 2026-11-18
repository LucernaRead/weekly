# WEEKLY-KIT — 2026-W48 Russian Spanish edition (VOL.5)

- slug：`2026-w48-ru-es`（fan-out 版；读者语Spanish）
- 刊期：2026-11-23（周一）至 2026-11-29（周日）；VOL.5
- 8 页（1950×2700，4 栏），150 道练习（A2 50 / B1 75 / B2 25），写作范文 96 词（80–100）
- P1 主头条：«Сборная выиграла 3:2: камбэк в Ташкенте»（去空白计 34 字符，≤ tools/cover.mjs LIMITS.headline.other 56）
- 状态：**fan-out 自查定稿（渲染与门禁见 §7），未入仓、未发布**——入仓/lint/commit 由协调员做（本任务不跑 insert.py、不 push；不提交任何东西）
- 核心版：`production/2026-w48/core-ru/`（已定稿，见核心 KIT；本版只改讲解层，俄语正文、事实、数字、答案键 150 题一字未动）
- **顺延 VOL.6**：委内瑞拉赛果（11 月 17 日 19:00 后）与第 15 轮全部八场赛果（11 月 22 日后）——两场赛事均在交稿日（11 月 16 日）之后，正文已按交稿日如实披露，两处未知披露句与 P7 下期预告均已指向 VOL.6（核心 KIT §7.5）。

## §1 规格与结构

- 每版等级：P1 A2 / P2 A2 / P3 A2→B1 / P4 B1 / P5 B1 / P6 B2 / P7 A2·B1·B2 / P8 混合
- 题型：完成句子 54、单选 42、词汇配对 20、完形单选 13、造句 12、句型转换 4、翻译 4、写作 1
- 编号连续 1–150，答案全部由注册表（REG）生成，P8 钥匙与正文同源
- P7「ФРАЗЫ НЕДЕЛИ」8 句全部逐字摘自本期正文（各句页码见 P7）；金句在正文中各出现恰好 2 次（正文 1 次 + P7 1 次），`check_core.py` 核验
- 俄语正文 Noto Serif（西里尔）；讲解层全部Spanish；读者可见内容无内部结构语义（无周次/语言代码/仓库链接/内部栏目名）
- 字体路由：拉丁读者：讲解层 Newsreader，俄语正文 Noto Serif（西里尔）；`_D5_READER = "latin"`；箭头 → 与 ✓ 由 Noto Sans/Serif CJK SC 回退渲染（核心版同款，无豆腐块）

## §2 每版内容

（与核心版一致，见核心 KIT §2；讲解层译文见本版各页，俄语正文、数字、事实未动。）

- **P1 头版**：国家队 11 月 12 日塔什干 3:2 逆转乌兹别克斯坦；17 日 19:00 主场迎战委内瑞拉；15 轮 20–22 日回归、16 轮 28–30 日；黑五 27 日、母亲节 29 日。
- **P2 生活**：11 月 23–29 日逐日节日；莫斯科天气；Юон《Зима. Ростов》配图；4 个冬季天气词；练习 11–28。
- **P3 文化**：11 月 29 日母亲节；26 日电影首映——«Голодные игры: Рассвет жатвы»与«Александр I»。练习 29–46。
- **P4 体育**：国家队盒（塔什干 2:3 全记录 + 委内瑞拉前瞻 + 交稿日未知的如实披露，两处披露句均指向 VOL.6）；15 轮赛程表；16 轮赛程表；14 轮后积分前五。1912 年奥运会俄罗斯足球队照片。练习 47–64。
- **P5 青年**：黑色星期五——2026 年 11 月 27 日星期五、网络星期一 30 日；各平台档期；礼物主线：27 日买、29 日送妈妈。市场照片。练习 65–82。
- **P6 深读（B2）**：23–29 日这一周怎么过；**标注的练习数据图**（Покупки и подарки 34%、Работа и учёба 30%、Кино и книги 16%、Спорт и прогулки 20%，合计 100%，附说明「这是编辑部练习数据，不是真实调查」）；正反两方盒。练习 83–100。
- **P7 语言**：冬季词（A2）、礼物词（B1）、祝贺表达（B2，поздравлять с + 工具格）；易错诊所 4 条；本周生词 «незабудка»；普希金肖像带；8 句金句（页码已核）；**来信栏为编辑示例 + 俄语 + Spanish双语披露**（见 §6）；下期预告 VOL.6。练习 101–112。
- **P8 测试与答案**：A 本周编年史完形 8 / B 常识单选 8 / C 玛莎阅读 4 / D 造句 4 / E 俄译Spanish 4 / F 词汇配对 4 / G 商店对话完形 5 / H 写作«Моя неделя 23–29 ноября» + 96 词范文；150 题答案全部按版面分页印出；«Морозко»（比利宾 1932）插图。练习 113–150。

## §3 趋势与事实来源（沿用核心 KIT §3，2026-11-16 核查，未重查）

- 乌兹别克斯坦–俄罗斯 2:3（11 月 12 日，塔什干）；俄罗斯–委内瑞拉（11 月 17 日 19:00，克拉斯诺达尔；赛果交稿时未知，顺延 VOL.6）；第 15 轮赛程（20–22 日，赛果顺延 VOL.6）；第 16 轮赛程（28–30 日）；14 轮后积分（«Зенит» 与 «Динамо» 31 分、«Спартак» 29、«Краснодар» 与 ЦСКА 26、«Локомотив» 第 15 名）；母亲节（1998 年设立，11 月 29 日）；黑色星期五（11 月 27 日）；莫斯科天气；电影 26 日首映；节日历。无国际政治、无编造事实。练习图表已标注为编辑部练习数据。

## §4 图片与授权（沿用核心 KIT §4，W47 已核实授权）

| 文件 | 内容 | 授权 |
|---|---|---|
| snowflake.jpg | 宾利雪花显微照片 №777（P1） | Wilson Bentley，公有领域 |
| yuon_winter.jpg | Юон《Зима. Ростов》（P2） | 康斯坦丁·尤恩，公有领域 |
| football1912.jpg | 1912 年奥运会俄罗斯足球队（P4） | 作者不详，1912 年，公有领域 |
| market.jpg | 市场蔬菜（P5） | Preston Keres（USDA），公有领域 |
| pushkin.jpg | 基普连斯基普希金肖像 1827（P7） | 公有领域 |
| morozko.jpg | 比利宾《Морозко》1932（P8） | 伊万·比利宾，公有领域 |

每图均有俄语图注 + Wikimedia Commons Artist 字段小字 credit；无一张图为生成图或库存摆拍。

## §5 构建与复现

- 构建代码：`production/2026-w48/2026-w48-ru-es/`（自核心复制后改讲解层；核心文件只读，未动）
  - `python run.py` → 8 个 SVG（`svg/`）；`python render.py` → 印版 PDF；`python check_core.py .`
  - 网版 PDF 只能用 `tools/webpdf.py svg Lucerna-VOL5-ru-es-web.pdf`
  - `.text.md` 用本版 `ru_textmd.py` 从源码导出，绝不从 PDF 提取
  - `svglib.py` / `bslib4.py` 沿用核心版；改动：svglib.py：`_D5_READER = "cjk"` → `"latin"`（其余与核心一致）；bslib4.py：note-box 前缀改为 "Nota — "（f.bridge "讲解｜" 前缀去掉，W47 先例）；content12.py：P1 gloss、P2 C bridge 与 P2「А ВЫ?」西文缩短（见 §7，版式原因）；content34.py：P4 B/D bridge 与配对 instr 缩短（见 §7，版式原因）
- 复现：`tools/freeze.py baseline --build . --core-svg svg --out <scratch>` → 8/8 SVG 字节一致（见 §7.3）
- `.text.md` 导出：`ru_textmd.py . 2026-w48-ru-es.text.md "VOL.5 · Russian text · Spanish explanations"`

## §6 读者来信披露（F-MAIL 规则）

- 截至交稿，**未收到用户直接发来的真实读者来信**，也没有真实最佳作文。P7 来信栏印的是**明确标注的编辑示例**：«…29 ноября я поздравлю маму с Днём матери!» — М. (пример от редакции)，并附俄语 + Spanish双语披露（披露译文见本版 P7；承诺顺延至 VOL.6）。P2「А ВЫ?」栏继续征集：给妈妈的两句俄语，最佳者登 VOL.6。

## §7 自查记录与门禁输出

### 门禁（gates.py es，首轮，2026-11-17 01:32 UTC，rc=0）

```
[PASS] check_core rc=0 
[PASS] golden BAD 0 golden BAD: 0
[PASS] gloss fails 0 gloss fails: 0
[PASS] collisions 0 same-baseline collisions: [] total 0
[PASS] p8 extract rc=0 
[PASS] p8 150/150 noted=150
[PASS] p8 compare CLEAN status: CLEAN  missing=[] extra_count=0 uncertain=[] keydiff=[137, 138, 139, 140]
[PASS] occlusion rc=0 
[PASS] occlusion 0 flags svg: 0 flags
[PASS] freeze rc=0 
[PASS] freeze direct sha256 8/8 p1:2edfb608, p2:2d69378b, p3:3933a93a, p4:a8076d4f, p5:19d81def, p6:6f2241ac, p7:6d230d43, p8:1ef3c495
[PASS] print PDF exists 16176595 B
[PASS] web PDF exists <7MB 2335317 B
[PASS] web text layer non-empty 57824 B
[PASS] print/web text multiset equal print 6790 words, web 6790 words
[PASS] P8 min font >=9.75pt min=9.75pt
[PASS] 150 keys identical to core diffs=['137', '138', '139', '140'] translation-exempt=['137', '138', '139', '140'] bad=[] n_ed=150
[PASS] text.md exists 
[PASS] text.md 150 exercises 65313 B key:=130 (core 130)
[PASS] paper #fbfaf6 
[PASS] no gold #f7f1e2 
[PASS] VOL.5 in footer, no VOL.4 
FAILURES: none
```

### 渲染内存实测（协调员新门 ≥500MB；每次起渲前可用内存）
- run.py 起渲前 1297MB；render.py 起渲前 1283MB；webpdf.py 起渲前 1231MB。无 OOM。锁 01:30:26 抢、01:32:12 释放。
- 锁等待：ko-fanout-fix（ko-es render，01:22–01:30）；01:30:20 空出时一次抢到。未动他人锁。

### 预检缩短（preflight.py，版式原因；均未动俄语正文/事实/答案键）
1. P2 C bridge「Completa con los números y las fechas de las páginas 1–2.」→「Números y fechas de las páginas 1–2.」（349.2pt，1 行）；P4 B「Completa con los números y los resultados de la página 4.」→「Números y resultados de la página 4.」（345.1pt，1 行）；P4 D「Completa con el tiempo correcto del verbo entre paréntesis.」→「El tiempo del verbo entre paréntesis.」（346.7pt，1 行）；P4 配对 instr「Empareja cada equipo con su rival de la jornada 16」（455.0pt）→「Empareja」（86.0pt）；P2「А ВЫ?」框西文 3 行→「¿Y tú? Escribe dos frases en ruso: una para mamá y otra sobre un regalo.」（2 行，eh 公式内字面量同步改）。
2. P1 词框 gloss 预防性缩短（fr 版同类 LINEX 教训）：「камбэк = una remontada (venir de atrás para ganar).」（456.7pt，2 行）→「камбэк = una remontada (venir de atrás).」（359.1pt，1 行）。首轮门禁 occlusion 0 flags，证明预防有效。

### 自查（本版）
- 8 张 cards 逐页目视：无重叠、无裁切、无豆腐块；P1 gloss 单行离分隔线、数字盒在第 1 栏、AHORA TÚ 完整；P2「А ВЫ?」框西文 2 行、图片与图注离分隔线；P4 61–64 全在页内、配对 instr「Empareja」不越栏；P6「PROS Y CONTRAS」框内；P7 来信栏双语披露完整、8 句金句带页码；P8 答案栏标题「SOLUCIONES — ORDENADAS POR PÁGINA; BUSCA EL NÚMERO DE EJERCICIO」+ 右注无重叠（余 37pt，目视清晰）、答案键 1–150 齐全。
- text.md 全文 868 行逐行读过：讲解层全西班牙语，无中文残留（汉字 0 个）、无他语残留；俄语正文、数字、事实与核心一致；VOL.6 顺延披露原文在 P4，P7 预告指向 VOL.6。
- SVG 提取文本扫描：仅西里尔 + 拉丁（西文）两种文字；仅有的 3 个汉字在 logo 内嵌 `<title>Lucerna 三色蛾</title>`（核心版同款，非渲染文本）；无假名、无韩文。
- P8 113–150 键逐条核对：与 ru-p8.json 及 P8 卡片答案栏一致（113 A、114 A、115 B、116 B、117 A、118 A、119 B、120 A、121 B、122 B、123 A、124 C、125 B、126 B、127 B、128 B、129 B、130 B、131 B、132 B、133–136 俄语造句键、137–140 西语模范译文、141 c、142 a、143 d、144 b、145 A、146 B、147 B、148 A、149 B、150 ✓）；gates 逐键比对 bad=[]。
- §1.1：纸色 #fbfaf6，无 #f7f1e2；VOL.5 页脚，8 页无 VOL.4；Newsreader（讲解层）+ Noto Serif（俄语）；P8 最小字号 9.75pt（恰在底线）；箭头 → / ✓ 由 Noto CJK 回退渲染（核心版同款）。
- 冻结：freeze baseline 8/8；check_core rc=0；golden BAD 0；gloss fails 0。

## §8 摘要（ABSTRACT.txt，单行，0 个 ASCII 双引号）

> Lucerna Semanario ruso VOL.5: la remontada 3:2 de Rusia ante Uzbekistán en Taskent, en casa contra Venezuela el 17 de noviembre, las jornadas 15 y 16 de la liga rusa, el Black Friday el 27 de noviembre, el Día de la Madre y el nomeolvides el 29 de noviembre, el estreno de Los juegos del hambre el 26 de noviembre; A2 a B2, 150 ejercicios sobre los temas de la semana para hispanohablantes que aprenden ruso.

## §9 交付状态

- **自查定稿，未推送、未发布**。本版目录：`production/2026-w48/2026-w48-ru-es/`
- 印版 PDF：`production/2026-w48/2026-w48-ru-es/Lucerna-VOL5-ru-es.pdf`——16176595 字节，8 页，SHA-256 `889ba0d346b944e22ec60fad7737978ea3b04addc34da6aaef9744824b01aec9`
- 网版 PDF：`production/2026-w48/2026-w48-ru-es/Lucerna-VOL5-ru-es-web.pdf`——2335317 字节（<7MB），SHA-256 `943a6b135cf88524266caacd0236d3dfdcc99203d73d15c3aef6fef5b66b6d1a`
- 8 SVG：`production/2026-w48/2026-w48-ru-es/svg/`；8 卡片：`cards/`
- 文本导出：`2026-w48-ru-es.text.md`（65313 字节 / 868 行 / 150 题 / 282 块）
- 摘要：`ABSTRACT.txt`（411 字节）；答案 JSON：`ru-p8.json`（150/150）
- 本任务未跑 insert.py、未 lint --write、未 push、未 commit；W43/W45/W46/W47 文件零改动；渲染锁已释放

## §10 FIX-LOG（独立复校 D 项返修，2026-11-17，agent 3854fd95）

复校报告 `scratch-proof-fanout-ru/PROOF-REPORT.md` 列 ru-es 3 项 D（盒标题墨水溢出），
其余门禁复校全过。修法：只缩短读者语 gloss，俄语标题一字不动；新 gloss 事前用
`scratch-fanout-ru/measure-fix.py`（与 tools/boxtitle_check.py 同款 PIL 真墨水量测）量测。

- D1 P1 数字盒：content12.py:47 `СБОРНАЯ В ЦИФРАХ　LA SELECCIÓN EN CIFRAS`
  → `СБОРНАЯ В ЦИФРАХ　EN CIFRAS`（墨水右缘 1140.9 → 951.9，盒右缘 961）。
- D2 P6 正反盒：content56.py:136 `ЗА И ПРОТИВ　PROS Y CONTRAS`
  → `ЗА И ПРОТИВ　PROS/CONTRAS`（墨水右缘 1875.4 → 1858.4，版心右缘 1862；余量 3.6px，
  渲染后 boxtitle 实测入盒）。
- D3 P7 诊所盒：content7.py:77 `ОШИБКИ　CLÍNICA DE ERRORES`
  → `ОШИБКИ　ERRORES`（墨水右缘 1865.6 → 1713.6，版心右缘 1862）。
- text.md 同步重导出：diff 仅 2 行（数字盒、P6 标题行；诊所盒标题 23pt 不入 text.md
  导出规则，见 ru_textmd.py），65,313 → 65,297 B。
- 渲染：锁 07:13:05Z 一次抢到；起渲前可用内存 991MB；run.py RC=0（TOTAL 150，
  零 OVERFLOW）、render.py RC=0、webpdf.py RC=0；锁 07:17:37Z 释放（先删 owner.txt 再 rmdir）。
- 门禁（gates.py es，RC=0）：check_core 0、golden BAD 0、gloss fails 0、collisions 0、
  p8 150/150 CLEAN（keydiff 仍仅 [137–140]）、occlusion 0 flags、freeze 直接 sha256 8/8
  （仅 P1 `0ed18cbc`、P6 `20686360`、P7 `7605c279` 变化，其余 5 页字节一致）、
  print/web 文字层 multiset 一致（6784 词）、P8 最小字号 9.75pt、key: 130=核心。
- boxtitle_check：0 DEFECT（55 titles，663 body lines）。
- 目视：三处盒标题均入盒，数字盒与 Q6「Три」无碰撞；P1/P6/P7 全页干净，
  无溢出/重叠/截断（P7 下半幅披露与金句分隔线关系与复校接受的冻结版式一致）。
- 新 SHA：print `2cb3622d11b0`（16,176,472 B）、web `6e3a661969a3`（2,335,192 B）、
  text `38e360828040`（65,297 B）。
