# WEEKLY-KIT — 2026-W48 Russian Portuguese edition (VOL.5)

- slug：`2026-w48-ru-pt`（fan-out 版；读者语Portuguese）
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
- 俄语正文 Noto Serif（西里尔）；讲解层全部Portuguese；读者可见内容无内部结构语义（无周次/语言代码/仓库链接/内部栏目名）
- 字体路由：拉丁读者：讲解层 Newsreader，俄语正文 Noto Serif（西里尔）；`_D5_READER = "latin"`；箭头 → 与 ✓ 由 Noto Sans/Serif CJK SC 回退渲染（核心版同款，无豆腐块）

## §2 每版内容

（与核心版一致，见核心 KIT §2；讲解层译文见本版各页，俄语正文、数字、事实未动。）

- **P1 头版**：国家队 11 月 12 日塔什干 3:2 逆转乌兹别克斯坦；17 日 19:00 主场迎战委内瑞拉；15 轮 20–22 日回归、16 轮 28–30 日；黑五 27 日、母亲节 29 日。
- **P2 生活**：11 月 23–29 日逐日节日；莫斯科天气；Юон《Зима. Ростов》配图；4 个冬季天气词；练习 11–28。
- **P3 文化**：11 月 29 日母亲节；26 日电影首映——«Голодные игры: Рассвет жатвы»与«Александр I»。练习 29–46。
- **P4 体育**：国家队盒（塔什干 2:3 全记录 + 委内瑞拉前瞻 + 交稿日未知的如实披露，两处披露句均指向 VOL.6）；15 轮赛程表；16 轮赛程表；14 轮后积分前五。1912 年奥运会俄罗斯足球队照片。练习 47–64。
- **P5 青年**：黑色星期五——2026 年 11 月 27 日星期五、网络星期一 30 日；各平台档期；礼物主线：27 日买、29 日送妈妈。市场照片。练习 65–82。
- **P6 深读（B2）**：23–29 日这一周怎么过；**标注的练习数据图**（Покупки и подарки 34%、Работа и учёба 30%、Кино и книги 16%、Спорт и прогулки 20%，合计 100%，附说明「这是编辑部练习数据，不是真实调查」）；正反两方盒。练习 83–100。
- **P7 语言**：冬季词（A2）、礼物词（B1）、祝贺表达（B2，поздравлять с + 工具格）；易错诊所 4 条；本周生词 «незабудка»；普希金肖像带；8 句金句（页码已核）；**来信栏为编辑示例 + 俄语 + Portuguese双语披露**（见 §6）；下期预告 VOL.6。练习 101–112。
- **P8 测试与答案**：A 本周编年史完形 8 / B 常识单选 8 / C 玛莎阅读 4 / D 造句 4 / E 俄译Portuguese 4 / F 词汇配对 4 / G 商店对话完形 5 / H 写作«Моя неделя 23–29 ноября» + 96 词范文；150 题答案全部按版面分页印出；«Морозко»（比利宾 1932）插图未入版（见 §7 末条：P8 答案区止于 y2260.65，无空位，de/es/fr/it 四版同款）。练习 113–150。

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
| morozko.jpg | 比利宾《Морозко》1932（P8，未入版，见 §2） | 伊万·比利宾，公有领域 |

每图均有俄语图注 + Wikimedia Commons Artist 字段小字 credit；无一张图为生成图或库存摆拍。

## §5 构建与复现

- 构建代码：`production/2026-w48/2026-w48-ru-pt/`（自核心复制后改讲解层；核心文件只读，未动）
  - `python run.py` → 8 个 SVG（`svg/`）；`python render.py` → 印版 PDF；`python check_core.py .`
  - 网版 PDF 只能用 `tools/webpdf.py svg Lucerna-VOL5-ru-pt-web.pdf`
  - `.text.md` 用本版 `ru_textmd.py` 从源码导出，绝不从 PDF 提取
  - `svglib.py` / `bslib4.py` 沿用核心版；改动：svglib.py：`_D5_READER = "cjk"` → `"latin"`；bslib4.py：fix1（W47 葡版已验证，沿用至 W48）：灰色右对齐注行锚点 NOTE_RIGHT = RIGHT − 10 + 共享 EX_NOTE「Respostas na página 8　Os níveis podem misturar-se; procure pelo número do exercício」（P1 快问桥接 + P2–P6 练习头注共 5 处，见 apply.py §6）；content12.py：P1 gloss「камбэк = uma reviravolta (a perder).」（317.5pt，1 行）；content34.py：P4 B/D bridge 与配对 instr「Associa」缩短；content7.py：P7 A1 gloss 删「forte」（「снегопад queda de neve; мороз geada; метель nevasca; сугроб monte de neve.」，2 行）；content8.py：P8 答案栏标题与右注缩短（见 §7）
  - 讲解层译文来源：W47 同语种 fan-out 译法库 `scratch-fanout-ru/w47_maps2.json`（pt 265 条）+ 本周新增串 `fresh_translations.json`（122 条 × 10 语）；新增串为本周人工译文（头条、导读、gloss、答案简析等）
- 复现：`tools/freeze.py baseline --build . --core-svg svg --out <scratch>` → 8/8 SVG 字节一致（见 §7）
- `.text.md` 导出：`ru_textmd.py . 2026-w48-ru-pt.text.md "VOL.5 · Russian text · Portuguese explanations"`

## §6 读者来信披露（F-MAIL 规则）

- 截至交稿，**未收到用户直接发来的真实读者来信**，也没有真实最佳作文。P7 来信栏印的是**明确标注的编辑示例**：«…29 ноября я поздравлю маму с Днём матери!» — М. (пример от редакции)，并附俄语 + Portuguese双语披露：「Настоящих писем и лучших сочинений к сроку сдачи не поступило: здесь пример от редакции. Обещание переносится на VOL.6. / Não chegaram cartas reais nem melhores redacções: é um exemplo da redacção; a promessa passa para VOL.6.」（承诺顺延至 VOL.6）。P2「А ВЫ?」栏继续征集：给妈妈的两句俄语，最佳者登 VOL.6。

## §7 自查记录与门禁输出

### 门禁（gates.py pt，第五轮，2026-11-17 02:55 UTC，rc=0）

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
[PASS] freeze direct sha256 8/8 p1:6fcc9745, p2:3d7d015a, p3:1d562ca4, p4:fd913cb7, p5:0be57601, p6:70bb994c, p7:d08b1d28, p8:d32c7d5d
[PASS] print PDF exists 16180581 B
[PASS] web PDF exists <7MB 2339290 B
[PASS] web text layer non-empty 58178 B
[PASS] print/web text multiset equal print 6820 words, web 6820 words
[PASS] P8 min font >=9.75pt min=9.75pt
[PASS] 150 keys identical to core diffs=['137', '138', '139', '140'] translation-exempt=['137', '138', '139', '140'] bad=[] n_ed=150
[PASS] text.md exists 
[PASS] text.md 150 exercises 66153 B key:=130 (core 130)
[PASS] paper #fbfaf6 
[PASS] no gold #f7f1e2 
[PASS] VOL.5 in footer, no VOL.4 
FAILURES: none
```

### 五轮迭代记录（构建日志 run-pt[1-5] / render-pt[1-5] / gates-pt[2,3,5]，均在 scratch-fanout-ru/）

- 第 1 轮（02:14–02:15 UTC）：run/render/webpdf/textmd 完成（印版 16,180,604 B）；门禁未留档。
- 第 2 轮（02:22–02:24 UTC）与第 3 轮（02:32–02:34 UTC）：门禁均报 P7 来信栏葡语披露行 LINEX——`p7-yazyk.svg 'redacções: é um exemplo da redacção; a' — later line box [87.0, 1801.0, 1863.0, 1803.0] crosses ink`（金句栏分隔线 y1802 穿过披露段行间）。
- 第 4 轮（02:50–02:51 UTC）：仅 run + render（无 webpdf/gates/textmd 日志）；第 5 轮（02:52–02:55 UTC）：run/render/webpdf/textmd/gates 全量重跑，门禁全 PASS。
- 注意（接续核查，2026-11-17 03:05 UTC）：run-pt2/3/4/5 四份日志字节一致，render-pt3/4 产物尺寸一致（16,180,580 B），即第 3→5 轮之间无内容改动记录，LINEX 标记在第 4–5 轮未复现。SVG 实测几何：披露行 1 基线 y1792.9、行 2 基线 y1821.3（20pt），分隔线 y1801–1803 位于两行墨迹带之间（距上行带底约 2px、距下行带顶约 0.7px），未划伤字形；en 版同位置几何一致（披露行同样跨过固定分隔线 y1802）。本次接续另跑 `occlusion_audit.py svg`（rc=0，selftest 6 类全触发）：**0 flags**，与终版门禁一致。结论：标记为 0.7px 级边界抖动，未复现；现状目视为偏紧但文字完整可读，列为已知偏紧、非缺陷。
- 渲染内存：上一任未留逐轮内存记录（第 5 轮时间线：run 02:52、render 02:53、webpdf 02:54、textmd 02:54、gates 02:55 UTC）；本次接续只复核门禁与目视，未重渲染。
- check_core（终版门禁内）：golden BAD 0（8 句各恰好 ×2）；gloss fails 0；P8 svg text chars 10719；orphan line-starts []；same-baseline collisions 0。
- 另：gates.py 翻译题豁免判定修正（de 版轮次修的 scratch 工具，非共享工具）：改按 content8.py 内冻结俄语「ПЕРЕВЕДИТЕ」小节定位；pt 验证得 {137, 138, 139, 140}。

### 本轮发现并已修的问题（讲解层缩短，均未动俄语正文/事实/答案键）

1. P1 gloss 预防性缩短（fr 版同类 LINEX 教训）：「камбэк = uma reviravolta (a perder).」（317.5pt，1 行）。
2. P2 C bridge →「Números e datas das páginas 1–2.」；P4 B →「Números e resultados da página 4.」；P4 D →「O tempo correto do verbo entre parênteses.」；配对 instr →「Associa」；「А ВЫ?」框葡文 2 行「E tu? Escreve duas frases em russo: uma para a mãe, outra sobre uma prenda.」。
3. P7 A1 gloss 删「forte」（见 §5）；P8 答案栏标题重叠预防：左「ОТВЕТЫ　RESPOSTAS — ORDENADAS POR PÁGINA; PROCURE O NÚMERO」+ 右「Cada resposta com uma breve nota　✓ = texto modelo」（余 324pt）。
4. bslib4.py fix1（W47 葡版已验证）：NOTE_RIGHT + EX_NOTE（见 §5），右对齐注行锚点左移 10px。

### 自查（本版，接续核查 2026-11-17 03:05–03:10 UTC，8 张 cards 逐页目视）

- P1：gloss 单行离分隔线、数字盒在第 2 栏、目录 7 行与等级标无重叠、快问 7–10 全在页内、雪花图注完整。P2：「А ВЫ?」框葡文 2 行、图片与图注离分隔线、练习 11–28 全在页内。P3：练习 29–46 全在页内。P4：15/16 轮表各 8 场无截断、两处 VOL.6 指向在版、练习 47–64 全在页内、1912 照片图注完整。P5：Q71 依据句「Если товар не подошёл, его можно вернуть.」与包裹句在版、练习 65–82 全在页内。P6：«выспаться» 句在版、日历与图表完整、免责句在版、「PRÓS E CONTRAS」框内、练习 83–100 全在页内。P7：来信栏双语披露完整、8 句金句带页码、诊所 4 条完整、下期预告一行完整在带内；披露段行间分隔线偏紧见上条（0.7px 边界，目视文字完整可读）。P8：答案栏标题 + 右注无重叠（余 324pt）、Q126 C 已换「Дождь всю неделю」、Q137–140 葡语模范译文、答案键 1–150 齐全；P8 答案区止于 y2260.65，«Морозко» 插图无空位未入版（de/es/fr/it 四版同款，en 版入版）。
- text.md 与核心交叉核查（脚本）：俄语词多重集与核心一致，仅差 1 个词「можно」（content34.py:103 gloss「можно + 不定式」→ 葡语「poder + infinitivo」，讲解层 gloss headword 正常翻译，俄语句「Маме можно подарить открытку.」未动）；汉字 0 个；key: 130（核心 130）；无 VOL.4/PATCH/TODO/XXX；VOL.6 在版。
- P8 113–150 键：gates 逐键比对 bad=[]（137–140 为葡语模范译文，豁免）；与 P8 卡片答案栏一致。
- §1.1：纸色 #fbfaf6，无 #f7f1e2；VOL.5 页脚，8 页无 VOL.4；Newsreader（讲解层）+ Noto Serif（俄语）；P8 最小字号 9.75pt（恰在底线）。
- 冻结：freeze baseline rc=0 + 直接 sha256 8/8；check_core rc=0；golden BAD 0；gloss fails 0。

## §8 摘要（ABSTRACT.txt，417 字节，单行，0 个 ASCII 双引号）

> Lucerna Semanário russo VOL.5: a reviravolta vitoriosa 3:2 da Rússia contra o Usbequistão em Tasquente, em casa contra a Venezuela a 17 de novembro, as jornadas 15 e 16 da liga russa, a Black Friday a 27 de novembro, o Dia da Mãe e o não-me-esqueças a 29 de novembro, a estreia de Jogos da Fome a 26 de novembro; A2 a B2, 150 exercícios sobre os temas da semana para falantes de português que aprendem russo.

## §9 交付状态

- **自查定稿，未推送、未发布**。本版目录：`production/2026-w48/2026-w48-ru-pt/`
- 印版 PDF：`production/2026-w48/2026-w48-ru-pt/Lucerna-VOL5-ru-pt.pdf`——16180581 字节，8 页，SHA-256 `88fc277f36e0f3a0cb08a997b632b9c9f4d9af3ec304731df0d6ab0928246039`
- 网版 PDF：`production/2026-w48/2026-w48-ru-pt/Lucerna-VOL5-ru-pt-web.pdf`——2339290 字节（<7MB），SHA-256 `5242632374d2a7f9d208861ed66893cab3810d7be46b892e5afce302e7b5c736`
- 8 SVG：`production/2026-w48/2026-w48-ru-pt/svg/`；8 卡片：`cards/`
- 文本导出：`2026-w48-ru-pt.text.md`（66153 字节 / 868 行 / 150 题 / 282 块），SHA-256 `5df772e2528f704eaab691bd8394c54dda9e2fb52983eab3fcc3988bec657b31`
- 摘要：`ABSTRACT.txt`（417 字节）；答案 JSON：`ru-p8.json`（150/150）
- 本任务未跑 insert.py、未 lint --write、未 push、未 commit；W43/W45/W46/W47 文件零改动；渲染锁已释放

## §10 FIX-LOG（独立复校 D 项返修，2026-11-17，agent 3854fd95）

复校报告 `scratch-proof-fanout-ru/PROOF-REPORT.md` 列 ru-pt 4 项 D（盒标题墨水溢出），
其余门禁复校全过。修法：只缩短读者语 gloss，俄语标题一字不动；新 gloss 事前用
`scratch-fanout-ru/measure-fix.py`（与 tools/boxtitle_check.py 同款 PIL 真墨水量测）量测。

- D1 P1 数字盒：content12.py:47 `СБОРНАЯ В ЦИФРАХ　A SELECÇÃO EM NÚMEROS`
  → `СБОРНАЯ В ЦИФРАХ　NÚMEROS`（墨水右缘 1158.9 → 948.9，盒右缘 961；弃用候选
  `EM NÚMEROS` 量测 995.9 仍超限）。
- D2 P1 媒体盒第二行：content12.py:72 `СМИ　O QUE DIZEM OS MEDIA`
  → `СМИ　DIZEM OS MEDIA`（墨水右缘 1907.4 → 1809.4，版心右缘 1862）。
- D3 P6 正反盒：content56.py:136 `ЗА И ПРОТИВ　PRÓS E CONTRAS`
  → `ЗА И ПРОТИВ　PRÓS/CONTRAS`（墨水右缘 1876.4 → 1858.4，版心右缘 1862；余量 3.6px，
  渲染后 boxtitle 实测入盒）。
- D4 P7 本周词盒：content7.py:88 `СЛОВО　A PALAVRA DA SEMANA`
  → `СЛОВО　PALAVRA DA SEMANA`（墨水右缘 1869.4 → 1846.4，版心右缘 1862）。
- text.md 同步重导出：diff 仅 3 行（数字盒、媒体盒、P6 标题行；P7 本周词盒标题 23pt
  不入 text.md 导出规则），66,153 → 66,129 B。
- 渲染：锁 07:25:55Z 一次抢到；起渲前可用内存 1300MB；run.py RC=0（TOTAL 150，
  零 OVERFLOW）、render.py RC=0、webpdf.py RC=0；锁 07:30:17Z 释放（先删 owner.txt 再 rmdir）。
- 门禁（gates.py pt，RC=0）：check_core 0、golden BAD 0、gloss fails 0、collisions 0、
  p8 150/150 CLEAN（keydiff 仍仅 [137–140]）、occlusion 0 flags（复校提及的 R2/R3
  P7 LINEX 告警未复现）、freeze 直接 sha256 8/8（仅 P1 `65989088`、P6 `d492c27a`、
  P7 `5bbe3058` 变化，其余 5 页字节一致）、print/web 文字层 multiset 一致（6812 词）、
  P8 最小字号 9.75pt、key: 130=核心。
- boxtitle_check：0 DEFECT（55 titles，659 body lines）。
- 目视：四处盒标题均入盒，数字盒与 Q6「Три」无碰撞；P1/P7 全页干净，P6 标题裁图
  入盒；无溢出/重叠/截断（P7 下半幅披露与金句分隔线间距极紧但无字形碰撞，
  与复校记录一致，放行）。
- 新 SHA：print `d6bb87f8421d`（16,180,393 B）、web `de8bd1b8539c`（2,339,114 B）、
  text `dca9b837e066`（66,129 B）。
