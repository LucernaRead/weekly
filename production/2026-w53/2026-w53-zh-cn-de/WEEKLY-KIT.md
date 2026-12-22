# Lucerna 简体中文周报 VOL.10 — WEEKLY-KIT（2026-w53-zh-cn-de）

刊期：2026-12-28（周一）–2027-01-03（周日）。截稿基准：2026-12-21。
目标语：简体中文（核心 core-zh-cn 冻结）；讲解层：德语（原生撰写）。
状态：builder 自校 round1 完成（proofread-round1.md，4 项已修复并
整期重渲染），待独立校对；未 insert、未 commit、未 push。
未自认证 FINAL。

## Spec

- 8 版，A2–B2，共 150 题全报连续编号，答案由登记表（REG）生成印于 P8。
  页分布：P1 10 / P2–P6 各 18 / P7 12 / P8 38。级别：A2 59 / B1 65 / B2 26。
  题型：完成句子 69、单选 49、词汇配对 20、完形单选 11、写作 1
  （范文 126 字，要求 120–180 字）。
- 头条「跨年夜全国在路上，南北两头热」；本周词「拼假」pīnjià（P1）。
- CJK 字体分层：核心简体中文走 Noto Serif/Sans CJK SC 面（TTC 索引 2，
  JP=0/KR=1/SC=2/TC=3），德语讲解走 Newsreader；svglib.py 与核心逐字节
  相同（含 D1 前导空格与 D2 尾空格 run advance 修复）。pdffonts 实测
  print 为 NotoSerifCJKsc / NotoSansCJKsc + Newsreader +
  UnifrakturMaguntia，web 为 LucernaNotoSerifCJKSC /
  LucernaNotoSansCJKSC + LucernaNewsreader +
  LucernaUnifrakturMaguntia；无 TC/JP/KR 面。
- 家具（照 W52 同版惯例）：刊头徽章「简体中文正文　德语讲解 —
  VEREINFACHTER CHINESISCHER TEXT　ERKLÄRUNGEN AUF DEUTSCH」；页脚
  「Lucerna　简体中文周报 VOL.10　简体中文正文　德语讲解」+
  「Seite N von 8」；栏头中文栏名照核心未改、德语副题（Leben /
  Kultur / Sport / Jugend / Tiefenlektüre / Sprachfokus /
  Test und Lösungen）；词注前缀「Hinweise｜」。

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
  写作 1；全部答案 + 德语简析。

## 核心与事实口径（照核心 KIT，未新增事实）

核心 core-zh-cn 独立复校 round6 整轮零问题（FINAL），四 SHA 复算一致：
text 0b288a82…（51,379 B）、print c3257558…（895,331 B）、
web 6d7becb6…（732,926 B）、ABSTRACT c29cd4dc…（418 B）。
关键事实与口径（同程月环比超过225%/337%/325%/316%、美团同比约
+10%/75%/677%、去哪儿约13倍、央视截至12-17票房超10亿、登高
已办31届/2027年第32届、CBA 12-31 2场/1-01 6场/1-02 4场）见
核心 WEEKLY-KIT.md 趋势与事实节；德语简析逐项保留平台名、口径与
限定词（über/etwa/bis zum/ab dem/gegenüber dem Vormonat/Vorjahr）。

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
mountain.jpg CC0 / phone.jpg CC0 / brush.jpg CC0 / writing.jpg CC0 /
lucerna-moth.svg 自有。逐张作者与尺寸见核心 KIT 图片表；Photo: 署名行
照核心惯例保留。

## 翻译范围

只译讲解层：刊头徽章、栏头副题、Hinweise 词注、题干说明、P7 教学段/
易错诊所/句式框/金句德语注、读者园地披露句、图注讲解部、图表德语注、
页眉页脚家具、P8 答案标题与 150 条简析。核心层（简体正文、题面、选项、
范文、图表标签、键）逐字节不动。翻译表 map.json 283 条 / 435 处替换
（scratch-fanout-zh-cn-de，apply_map.py 先核次数后写）；自校另修
4 项（见 proofread-round1.md）。

## Build 复现命令

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-cn-de
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py          # TOTAL 150，零警告
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py --textmd
# 渲染须持 render 锁 + 内存门（available ≥500MB），中间件放 scratch：
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py       # cards/*.png + Lucerna-VOL10-zh-cn-de.pdf（raw，移 scratch）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw.pdf> <print-jpeg.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-jpeg.pdf> Lucerna-VOL10-zh-cn-de.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw.pdf> <web-jpeg.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <web-jpeg.pdf> Lucerna-VOL10-zh-cn-de-web.pdf
```

## Measurements（2026-12-21 实测）

- run.py：TOTAL 150（A2 59 / B1 65 / B2 26；P1 10 / P2–P6 各 18 /
  P7 12 / P8 38），零 FLOW OVERFLOW / HEAD TOO WIDE。
- freeze baseline：8/8 SVG 逐字节相同，核心 SVG 未被改动。
  freeze diff --strict-cjk：rc=1，新增 CJK 89 字逐串裁定——净新增仅
  家具配对串「　简体中文正文　德语讲解」每页 1 次（P1 另加徽章同串，
  P1 共 12、其余各 11）；其余含 CJK 的 added/removed 串为同一核心文字
  重新分段（P7 教学段重排、P1「拼假」、P4「峰值」），removed 另含
  页脚页码与徽章「英语讲解」。无新目标语正文（W51/W52 同版同裁定）。
- p8 compare：CLEAN，150/150，missing=[] extra=0 uncertain=[]
  keydiff=[]。
- occlusion_audit（selftest 通过）：0 flags。boxtitle_check：62 titles、
  684 body lines，0 DEFECT / 0 OBSERVE / 0 marginal。
  spill_sweep：39 boxes，0 SPILL（140 OBSERVE 为邻框文本）。
- cards 8 张逐张目检：无溢出/重叠/压页脚；CJK↔Latin 接缝（Hinweise
  词注、栏头、P7 教学段、P8 简析）无粘连/豆腐块；7 图图注与图面相符、
  授权小字齐全；P4 赛程（含1月2日4场）、P6 图表（全部出发轮廓条+
  延伸段）核对。
- print PDF：raw 5,638,862 B → flate_to_jpeg q80 3,675,531 B →
  font_dedup 898,413 B（<1MB）。web PDF：webpdf raw 1,800,617 B →
  flate_to_jpeg q80 1,281,875 B → font_dedup 735,981 B。
- pdftotext：print = web 逐字节一致，各 52,150 B（>0，文字层合格）。
  pdfinfo：print/web 均 8 页，1462.5×2025pt。
- 渲染差（pdftoppm 72dpi，web vs print 逐页平均绝对差/255）：8 页
  均值 0.000435（≤0.0005）；逐页 P1 0.001642（大图降尺寸，与核心
  同值）、其余 ≤0.000515。q80 保留，未用 q85。
- P8 答案字号 13.3px = 9.975pt（≥9.75pt 下限）；答案末行真实
  baseline y=2539.1px（1904.3pt），页脚线 2596px，无侵入。
- 日期星期 date -d（Asia/Shanghai）复核：12-17 周四、12-21 周一、
  12-26 周六、12-28 周一、12-31 周四、2027-01-01 周五、01-02 周六、
  01-03 周日、01-04 周一、01-05 周二、02-06 周六，与版面一致。
- 四 SHA（sha256sum 实测）：
  - text 2026-w53-zh-cn-de.text.md：4e217fc84af66e4c3a650884ce5944078e960ebbfa5a0eb5c77316cf0c7cfa25（52,812 B）
  - print Lucerna-VOL10-zh-cn-de.pdf：d4bdcd1e44fea306ad9b2faaf50629412f7a2f9327ecf6609a6e8faece31c46a（898,413 B）
  - web Lucerna-VOL10-zh-cn-de-web.pdf：159bd51247f800554a130a47c4bb767d270a563b8da667ac1534132823ab09e4（735,981 B）
  - ABSTRACT.txt：9f5ed5af191194da03cc788b15a68cbe0593e98928bd12f1f97fc46a63e4e0c7（505 B，德语单行，无 ASCII 双引号）

## Proofread record

builder 自校一轮见 proofread-round1.md（含 4 项修复与保留项）。
未自认证 FINAL，待独立校对整轮零问题。

## 红线合规

不碰中国国内政治、不碰国际政治；简繁独立（未参考/转换繁體版）；
无编造数字、比分、来信；TO-FILL-1 至 TO-FILL-7 逐项字面标记
（带到期日）；读者面无内部结构标签。

## 渲染锁记录

锁：/home/hatch/workspace/weekly-git/tools/render.lock.d，原子 mkdir
claim + owner.txt，只删自己建的锁，绝不碰他人锁。首渲 claim
2026-12-21T13:51:30Z（available 2354MB），自校修复后终渲 claim
2026-12-21T14:03:23Z（0.2 秒紧轮询，available 1606MB ≥500MB），
渲染+压缩管线全程持锁，完后只释放自有锁；中间件在
scratch-fanout-zh-cn-de。

## 更正记录（2026-12-22，P5 拼音）

已发版真错误 in-map 更正（core 不动）：P5 Hinweise 词注「晒图」拼音
由缺声调的旧文改为 shàitú。源 content56.py:23 共 1 处，count 断言
replace；整期重渲 print/web（渲染锁 claim 2026-12-22T19:46:51Z，
available 1074MB，只释自有锁）。新四 SHA 见上 Measurements 节
（ABSTRACT 未变）。自校：TOTAL 150 零警告；freeze 改前→改后仅 P5
+1/−1 串、其余 7 页零变化、added CJK 0（core→本版 strict-cjk
added 89 与原 KIT 家具裁定相同）；p8 CLEAN 150/150；occlusion 0
flags；boxtitle 62 titles/684 body lines 0 DEFECT；spill 39 boxes
0 SPILL；pdftotext print=web 逐字节一致各 52,150 B；旧文在源/
.text.md/SVG/PDF 文本层零残留、新文各 1 处在位；P5 目检干净。
详见 FIX-LOG.md。待独立复校，更正 commit 由 publisher 做；
未动 index.json、未发布。
