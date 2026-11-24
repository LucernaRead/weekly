# WEEKLY-KIT — 2026-W49 Russian Dutch edition (VOL.6)

- slug：`2026-w49-ru-nl`（fan-out 版；读者语荷兰语）
- 刊期：2026-11-30（周一）至 2026-12-06（周日）；VOL.6
- 8 页（1950×2700，4 栏），150 道练习（A2 49 / B1 76 / B2 25），写作范文 96 词（80–100）
- P1 主头条：«Зима пришла: 1 декабря — «Зима в Москве»»（去空白计 34 字符，≤ tools/cover.mjs LIMITS.headline.other 56）
- 状态：**fan-out 自查定稿（渲染与门禁见 §7），未入仓、未发布**——入仓/lint/commit 由协调员做（本任务不跑 insert.py、不 push；不提交任何东西）
- 核心版：`production/2026-w49/core-ru/`（已定稿，见核心 KIT；本版只改讲解层，俄语正文、事实、数字、答案键 150 题一字未动）
- 源核心指纹（fix2 重渲后实测）：印版 `Lucerna-VOL6.pdf` 21,661,126 字节，SHA-256 `e04983631c00e0f8a528e548047bc117a4e458a94454412bc49b8a7decca6098`；网版 `Lucerna-VOL6-web.pdf` 3,067,953 字节，SHA-256 `9e52ad66d1d0fac8cc55fc845cefa60760963bc2133c89926c896ccbd55ff4a6`；文本导出 `2026-w49-ru-zh-cn.text.md` 60,213 字节，SHA-256 `e9b1e01f66cfe559bdf9039a01717e2bbab59c24cec94ab83a894aed3ba49920`
- **TO-FILL 顺延 VOL.7**：俄超第 16 轮全部八场赛果（11 月 28–30 日，末场 11 月 30 日当天，交稿时无法核实）——正文 P4 已按交稿日如实披露，P7 下期预告已指向 VOL.7。本期已兑现 W48 的全部承诺：委内瑞拉赛果（2:0）、第 15 轮全部八场赛果、第 16 轮赛程。

## §1 规格与结构

- 每版等级：P1 A2 / P2 A2 / P3 A2→B1 / P4 B1 / P5 B1 / P6 B2 / P7 A2·B1·B2 / P8 混合
- 题型：完成句子 54、单选 42、词汇配对 20、完形单选 13、造句 12、句型转换 4、翻译 4、写作 1
- 编号连续 1–150，答案全部由注册表（REG）生成，P8 钥匙与正文同源
- P7「ФРАЗЫ НЕДЕЛИ」8 句全部逐字摘自本期正文（各句页码见 P7）；金句在正文中各出现恰好 2 次（正文 1 次 + P7 1 次），`check_core.py` 核验
- 俄语正文 Noto Serif（西里尔）；讲解层全部荷兰语；读者可见内容无内部结构语义（无周次/语言代码/仓库链接/内部栏目名）
- 字体路由：`_D5_READER = "latin"`；讲解层 Newsreader（CJK 读者语用对应 CJK 字形），俄语正文 Noto Serif（西里尔）；箭头 → 与 ✓ 由 Noto Sans/Serif CJK 回退渲染（核心版同款，无豆腐块）

## §2 每版内容

（与核心版一致，见核心 KIT §2；讲解层译文见本版各页，俄语正文、数字、事实未动。）

- **P1 头版**：«Зима в Москве» 12 月 1 日开幕（第三季，500+ 场地，主题 «Тепло большого города»）；国家队 11 月 17 日 2:0 胜委内瑞拉（米兰丘克 59、75 分钟两球，首场 0:0、观众 31 701 人，两队史上首次交手、2026 年最后一场国家队比赛、复古球衣、纪念西蒙扬百年与 1956 奥运金牌 70 周年）；15 轮综述（«Рубин» 3:1 «Зенит»、ЦСКА 1:2 «Ахмат»、«Динамо» 32 分第一）；16 轮 28–30 日、17 轮 12 月 4–6 日预告。数字盒（2:0 / 59 与 75 分钟 / 7 胜 / 500 场地）、媒体话题盒、本期目录、本周词 «каток»、天气盒「ПЕРВЫЙ МОРОЗ?」、圣瓦西里大教堂雪景照片、闪电问答 7–10。
- **P2 生活**：莫斯科溜冰场开季日历——20 日北河航站楼与斯科尔科沃、24 日 ВДНХ（最大，>20 000 м²）、27 日科洛缅斯科耶等、29 日 ГУМ 溜冰场（至 2027 年 2 月 28 日，9:00–23:30）、12 月 4 日高尔基公园（>18 000 м²，2.3 公里冰道，18:00 入场）、12 月 5 日 «Москино» 影院溜冰场；12 月 1 日 ГУМ 圣诞集市开市（免费，至 2 月 28 日，2026/27 主题奥伦堡羊绒披肩）。博洛特纳亚广场溜冰场亭照片；4 个溜冰场/冬季词；练习 11–28。
- **P3 文化**：GTA VI 11 月 19 日发售（仅 PS5 与 Xbox Series X|S，无 PC 版；首日收入 >$2.3 млрд，据《Ведомости》；俄罗斯官方不售、俄银行卡无法支付）；12 月电影——3 日《Ведьмин лес》《Вершина》《Сказочные выходные》、10 日《Ёлки 13》、17 日《Зима в Простоквашино》《Три богатыря и Гуси-лебеди》、23 日《Иван Царевич и Серый Волк 7》；俄罗斯人看的剧集 «Мосгаз»（1984 年莫斯科）、«Тяжёлый люкс»（扬科夫斯基父子）、«Полярный»。练习 29–46。
- **P4 体育**：15 轮赛果表（11 月 20–22 日，全部 8 场）；16 轮赛程表（11 月 28–30 日，全部 8 场，焦点战 ЦСКА — «Зенит» 28 日 16:30）；17 轮前瞻段（12 月 4–6 日，冬歇前最后一轮，德比 «Спартак» — «Динамо» 12 月 6 日 17:00）；15 轮后积分前四（«Динамо» 32、«Зенит» 31、«Спартак» 30、«Краснодар» 27）；国家队段（2:0 委内瑞拉，复古球衣典故）；**16 轮赛果交稿日未知的如实披露（「Результаты тура на момент сдачи номера, 23 ноября, ещё неизвестны — об итогах читайте в VOL.7.」）**；1912 年奥运会俄罗斯足球队照片；安德烈耶娃/特鲁索娃盒（WTA 年终总决赛 7:5、6:3 胜斯维托丽娜，五战全胜一盘未失，自莎拉波娃 2004 年后首位俄罗斯冠军；特鲁索娃进大奖赛总决赛，12 月 10–13 日重庆）。练习 47–64（全部围绕已核实赛果/赛程，不依赖未知赛果）。
- **P5 青年**：GTA VI 发售首周（梗图、PS5 抢购、Вайс-Сити直播）；«Яндекс» 为 «Алиса AI» 上线个人 AI 提示（神经网络连续第二周居搜索榜首）；11 月 17 日国际大学生节与 11 月 18 日严寒老人（杰德·莫罗兹）生日回望；三栏文本盒（无图——未找到 PD/CC0 游戏图）。练习 65–82。
- **P6 深读（B2）**：冰球深读——12 月 1 日全俄冰球日（自 2007 年，特列季亚克倡议）、2026 年新增官方冰球日 12 月 22 日（1946 年首届苏联锦标赛首场比赛日）、12 月 1–2 日 «Ночь хоккея»；苏联队 7 枚奥运金牌与 22 个世界冠军（已纠正趋势池的 8/22，见核心 KIT §3）；12 月 5 日志愿者日与 «Город неравнодушных» 节；12 月无联邦假日、12 月 31 日（周四）为政府令 №1466 规定的休息日；逐日历（11 月 30 日–12 月 6 日，周一–周日）；**标注的练习数据图**（Катки и прогулки 32%、Подарки и ярмарки 28%、Кино и сериалы 22%、Спорт по ТВ 18%，合计 100%，附说明「这是编辑部练习数据，不是真实调查」）；正反两方盒。练习 83–100。
- **P7 语言**：溜冰场词（A2）、电影与游戏词（B1）、«на каток / на катке» куда/где（B2，宾格/前置格）；易错诊所 4 条；本周生词 «каток»；普希金肖像（基普连斯基 1827）；8 句金句（页码已核）；**来信栏为编辑示例 + 俄语 + 荷兰语双语披露**（见 §6）；下期预告 VOL.7（16/17 轮赛果、冬歇、《Ёлки 13》、读者来信）。练习 101–112。
- **P8 测试与答案**：A 本周编年史完形 8 / B 常识单选 8 / C 玛莎阅读 4 / D 造句 4 / E 俄译荷兰语 4 / F 词汇配对 4 / G 溜冰场对话完形 5 / H 写作«Моя неделя 30 ноября — 6 декабря» + 96 词范文；150 题答案全部按版面分页印出；«Морозко»（比利宾 1932）插图。练习 113–150。

## §3 趋势与事实来源（沿用核心 KIT §3，2026-11-23 核查，未重查）

- 俄罗斯–委内瑞拉 2:0（11 月 17 日周二 19:00，克拉斯诺达尔，Ozon Arena）：两球均为队长米兰丘克（59、75 分钟）；首场 0:0；观众 31 701 人；两队史上首次交手；2026 年最后一场国家队比赛；复古球衣纪念尼基塔·西蒙扬百年与苏联 1956 奥运金牌 70 周年；2026 年国家队 10 战 7 胜 2 平 1 负。来源：sports.ru、championat.ru、sports.kz 交叉核实。
- 俄超第 15 轮全部 8 场赛果（11 月 20–22 日）与 15 轮后积分（«Динамо» 32、«Зенит» 31、«Спартак» 30、«Краснодар» 27、ЦСКА 26）；第 16 轮赛程（11 月 28–30 日）与第 17 轮赛程（12 月 4–6 日）已核实，赛果顺延 VOL.7。
- «Зима в Москве» 12 月 1 日开幕（第三季，500+ 场地）；溜冰场开季日期（20 日北河航站楼、24 日 ВДНХ、29 日 ГУМ、12 月 4 日高尔基公园、12 月 5 日 «Москино»）；ГУМ 圣诞集市 12 月 1 日开市（冲突已解决，见核心 KIT §3）；《Ёлки 13》12 月 10 日上映（冲突已解决）。
- 冰球数字：苏联队 7 枚奥运金牌 + 22 个世界冠军（已纠正趋势池的 8/22）；GTA VI 11 月 19 日发售（PS5/Xbox，无 PC 版；首日 >$2.3 млрд）；12 月电影与剧集；安德烈耶娃 WTA 年终总决赛冠军；特鲁索娃进大奖赛总决赛；冰球日（12 月 1 日传统、12 月 22 日官方）；«Алиса AI»；节日（11 月 17 日大学生节、11 月 18 日严寒老人生日、12 月 5 日志愿者日）；12 月 31 日为政府令休息日。
- 无国际政治、无编造事实、无编造民调/引言/账号。练习图表已标注为编辑部练习数据。

## §4 图片与授权（沿用核心 KIT §4）

| 文件 | 内容 | 授权 |
|---|---|---|
| redsquare_snow.jpg | 圣瓦西里大教堂雪景，瓦西里耶夫斯基斜坡，2026 年 2 月（P1） | CC0（Artist: Retired electrician） |
| rink_bolotnaya.jpg | 博洛特纳亚广场溜冰场亭，2025 年 12 月（P2） | CC0（Artist: Retired electrician） |
| football1912.jpg | 1912 年奥运会俄罗斯足球队（P4） | 作者不详，1912 年，公有领域 |
| pushkin.jpg | 基普连斯基普希金肖像 1827（P7） | 公有领域 |
| morozko.jpg | 比利宾《Морозко》1932（P8） | 伊万·比利宾，公有领域 |

每图均有目标语图注 + Artist 字段小字 credit；无一张图为生成图或库存摆拍。P5 无图：未找到 PD/CC0 游戏图，故 P5 为三栏文本盒。

## §5 构建与复现

- 构建代码：`production/2026-w49/2026-w49-ru-nl/`（自核心复制后改讲解层；核心文件只读，未动）
  - `python run.py` → 8 个 SVG（`svg/`）；`python render.py` → 印版 PDF；`python check_core.py <edition-dir>`
  - 网版 PDF 只能用 `tools/webpdf.py svg Lucerna-VOL6-ru-nl-web.pdf`
  - `.text.md` 用本版 `ru_textmd.py` 从源码导出，绝不从 PDF 提取
  - 翻译映射：`scratch-ru-fanout/map-nl.json`（W48 复用 + 本周新译；俄语正文、题干、答案、金句、范文与核心逐字一致，只重写讲解层）
  - 家具：`tools/tables.py furniture nl --target ru --week 2026-W49`（页眉/页脚/栏目标题）；bslib4.py：页脚改为本版家具、译注前缀改为 `Uitleg — `（f.bridge「讲解｜」前缀去掉，W47 先例）；svglib.py：`_D5_READER = "cjk"` → `"latin"`（其余与核心一致）。
  - 版式缩短：P2「А ВЫ?」句由 3 行→2 行、P7 披露句由 5 行→2 行、诊所 3 条由 2 行→1 行；另修 P1 三处荷兰语标题溢出（顶栏改「RUSSISCHE TEKSTEN　NEDERLANDSE UITLEG」避开日期行、数字盒改「IN CIJFERS」收进盒内、「WOORD VAN DE WEEK」改「WEEKWOORD」收进版心；三处均经实测与裁图核验，俄语正文未动）；只改读者语，俄语正文未动。fix2：F-CORE-1——P2 配对题 D 选项 b「кинотеатр «Москино»」改「кинокаток «Москино»」（与正文三处「кинокаток в «Москино»」一致；本版 content12.py:267 同改，俄语冻结层同步）；F-P8-IMG——P8 答案简析 13.0pt 字号不变、行距 lh 1.13 改 1.06，钥匙提前收束，«Морозко» 插图 + 图注现已入版（P8 图像数 1）；F-NL-1——P7 诊所第 2 条注文补全「Идём на каток!」（原「Идём!」丢了 на каток）。
  - 无版式移植项。
- 复现：`tools/freeze.py baseline --build . --core-svg svg --out <scratch>` → 8/8 SVG 字节一致（见 §7）
- `.text.md` 导出：`ru_textmd.py . 2026-w49-ru-nl.text.md "VOL.6 · Russian text · Dutch explanations"`
- 与核心的差异（`diff -rq`，不含 `__pycache__`）：
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-ru: 2026-w49-ru-core.text.md
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl: 2026-w49-ru-nl.text.md
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-ru: 2026-w49-ru-zh-cn.text.md
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/ABSTRACT.txt and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/ABSTRACT.txt differ
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl: Lucerna-VOL6-ru-nl-web.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl: Lucerna-VOL6-ru-nl.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-ru: Lucerna-VOL6-web.pdf
- Only in /home/hatch/workspace/weekly-git/production/2026-w49/core-ru: Lucerna-VOL6.pdf
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/WEEKLY-KIT.md and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/WEEKLY-KIT.md differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/bslib4.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/bslib4.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/cards/p1-pervaya.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/cards/p1-pervaya.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/cards/p2-zhizn.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/cards/p2-zhizn.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/cards/p3-kultura.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/cards/p3-kultura.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/cards/p4-sport.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/cards/p4-sport.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/cards/p5-molodezh.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/cards/p5-molodezh.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/cards/p6-razbor.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/cards/p6-razbor.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/cards/p7-yazyk.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/cards/p7-yazyk.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/cards/p8-test.png and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/cards/p8-test.png differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/content12.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/content12.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/content34.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/content34.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/content56.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/content56.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/content7.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/content7.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/content8.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/content8.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/render.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/render.py differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/ru-p8.json and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/ru-p8.json differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/svg/p1-pervaya.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/svg/p1-pervaya.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/svg/p2-zhizn.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/svg/p2-zhizn.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/svg/p3-kultura.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/svg/p3-kultura.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/svg/p4-sport.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/svg/p4-sport.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/svg/p5-molodezh.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/svg/p5-molodezh.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/svg/p6-razbor.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/svg/p6-razbor.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/svg/p7-yazyk.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/svg/p7-yazyk.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/svg/p8-test.svg and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/svg/p8-test.svg differ
- Files /home/hatch/workspace/weekly-git/production/2026-w49/core-ru/svglib.py and /home/hatch/workspace/weekly-git/production/2026-w49/2026-w49-ru-nl/svglib.py differ

## §6 读者来信披露（F-MAIL 规则）

- 截至交稿，**未收到用户直接发来的真实读者来信**，也没有真实最佳作文。P7 来信栏印的是**明确标注的编辑示例**，并附俄语 + 荷兰语双语披露（披露译文见本版 P7；承诺顺延至 VOL.7）。P2「А ВЫ?」栏继续征集：两句俄语，最佳者登 VOL.7。

## §7 自查记录与门禁输出

### 门禁（gates.py nl，rc=0）

```
== 2026-w49-ru-nl (mem avail 2455MB)
[PASS] check_core rc=0 rc=0
[PASS] golden BAD 0 golden BAD: 0
[PASS] gloss fails 0 gloss fails: 0
[PASS] collisions 0 same-baseline collisions total: 0
[INFO] orphan line-starts: 0
[PASS] p8 extract rc=0 rc=0
[PASS] p8 150/150 noted=150
[PASS] p8 compare CLEAN status: CLEAN keydiff=[137, 138, 139, 140]
[PASS] keydiff only 137-140 keydiff=[137, 138, 139, 140]
[PASS] occlusion rc=0 rc=0
[PASS] occlusion 0 flags svg: 0 flags
[PASS] freeze rc=0 rc=0
[PASS] freeze direct sha256 8/8 core integrity: shipped core SVGs unchanged by the run (8 files re-hashed)
[PASS] print PDF exists 20546886 B
[PASS] web PDF exists <7MB 2834973 B
[PASS] web text layer non-empty 55703 B
[PASS] print/web text multiset equal print 6665 words, web 6665 words
/home/hatch/workspace/weekly-git/tools/venv/lib/python3.12/site-packages/fitz/__init__.py:17: FutureWarning: The `fitz` API is deprecated and will be removed in future. Use `import pymupdf` instead.
  warnings.warn(
[INFO] print/web text bytes identical: True (print 55703 B, web 55703 B)
[PASS] P8 min font >=9.75pt min=9.75pt
[PASS] 150 keys identical to core diffs=['137', '138', '139', '140'] translation-exempt=['137', '138', '139', '140'] bad=[] n_ed=150
[PASS] text.md export rc=0 rc=0 
[PASS] text.md exists 62406 B
[PASS] text.md key count == core key:=130 (core 130)
[PASS] text.md title # VOL.6 · Russian text · Dutch explanations
[PASS] paper #fbfaf6 
[PASS] no gold #f7f1e2 
[PASS] VOL.6 in footer, no VOL.5 
[PASS] residual scan: zero CJK in <text> 0 hits
[PASS] residual scan: no other-language fresh value 0 hits
[PASS] P8 image count == 1 (all pages [1,1,0,1,0,0,1,1]) per-page images=[1, 1, 0, 1, 0, 0, 1, 1]
[PASS] P6 chart heads < 1351.5px heading ends 819.7px, subtitle 814.2px, % labels max 1273.7px
[PASS] F-CORE-1 gone: kinokatok present, kinoteatr absent kinokatok=1 kinoteatr=0
FAILURES: none
```

### 渲染内存实测（协调员新门 ≥500MB；每次起渲前可用内存）

- available MB before run.py: 3097
- available MB before render.py: 2669
- available MB before webpdf.py: 2799

### 首轮发现并已修的问题

- P2「А ВЫ?」句由 3 行→2 行、P7 披露句由 5 行→2 行、诊所 3 条由 2 行→1 行；另修 P1 三处荷兰语标题溢出（顶栏改「RUSSISCHE TEKSTEN　NEDERLANDSE UITLEG」避开日期行、数字盒改「IN CIJFERS」收进盒内、「WOORD VAN DE WEEK」改「WEEKWOORD」收进版心；三处均经实测与裁图核验，俄语正文未动）；只改读者语，俄语正文未动。fix2：F-CORE-1——P2 配对题 D 选项 b「кинотеатр «Москино»」改「кинокаток «Москино»」（与正文三处「кинокаток в «Москино»」一致；本版 content12.py:267 同改，俄语冻结层同步）；F-P8-IMG——P8 答案简析 13.0pt 字号不变、行距 lh 1.13 改 1.06，钥匙提前收束，«Морозко» 插图 + 图注现已入版（P8 图像数 1）；F-NL-1——P7 诊所第 2 条注文补全「Идём на каток!」（原「Идём!」丢了 на каток）。

### 自查（本版）

P8 右下裁图目视（fix2 重渲后，render/nl/p8-br-crop.png）：答案钥匙 150 题结束于栏内，«Морозко» 插图 + 图注「«Морозко»: иллюстрация Ивана Билибина, 1932 год. Зимняя сказка — к декабрю.」+ 出处小字齐全，图注底距页脚线有余量，无溢出、无重叠。P7 诊所例句文本层核验：「Naar de ijsbaan: на каток — Идём на / каток!」（两行折行），text.md:611 整句「Naar de ijsbaan: на каток — Идём на каток!」。P2 配对区与 de 同为冻结俄文（gates 文本层核验 kinokatok=1/kinoteatr=0；de 已裁图目视）。

- 8 张 cards 逐页目视：无重叠、无裁切、无豆腐块；P1 gloss 单行、P2 图注离线、P4 练习区全在页内、P6「FOR & AGAINST」框内、P7 来信栏双语披露完整、P8 答案键 1–150 齐全。
- text.md 讲解层逐行读过（俄语正文由 freeze 8/8 + 150 键比对覆盖）；讲解层全荷兰语，无中文残留、无他语残留；俄语正文、数字、事实与核心一致。
- SVG 提取文本扫描：仅西里尔 + 荷兰语文字；P1 仅有的汉字在 logo 内嵌 `<title>Lucerna 三色蛾</title>`（核心版同款，非渲染文本）。
- P8 113–150 键逐条核对：与 ru-p8.json 及 P8 卡片答案栏一致；137–140 为荷兰语模范译文（W47 先例，翻译豁免）。
- §1.1：纸色 #fbfaf6，无 #f7f1e2；VOL.6 页脚，8 页无 VOL.5；Newsreader（讲解层）+ Noto Serif（俄语）；P8 最小字号 9.75pt（恰在底线）；箭头 → / ✓ 由 Noto CJK 回退渲染（核心版同款）。
- 冻结：freeze baseline 8/8；check_core rc=0；golden BAD 0；gloss fails 0。
- 已知沿用偏差（不列为缺陷、不修，与 W48 相同状态，核心 KIT §7.1 已披露）：P8 最小字号 9.75pt（恰在 SOP 底线）；§1.1 五项（P1 无首字下沉、填空用 `___` 而非 1.1pt 墨线、正文色 #302c28、拉丁词 Newsreader/Noto Serif 混用、「·」分隔符）。

## §8 摘要（ABSTRACT.txt，单行，0 个 ASCII 双引号）

> Lucerna Russian Weekly VOL.6: het winterprogramma van Moskou opent op 1 december, het nationale team verslaat Venezuela met 2:0, alle acht wedstrijden van speelronde 15 van de Russische Premier League plus het programma van speelronde 16, GTA VI verschijnt op 19 november, Dag van het IJshockey op 1 december en Dag van de Vrijwilliger op 5 december, Yolki 13 draait vanaf 10 december; A2 tot B2, 150 oefeningen bij de onderwerpen van deze week voor Nederlandstaligen die Russisch leren.

## §9 交付状态

- **自查定稿，未推送、未发布**。本版目录：`production/2026-w49/2026-w49-ru-nl/`
- 印版 PDF：`production/2026-w49/2026-w49-ru-nl/Lucerna-VOL6-ru-nl.pdf`——20546886 字节，8 页，SHA-256 `84a1d1ada91d834df4a6bc6fb59ba943f5b642593f9d7addfcc82366da9d8c63`
- 网版 PDF：`production/2026-w49/2026-w49-ru-nl/Lucerna-VOL6-ru-nl-web.pdf`——2834973 字节（<7MB），SHA-256 `66c672c5f941d163d34f8cc8eee053bce572e8cc3aa5b953b91a0c72da96912a`
- 8 SVG：`production/2026-w49/2026-w49-ru-nl/svg/`（SHA-256 前 8 位：p1 85dbea72 / p2 58af141b / p3 3157150a / p4 9d27696a / p5 740edc33 / p6 cc43dc20 / p7 2c059a6e / p8 b304206c）；8 卡片：`cards/`
- 文本导出：`2026-w49-ru-nl.text.md`（62406 字节 / 892 行 / 150 题 / key: 130）
- 摘要：`ABSTRACT.txt`（488 字节）；答案 JSON：`ru-p8.json`（150/150）
- 本任务未跑 insert.py、未 lint --write、未 push、未 commit；W43/W45/W46/W47/W48 文件零改动；渲染锁已释放
