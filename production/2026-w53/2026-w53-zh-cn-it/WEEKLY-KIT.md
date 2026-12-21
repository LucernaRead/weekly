# Lucerna 简体中文周报 VOL.10 — WEEKLY-KIT（2026-w53-zh-cn-it）

刊期：2026-12-28（周一）–2027-01-03（周日）。截稿基准：2026-12-21。
目标语：简体中文（核心 core-zh-cn 冻结）；讲解层：意大利语（原生撰写）。
状态：builder 自校 round1 完成；独立校对 round2 NOT FINAL（1 项：
P5 词注拼音 shàitu 应为 shàitú）；fix round3 已修复该 1 项并整期
重渲染、全门复跑（FIX-round3.md），待从头再做一轮全量独立校对；
未 insert、未 commit、未 push。未自认证 FINAL。

## Spec

- 8 版，A2–B2，共 150 题全报连续编号，答案由登记表（REG）生成印于 P8。
  页分布：P1 10 / P2–P6 各 18 / P7 12 / P8 38。级别：A2 59 / B1 65 / B2 26。
  题型：完成句子 69、单选 49、词汇配对 20、完形单选 11、写作 1
  （范文 126 字，要求 120–180 字）。
- 头条「跨年夜全国在路上，南北两头热」；本周词「拼假」pīnjià（P1）。
- excerpt 种子（zh-cn 家族已定，逐字，exercises=150）：「12月31日星期四是跨年夜，全国很多人都在路上。12月17日，这一天的火车票开售，北京到石家庄、温州到杭州、深圳到厦门等线路，部分车次上午就售罄了。」
- CJK 字体分层：核心简体中文走 Noto Serif/Sans CJK SC 面（TTC 索引 2，
  JP=0/KR=1/SC=2/TC=3），意大利语讲解走 Newsreader；svglib.py 与核心
  逐字节相同（含 D1 前导空格与 D2 尾空格 run advance 修复）。pdffonts
  实测 print 为 NotoSerifCJKsc / NotoSansCJKsc + Newsreader +
  UnifrakturMaguntia，web 为 LucernaNotoSerifCJKSC /
  LucernaNotoSansCJKSC + LucernaNewsreader +
  LucernaUnifrakturMaguntia；无 TC/JP/KR 面，全部 embedded/subset/unicode。
  汉字只出现在中文正文与冻结引用处，讲解层无汉字残留（P7 教学段引用
  中文例句为冻结引用）；简体独立原生，未由繁體转换。
- 家具（tables.py furniture it --target zh-cn 核对 + zh-cn-de 家族式）：
  tables 串为 badge「TESTI IN CINESE SEMPLIFICATO　SPIEGAZIONI IN
  ITALIANO」、footer「Lucerna　SETTIMANALE CINESE SEMPLIFICATO VOL.10　…」、
  page「Pagina {n} di 8」、gloss「Nota — 」。本版照同家族 zh-cn-de 与
  W52 zh-cn-it 先例保留中文配对可见：刊头徽章「简体中文正文　意大利语
  讲解 — TESTI IN CINESE SEMPLIFICATO　SPIEGAZIONI IN ITALIANO」；页脚
  「Lucerna　简体中文周报 VOL.10　简体中文正文　意大利语讲解」+
  「Pagina N di 8」；栏头中文栏名照核心未改、意大利语副题（Vita /
  Cultura / Sport / Giovani / Lettura approfondita / Focus sulla lingua /
  Test e risposte）；词注前缀「Nota — 」（tables 串）；P8 分隔
  「— Pagina N —」。

## Contents

- P1 头版 A2（Q1–10）：跨年夜全国在路上头条、本周日历、目录、本周词「拼假」、
  元旦三天假小稿、快讯、闪电问答。
- P2 生活 A2→B1（Q11–28）：请四天假休九天、高速不免费、上海新年第一游、跨年词语卡。
- P3 文化 A2→B1（Q29–46）：跨年晚会/演唱会/电影、贺岁档收官、《沙丘3》、
  春节档预告、TO-FILL-2/3。
- P4 体育 B1（Q47–64）：全国新年登高（已办31届、2027年为第32届）、
  CBA 跨年赛程（含1月2日4场）、冰雪大世界、冰雪节 1月5日预告、TO-FILL-4/5。
- P5 青年 B1（Q65–82）：汉语盘点年度字“智”/词“词元”、听歌报告、游戏冬日版本、
  TO-FILL-6。
- P6 深读 B2（Q83–100）：跨年出行读图表（同程口径条形图，标注平台/月环比/日期；
  “全部出发”只公布超过225%，条长只画到225%并加延伸段注明实际更高；
  预订热度≠实际客流）。
- P7 词语 A2/B1/B2（Q101–112）：跨年的量词、先…再…、词元与爱你老己；
  易错诊所、句式框、读者园地（编辑示例 + 披露）、本周金句、VOL.11 预告。
- P8 测验（Q113–150）：判断对错 8、大测验 10、完成句子 10、阅读 6、情景 3、
  写作 1；全部答案 + 意大利语简析。

## 核心与事实口径（照核心 KIT，未新增事实）

核心 core-zh-cn 独立复校 round6 整轮零问题（FINAL），四 SHA 开工与收尾
两次复算一致：
- text 2026-w53-zh-cn-zh-cn.text.md：0b288a82fb8e58d01c96ad41a6b283e302bf7d6b2d9d32b80a9e538d3d78b4ed（51,379 B）
- print Lucerna-VOL10.pdf：c3257558e07cdbd68127cc859581e395cae796772f13e0b908834ae2fc29c182（895,331 B）
- web Lucerna-VOL10-web.pdf：6d7becb6738d1622fc1263544f08bc76a18838b629d7a5e0619665e5e489ddbc（732,926 B）
- ABSTRACT.txt：c29cd4dc98a6aabfed5c557c488ff048af2f9e2e804b50a8ed1695f9782b2830（418 B）
关键事实与口径（同程月环比超过225%/337%/325%/316%、美团同比约
+10%/75%/677%、去哪儿约13倍、央视截至12-17票房超10亿、登高
已办31届/2027年第32届、CBA 12-31 2场/1-01 6场/1-02 4场）见
核心 WEEKLY-KIT.md 趋势与事实节；意大利语简析逐项保留平台名、口径与
限定词（oltre/circa/entro il/dal/sul mese/sull'anno）。

## TO-FILL（照核心 7 项，正文逐项字面标记同序等值，TO-FILL-1 两处、其余各一处，未预写结果）

1. TO-FILL-1（P1 头条/P6，到期 2027-01-04）：元旦假期实际出行总量、铁路/民航旅客数。
2. TO-FILL-2（P3 补填框，到期 2026-12-31）：各台跨年晚会最终节目单与官宣嘉宾。
3. TO-FILL-3（P3 补填框，到期 2027-01-01）：贺岁档最终票房与《活久久》《沙丘3》首日票房。
4. TO-FILL-4（P4 补填框，到期 2027-01-03）：CBA 12-31/1-01/1-02 官方对阵复核与赛后比分。
5. TO-FILL-5（P4 补填框，到期 2027-01-02）：全国新年登高实际参与人数与主会场实况。
6. TO-FILL-6（P5 补填框，到期 2026-12-28）：年度听歌报告分享热度与官方热门歌曲榜。
7. TO-FILL-7（P7 读者园地，到期 2027-01-04）：真实读者来信与最佳 P8 作文
   （顺延 VOL.11，只有用户直接发送的真实来信才可刊登）。

## 图片授权（照核心，assets 逐字节拷自核心，diff -rq 一致）

fireworks.jpg CC0 / shanghai.jpg CC0 / popcorn.jpg CC0 /
mountain.jpg CC0 / phone.jpg CC0 / brush.jpg CC0 / writing.jpg CC0 /
lucerna-moth.svg 自有。逐张作者与尺寸见核心 KIT 图片表；Photo: 署名行
照核心惯例保留，图注出处与图面相符（8 卡目检）。

## 翻译范围与讲解层决定

只译讲解层：刊头徽章、栏头副题、Nota 词注、题干说明、P7 教学段/
易错诊所/句式框/金句意大利语注、读者园地披露句、图注讲解部、图表
意大利语注、页眉页脚家具、P8 答案标题与 150 条简析。核心层（简体
正文、题面、选项、范文、图表标签、键）逐字节不动；翻译题无（本题型
无翻译题，key 与核心全一致，p8 keydiff=[]）。翻译表 map.json 284 条 /
442 处替换（scratch-fanout-zh-cn-it，apply_map.py 先核次数后写）；
自校另修 2 项（见 proofread-round1.md）。
意大利语决定：日期短式 31 dic / 1-3 gen；千分位点（43.000）、小数
逗号（1,25 milioni）；口径 = base di calcolo，月环比 = sul mese
(precedente)，同比 = sull'anno (precedente)，百分点 = punti
percentuali；拼假 = attaccare le ferie (annuali) a una festa；量词 =
classificatori；金句逐字保留中文、意大利语注译；gloss 词均在正文出现
（照核心词表）。

## Build 复现命令

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-cn-it
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py          # TOTAL 150，零警告
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py --textmd
# 渲染须持 render 锁 + 内存门（available ≥500MB），中间件放 scratch：
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py       # cards/*.png + Lucerna-VOL10-zh-cn-it.pdf（raw，移 scratch）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw.pdf> <print-jpeg.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-jpeg.pdf> Lucerna-VOL10-zh-cn-it.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw.pdf> <web-jpeg.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <web-jpeg.pdf> Lucerna-VOL10-zh-cn-it-web.pdf
```

## Measurements（2026-12-21 实测）

- run.py：TOTAL 150（A2 59 / B1 65 / B2 26；P1 10 / P2–P6 各 18 /
  P7 12 / P8 38），零 FLOW OVERFLOW / HEAD TOO WIDE（修复后）。
- freeze baseline：8/8 SVG 逐字节相同，核心 SVG 未被改动。
  freeze diff --strict-cjk：rc=1，新增 CJK 107 字逐串裁定——净新增仅
  家具配对串「　简体中文正文　意大利语讲解」每页 1 次（P1 另加徽章
  同串，P1 共 16、其余各 13）；其余含 CJK 的 added/removed 串为同一
  核心文字重新分段（P1「拼假/开售」、P7 教学段重排、P8 范文前缀
  「Risposta modello: 」移行），removed 另含页脚页码与徽章「英语讲解」。
  无新目标语正文（与 zh-cn-de 同类裁定）。
- p8 compare：CLEAN，150/150，missing=[] extra=0 uncertain=[]
  keydiff=[]（note-set equality，key 与核心全一致）。
- occlusion_audit（selftest 通过）：0 flags（修复 P3 LINEX 后）。
  boxtitle_check：62 titles、670 body lines，0 DEFECT / 0 OBSERVE /
  0 marginal。spill_sweep：39 boxes，0 SPILL（138 OBSERVE 为邻框文本）。
  style_check rc=0（P8 min font 9.98pt，badge mismatches none）。
  pdf_edge_scan：8 页 0 TOUCH / 0 NEAR。
- cards 8 张逐张目检：无溢出/重叠/压页脚；CJK↔Latin 接缝（Nota 词注、
  栏头、P7 教学段、P8 简析）无粘连/豆腐块；7 图图注与图面相符、
  授权小字齐全；P4 赛程（含1月2日4场）、P6 图表（全部出发轮廓条+
  延伸段）核对；读者面无内部结构语义。
- print PDF：raw 5,623,965 B → flate_to_jpeg q80 → font_dedup
  888,815 B（<1MB）。web PDF：webpdf raw 1,792,493 B → flate_to_jpeg
  q80 1,273,751 B → font_dedup 726,423 B。（fix round3 后实测）
- pdftotext：print = web 逐字节一致，各 51,737 B（>0，文字层合格）。
  pdfinfo：print/web 均 8 页，1462.5×2025pt。
- 渲染差（pdftoppm 72dpi，web vs print 逐页平均绝对差/255）：8 页
  均值 0.000435（≤0.0005）；逐页 P1 0.001642（大图降尺寸，与核心
  同值）、其余 ≤0.000515。q80 保留，未用 q85。
- P8 答案字号 13.3px = 9.975pt（≥9.75pt 下限）；答案末行真实
  baseline y=2475.7px（1856.7pt），页脚线 2596px，无侵入。
- 日期星期 date -d（Asia/Shanghai）复核：12-17 周四、12-21 周一、
  12-26 周六、12-28 周一、12-31 周四、2027-01-01 周五、01-02 周六、
  01-03 周日、01-04 周一、01-05 周二、02-06 周六，与版面一致。
  算术复核：430+487=917、337−325=12、337−316=21 个百分点、
  Q91 不等式界 100、2+4+3=9、贺岁档 35 天、春节假 9 天、范文 126 字。
- 四 SHA（sha256sum 实测）：
  - text 2026-w53-zh-cn-it.text.md：8e8221bbd7845e6fe2f2f8ecde9494d9dae00fb6c6ea75829f9ac09673694d55（52,388 B）
  - print Lucerna-VOL10-zh-cn-it.pdf：0da40dc9b48bf96ec197066b90136904566341a0cc9e8f374b733f38165f0a45（888,815 B）
  - web Lucerna-VOL10-zh-cn-it-web.pdf：3433f1d6502c8824d0fd6f4600bedd5ce915549852edddda2b84230c1a535f24（726,423 B）
  - ABSTRACT.txt：40d3303cb348bdecdf97a69ebe4e80a933b8a08a49989f885bc40cb5877b5777（488 B，意大利语单行，无 ASCII 双引号）

## Proofread record

builder 自校一轮见 proofread-round1.md（含 2 项修复与保留项）。
独立校对 round2 见 proofread-round2-independent.md（首行 NOT FINAL，
1 项）。fix round3 见 FIX-round3.md。未自认证 FINAL，待修复后从头
再做一轮全量独立校对、整轮零问题。

## 修复记录（fix round3，2026-12-21）

协调员裁定：只修本版讲解层 1 处，核心与中文冻结正文不动。P5 词注
拼音「shàitu 晒图」→「shàitú 晒图」（图第二声；content56.py:23，
计数断言替换 1 处；全版扫查旧串 shàitu 为 0、新串恰 1 处，见
FIX-round3.md）。此误继承自核心 core-zh-cn，同家族已发布 zh-cn-de
更正另行处理、不属本版；后续 zh-cn 版 brief 将注明。本版讲解层
偏离核心讲解层一字调号（tu→tú），中文冻结正文与核心未动。整期
重渲染（8 页全渲）+ 全门复跑结果与新四 SHA 见 FIX-round3.md 与
上 Measurements。

## 红线合规

不碰中国国内政治、不碰国际政治（讲解层亦未引入）；简繁独立（未参考/
转换繁體版）；无编造数字、比分、来信；TO-FILL-1 至 TO-FILL-7 逐项
字面标记（带到期日）；读者面无内部结构标签。

## 渲染锁记录

锁：/home/hatch/workspace/weekly-git/tools/render.lock.d，原子 mkdir
claim + owner.txt，只删自己建的锁，绝不碰他人锁。终渲 claim
2026-12-21T19:10:26Z（MemAvailable 686MB ≥500MB），渲染+压缩管线
全程持锁，完后只释放自有锁；中间件在 scratch-fanout-zh-cn-it。fix round3 终渲 claim
2026-12-21T19:30:17Z（MemAvailable 2228MB ≥500MB），渲染+压缩
管线全程持锁，完后只释放自有锁；中间件在 scratch-fix-zh-cn-it。
