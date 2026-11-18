# WEEKLY-KIT — 2026-W48 Russian English edition (VOL.5)

- slug：`2026-w48-ru-en`（fan-out 版；读者语English）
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
- 俄语正文 Noto Serif（西里尔）；讲解层全部English；读者可见内容无内部结构语义（无周次/语言代码/仓库链接/内部栏目名）
- 字体路由：拉丁读者：讲解层 Newsreader，俄语正文 Noto Serif（西里尔）；`_D5_READER = "latin"`；箭头 → 与 ✓ 由 Noto Sans/Serif CJK SC 回退渲染（核心版同款，无豆腐块）

## §2 每版内容

（与核心版一致，见核心 KIT §2；讲解层译文见本版各页，俄语正文、数字、事实未动。）

- **P1 头版**：国家队 11 月 12 日塔什干 3:2 逆转乌兹别克斯坦；17 日 19:00 主场迎战委内瑞拉；15 轮 20–22 日回归、16 轮 28–30 日；黑五 27 日、母亲节 29 日。
- **P2 生活**：11 月 23–29 日逐日节日；莫斯科天气；Юон《Зима. Ростов》配图；4 个冬季天气词；练习 11–28。
- **P3 文化**：11 月 29 日母亲节；26 日电影首映——«Голодные игры: Рассвет жатвы»与«Александр I»。练习 29–46。
- **P4 体育**：国家队盒（塔什干 2:3 全记录 + 委内瑞拉前瞻 + 交稿日未知的如实披露，两处披露句均指向 VOL.6）；15 轮赛程表；16 轮赛程表；14 轮后积分前五。1912 年奥运会俄罗斯足球队照片。练习 47–64。
- **P5 青年**：黑色星期五——2026 年 11 月 27 日星期五、网络星期一 30 日；各平台档期；礼物主线：27 日买、29 日送妈妈。市场照片。练习 65–82。
- **P6 深读（B2）**：23–29 日这一周怎么过；**标注的练习数据图**（Покупки и подарки 34%、Работа и учёба 30%、Кино и книги 16%、Спорт и прогулки 20%，合计 100%，附说明「这是编辑部练习数据，不是真实调查」）；正反两方盒。练习 83–100。
- **P7 语言**：冬季词（A2）、礼物词（B1）、祝贺表达（B2，поздравлять с + 工具格）；易错诊所 4 条；本周生词 «незабудка»；普希金肖像带；8 句金句（页码已核）；**来信栏为编辑示例 + 俄语 + English双语披露**（见 §6）；下期预告 VOL.6。练习 101–112。
- **P8 测试与答案**：A 本周编年史完形 8 / B 常识单选 8 / C 玛莎阅读 4 / D 造句 4 / E 俄译English 4 / F 词汇配对 4 / G 商店对话完形 5 / H 写作«Моя неделя 23–29 ноября» + 96 词范文；150 题答案全部按版面分页印出；«Морозко»（比利宾 1932）插图。练习 113–150。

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

- 构建代码：`production/2026-w48/2026-w48-ru-en/`（自核心复制后改讲解层；核心文件只读，未动）
  - `python run.py` → 8 个 SVG（`svg/`）；`python render.py` → 印版 PDF；`python check_core.py .`
  - 网版 PDF 只能用 `tools/webpdf.py svg Lucerna-VOL5-ru-en-web.pdf`
  - `.text.md` 用本版 `ru_textmd.py` 从源码导出，绝不从 PDF 提取
  - `svglib.py` / `bslib4.py` 沿用核心版；改动：svglib.py：`_D5_READER = "cjk"` → `"latin"`（其余与核心一致）；bslib4.py：note-box 前缀改为 "Note — "（f.bridge "讲解｜" 前缀去掉，W47 先例）；content12.py：P1 gloss 与 P2「А ВЫ?」英文缩短（见 §7，版式原因）；content34.py：P4 两条 bridge 与配对 instr 缩短（见 §7，版式原因）
- 复现：`tools/freeze.py baseline --build . --core-svg svg --out <scratch>` → 8/8 SVG 字节一致（见 §7.3）
- `.text.md` 导出：`ru_textmd.py . 2026-w48-ru-en.text.md "VOL.5 · Russian text · English explanations"`

## §6 读者来信披露（F-MAIL 规则）

- 截至交稿，**未收到用户直接发来的真实读者来信**，也没有真实最佳作文。P7 来信栏印的是**明确标注的编辑示例**：«…29 ноября я поздравлю маму с Днём матери!» — М. (пример от редакции)，并附俄语 + English双语披露（披露译文见本版 P7；承诺顺延至 VOL.6）。P2「А ВЫ?」栏继续征集：给妈妈的两句俄语，最佳者登 VOL.6。

## §7 自查记录与门禁输出

### 门禁（gates.py en，第二轮，2026-11-16 23:09 UTC，rc=0）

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
[PASS] freeze direct sha256 8/8 p1:1c2ae3c5, p2:b42d5464, p3:08b7c810, p4:e0074e5c, p5:1f14527a, p6:8d8a4d12, p7:653cc3c9, p8:defa4c55
[PASS] print PDF exists 18879347 B
[PASS] web PDF exists <7MB 2649614 B
[PASS] web text layer non-empty 57584 B
[PASS] print/web text multiset equal print 6837 words, web 6837 words
[PASS] P8 min font >=9.75pt min=9.75pt
[PASS] 150 keys identical to core diffs=['137', '138', '139', '140'] translation-exempt=['137', '138', '139', '140'] bad=[] n_ed=150
[PASS] text.md exists 
[PASS] text.md 150 exercises 64133 B key:=130 (core 130)
[PASS] paper #fbfaf6 
[PASS] no gold #f7f1e2 
[PASS] VOL.5 in footer, no VOL.4 
FAILURES: none
```

### 渲染内存实测（协调员新门 ≥500MB；每次起渲前可用内存）
- run.py 起渲前 768MB；render.py 起渲前 849MB；webpdf.py 起渲前 657MB。无 OOM。
- 锁：render.lock.d 两次抢锁成功、两次立即释放（owner.txt 先删后 rmdir）。

### 首轮发现并已修的 4 个问题（讲解层缩短，均未动俄语正文/事实/答案键）
1. P4 练习区溢出（run.py 4×FLOW OVERFLOW，61–64 题压页脚）：B 节 bridge「Fill in the gaps with numbers and scores from page 4.」→「Fill in the numbers and scores from page 4.」（406.5pt ≤ 栏宽 422.5）；D 节 bridge「Fill in the gaps with the right tense of the verb in brackets.」→「Use the right tense of the verb in brackets.」（399.5pt）。重跑后零溢出，P4-ex 止于 y=2505（底线 2580）。
2. P4 配对 instr 越栏重叠（occlusion TEXTX ×2 + check_core 同基线碰撞 ×3）：「Match each team with its round 16 opponent」（19.5pt 计 426.7pt，栏内可用约 254pt）→「Match teams to opponents」（241.0pt）。重跑后 0 碰撞、0 flags。
3. P1 词框 gloss 折行压分隔线（occlusion LINEX）：「камбэк = a comeback win (coming from behind).」（426.0pt，栏宽 422.5，折 2 行）→「камбэк = a comeback (coming from behind).」（389.0pt，1 行）。
4. P2 图注压分隔线（occlusion LINEX ×7）：右栏「А ВЫ?」框英文译文 4 行（核心中文 2 行），框高 +58pt，图片与图注整体下移压 y=1554 分隔线。英文改为「And you? Two Russian sentences: one for Mum, one about a present.」（2 行，eh 公式内字面量同步改），图注回核心位置（P2 winter ends 1537.3）。
- 另：gates.py 自身两处判定修正（本版 scratch 工具，非共享工具）：occlusion「0 flags」子串误判（"10 flags" 含 "0 flags"）→ 改为 "svg: 0 flags" 精确匹配；150 键逐键比对豁免翻译题（137–140，模范译文按读者语写，W47 英版与核心亦仅差此 4 键）；text.md 计数改为与核心版计数相等（key: 130，两版一致），原 ≥150 阈值与 ru_textmd.py 实际格式不符。

### 自查（本版）
- 8 张 cards 逐页目视：无重叠、无裁切、无豆腐块；P1 gloss 单行、P2 图注离线、P4 61–64 全在页内、P6「FOR & AGAINST」框内、P7 来信栏双语披露完整、P8 答案键 1–150 齐全。
- text.md 全文 868 行逐行读过：讲解层全英文，无中文残留、无他语残留；俄语正文、数字、事实与核心一致。
- SVG 提取文本扫描：仅西里尔 + 拉丁（英文）两种文字；P1 仅有的 3 个汉字在 logo 内嵌 `<title>Lucerna 三色蛾</title>`（核心版同款，非渲染文本）。
- P8 113–150 键逐条核对：与 ru-p8.json 及 P8 卡片答案栏一致；137–140 为英文模范译文（W47 先例）。
- §1.1：纸色 #fbfaf6，无 #f7f1e2；VOL.5 页脚，8 页无 VOL.4；Newsreader（讲解层）+ Noto Serif（俄语）；P8 最小字号 9.75pt（恰在底线）；箭头 → / ✓ 由 Noto CJK 回退渲染（核心版同款）。
- 冻结：freeze baseline 8/8；check_core rc=0；golden BAD 0；gloss fails 0。

## §8 摘要（ABSTRACT.txt，单行，0 个 ASCII 双引号）

> Lucerna Russian Weekly VOL.5: Russia's 3:2 comeback win over Uzbekistan in Tashkent, at home to Venezuela on 17 November, Russian Premier League rounds 15 and 16, Black Friday on 27 November, Mother's Day and the forget-me-not on 29 November, The Hunger Games premiere on 26 November; A2 to B2, 150 exercises on this week's topics for English-speaking learners of Russian.

## §9 交付状态

- **自查定稿，未推送、未发布**。本版目录：`production/2026-w48/2026-w48-ru-en/`
- 印版 PDF：`production/2026-w48/2026-w48-ru-en/Lucerna-VOL5-ru-en.pdf`——18879347 字节，8 页，SHA-256 `d31398d7cbcaf4eb7cdf9d4fa232ecb6c3e6751cdc561f1fc08f9e7e242d0577`
- 网版 PDF：`production/2026-w48/2026-w48-ru-en/Lucerna-VOL5-ru-en-web.pdf`——2649614 字节（<7MB），SHA-256 `6e970abcdd1bb3bd770cf1831a7c268a98abff49500d42d467fb64a48bde7889`
- 8 SVG：`production/2026-w48/2026-w48-ru-en/svg/`；8 卡片：`cards/`
- 文本导出：`2026-w48-ru-en.text.md`（64133 字节 / 868 行 / 150 题 / 282 块）
- 摘要：`ABSTRACT.txt`（372 字节）；答案 JSON：`ru-p8.json`（150/150）
- 本任务未跑 insert.py、未 lint --write、未 push、未 commit；W43/W45/W46/W47 文件零改动；渲染锁已释放

## §10 FIX-LOG（独立复校 D 项返修，2026-11-17，agent 3854fd95）

复校报告 `scratch-proof-fanout-ru/PROOF-REPORT.md` 列 ru-en 3 项 D（盒标题墨水溢出），
其余门禁复校全过。修法：只缩短读者语 gloss，俄语标题一字不动；新 gloss 事前用
`scratch-fanout-ru/measure-fix.py`（与 tools/boxtitle_check.py 同款 PIL 真墨水量测）量测。

- D1 P1 数字盒：content12.py:47 `СБОРНАЯ В ЦИФРАХ　THE TEAM IN NUMBERS`
  → `СБОРНАЯ В ЦИФРАХ　NUMBERS`（墨水右缘 1121.9 → 946.9，盒右缘 961；弃用候选
  `IN NUMBERS` 量测 980.9 仍超限）。
- D2 P1 媒体盒第二行：content12.py:72 `СМИ　WHAT THE MEDIA SAY`
  → `СМИ　THE MEDIA SAY`（墨水右缘 1886.4 → 1788.4，版心右缘 1862）。
- D3 P1 目录盒：content12.py:90 `В ЭТОМ НОМЕРЕ　IN THIS ISSUE`
  → `В ЭТОМ НОМЕРЕ　THIS ISSUE`（墨水右缘 1868.4 → 1833.4，版心右缘 1862）。
- text.md 同步重导出：diff 仅上述 3 行（`### ` 行），64,133 → 64,113 B。
- 渲染：锁 07:07:44Z 一次抢到；起渲前可用内存 1759–1935MB；run.py RC=0（TOTAL 150，
  零 OVERFLOW）、render.py RC=0、webpdf.py RC=0；锁 07:12:49Z 释放（先删 owner.txt 再 rmdir）。
- 门禁（gates.py en，RC=0）：check_core 0、golden BAD 0、gloss fails 0、collisions 0、
  p8 150/150 CLEAN（keydiff 仍仅 [137–140]）、occlusion 0 flags、freeze 直接 sha256 8/8
  （仅 P1 `96541fda` 变化，其余 7 页字节一致）、print/web 文字层 multiset 一致
  （6832 词）、P8 最小字号 9.75pt、key: 130=核心。
- boxtitle_check：0 DEFECT（55 titles，659 body lines）。
- 目视：三处盒标题均入盒，数字盒与 Q6「Три」无碰撞；P1 全页干净，无溢出/重叠/截断。
- 新 SHA：print `ff029febeb47`（18,879,334 B）、web `8c7275c1bbf7`（2,649,617 B）、
  text `dd0b1c83e876`（64,113 B）。
