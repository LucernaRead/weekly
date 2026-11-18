# WEEKLY-KIT — 2026-W48 Russian Traditional Chinese edition (VOL.5)

- slug：`2026-w48-ru-zh-tw`（fan-out 版；读者语Traditional Chinese）
- 刊期：2026-11-23（周一）至 2026-11-29（周日）；VOL.5
- 8 页（1950×2700，4 栏），150 道练习（A2 50 / B1 75 / B2 25），写作范文 96 词（80–100）
- P1 主头条：«Сборная выиграла 3:2: камбэк в Ташкенте»（去空白计 34 字符，≤ tools/cover.mjs LIMITS.headline.other 56）
- 状态：**fan-out 自查定稿（渲染与门禁见 §7），未入仓、未发布**——入仓/lint/commit 由协调员做（本任务不跑 insert.py、不 push；不提交任何东西）
- 核心版：`production/2026-w48/core-ru/`（已定稿，见核心 KIT；本版只改讲解层，俄语正文、事实、数字、答案键 150 题一字未动）
- **顺延 VOL.6**：委内瑞拉赛果（11 月 17 日 19:00 后）与第 15 轮全部八场赛果（11 月 22 日后）——两场赛事均在交稿日（11 月 16 日）之后，正文已按交稿日如实披露，两处未知披露句与 P7 下期预告均已指向 VOL.6（核心 KIT §7.5）。
- 简繁独立：本版为繁体中文读者版（台湾与香港读者），与简体版各自独立，绝不互转；讲解层全部繁体。

## §1 规格与结构

- 每版等级：P1 A2 / P2 A2 / P3 A2→B1 / P4 B1 / P5 B1 / P6 B2 / P7 A2·B1·B2 / P8 混合
- 题型：完成句子 54、单选 42、词汇配对 20、完形单选 13、造句 12、句型转换 4、翻译 4、写作 1
- 编号连续 1–150，答案全部由注册表（REG）生成，P8 钥匙与正文同源
- P7「ФРАЗЫ НЕДЕЛИ」8 句全部逐字摘自本期正文（各句页码见 P7）；金句在正文中各出现恰好 2 次（正文 1 次 + P7 1 次），`check_core.py` 核验
- 俄语正文 Noto Serif（西里尔）；讲解层全部繁体中文；读者可见内容无内部结构语义（无周次/语言代码/仓库链接/内部栏目名）
- 字体路由：中日韩读者：讲解层 Noto Sans CJK TC，俄语正文 Noto Serif（西里尔）；svglib 沿用核心版（W47 前例，未改）；箭头 → 与 ✓ 由 Noto Sans/Serif CJK TC 回退渲染（核心版同款，无豆腐块）

## §2 每版内容

（与核心版一致，见核心 KIT §2；讲解层译文见本版各页，俄语正文、数字、事实未动。）

- **P1 头版**：国家队 11 月 12 日塔什干 3:2 逆转乌兹别克斯坦；17 日 19:00 主场迎战委内瑞拉；15 轮 20–22 日回归、16 轮 28–30 日；黑五 27 日、母亲节 29 日。
- **P2 生活**：11 月 23–29 日逐日节日；莫斯科天气；Юон《Зима. Ростов》配图；4 个冬季天气词；练习 11–28。
- **P3 文化**：11 月 29 日母亲节；26 日电影首映——«Голодные игры: Рассвет жатвы»与«Александр I»。练习 29–46。
- **P4 体育**：国家队盒（塔什干 2:3 全记录 + 委内瑞拉前瞻 + 交稿日未知的如实披露，两处披露句均指向 VOL.6）；15 轮赛程表；16 轮赛程表；14 轮后积分前五。1912 年奥运会俄罗斯足球队照片。练习 47–64。
- **P5 青年**：黑色星期五——2026 年 11 月 27 日星期五、网络星期一 30 日；各平台档期；礼物主线：27 日买、29 日送妈妈。市场照片。练习 65–82。
- **P6 深读（B2）**：23–29 日这一周怎么过；**标注的练习数据图**（Покупки и подарки 34%、Работа и учёба 30%、Кино и книги 16%、Спорт и прогулки 20%，合计 100%，附说明「这是编辑部练习数据，不是真实调查」）；正反两方盒。练习 83–100。
- **P7 语言**：冬季词（A2）、礼物词（B1）、祝贺表达（B2，поздравлять с + 工具格）；易错诊所 4 条；本周生词 «незабудка»；普希金肖像带；8 句金句（页码已核）；**来信栏为编辑示例 + 俄语 + 繁体中文双语披露**（见 §6）；下期预告 VOL.6。练习 101–112。
- **P8 测试与答案**：A 本周编年史完形 8 / B 常识单选 8 / C 玛莎阅读 4 / D 造句 4 / E 俄译繁体中文 4 / F 词汇配对 4 / G 商店对话完形 5 / H 写作«Моя неделя 23–29 ноября» + 96 词范文；150 题答案全部按版面分页印出；«Морозко»（比利宾 1932）插图在版（P8 答案区止于 y2231.27，与核心一致）。练习 113–150。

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

- 构建代码：`production/2026-w48/2026-w48-ru-zh-tw/`（自核心复制后改讲解层；核心文件只读，未动）
  - `python run.py` → 8 个 SVG（`svg/`）；`python render.py` → 印版 PDF；`python check_core.py .`
  - 网版 PDF 只能用 `tools/webpdf.py svg Lucerna-VOL5-ru-zh-tw-web.pdf`
  - `.text.md` 用本版 `ru_textmd.py` 从源码导出，绝不从 PDF 提取
  - `svglib.py` / `bslib4.py` 沿用核心版；改动：bslib4.py：页脚改为繁体中文（「Lucerna　俄語週報 VOL.5　正文俄語　講解繁體中文」/「第 {n} 版／共 {total} 版」）；content8.py：寫作題 bridge「寫作題（無唯一答案）；範文（96詞）見下。」、B1「寫作」（任務书残留假阳性，见 §7）；content34.py 等讲解层译文全部繁体
  - 讲解层译文来源：W47 同语种 fan-out 译法库 `scratch-fanout-ru/w47_maps2.json`（zh-tw 276 条）+ 本周新增串 `fresh_translations.json`（122 条 × 10 语）；新增串为本周人工译文（头条、导读、gloss、答案简析等）
- 复现：`tools/freeze.py baseline --build . --core-svg svg --out <scratch>` → 8/8 SVG 字节一致（见 §7）
- `.text.md` 导出：`ru_textmd.py . 2026-w48-ru-zh-tw.text.md "VOL.5 · Russian text · Traditional Chinese explanations"`

## §6 读者来信披露（F-MAIL 规则）

- 截至交稿，**未收到用户直接发来的真实读者来信**，也没有真实最佳作文。P7 来信栏印的是**明确标注的编辑示例**：«…29 ноября я поздравлю маму с Днём матери!» — М. (пример от редакции)，并附俄语 + 繁体中文双语披露（披露译文见本版 P7；承诺顺延至 VOL.6）。P2「А ВЫ?」栏继续征集：给妈妈的两句俄语，最佳者登 VOL.6。

## §7 自查记录与门禁输出

### 门禁（gates.py zh-tw，首轮，2026-11-17 04:31 UTC，rc=0）

```
[PASS] check_core rc=0 
[PASS] golden BAD 0 golden BAD: 0
[PASS] gloss fails 0 gloss fails: 0
[PASS] collisions 0 same-baseline collisions: [] total 0
[PASS] p8 extract rc=0 
[PASS] p8 150/150 noted=150
[PASS] p8 compare CLEAN status: CLEAN  missing=[] extra_count=0 uncertain=[] keydiff=[138, 139, 140]
[PASS] occlusion rc=0 
[PASS] occlusion 0 flags svg: 0 flags
[PASS] freeze rc=0 
[PASS] freeze direct sha256 8/8 p1:526bcecb, p2:794cfa1c, p3:c1ff13e4, p4:41601c24, p5:b2e32129, p6:74a4728d, p7:b9d27afb, p8:b12e2b9b
[PASS] print PDF exists 20043753 B
[PASS] web PDF exists <7MB 2962656 B
[PASS] web text layer non-empty 55911 B
[PASS] print/web text multiset equal print 5749 words, web 5749 words
[PASS] P8 min font >=9.75pt min=9.75pt
[PASS] 150 keys identical to core diffs=['138', '139', '140'] translation-exempt=['137', '138', '139', '140'] bad=[] n_ed=150
[PASS] text.md exists 
[PASS] text.md 150 exercises 61884 B key:=130 (core 130)
[PASS] paper #fbfaf6 
[PASS] no gold #f7f1e2 
[PASS] VOL.5 in footer, no VOL.4 
FAILURES: none
```

### 渲染内存实测（协调员新门 ≥500MB）
- 抢锁 04:29:38 UTC（可用 704MB；等锁约 47 分钟，03:43–04:29 轮询，锁主依次为 core-zh-cn-fix、zh-cn-fix、pt-zh-tw-fanout、fanout-zh-cn-fix1、es-fanout、pt-es-label-fix、zh-cn-fix，均未动他人锁）；run 后 953MB、render/webpdf 后 1023MB、gates 后 1068MB。无 OOM。锁 ~04:32 释放（先删 owner.txt 再 rmdir）。
- keydiff 说明：Q137 与核心完全一致（「11月24日星期二，海象日。」简繁无异字），故 keydiff=[138, 139, 140] 而非 [137, 138, 139, 140]；gates 逐键比对 bad=[]，属预期。
- 另：gates.py 翻译题豁免判定修正（de 版轮次修的 scratch 工具，非共享工具）：改按 content8.py 内冻结俄语「ПЕРЕВЕДИТЕ」小节定位；zh-tw 验证得 {137, 138, 139, 140}（其中 137 与核心同值）。

### 自查（本版）
- 8 张 cards 逐页目视：无重叠、无裁切、无豆腐块；P1 gloss 2 行、数字盒标题「СБОРНАЯ В ЦИФРАХ　數字看國家隊」在框内、目录 7 行与等级标无重叠、快问 7–10 全在页内；P2「А ВЫ?」框繁体 2 行、图片与图注离分隔线、练习 11–28 全在页内；P3 练习 29–46 全在页内；P4 15/16 轮表各 8 场无截断、两处 VOL.6 指向在版、练习 47–64 全在页内；P5 Q71 依据句与包裹句在版、练习 65–82 全在页内；P6«выспаться» 句在版、日历与图表完整、免责句在版、「正反兩方」框内、练习 83–100 全在页内；P7 来信栏双语披露完整（繁体披露 2 行，止于金句分隔线上方）、8 句金句带页码、诊所 4 条完整、下期预告一行完整在带内、练习 101–112 全在页内；P8 答案栏标题 + 右注无重叠（余 873pt）、Q126 B（选项 C «Дождь всю неделю»）、Q137–140 繁体模范译文、答案键 1–150 齐全、«Морозко» 插图在版。
- text.md 交叉核查（脚本）：俄语词多重集与核心一致，仅差 1 个词「можно」（content34.py:103 gloss「можно + 不定式」→ 繁体「可以 + 不定式」，讲解层 gloss headword 正常翻译，俄语句未动）；汉字 2776 字（繁体讲解层，预期）、假名 0 个、韩文 0 个；key: 130（核心 130）；无 VOL.4/PATCH/TODO/XXX；VOL.6 在版；apply 简体字残留检查 = 0。
- P8 113–150 键逐条核对：与 ru-p8.json 及 P8 卡片答案栏一致（113 A、114 A、115 B、116 B、117 A、118 A、119 B、120 A、121 B、122 B、123 A、124 C、125 B、126 B、127 B、128 B、129 B、130 B、131 B、132 B、133–136 俄语造句键、137–140 繁体模范译文、141 c、142 a、143 d、144 b、145 A、146 B、147 B、148 A、149 B、150 ✓）；gates 逐键比对 bad=[]。
- §1.1：纸色 #fbfaf6，无 #f7f1e2；VOL.5 页脚，8 页无 VOL.4；Noto Sans CJK TC（讲解层）+ Noto Serif（俄语）；P8 最小字号 9.75pt（恰在底线）；P7 col3（第 4 栏）止于 1731.08。
- 冻结：freeze baseline rc=0 + 直接 sha256 8/8；check_core rc=0；golden BAD 0；gloss fails 0；P8 svg text chars 8084；orphan line-starts 7 条（见下）。
- **orphan line-starts 说明（非缺陷，核心同款）**：p8 提取报 7 条——P2 y=2508「、」为行中标点（「用第1、2版的數字和日期填空。」行内）、P7 诊所栏 4 条「。」为行末句号（提取器误报）、唯一真行首标点为 P7 B2 gloss 第二行行首「；」（「；желаю 祝願。」）。该「；」行首与核心简体版 SVG 逐字节一致（core p7-yazyk.svg y=690.025 x=989 同为 '；'），属冻结核心版式，不改。gates 对 orphan 不设门（FAILURES: none）。
- 任务书 REMAIN 假阳性（已核，不改）：content8.py:111/126「寫作」为已译成的繁体题型标签（bridge「寫作題（無唯一答案）；範文（96詞）見下。」、B1「寫作」），与简体同形故被 LEFTOVER 检出；apply 简体字检查 = 0。

## §8 摘要（ABSTRACT.txt，351 字节，单行，0 个 ASCII 双引号）

> Lucerna 俄語週報 VOL.5：俄羅斯隊在塔什干以 3:2 逆轉烏茲別克，11 月 17 日主場迎戰委內瑞拉，俄超第 15 輪與第 16 輪，11 月 27 日黑色星期五，11 月 29 日母親節與勿忘我，11 月 26 日《飢餓遊戲》上映。A2 到 B2，150 道本週話題練習。給學俄語的繁體中文讀者。

## §9 交付状态

- **自查定稿，未推送、未发布**。本版目录：`production/2026-w48/2026-w48-ru-zh-tw/`
- 印版 PDF：`production/2026-w48/2026-w48-ru-zh-tw/Lucerna-VOL5-ru-zh-tw.pdf`——20043753 字节，8 页，SHA-256 `6472835e08308fb5e9768331fd824e771e00de2aa895210d873cadfa82150d34`
- 网版 PDF：`production/2026-w48/2026-w48-ru-zh-tw/Lucerna-VOL5-ru-zh-tw-web.pdf`——2962656 字节（<7MB），SHA-256 `9384799d6b26c1b723b415b15ac536d280850cd787c7b0f66becf5c972d00a2a`
- 8 SVG：`production/2026-w48/2026-w48-ru-zh-tw/svg/`；8 卡片：`cards/`
- 文本导出：`2026-w48-ru-zh-tw.text.md`（61884 字节 / 868 行 / 150 题 / 282 块），SHA-256 `351bce2e1fa37069402b7f48de72702640e142a5079a077b446798ce80be2ddc`
- 摘要：`ABSTRACT.txt`（351 字节）；答案 JSON：`ru-p8.json`（150/150）
- 本任务未跑 insert.py、未 lint --write、未 push、未 commit；W43/W45/W46/W47 文件零改动；渲染锁已释放
