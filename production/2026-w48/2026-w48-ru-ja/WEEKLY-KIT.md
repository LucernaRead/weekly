# WEEKLY-KIT — 2026-W48 Russian Japanese edition (VOL.5)

- slug：`2026-w48-ru-ja`（fan-out 版；读者语Japanese）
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
- 俄语正文 Noto Serif（西里尔）；讲解层全部日语；读者可见内容无内部结构语义（无周次/语言代码/仓库链接/内部栏目名）
- 字体路由：中日韩读者：讲解层 Noto Sans CJK JP，俄语正文 Noto Serif（西里尔）；svglib JP 路由（`_jp_index`、Noto Serif/Sans CJK JP，143 行禁则处理，第 297 行插入）；箭头 → 与 ✓ 由 Noto Sans/Serif CJK JP 回退渲染（核心版同款，无豆腐块）

## §2 每版内容

（与核心版一致，见核心 KIT §2；讲解层译文见本版各页，俄语正文、数字、事实未动。）

- **P1 头版**：国家队 11 月 12 日塔什干 3:2 逆转乌兹别克斯坦；17 日 19:00 主场迎战委内瑞拉；15 轮 20–22 日回归、16 轮 28–30 日；黑五 27 日、母亲节 29 日。
- **P2 生活**：11 月 23–29 日逐日节日；莫斯科天气；Юон《Зима. Ростов》配图；4 个冬季天气词；练习 11–28。
- **P3 文化**：11 月 29 日母亲节；26 日电影首映——«Голодные игры: Рассвет жатвы»与«Александр I»。练习 29–46。
- **P4 体育**：国家队盒（塔什干 2:3 全记录 + 委内瑞拉前瞻 + 交稿日未知的如实披露，两处披露句均指向 VOL.6）；15 轮赛程表；16 轮赛程表；14 轮后积分前五。1912 年奥运会俄罗斯足球队照片。练习 47–64。
- **P5 青年**：黑色星期五——2026 年 11 月 27 日星期五、网络星期一 30 日；各平台档期；礼物主线：27 日买、29 日送妈妈。市场照片。练习 65–82。
- **P6 深读（B2）**：23–29 日这一周怎么过；**标注的练习数据图**（Покупки и подарки 34%、Работа и учёба 30%、Кино и книги 16%、Спорт и прогулки 20%，合计 100%，附说明「这是编辑部练习数据，不是真实调查」）；正反两方盒。练习 83–100。
- **P7 语言**：冬季词（A2）、礼物词（B1）、祝贺表达（B2，поздравлять с + 工具格）；易错诊所 4 条；本周生词 «незабудка»；普希金肖像带；8 句金句（页码已核）；**来信栏为编辑示例 + 俄语 + 日语双语披露**（见 §6）；下期预告 VOL.6。练习 101–112。
- **P8 测试与答案**：A 本周编年史完形 8 / B 常识单选 8 / C 玛莎阅读 4 / D 造句 4 / E 俄译日语 4 / F 词汇配对 4 / G 商店对话完形 5 / H 写作«Моя неделя 23–29 ноября» + 96 词范文；150 题答案全部按版面分页印出；«Морозко»（比利宾 1932）插图在版（P8 答案区止于 y2231.27，与核心一致）。练习 113–150。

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

- 构建代码：`production/2026-w48/2026-w48-ru-ja/`（自核心复制后改讲解层；核心文件只读，未动）
  - `python run.py` → 8 个 SVG（`svg/`）；`python render.py` → 印版 PDF；`python check_core.py .`
  - 网版 PDF 只能用 `tools/webpdf.py svg Lucerna-VOL5-ru-ja-web.pdf`
  - `.text.md` 用本版 `ru_textmd.py` 从源码导出，绝不从 PDF 提取
  - `svglib.py` / `bslib4.py` 沿用核心版；改动：svglib.py：JP 路由（`_sc_index`→`_jp_index`、SC→JP 字形、Noto Serif/Sans CJK JP）+ 143 行禁则处理（第 297 行插入，行首禁则标点不落行首）；bslib4.py：页脚改为日文（「Lucerna　ロシア語週刊 VOL.5　本文はロシア語　解説は日本語」/「{n}ページ（全{total}ページ）」）；content8.py：作文 bridge「作文（決まった答えはありません）；模範文は下にあります（96 語）。」、B1「作文」（任务书残留假阳性，见 §7）；content34.py：配对 instr →「チームと対戦相手を結ぶ」（213.9pt）
  - 讲解层译文来源：W47 同语种 fan-out 译法库 `scratch-fanout-ru/w47_maps2.json`（ja 276 条）+ 本周新增串 `fresh_translations.json`（122 条 × 10 语）；新增串为本周人工译文（头条、导读、gloss、答案简析等）
- 复现：`tools/freeze.py baseline --build . --core-svg svg --out <scratch>` → 8/8 SVG 字节一致（见 §7）
- `.text.md` 导出：`ru_textmd.py . 2026-w48-ru-ja.text.md "VOL.5 · Russian text · Japanese explanations"`

## §6 读者来信披露（F-MAIL 规则）

- 截至交稿，**未收到用户直接发来的真实读者来信**，也没有真实最佳作文。P7 来信栏印的是**明确标注的编辑示例**：«…29 ноября я поздравлю маму с Днём матери!» — М. (пример от редакции)，并附俄语 + 日语双语披露（披露译文见本版 P7；承诺顺延至 VOL.6）。P2「А ВЫ?」栏继续征集：给妈妈的两句俄语，最佳者登 VOL.6。

## §7 自查记录与门禁输出

### 门禁（gates.py ja，首轮，2026-11-17 04:42 UTC，rc=0）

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
[PASS] freeze direct sha256 8/8 p1:cdf312a2, p2:0020a8f5, p3:82b2769b, p4:c99d6e4b, p5:37a44430, p6:14a7d333, p7:2e2d953f, p8:66f41ab7
[PASS] print PDF exists 26197154 B
[PASS] web PDF exists <7MB 3020478 B
[PASS] web text layer non-empty 58644 B
[PASS] print/web text multiset equal print 5701 words, web 5701 words
[PASS] P8 min font >=9.75pt min=9.75pt
[PASS] 150 keys identical to core diffs=['137', '138', '139', '140'] translation-exempt=['137', '138', '139', '140'] bad=[] n_ed=150
[PASS] text.md exists 
[PASS] text.md 150 exercises 65354 B key:=130 (core 130)
[PASS] paper #fbfaf6 
[PASS] no gold #f7f1e2 
[PASS] VOL.5 in footer, no VOL.4 
FAILURES: none
```

### 渲染内存实测（协调员新门 ≥500MB）
- 抢锁 04:39:46 UTC（可用 1411MB；等锁约 3 分钟，锁主 core-zh-cn-fix2 04:34–04:37）；run 后 1418MB、render/webpdf 后 1289MB、gates 后 1195MB。无 OOM。锁 ~04:43 释放（先删 owner.txt 再 rmdir）。
- 另：gates.py 翻译题豁免判定修正（de 版轮次修的 scratch 工具，非共享工具）：改按 content8.py 内冻结俄语「ПЕРЕВЕДИТЕ」小节定位；ja 验证得 {137, 138, 139, 140}。

### 自查（本版）
- 8 张 cards 逐页目视：无重叠、无裁切、无豆腐块；P1 gloss 2 行、数字盒标题「СБОРНАЯ В ЦИФРАХ　数字で見る代表チーム」在框内、目录 7 行与等级标无重叠、快问 7–10 全在页内；P2「А ВЫ?」框日语 2 行、图片与图注离分隔线、练习 11–28 全在页内；P3 练习 29–46 全在页内；P4 15/16 轮表各 8 场无截断、两处 VOL.6 指向在版、练习 47–64 全在页内；P5 Q71 依据句与包裹句在版、练习 65–82 全在页内；P6«выспаться» 句在版、日历与图表完整、免责句在版、「賛成と反対」框内、练习 83–100 全在页内；P7 来信栏双语披露完整（日语披露 2 行，止于金句分隔线上方）、8 句金句带页码、诊所 4 条完整、下期预告一行完整在带内、练习 101–112 全在页内；P8 答案栏标题 + 右注无重叠（余 572pt）、Q126 B（选项 C «Дождь всю неделю»）、Q137–140 日语模范译文、答案键 1–150 齐全、«Морозко» 插图在版。
- text.md 交叉核查（脚本）：俄语词多重集与核心一致，仅差 1 个词「можно」（content34.py:103 gloss「можно + 不定式」→ 日语「できる + 不定形」，讲解层 gloss headword 正常翻译，俄语句未动）；汉字 1853 字、假名 2075 字（日语讲解层，预期）、韩文 0 个；key: 130（核心 130）；无 VOL.4/PATCH/TODO/XXX；VOL.6 在版。
- P8 113–150 键逐条核对：与 ru-p8.json 及 P8 卡片答案栏一致（113 A、114 A、115 B、116 B、117 A、118 A、119 B、120 A、121 B、122 B、123 A、124 C、125 B、126 B、127 B、128 B、129 B、130 B、131 B、132 B、133–136 俄语造句键、137–140 日语模范译文、141 c、142 a、143 d、144 b、145 A、146 B、147 B、148 A、149 B、150 ✓）；gates 逐键比对 bad=[]。
- §1.1：纸色 #fbfaf6，无 #f7f1e2；VOL.5 页脚，8 页无 VOL.4；Noto Sans CJK JP（讲解层）+ Noto Serif（俄语）；P8 最小字号 9.75pt（恰在底线）；P7 col3（第 4 栏）止于 1789.08。
- 冻结：freeze baseline rc=0 + 直接 sha256 8/8；check_core rc=0；golden BAD 0；gloss fails 0；P8 svg text chars 8456；orphan line-starts 5 条（见下）。
- **orphan line-starts 说明（提取器误报，非缺陷）**：p8 提取报 5 条——P2 y=2508「、」为行中标点（「1、2ページの数字と日付で空所を埋めよ。」行内）、P7 诊所栏 4 条「。」为行末句号；无真行首标点（日语禁则处理已生效，B2 gloss 无「；」行首）。gates 对 orphan 不设门（FAILURES: none）。
- 任务书 REMAIN 假阳性（已核，不改）：content8.py:109–111/126「語）」「作文」为已译成的日语题型标签（bridge「作文（決まった答えはありません）；模範文は下にあります（96 語）。」、B1「作文」），汉字为日语固有写法；apply 汉字残留 439 字为日语汉字本身（预期）。

## §8 摘要（ABSTRACT.txt，449 字节，单行，0 个 ASCII 双引号）

> Lucerna ロシア語週刊 VOL.5：ロシア代表がタシケントでウズベキスタンに3対2で逆転勝利、11月17日にホームでベネズエラと対戦、ロシアリーグ第15節と第16節、11月27日のブラックフライデー、11月29日の母の日とわすれな草、11月26日『ハンガー・ゲーム』公開。A2からB2まで、今週の話題の練習問題150問。ロシア語を学ぶ日本語話者のための一冊。

## §9 交付状态

- **自查定稿，未推送、未发布**。本版目录：`production/2026-w48/2026-w48-ru-ja/`
- 印版 PDF：`production/2026-w48/2026-w48-ru-ja/Lucerna-VOL5-ru-ja.pdf`——26197154 字节，8 页，SHA-256 `78c7e24b81be7e42274365a177801f0f42ba0702fc33c168fb66b1368ba7b4e0`
- 网版 PDF：`production/2026-w48/2026-w48-ru-ja/Lucerna-VOL5-ru-ja-web.pdf`——3020478 字节（<7MB），SHA-256 `07840eb736e981653ce64d3d002df26c981f9a08c78e0242d3cfc0a1a5ea7878`
- 8 SVG：`production/2026-w48/2026-w48-ru-ja/svg/`；8 卡片：`cards/`
- 文本导出：`2026-w48-ru-ja.text.md`（65354 字节 / 868 行 / 150 题 / 282 块），SHA-256 `ecbd3551b67d441c61820b42ac3ae308820db6e6b0205ac1299facdda72b08cb`
- 摘要：`ABSTRACT.txt`（449 字节）；答案 JSON：`ru-p8.json`（150/150）
- 本任务未跑 insert.py、未 lint --write、未 push、未 commit；W43/W45/W46/W47 文件零改动；渲染锁已释放

## §10 FIX-LOG（独立复校 D 项返修，2026-11-17，agent 3854fd95）

复校报告 `scratch-proof-fanout-ru/PROOF-REPORT.md` 列 ru-ja 1 项 D（盒标题墨水溢出），
其余门禁复校全过。修法：只缩短读者语 gloss，俄语标题一字不动；新 gloss 事前用
`scratch-fanout-ru/measure-fix.py`（与 tools/boxtitle_check.py 同款 PIL 真墨水量测）量测。

- D1 P1 数字盒：content12.py:47 `СБОРНАЯ В ЦИФРАХ　数字で見る代表チーム`
  → `СБОРНАЯ В ЦИФРАХ　代表チーム`（墨水右缘 1047.9 → 932.9，盒右缘 961）。
- text.md 同步重导出：diff 仅 1 行（数字盒标题行），65,354 → 65,339 B。
- 渲染：锁 07:30:27Z 一次抢到；起渲前可用内存 1234MB；run.py RC=0（TOTAL 150，
  零 OVERFLOW）、render.py RC=0、webpdf.py RC=0；锁 07:34:34Z 释放（先删 owner.txt 再 rmdir）。
- 门禁（gates.py ja，RC=0）：check_core 0、golden BAD 0、gloss fails 0、collisions 0、
  p8 150/150 CLEAN（keydiff 仍仅 [137–140]）、occlusion 0 flags、freeze 直接 sha256 8/8
  （仅 P1 `b06f50f3` 变化，其余 7 页字节一致）、print/web 文字层 multiset 一致
  （5701 词）、P8 最小字号 9.75pt、key: 130=核心。
- boxtitle_check：0 DEFECT（55 titles，689 body lines）。
- 目视：数字盒标题入盒，与 Q6「Три」无碰撞；P1 全页干净，无溢出/重叠/截断、无豆腐块。
- 新 SHA：print `41c828190dc4`（26,196,210 B）、web `8f3f0093ca9d`（3,019,471 B）、
  text `7b4122e8de3e`（65,339 B）。
