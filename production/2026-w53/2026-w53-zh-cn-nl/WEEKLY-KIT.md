# Lucerna 简体中文周报 VOL.10 — WEEKLY-KIT（2026-w53-zh-cn-nl）

刊期：2026-12-28（周一）–2027-01-03（周日）。截稿基准：2026-12-21。
目标语：简体中文（核心 core-zh-cn 冻结）；讲解层：荷兰语（原生撰写）。
状态：builder 自校 round1 完成（proofread-round1.md），待独立校对；
未 insert、未 commit、未 push。未自认证 FINAL。

## Spec

- 8 版，A2–B2，共 150 题全报连续编号，答案由登记表（REG）生成印于 P8。
  页分布：P1 10 / P2–P6 各 18 / P7 12 / P8 38。级别：A2 59 / B1 65 / B2 26。
  题型：完成句子 69、单选 49、词汇配对 20、完形单选 11、写作 1
  （范文 126 字，要求 120–180 字）。
- 头条「跨年夜全国在路上，南北两头热」；本周词「拼假」pīnjià（P1）。
- excerpt 种子（zh-cn 家族已定，逐字，exercises=150）：「12月31日星期四是跨年夜，全国很多人都在路上。12月17日，这一天的火车票开售，北京到石家庄、温州到杭州、深圳到厦门等线路，部分车次上午就售罄了。」
- CJK 字体分层：核心简体中文走 Noto Serif/Sans CJK SC 面（TTC 索引 2，
  JP=0/KR=1/SC=2/TC=3），荷兰语讲解走 Newsreader；svglib.py 与核心
  逐字节相同（含 D1 前导空格与 D2 尾空格 run advance 修复）。pdffonts
  实测 print 为 NotoSerifCJKsc / NotoSansCJKsc + Newsreader +
  UnifrakturMaguntia，web 为 LucernaNotoSerifCJKSC /
  LucernaNotoSansCJKSC + LucernaNewsreader +
  LucernaUnifrakturMaguntia；无 TC/JP/KR 面，全部 embedded/subset/unicode。
  汉字只出现在中文正文与冻结引用处，讲解层无汉字残留（P7 教学段引用
  中文例句为冻结引用）；简体独立原生，未由繁體转换。8 卡目检简体字形
  （这/国/时/车/门等）为 SC 面，无错字形、无豆腐块。
- 家具（tables.py furniture nl --target zh-cn --week 2026-w53 逐字）：
  badge「TEKSTEN IN HET CHINEES (VEREENVOUDIGD)　UITLEG IN HET
  NEDERLANDS — DE EDITIE VOOR NEDERLANDSTALIGE LEZERS」；footer
  「Lucerna　CHINEES WEEKBLAD VOL.10　TEKSTEN IN HET CHINEES
  (VEREENVOUDIGD)　UITLEG IN HET NEDERLANDS」；page「Pagina {n} van 8」；
  gloss 前缀「Uitleg — 」。badge 串长，字号由 14 降为 12px 使其右端
  x=910 避开报头蛾图（蛾左缘 927），串本身逐字未改。栏头中文栏名照
  核心未改、荷兰语副题（Leven / Cultuur / Sport / Jongeren /
  Verdieping / Taal in focus / Toets en antwoorden）；P8 分隔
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
  写作 1；全部答案 + 荷兰语简析。

## 核心与事实口径（照核心 KIT，未新增事实）

核心 core-zh-cn 独立复校 round6 整轮零问题（FINAL），四 SHA 开工复算
与核心 KIT 逐一一致：
- text 2026-w53-zh-cn-zh-cn.text.md：0b288a82fb8e58d01c96ad41a6b283e302bf7d6b2d9d32b80a9e538d3d78b4ed（51,379 B）
- print Lucerna-VOL10.pdf：c3257558e07cdbd68127cc859581e395cae796772f13e0b908834ae2fc29c182（895,331 B）
- web Lucerna-VOL10-web.pdf：6d7becb6738d1622fc1263544f08bc76a18838b629d7a5e0619665e5e489ddbc（732,926 B）
- ABSTRACT.txt：c29cd4dc98a6aabfed5c557c488ff048af2f9e2e804b50a8ed1695f9782b2830（418 B）
关键事实与口径（同程月环比超过225%/337%/325%/316%、美团同比约
+10%/75%/677%、去哪儿约13倍、央视截至12-17票房超10亿、登高
已办31届/2027年第32届、CBA 12-31 2场/1-01 6场/1-02 4场）见
核心 WEEKLY-KIT.md 趋势与事实节；荷兰语简析逐项保留平台名、口径与
限定词（ruim/ongeveer/vanaf/tot en met/maand-op-maand/jaar-op-jaar）。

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
lucerna-moth.svg 自有。逐张作者与尺寸见核心 KIT 图片表；Foto: 署名行
荷兰语化，图注出处与图面相符（8 卡目检）。

## 翻译范围与讲解层决定

只译讲解层：刊头徽章、栏头副题、Uitleg 词注、题干说明、P7 教学段/
易错诊所/句式框/金句荷兰语注、读者园地披露句、图注讲解部、图表
荷兰语注、页眉页脚家具、P8 答案标题与 150 条简析。核心层（简体
正文、题面、选项、范文、图表标签、键）逐字节不动；本题型无翻译题，
key 与核心全一致，p8 keydiff=[]。翻译表 map.json 285 条 / 449 处替换
（scratch-fanout-zh-cn-nl，先副本逐条核次数后写）；自校另修 4 项
（见 proofread-round1.md）。
已知核心注音缺陷修正（协调员裁定）：P5 词注拼音「shàitu 晒图」→
「shàitú 晒图」（content56.py，map 内 in-map 修正，旧串全版 0 处、
新串恰 1 处）；核心源与冻结中文未动，讲解层偏离核心讲解层一字调号。
荷兰语决定：de/het 与动词位置按荷兰语原生语序（bijzin 动词尾置、
「er is geen eenduidig antwoord」桥句）；日期短式 31 dec / 1-3 jan，
时间 19.30 uur / 21.00 uur / 08.00 uur；千分位点（43.000）、小数
逗号（1,25 miljoen）；口径 = rekenbasis，月环比 = maand-op-maand，
同比 = jaar-op-jaar，百分点 = procentpunten，预订热度 =
boekingsdrukte（≠ reizigersstroom）；拼假 = verlofdagen aan een
feestdag plakken；量词 = maatwoorden；北京 = Peking；金句逐字保留
中文、荷兰语注译（blz. 页码）；gloss 词均在正文出现（照核心词表，
逐词计数核过）。

## Build 复现命令

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-cn-nl
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py          # TOTAL 150，零警告
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py --textmd
# 渲染须持 render 锁 + 内存门（available ≥500MB），中间件放 scratch：
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py       # cards/*.png + Lucerna-VOL10-zh-cn-nl.pdf（raw，移 scratch）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw.pdf> <print-jpeg.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-jpeg.pdf> Lucerna-VOL10-zh-cn-nl.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw.pdf> <web-jpeg.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <web-jpeg.pdf> Lucerna-VOL10-zh-cn-nl-web.pdf
```

## Measurements（2026-12-21 实测）

- run.py：TOTAL 150（A2 59 / B1 65 / B2 26；P1 10 / P2–P6 各 18 /
  P7 12 / P8 38），零 FLOW OVERFLOW / HEAD TOO WIDE（修复后）。
- freeze baseline：8/8 SVG 逐字节相同，核心 SVG 未被改动。
  freeze diff --strict-cjk：rc=1，新增 CJK 7 字逐字裁定——全部为
  U+3000 全角空格（P2–P8 各 1，tables 家具 footer 分隔符比核心多
  一个），无汉字新增；汉字净减少为家具中文串按 tables 逐字换荷兰语
  （badge/footer/page 三串，map 内汉字变化仅此 3 条）。其余
  added/removed 串为讲解层翻译与同一核心文字重新分段。无新目标语
  正文，简体正文冻结（shàitú 修正为拼音调号、非汉字）。
- p8 compare：CLEAN，150/150，missing=[] extra_count=0 uncertain=[]
  keydiff=[]（note-set 与核心一致，key 与核心全一致）。
- occlusion_audit（selftest 通过）：0 flags。
  boxtitle_check：62 titles、669 body lines，0 DEFECT / 0 OBSERVE /
  0 marginal。spill_sweep：39 boxes，0 SPILL（140 OBSERVE 为邻框文本）。
  style_check rc=0（P8 min font 9.98pt，badge mismatches none；P1 min
  9.00pt 为 badge 家具行 12px）。pdf_edge_scan：8 页 0 TOUCH / 0 NEAR。
- cards 8 张逐张目检：无溢出/重叠/压页脚；简体字形 SC 面目检无错字形；
  CJK↔Latin 接缝（Uitleg 词注、栏头、P7 教学段、P8 简析）无粘连/
  豆腐块；7 图图注与图面相符、授权小字齐全；P4 赛程（含1月2日4场）、
  P6 图表（全部出发轮廓条+延伸段）核对；读者面无内部结构语义。
- print PDF：raw 5,608,424 B → flate_to_jpeg q80 3,645,093 B →
  font_dedup 890,690 B（<1MB）。web PDF：webpdf raw 1,776,270 B →
  flate_to_jpeg q80 1,257,528 B → font_dedup 728,278 B。
- pdftotext：print = web 逐字节一致，各 51,310 B（>0，文字层合格）。
  pdfinfo：print/web 均 8 页，1462.5×2025pt。
- 渲染差（pdftoppm 72dpi，web vs print 逐页平均绝对差/255）：8 页
  均值 0.000435（≤0.0005）；逐页 P1 0.001642（大图降尺寸，与核心
  同值）、其余 ≤0.000515。q80 保留，未用 q85。
- P8 答案字号 13.3px = 9.975pt（≥9.75pt 下限）；答案末行真实
  baseline y=2475.7px（1856.7pt），页脚线 2596px，无侵入。
- 日期星期 date -d（Asia/Shanghai）复核：12-01 周二、12-16 周三、
  12-17 周四、12-21 周一、12-24 周四、12-26 周六、12-27 周日、
  12-28 周一、12-31 周四、2027-01-01 周五、01-02 周六、01-03 周日、
  01-04 周一、01-05 周二、02-06 周六，与版面一致。
  算术复核：430+487=917、337−325=12、337−316=21 个百分点、
  Q91 不等式界 100、2+4+3=9、贺岁档 35 天、春节假 9 天、范文 126 字。
- 四 SHA（sha256sum 实测）：
  - text 2026-w53-zh-cn-nl.text.md：06e53e6b5fed96ee5390288348669141296b62523f710e71e96ba1064e1c8ed6（51,955 B）
  - print Lucerna-VOL10-zh-cn-nl.pdf：83f689558d5d4c62ef2a3ef7231839788dfdac14a06b341c60756dc7a69534d0（890,690 B）
  - web Lucerna-VOL10-zh-cn-nl-web.pdf：affdd2f8b2333894c1fd51bd4189bca04d48c189c80f84c2966b0d1af79fc700（728,278 B）
  - ABSTRACT.txt：4078106df761101c7dc34a552466dd97c81a6f8acfd4930606effa31442f333b（503 B，荷兰语单行，无 ASCII 双引号）

## Proofread record

builder 自校一轮见 proofread-round1.md（含 4 项修复与保留项）。
未自认证 FINAL，待独立校对整轮零问题。

## 红线合规

不碰中国国内政治、不碰国际政治（讲解层亦未引入）；简繁独立（未参考/
转换繁體版）；无编造数字、比分、来信；TO-FILL-1 至 TO-FILL-7 逐项
字面标记（带到期日）；读者面无内部结构标签。

## 渲染锁记录

锁：/home/hatch/workspace/weekly-git/tools/render.lock.d，原子 mkdir
claim + owner.txt，只删自己建的锁，绝不碰他人锁。首渲 claim
2026-12-21T22:15:33Z（MemAvailable 580MB ≥500MB），终渲 claim
2026-12-21T22:20:55Z（MemAvailable 877MB），渲染+压缩管线全程持锁，
完后只释放自有锁；中间件在 scratch-fanout-zh-cn-nl。
