# Lucerna 简体中文周报 VOL.9 — WEEKLY-KIT（core-zh-cn）

刊期：2026-12-21（周一）–2026-12-27（周日）。截稿基准：2026-12-14。
目标语：简体中文（大陆原生选题、核心层简体中文原创）；讲解层：英语。
状态：独立校对 round 3 的 2 项（开园日公布后框架重写 + 三段段末句号）已
逐项修复并整期重渲（见 FIX-LOG.md round 3 节）；待独立复校；未 insert、
未 commit、未 push。

## Spec

- 8 版，A2–B2，共 150 题全报连续编号，答案由登记表（REG）生成印于 P8。
  页分布：P1 10 / P2–P6 各 18 / P7 12 / P8 38。级别：A2 59 / B1 65 / B2 26。
  题型：完成句子 69、单选 49、词汇配对 20、完形单选 11、写作 1（范文 142 字，
  要求 120–180 字）。
- 头条「冰雪大世界第28届，12月16日开园」17 字（cover 上限 30）。
  Excerpt 候选（P1 首段整句）：「第28届哈尔滨冰雪大世界12月16日10时开园，
  赶在圣诞周迎客。12月16日到23日，标准成人票酬宾特价298元一张；
  12月24日起恢复328元。」（≤100 字）
- 本周词：「数九」shǔjiǔ（P1）。
- CJK 字体分层：核心简体中文走 Noto Serif/Sans CJK SC 面（TTC 索引 2，
  JP=0/KR=1/SC=2/TC=3），英语讲解走 Newsreader；svglib.py 含 D1 前导空格与
  D2 尾空格 run advance 修复（D2 自 W51 core-ko 移植）。

## Contents

- P1 头版 A2（Q1–10）：冰雪大世界第 28 届头条、本周日历、目录、本周词「数九」、
  冬至小稿、快讯、闪电问答。
- P2 生活 A2→B1（Q11–28）：冬至到了：北饺子，南汤圆；平安夜送平安果；冬至词语卡。
- P3 文化 A2→B1（Q29–46）：贺岁档 35 天，国产片唱主角；跨年晚会先看官宣；
  星光大赏 TO-FILL-3。
- P4 体育 B1（Q47–64）：滑雪季正热，CBA 冬日赛程；本周赛程表；CBA/电竞
  TO-FILL-5/6。
- P5 青年 B1（Q65–82）：十大流行语：手搓也是一种认真；游戏、新手机
  （vivo S70 售价已填）、考研考后 TO-FILL-7。
- P6 深读 B2（Q83–100）：冰雪经济：先算账，再出发；练习预算柱图（明确标注练习数据）。
- P7 词语 A2/B1/B2（Q101–112）：冬至量词、越…越…/友好型、手搓与大结果；
  易错诊所、句式框、读者园地（编辑示例 + 披露）、本周金句、VOL.10 预告。
- P8 测验（Q113–150）：判断对错 8、大测验 10、完成句子 10、阅读 6、情景 3、
  写作 1；全部答案 + 英文简析。

## 趋势与事实来源（口径）

来源文件：hidden_files/w52/trend-zh-cn.md（趋势池），正文只采用其中已核条目：

- 冰雪大世界第 28 届：125 万平方米、约 40 万立方米冰雪、1000 余座冰雪建筑、
  哈冰秀联票 358 元、2026-12-06 09:00 起预售、《冰雪奇缘》主题区约 2 万
  平方米、与迪士尼中国合作。**开园日已于 2026-12-14 公布：12-16 10:00
  开园；2026-12-16 至 12-23 标准成人票酬宾特价 298 元/张，12-24（含）起
  恢复原价 328 元/张。**来源：中新网哈尔滨 2026-12-14 电（记者王琳），
  转载页 Published 2026-12-14T12:04:41Z，https://vo78.cc/sites/14/articles/49708
  （2026-12-14 复核）。原 TO-FILL-1（开园日）已填实删除。
- 冬至：2026-12-22 周二，北京时间 04:50 交节，农历十一月十四；北饺子南汤圆、
  羊肉汤、赤豆糯米饭、冬节丸；数九 81 天。上海祭扫高峰提示 12-12/13/19/20/22。
- 平安夜/圣诞：12-24 周四 / 12-25 周五，大陆非定假日照常上班；平安果、聚餐、
  市集为城市习俗，具体市集日期未写死。
- 元旦：2027-01-01 周五至 01-03 周日放假 3 天，无调休。
- 贺岁档：2026-11-27 至 12-31 共 35 天；截至 12-10 票房破 5 亿元、观影人次
  超千万、放映超 630 万场、近 70 部定档（央视财经 2026-12-10「近70部新片定档」）；《西游记之真假美猴王》12-05、
  《偷偷藏不住》12-12、《活久久》《沙丘3》定档 12-31。
- 跨年晚会：据定档信息浙江卫视 2026-12-31 19:30 衢州市体育中心体育场；
  嘉宾等官宣，网传名单不信（来源等级较低，独立校对可裁保留与否）。
- 滑雪：可可托海 10-20 开板；崇礼 10-31 九大雪场联动、219 条雪道；
  吉林 11-28 集中开板；松花湖 2.8 公里「日落大道」、滑雪面积扩至 240 万平方米。
- CBA：2026-12-23 周三天津先行者主场对深圳马可波罗（对阵/日期/主客多源
  一致；场馆两源冲突且无 CBA 官方赛程源，正文已删场馆名，Q60 改押主场）；
  12-25 至 27 对阵/赛果 TO-FILL-6，未编比分。
- 十大流行语：2026-12-01《咬文嚼字》发布十词，未展开「新大众××」背景。
- 游戏：《王者荣耀世界》S2「剑心不灭」12-03 上线，新区域姑射山、角色李白。
- 新机：vivo S70 系列 2026-12-14 19 时发布、主打闪光人像；官方零售价
  3399 元起（标准版 8+256GB），2026-12-18 正式开售，已填正文（原
  TO-FILL-9 删除）。来源：发布会当晚多源一致报道官方零售价——中关村在线
  2026-12-14 20:09:58 https://mobile.zol.com.cn/1284/12843097.html 、
  IT之家 2026-12-14 现场 https://www.ithome.com/1/041/765.htm （2026-12-14
  复核；国补价未入稿）。小米 18、一加、荣耀爆料未入稿。
- 研考：初试 2026-12-19 至 20 已结束；考后反应 TO-FILL；未写报名总数。
- 冰雪经济：2025 年冰雪产业规模 10053 亿元，标注《2026 中国冰雪产业发展
  研究报告》报告口径、非官方统计。P6 预算图为明确标注的练习数据
  （门票 3 人 984 / 住宿 2 晚 1200 / 吃饭 600 / 市内交通 200 / 保暖用品 300，
  合计 3284 元）。

## 图片授权（只用 PD/CC0，逐张已核；assets 只放嵌入分辨率压缩版）

| 文件 | 尺寸/字节 | 作品 / 作者 | 授权 | 用处 |
|---|---|---|---|---|
| assets/harbin.jpg | 900×329 / 67,757 | Harbin Ice & Snow Festival 2026 / Garosio33 | CC0 | P1 冰雕（按图框比例预裁中心带） |
| assets/jiaozi.jpg | 600×326 / 21,578 | Jiaozi wrappers / Fumikas Sagisavas | CC0 | P2 饺子皮（预裁） |
| assets/popcorn.jpg | 600×262 / 32,202 | Popcorn 9 / ViajeroExtraviado | CC0 | P3 爆米花（预裁） |
| assets/ski.jpg | 360×479 / 30,361 | Julia Scheib / Kasper2006 | Public domain | P4 滑雪运动员上半身（竖框 180×240，图注在图侧） |
| assets/phone.jpg | 600×312 / 17,845 | Smartphone in Hand (Unsplash) / NeONBRAND | CC0 | P5 手机（预裁） |
| assets/brush.jpg | 700×209 / 28,565 | Mx. Granger（复用 W51） | CC0 | P7 毛笔全长（竖图裁条旋转横置） |
| assets/writing.jpg | 700×347 / 28,807 | Tookapic（复用 W51） | CC0 | P8 写一写（预裁） |
| assets/lucerna-moth.svg | — | 品牌 moth | 自有 | 报头 |

原图与中间件在 scratch（hidden_files/w52/scratch-core-zh-cn/），清理归协调员。
W51 的 CC BY/CC BY-SA 图（cinema、ice2、luge）未复用。

## TO-FILL（正文逐项字面标记 TO-FILL-n + 到期日，与本表一一对应；未编数）

round 3 重写后重新编号（原 11 项中原 1 开园日、原 9 vivo 售价已填实删除；
其余顺延编号，映射：原2→1、原3→2、原4→3、原5→4、原6→5、原7→6、
原8→7、原10→8、原11→9）。现 9 项：

1. TO-FILL-1（P1 头条，到期 2026-12-28）：开园首日（12-16）及 12-21 至 27
   入园客流 — 官方发布后才可写。
2. TO-FILL-2（P1 头条，到期 2026-12-27）：《冰雪奇缘》主题区正式名称与
   开放状态 — 等迪士尼中国/园区口径。
3. TO-FILL-3（P3 补填框，到期 2026-12-21）：星光大赏 2026-12-20 晚获奖
   名单与红毯看点 — 以官方发布补填。
4. TO-FILL-4（P3 补填框，到期 2026-12-28）：贺岁档截至 2026-12-27 票房与
   观影人次 — 正文只写截至 12-10 数字。
5. TO-FILL-5（P4 补填框，到期 2026-12-28）：CBA 12-23 赛果、12-25 至 27
   对阵/场馆/赛果 — 等 CBA 官方赛程/战报。
6. TO-FILL-6（P4 补填框，到期 2026-12-21）：PMGC/PGC 冠军与中国战队
   名次 — 决赛 12-13 已结束，截稿前补填。
7. TO-FILL-7（P5 补填框，到期 2026-12-21）：考研考后第一反应与考后安排。
8. TO-FILL-8（P3 跨年晚会段，到期 2026-12-31）：跨年晚会官宣嘉宾 —
   正文只预告等官宣，不得用网传名单。
9. TO-FILL-9（P7 读者园地，到期 2026-12-28）：真实读者来信与最佳 P8
   作文 — P7 已披露顺延 VOL.10；只有用户直接发送的真实来信才可刊登
   （不查邮箱）。

W51 内部 TO-FILL 承接：星光大赏结果、PMGC/PGC 冠军、考研考后反应、冰雪大世界
确切开园日 — 开园日已填实（12-16 10:00）；其余三项在本期标记为上表 3/6/7。

## W51 承诺兑现对照（w51-promises.md zh-cn 节，3 条）

1. 「冬至到了」— 已兑现：P1 日历/小稿/本周词、P2 整版、P7 量词与易错诊所，
   2026-12-22 周二 04:50 交节。
2. 跨年夜《沙丘3》（12-31 属 VOL.10 周）— 已按预告兑现：P1 片单、P3 贺岁档、
   P7 VOL.10 预告；未冒充本期事件。
3. 「你们的来信和第8版最佳作文」— 无真实来信：P7 印新编辑示例信（小梅）+ 披露，
   写明截至 2026-12-14 未收到、顺延 VOL.10、延期不是取消。

## Build 复现命令

```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-cn-it
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py          # content12→34→56→7→8，TOTAL 150
# 渲染须持 render 锁 + 内存门（available ≥500MB），中间件放 scratch：
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py       # cards/*.png + Lucerna-VOL9.pdf（raw，移 scratch）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw.pdf> <print-jpeg.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-jpeg.pdf> Lucerna-VOL9.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw.pdf> <web-jpeg.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <web-jpeg.pdf> Lucerna-VOL9-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py --textmd   # 2026-w52-zh-cn-it.text.md（节标题为版面标题）
```

## Measurements（2026-12-15 takeover 实测，意语讲解层）

- run.py：TOTAL 150（A2 59 / B1 65 / B2 26；P1 10 / P2–P6 各 18 /
  P7 12 / P8 38），零 FLOW OVERFLOW / HEAD TOO WIDE。翻译表 map.json
  293 条 / 450 处（scratch-fanout-zh-cn-it，apply_map 先核次数后写）。
- freeze baseline：8/8 SVG 逐字节相同（前任日志）。freeze diff
  --strict-cjk：rc=0，新增 CJK 0 字；新增 Latin 536 串（意语讲解）。
- p8 compare：CLEAN，150/150，missing=[] extra=0 uncertain=[]
  keydiff=[]。键 Q2=16、Q4=328、Q7=C、Q9=B、Q113=A、Q116=A、
  Q121=A、Q122=B 与核心一致。
- occlusion_audit（selftest 通过）：0 flags。boxtitle_check：56 titles、
  626 body lines，0 DEFECT / 0 OBSERVE / 0 marginal。
  spill_sweep：36 boxes，0 SPILL（104 OBSERVE 为邻框文本）。
- cards 8 张逐张目检：无溢出/重叠/压页脚，badge/页脚不压图框、右缘
  不触边；CJK↔Latin 接缝无粘连/豆腐块；7 图图注与授权小字齐全；
  P7 读者来信披露 VOL.10 不断行。
- print PDF：raw 5,739,596 B → flate_to_jpeg q80 3,614,488 B →
  font_dedup 883,484 B（<1MB）。web PDF：webpdf raw 1,846,427 B →
  flate_to_jpeg q80 1,223,004 B → font_dedup 733,279 B。
- pdftotext：print = web 逐字节一致，各 45,731 B。pdfinfo：均 8 页，
  1462.5×2025pt。pdffonts：SC 面 NotoSerifCJKsc/NotoSansCJKsc +
  Newsreader + UnifrakturMaguntia，无 TC/JP/KR 面。
- 渲染差（pdftoppm 72dpi，web vs print 逐页平均绝对差/255）：8 页均值
  0.000426（≤0.0005）；逐页 P1 0.001861、其余 ≤0.000352。
  q80 保留，未用 q85。
- TO-FILL-1…9 各恰 1 次、逐字同核心；哈尔滨 12-16 10:00、298 至
  12-23、328 自 12-24、vivo S70 3399 元起 12-18 均在版面。
- 四 SHA（sha256sum 实测）：
  - text 2026-w52-zh-cn-it.text.md：734500adea8c9298269e8994d4b328b7084c4f01f4a19705ca02c201328f755a（46,382 B）
  - print Lucerna-VOL9.pdf：d13f6bbcfe38755428b4cfa3460bacf39fd0ad6f287c2204d5126b3c799321e6（883,484 B）
  - web Lucerna-VOL9-web.pdf：ca354afa63c4b4c77d8e8765bc45432106002b00f51ade36a930c09126d8459a（733,279 B）
  - ABSTRACT.txt：8c9be7a18d71c1630608636923a9e7b769c13cbbef71178c68ec98aa7946dbca（378 B，意语单行，无 ASCII 双引号）
- 杂散文件 2026-w52-zh-cn-zh-cn.text.md 为核心副本，非本版 text，
  发布须排除。

## Proofread record

builder 自校一轮（round 1）见 proofread-round1.md。独立校对 round 2
（9 项）与 round 3（proofread-round3-independent.md，NOT FINAL，2 项）已
逐项修复，见 FIX-LOG.md；修复后全门复跑结果见 Measurements。
意语版 takeover 自校见 proofread-it-round1.md；未自认证 FINAL，待独立校对。核心 round4 FINAL 为核心裁决，非本版。

## 红线合规

不碰中国国内政治、不碰国际政治；简繁独立（未参考/转换繁体版）；无编造数字、
比分、来信；TO-FILL-1 至 TO-FILL-9 逐项字面标记（带到期日，round 3 后重新编号）；版面无内部结构标签（VOL/版号/补填框照 W51 惯例）。

## 渲染锁记录

锁：/home/hatch/workspace/weekly-git/tools/render.lock.d，原子 mkdir claim，
owner.txt 写名字+UTC+pid，只删自己建的锁；渲染前 free -m，available ≥500MB。
首渲时锁为 w52-core-de（pid 11991）占用，未动他人锁，5 秒紧轮询抢到后渲染
（available 833MB）。后续重渲同样轮询等待（期间 w52-core-zh-tw 持锁），
均只释放自有锁。
修复重渲（2026-12-14）：同样原子认领 + owner.txt + 内存门（available
1337MB / 2157MB），只释放自有锁；中间件在 scratch-core-zh-cn。

round 3 重写重渲（2026-12-14）：原子 mkdir claim + owner.txt，前台紧轮询
（1 秒→0.2 秒）约 70 分钟抢到（18:35 UTC），available 1309MB ≥500MB，
渲染完只释放自有锁；中间件在 scratch-core-zh-cn（r3-*）。
