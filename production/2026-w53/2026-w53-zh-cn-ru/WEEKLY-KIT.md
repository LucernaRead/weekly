# Lucerna 简体中文周报 VOL.10 — WEEKLY-KIT（2026-w53-zh-cn-ru）

刊期：2026-12-28（周一）–2027-01-03（周日）。截稿基准：2026-12-21。
目标语：简体中文（核心 core-zh-cn 冻结）；讲解层：俄语（原生撰写）。
状态：builder 自校 round1 完成（proofread-round1.md，5 项已修复并
整期重渲染），待独立校对；未 insert、未 commit、未 push。
未自认证 FINAL。

## Spec

- 8 版，A2–B2，共 150 题全报连续编号，答案由登记表（REG）生成印于 P8。
  页分布：P1 10 / P2–P6 各 18 / P7 12 / P8 38。级别：A2 59 / B1 65 / B2 26。
  题型：完成句子 69、单选 49、词汇配对 20、完形单选 11、写作 1
  （范文 126 字，要求 120–180 字）。
- 头条「跨年夜全国在路上，南北两头热」；本周词「拼假」pīnjià（P1）。
  excerpt 种子（frontmatter 逐字）：「12月31日星期四是跨年夜，
  全国很多人都在路上。12月17日，这一天的火车票开售，北京到石家庄、
  温州到杭州、深圳到厦门等线路，部分车次上午就售罄了。」exercises=150。
- 字体分层：核心简体中文走 Noto Serif/Sans CJK SC 面（TTC 索引 2，
  JP=0/KR=1/SC=2/TC=3）；俄语讲解 sans 层走 Noto Sans
  （svglib _D5_READER="ru"，照 W52 zh-cn-ru），serif 层西里尔
  路由 Noto Serif（Medium/Bold 量），西里尔词距不塌陷；D1/D2
  run 修复照核心。pdffonts 实测 print 为 NotoSerifCJKsc /
  NotoSansCJKsc + NotoSerif-Medium + NotoSans (Medium/Bold) +
  Newsreader + UnifrakturMaguntia，web 为 Lucerna 前缀同族；
  无 TC/JP/KR 面。
- 家具（照 W52 zh-cn-ru 逐字承袭，VOL.9→10）：刊头徽章
  「简体中文正文　俄语讲解 — ТЕКСТ НА УПРОЩЁННОМ КИТАЙСКОМ
  ПОЯСНЕНИЯ НА РУССКОМ」；页脚「Lucerna　简体中文周报 VOL.10
  简体中文正文　俄语讲解」+「Страница N из 8」；栏头中文栏名
  照核心未改、俄语副题（Жизнь / Культура / Спорт / Молодёжь /
  Глубокое чтение / Языковой фокус / Тест и ответы）；词注前缀
  「Пояснения｜」。tables.py 无 ru 列，家具照已发 W52 同版。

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
  写作 1；全部答案 + 俄语简析。

## 核心与事实口径（照核心 KIT，未新增事实）

核心 core-zh-cn 四 SHA 复算一致：text 0b288a82…（51,379 B）、
print c3257558…（895,331 B）、web 6d7becb6…（732,926 B）、
ABSTRACT c29cd4dc…（418 B）。关键事实与口径（同程月环比超过
225%/337%/325%/316%、美团同比约+10%/75%/677%、去哪儿约13倍、
央视截至12-17票房超10亿、登高已办31届/2027年第32届、CBA
12-31 2场/1-01 6场/1-02 4场）见核心 WEEKLY-KIT.md 趋势与事实
节；俄语简析逐项保留平台名、口径与限定词（более чем / около /
к предыдущему месяцу / к прошлому году / с … / к … /
до … включительно）。
拼音裁定：P5 词注「晒图」shàitú（核心讲解层 shàitu 漏声调，
zh-cn-it/nl 同修）；核心中文正文冻结未动。

## TO-FILL（照核心 7 项，正文逐项字面标记，TO-FILL-1 两处、其余各一处）

1. TO-FILL-1（P1 头条/P6，到期 2027-01-04）：元旦假期实际出行总量、铁路/民航旅客数。
2. TO-FILL-2（P3 补填框，到期 2026-12-31）：各台跨年晚会最终节目单与官宣嘉宾。
3. TO-FILL-3（P3 补填框，到期 2027-01-01）：贺岁档最终票房与《活久久》《沙丘3》首日票房。
4. TO-FILL-4（P4 补填框，到期 2027-01-03）：CBA 12-31/1-01/1-02 官方对阵复核与赛后比分。
5. TO-FILL-5（P4 补填框，到期 2027-01-02）：全国新年登高实际参与人数与主会场实况。
6. TO-FILL-6（P5 补填框，到期 2026-12-28）：年度听歌报告分享热度与官方热门歌曲榜。
7. TO-FILL-7（P7 读者园地，到期 2027-01-04）：真实读者来信与最佳 P8 作文
   （顺延 VOL.11，只有用户直接发送的真实来信才可刊登）。

## 图片授权（照核心，assets 逐字节拷自核心）

fireworks.jpg CC0 / shanghai.jpg CC0 / popcorn.jpg CC0 /
mountain.jpg CC0 / phone.jpg CC0 / brush.jpg CC0 /
writing.jpg CC0 / lucerna-moth.svg 自有。逐张作者与尺寸见核心
KIT 图片表；Photo: 署名行照核心惯例保留。

## 翻译范围

只译讲解层：刊头徽章、栏头副题、Пояснения 词注、题干说明、
P7 教学段/易错诊所/句式框/金句俄语注、读者园地披露句、图注
讲解部、图表俄语注、页眉页脚家具、P8 答案标题与 150 条简析。
核心层（简体正文、题面、选项、范文、图表标签、键）逐字节不动。
翻译表 map.json 274 条 / 418 处替换（scratch-fanout-zh-cn-ru，
build_map.py → map.json → apply_map.py 先核次数后写）；自校另修
5 项（见 proofread-round1.md）。

## Build 复现命令

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-cn-ru
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py          # TOTAL 150，零警告
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py --textmd
# 渲染须持 render 锁 + 内存门（available ≥500MB），中间件放 scratch：
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py       # cards/*.png + Lucerna-VOL10-zh-cn-ru.pdf（raw，移 scratch）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw.pdf> <print-jpeg.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-jpeg.pdf> Lucerna-VOL10-zh-cn-ru.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw.pdf> <web-jpeg.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <web-jpeg.pdf> Lucerna-VOL10-zh-cn-ru-web.pdf
```

## Measurements（2026-12-21 实测）

- run.py：TOTAL 150（A2 59 / B1 65 / B2 26；P1 10 / P2–P6 各 18 /
  P7 12 / P8 38），零 FLOW OVERFLOW / HEAD TOO WIDE。
- freeze baseline：8/8 SVG 逐字节相同，核心 SVG 未被改动。
  freeze diff --strict-cjk：rc=1，新增 CJK 89 字逐串裁定——净新增仅
  家具配对串「　简体中文正文　俄语讲解」每页 1 次（P1 另加徽章同串，
  P1 共 12、其余各 11）；其余含 CJK 的 added/removed 串为同一核心文字
  重新分段（P1「拼假」、P6「月环比」、P7 教学段重排、P8 范文重排），
  removed 另含页脚页码与徽章「英语讲解」。无新目标语正文
  （W52/W53 同家族同裁定）。
- p8 compare：CLEAN，150/150，missing=[] extra_count=0 uncertain=[]
  keydiff=[]（note-set 与核心相等）。
- occlusion_audit（selftest 通过）：0 flags。boxtitle_check：62 titles、
  686 body lines，0 DEFECT / 0 OBSERVE / 0 marginal。
  spill_sweep：39 boxes，0 SPILL（146 OBSERVE 为邻框文本）。
- cards 8 张逐张目检：无溢出/重叠/压页脚；serif 西里尔接缝
  （P7 教学段、P8 全部 note 裁图放大 + run 坐标几何扫）无粘连/
  多空格/豆腐块；7 图图注与图面相符、授权小字齐全；P4 赛程
  （含1月2日4场）、P6 图表（全部出发轮廓条+延伸段）核对。
- print PDF：raw 5,871,093 B → flate_to_jpeg q80 3,907,762 B →
  font_dedup 1,133,036 B。web PDF：webpdf raw 2,030,970 B →
  flate_to_jpeg q80 1,512,228 B → font_dedup 967,599 B。
- pdftotext：print = web 逐字节一致，各 58,993 B（>0，文字层合格）。
  pdfinfo：print/web 均 8 页，1462.5×2025pt。
- 渲染差（pdftoppm 72dpi，web vs print 逐页平均绝对差/255）：8 页
  均值 0.000450（≤0.0005）；逐页 P1 0.001608（大图降尺寸）、
  其余 ≤0.000463。q80 保留，未用 q85。
- P8 答案字号 13.3px = 9.975pt（≥9.75pt 下限）；答案末行真实
  baseline y=2537.2px（1902.9pt），页脚线 2596px，无侵入。
- 日期星期 date -d（Asia/Shanghai）复核：12-17 周四、12-21 周一、
  12-26 周六、12-28 周一、12-31 周四、2027-01-01 周五、01-02 周六、
  01-03 周日、01-04 周一、01-05 周二、02-06 周六，与版面一致。
- 四 SHA（sha256sum 实测）：
  - text 2026-w53-zh-cn-ru.text.md：1aa622901f12fd4781c2fafa67ee412a16e112187d12db0af8d6628500b39416（59,941 B）
  - print Lucerna-VOL10-zh-cn-ru.pdf：8f190670ce93ceced2606f7a7bc67557958994e2a5054f402d02096613ec94d9（1,133,036 B）
  - web Lucerna-VOL10-zh-cn-ru-web.pdf：d4dc16e796e091bd990fd30d7b684a7896bbef3fa654925c18df7522eeb549b6（967,599 B）
  - ABSTRACT.txt：c4dcbfb8a25aedbb062978b5cd09b5ff7b7ccf63ee1aac7786f574f1d37c0d10（768 B，俄语单行，无 ASCII 双引号）

## Proofread record

builder 自校一轮见 proofread-round1.md（含 5 项修复与保留项）。
未自认证 FINAL，待独立校对整轮零问题。

## 红线合规

不碰中国国内政治、不碰国际政治；简繁独立（未参考/转换繁體版）；
无编造数字、比分、来信；TO-FILL-1 至 TO-FILL-7 逐项字面标记
（带到期日）；读者面无内部结构标签。

## 渲染锁记录

锁：/home/hatch/workspace/weekly-git/tools/render.lock.d，原子 mkdir
claim + owner.txt，只删自己建的锁，绝不碰他人锁。首渲 claim
2026-12-22T00:39:55Z（available 1104MB），自校修复后终渲 claim
2026-12-22T00:49:19Z（available 1059MB ≥500MB），渲染+压缩管线
全程持锁，完后只释放自有锁；中间件在 scratch-fanout-zh-cn-ru。
