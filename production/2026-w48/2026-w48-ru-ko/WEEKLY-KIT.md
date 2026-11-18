# WEEKLY-KIT — 2026-W48 Russian Korean edition (VOL.5)

- slug：`2026-w48-ru-ko`（fan-out 版；读者语Korean）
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
- 俄语正文 Noto Serif（西里尔）；讲解层全部Korean；读者可见内容无内部结构语义（无周次/语言代码/仓库链接/内部栏目名）
- 字体路由：中日韩读者：讲解层 Noto Sans CJK KR，俄语正文 Noto Serif（西里尔）；svglib KR 路由（`_kr_index`，Noto Serif/Sans CJK KR）；箭头 → 与 ✓ 由 Noto Sans/Serif CJK KR 回退渲染（核心版同款，无豆腐块）

## §2 每版内容

（与核心版一致，见核心 KIT §2；讲解层译文见本版各页，俄语正文、数字、事实未动。）

- **P1 头版**：国家队 11 月 12 日塔什干 3:2 逆转乌兹别克斯坦；17 日 19:00 主场迎战委内瑞拉；15 轮 20–22 日回归、16 轮 28–30 日；黑五 27 日、母亲节 29 日。
- **P2 生活**：11 月 23–29 日逐日节日；莫斯科天气；Юон《Зима. Ростов》配图；4 个冬季天气词；练习 11–28。
- **P3 文化**：11 月 29 日母亲节；26 日电影首映——«Голодные игры: Рассвет жатвы»与«Александр I»。练习 29–46。
- **P4 体育**：国家队盒（塔什干 2:3 全记录 + 委内瑞拉前瞻 + 交稿日未知的如实披露，两处披露句均指向 VOL.6）；15 轮赛程表；16 轮赛程表；14 轮后积分前五。1912 年奥运会俄罗斯足球队照片。练习 47–64。
- **P5 青年**：黑色星期五——2026 年 11 月 27 日星期五、网络星期一 30 日；各平台档期；礼物主线：27 日买、29 日送妈妈。市场照片。练习 65–82。
- **P6 深读（B2）**：23–29 日这一周怎么过；**标注的练习数据图**（Покупки и подарки 34%、Работа и учёба 30%、Кино и книги 16%、Спорт и прогулки 20%，合计 100%，附说明「这是编辑部练习数据，不是真实调查」）；正反两方盒。练习 83–100。
- **P7 语言**：冬季词（A2）、礼物词（B1）、祝贺表达（B2，поздравлять с + 工具格）；易错诊所 4 条；本周生词 «незабудка»；普希金肖像带；8 句金句（页码已核）；**来信栏为编辑示例 + 俄语 + Korean双语披露**（见 §6）；下期预告 VOL.6。练习 101–112。
- **P8 测试与答案**：A 本周编年史完形 8 / B 常识单选 8 / C 玛莎阅读 4 / D 造句 4 / E 俄译Korean 4 / F 词汇配对 4 / G 商店对话完形 5 / H 写作«Моя неделя 23–29 ноября» + 96 词范文；150 题答案全部按版面分页印出；«Морозко»（比利宾 1932）插图在版（P8 答案区止于 y2231.27，与核心一致）。练习 113–150。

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

- 构建代码：`production/2026-w48/2026-w48-ru-ko/`（自核心复制后改讲解层；核心文件只读，未动）
  - `python run.py` → 8 个 SVG（`svg/`）；`python render.py` → 印版 PDF；`python check_core.py .`
  - 网版 PDF 只能用 `tools/webpdf.py svg Lucerna-VOL5-ru-ko-web.pdf`
  - `.text.md` 用本版 `ru_textmd.py` 从源码导出，绝不从 PDF 提取
  - `svglib.py` / `bslib4.py` 沿用核心版；改动：svglib.py：KR 路由（`_sc_index`→`_kr_index`、SC→KR 字形、Noto Serif/Sans CJK KR）；bslib4.py：页脚改为韩文（「Lucerna　러시아어 주간지 VOL.5　텍스트는 러시아어　해설은 한국어」/「제 {n} 면 / 총 {total} 면」）；content12.py：P1 数字盒标题 gloss 缩短（见 §7）；content34.py：P4 C bridge →「동사의 올바른 형태나 격으로 빈칸을 채우세요.」（388.4pt，1 行）、配对 instr →「팀과 상대 연결하기」（153.0pt）；content7.py：「А ВЫ?」框韩文 2 行「여러분은요? 러시아어로 두 문장: 엄마께 드리는 축하 한 문장, 선물에 대한 한 문장.」
  - 讲解层译文来源：W47 同语种 fan-out 译法库 `scratch-fanout-ru/w47_maps2.json`（ko 276 条）+ 本周新增串 `fresh_translations.json`（122 条 × 10 语）；新增串为本周人工译文（头条、导读、gloss、答案简析等）
- 复现：`tools/freeze.py baseline --build . --core-svg svg --out <scratch>` → 8/8 SVG 字节一致（见 §7）
- `.text.md` 导出：`ru_textmd.py . 2026-w48-ru-ko.text.md "VOL.5 · Russian text · Korean explanations"`

## §6 读者来信披露（F-MAIL 规则）

- 截至交稿，**未收到用户直接发来的真实读者来信**，也没有真实最佳作文。P7 来信栏印的是**明确标注的编辑示例**：«…29 ноября я поздравлю маму с Днём матери!» — М. (пример от редакции)，并附俄语 + Korean双语披露（披露译文见本版 P7；承诺顺延至 VOL.6）。P2「А ВЫ?」栏继续征集：给妈妈的两句俄语，最佳者登 VOL.6。

## §7 自查记录与门禁输出

### 门禁（gates.py ko，第二轮，2026-11-17 03:31 UTC，rc=0）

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
[PASS] freeze direct sha256 8/8 p1:7f2c1b45, p2:c1ce39e2, p3:7fae6141, p4:35b52862, p5:c5913ddb, p6:3ed07bea, p7:ecbe9631, p8:f8fcf8da
[PASS] print PDF exists 19973028 B
[PASS] web PDF exists <7MB 2806291 B
[PASS] web text layer non-empty 58540 B
[PASS] print/web text multiset equal print 6353 words, web 6353 words
[PASS] P8 min font >=9.75pt min=9.75pt
[PASS] 150 keys identical to core diffs=['137', '138', '139', '140'] translation-exempt=['137', '138', '139', '140'] bad=[] n_ed=150
[PASS] text.md exists 
[PASS] text.md 150 exercises 65490 B key:=130 (core 130)
[PASS] paper #fbfaf6 
[PASS] no gold #f7f1e2 
[PASS] VOL.5 in footer, no VOL.4 
FAILURES: none
```

### 渲染内存实测（协调员新门 ≥500MB）
- 抢锁 03:21:17 UTC（可用 1013MB）；第一轮 run/render/webpdf/textmd/gates 各步后可用 863–1096MB；第二轮 run 后 982MB、render/webpdf/textmd 后 976MB、gates 后 1222MB。无 OOM。锁 03:32 前后释放（先删 owner.txt 再 rmdir）。

### 首轮发现并已修的问题（1 处真缺陷，讲解层缩短，未动俄语正文/事实/答案键）
1. P1 数字盒标题与 Q6 首词重叠（gates 首轮：occlusion TEXTX 1 flag）：盒标题「СБОРНАЯ В ЦИФРАХ　숫자로 보는 대표팀」23pt 止于 x≈1005，越过第 2 栏右缘（961）撞上第 3 栏 Q6 首词「Три」（x=989，y=1420.1；标题基线 y=1427.41）。根因：韩版 P1 gloss 较短，数字盒上移 30px，标题基线恰与 Q6 首行重合（en/de 版盒标题在 y=1457.14，与 Q6 差 37px，无碰撞）。修复：标题 gloss「숫자로 보는 대표팀」→「대표팀 숫자」（「国家队·数字」，止于 x≈932，距 Q6 首词 57px）。重跑后零溢出、occlusion 0 flags；freeze 仅 P1 变化（cc657f8f→7f2c1b45），其余 7 页字节一致。
2. 预检缩短（preflight.py，上一任在 de 版等锁期间完成）：P4 C bridge（见 §5）、配对 instr「팀과 상대 연결하기」、P2「А ВЫ?」框韩文 2 行；P8 标题经测余 735pt，无需改。
- 另：gates.py 翻译题豁免判定修正（de 版轮次修的 scratch 工具，非共享工具）：改按 content8.py 内冻结俄语「ПЕРЕВЕДИТЕ」小节定位；ko 验证得 {137, 138, 139, 140}。

### 自查（本版）
- 8 张 cards 逐页目视：无重叠、无裁切、无豆腐块；P1 gloss 2 行、数字盒标题已修（止于框内）、目录 7 行与等级标无重叠、快问 7–10 全在页内；P2「А ВЫ?」框韩文 2 行、图片与图注离分隔线、练习 11–28 全在页内；P3 练习 29–46 全在页内；P4 15/16 轮表各 8 场无截断、两处 VOL.6 指向在版、练习 47–64 全在页内；P5 Q71 依据句与包裹句在版、练习 65–82 全在页内；P6«выспаться» 句在版、日历与图表完整、免责句在版、「찬성과 반대」框内、练习 83–100 全在页内；P7 来信栏双语披露完整（韩文披露 3 行，止于金句分隔线上方）、8 句金句带页码、诊所 4 条完整、下期预告一行完整在带内、练习 101–112 全在页内；P8 答案栏标题 + 右注无重叠、Q126 C 已换「Дождь всю неделю」、Q137–140 韩语模范译文、答案键 1–150 齐全、«Морозко» 插图在版。
- text.md 交叉核查（脚本）：俄语词多重集与核心一致，仅差 1 个词「можно」（content34.py:103 gloss「можно + 不定式」→ 韩语「할 수 있다 + 부정사」，讲解层 gloss headword 正常翻译，俄语句未动）；汉字 0 个、假名 0 个、韩文 3817 字；key: 130（核心 130）；无 VOL.4/PATCH/TODO/XXX；VOL.6 在版。
- P8 113–150 键逐条核对：与 ru-p8.json 及 P8 卡片答案栏一致（113 A、114 A、115 B、116 B、117 A、118 A、119 B、120 A、121 B、122 B、123 A、124 C、125 B、126 B、127 B、128 B、129 B、130 B、131 B、132 B、133–136 俄语造句键、137–140 韩语模范译文、141 c、142 a、143 d、144 b、145 A、146 B、147 B、148 A、149 B、150 ✓）；gates 逐键比对 bad=[]。
- §1.1：纸色 #fbfaf6，无 #f7f1e2；VOL.5 页脚，8 页无 VOL.4；Noto Sans CJK KR（讲解层）+ Noto Serif（俄语）；P8 最小字号 9.75pt（恰在底线）；P7 col3 止于 1760.08（<1802）。
- 冻结：freeze baseline rc=0 + 直接 sha256 8/8；check_core rc=0；golden BAD 0；gloss fails 0；P8 svg text chars 8653；orphan line-starts []。

## §8 摘要（ABSTRACT.txt，455 字节，单行，0 个 ASCII 双引号）

> Lucerna 러시아어 주간지 VOL.5: 타슈켄트에서 우즈베키스탄을 3:2로 역전한 러시아 대표팀, 11월 17일 홈에서 베네수엘라와 맞대결, 러시아 리그 15라운드와 16라운드, 11월 27일 블랙프라이데이, 11월 29일 어머니의 날과 물망초, 11월 26일 《헝거 게임》 개봉. A2부터 B2까지, 이번 주 화제의 연습 문제 150개. 러시아어를 배우는 한국어 사용자를 위한 책.

## §9 交付状态

- **自查定稿，未推送、未发布**。本版目录：`production/2026-w48/2026-w48-ru-ko/`
- 印版 PDF：`production/2026-w48/2026-w48-ru-ko/Lucerna-VOL5-ru-ko.pdf`——19973028 字节，8 页，SHA-256 `591c94d2497ed2011bed48c2995f92eafd80ab3539b7b48d589ec27f2d787837`
- 网版 PDF：`production/2026-w48/2026-w48-ru-ko/Lucerna-VOL5-ru-ko-web.pdf`——2806291 字节（<7MB），SHA-256 `30daa593c37d8383b8f0dee098480bd6840e3a41a932bb49ecb3d4bd400f4804`
- 8 SVG：`production/2026-w48/2026-w48-ru-ko/svg/`；8 卡片：`cards/`
- 文本导出：`2026-w48-ru-ko.text.md`（65490 字节 / 868 行 / 150 题 / 282 块），SHA-256 `ccacc4f57b4b2bd2e2a88f41b241cac975da698295a7ac812d9379336df925bf`
- 摘要：`ABSTRACT.txt`（455 字节）；答案 JSON：`ru-p8.json`（150/150）
- 本任务未跑 insert.py、未 lint --write、未 push、未 commit；W43/W45/W46/W47 文件零改动；渲染锁已释放
