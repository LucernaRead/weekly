# Lucerna 简体中文周报 VOL.10 — WEEKLY-KIT（2026-w53-zh-cn-pt）

刊期：2026-12-28（周一）–2027-01-03（周日）。截稿基准：2026-12-21。
目标语：简体中文（核心 core-zh-cn 冻结）；讲解层：葡萄牙语
（欧洲葡萄牙语原生重写，tu 人称全版一致，照 W52 zh-cn-pt 先例）。
状态：builder 自校 round1 完成（proofread-round1.md，4 项已修复并
整期重渲染），待独立校对；未 insert、未 commit、未 push。
未自认证 FINAL。

## Spec

- 8 版，A2–B2，共 150 题全报连续编号，答案由登记表（REG）生成印于 P8。
  页分布：P1 10 / P2–P6 各 18 / P7 12 / P8 38。级别：A2 59 / B1 65 / B2 26。
  题型：完成句子 69、单选 49、词汇配对 20、完形单选 11、写作 1
  （范文 126 字，要求 120–180 字）。
- 头条「跨年夜全国在路上，南北两头热」；本周词「拼假」pīnjià（P1）。
- Insert excerpt（从已发布 donor zh-cn-de/zh-cn-it frontmatter 逐字复制，
  exercises=150）：「12月31日星期四是跨年夜，全国很多人都在路上。12月17日，
  这一天的火车票开售，北京到石家庄、温州到杭州、深圳到厦门等线路，
  部分车次上午就售罄了。」
- CJK 字体分层：核心简体中文走 Noto Serif/Sans CJK SC 面（TTC 索引 2，
  JP=0/KR=1/SC=2/TC=3），葡萄牙语讲解走 Newsreader；svglib.py 与核心
  逐字节相同（含 D1/D2 run advance 修复）。pdffonts 实测 print 为
  NotoSerifCJKsc / NotoSansCJKsc + Newsreader16pt + UnifrakturMaguntia，
  web 为 LucernaNotoSerifCJKSC / LucernaNotoSansCJKSC +
  LucernaNewsreader + LucernaUnifrakturMaguntia；无 TC/JP/KR 面，
  汉字不上拉丁面。
- 家具（照 W52 同版惯例 VOL.9→10）：徽章「简体中文正文　葡萄牙语讲解 —
  TEXTO EM CHINÊS SIMPLIFICADO　EXPLICAÇÕES EM PORTUGUÊS」；页脚
  「Lucerna　简体中文周报 VOL.10　简体中文正文　葡萄牙语讲解」+
  「Página N de 8」；栏头中文栏名照核心未改、葡语副题（Primeira página /
  Vida / Cultura / Desporto / Jovens / Leitura aprofundada / Palavras /
  Teste e respostas）；词注前缀「Notas｜」。Level 徽章与 Photo: 署名行
  照 W52 pt 先例保留。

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
- P6 深读 B2（Q83–100）：跨年出行读图表（同程口径条形图；“全部出发”只公布
  超过225%，条长只画到225%并加延伸段注明实际更高；预订热度≠实际客流）。
- P7 词语 A2/B1/B2（Q101–112）：跨年的量词、先…再…、词元与爱你老己；
  易错诊所、句式框、读者园地（编辑示例 + 披露）、本周金句、VOL.11 预告。
- P8 测验（Q113–150）：判断对错 8、大测验 10、完成句子 10、阅读 6、情景 3、
  写作 1；全部答案 + 葡语简析。

## 核心与事实口径（照核心 KIT，未新增事实）

核心 core-zh-cn 独立复校 round6 整轮零问题（FINAL），四 SHA 复算一致：
text 0b288a82fb8e58d01c96ad41a6b283e302bf7d6b2d9d32b80a9e538d3d78b4ed
（51,379 B）、print c3257558e07cdbd68127cc859581e395cae796772f13e0b908834ae2fc29c182
（895,331 B）、web 6d7becb6738d1622fc1263544f08bc76a18838b629d7a5e0619665e5e489ddbc
（732,926 B）、ABSTRACT c29cd4dc98a6aabfed5c557c488ff048af2f9e2e804b50a8ed1695f9782b2830
（418 B）。关键事实与口径（同程月环比超过225%/337%/325%/316%、美团同比约
+10%/75%/677%、去哪儿约13倍、央视截至12-17票房超10亿、登高已办31届/
2027年第32届、CBA 12-31 2场/1-01 6场/1-02 4场、冰雪大世界成人票
12-24起328元）见核心 WEEKLY-KIT.md 趋势与事实节；葡语简析逐项保留平台名、
口径与限定词（mais de/cerca de/até/a partir de/face ao mês anterior/
face ao ano anterior/por volta de），含来源行类限定半句（P6 图注
Tongcheng/face ao mês anterior/por volta de 17 de dezembro；P4 赛程注
calendário oficial da CBA）。拼音：核心 P5 词注 shàitu 缺调，讲解层
引用处写 shàitú（晒图），未照抄缺调形；冻结正文未动。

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

只译讲解层：刊头徽章、栏头副题、Notas 词注、题干说明、P7 教学段/
易错诊所/句式框/金句葡语注、读者园地披露句、图表葡语注、页眉页脚家具、
P8 答案标题与 150 条简析。核心层（简体正文、题面、选项、范文、图表标签、
键）逐字节不动。翻译表 apply_map.py 258 条 / 397 处替换
（scratch-fanout-zh-cn-pt，先核次数后写）+ 自校修复 4 项
（见 proofread-round1.md）。

## Build 复现命令

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-zh-cn-pt
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py          # TOTAL 150，零警告
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py --textmd
# 渲染须持 render 锁 + 内存门（available ≥500MB），中间件放 scratch：
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py       # cards/*.png + Lucerna-VOL10-zh-cn-pt.pdf（raw，移 scratch）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw.pdf> <print-jpeg.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-jpeg.pdf> Lucerna-VOL10-zh-cn-pt.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw.pdf> <web-jpeg.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <web-jpeg.pdf> Lucerna-VOL10-zh-cn-pt-web.pdf
```

## Measurements（2026-12-22 实测）

- run.py：TOTAL 150（A2 59 / B1 65 / B2 26；P1 10 / P2–P6 各 18 /
  P7 12 / P8 38），零 FLOW OVERFLOW / HEAD TOO WIDE。
- freeze baseline：8/8 SVG 逐字节相同，核心 SVG 未被改动。
  freeze diff --strict-cjk：rc=1，新增 CJK 107 字逐串裁定——净新增仅
  家具配对串「　简体中文正文　葡萄牙语讲解」每页 1 次（P1 另加徽章
  「简体中文正文　葡萄牙语讲解」）；其余含 CJK 的 added 串为同一核心
  文字重新分段（P1「拼假」、P3/P5/P7 教学段重排）。无新目标语正文，
  冻结零漂移（W52 同版同裁定 107 字）。
- p8 compare：CLEAN，150/150，missing=[] extra_count=0 uncertain=[]
  keydiff=[]（note-set 与核心相等，键三方一致）。
- occlusion_audit（selftest 通过）：0 flags，NEW vs core 0。
  boxtitle_check：62 titles、684 body lines，0 DEFECT / 0 OBSERVE /
  0 marginal。spill_sweep：39 boxes，0 SPILL（147 OBSERVE 为邻框文本）。
- .text.md 内部语义 grep（serif/sans 独立行、色值、字体名、saved,/
  exercises so far/TOTAL exercises/MODEL words/flow tag、SOP/proofread/
  lint/scratch）：0 命中；英文讲解残留 grep 0（Dec 17. 一项自校修复后）。
- cards 8 张逐张目检：无溢出/重叠/压页脚；CJK↔Latin 接缝（Notas 词注、
  栏头、P7 教学段、P8 简析）无粘连/豆腐块；7 图图注与图面相符、授权
  小字齐全；P4 赛程（含1月2日4场）、P6 图表（全部出发轮廓条+延伸段）
  核对。
- print PDF：raw 5,640,681 B → flate_to_jpeg q80 3,677,353 B →
  font_dedup 897,541 B（<1MB）。web PDF：webpdf raw 1,803,672 B →
  flate_to_jpeg q80 1,284,930 B → font_dedup 735,125 B。
- pdftotext：print = web 逐字节一致，各 52,594 B（>0，文字层合格）。
  pdfinfo：print/web 均 8 页，1462.5×2025pt。
- 渲染差（pdftoppm 72dpi，web vs print 逐页平均绝对差/255）：8 页
  均值 0.000406（≤0.0005）；逐页 P1 0.001609（大图降尺寸，与核心
  同类）、其余 ≤0.000439。q80 保留。
- P8 答案字号 13.3px = 9.975pt（≥9.75pt 下限）；答案末行 flow
  y=2521.8px（bottom 2560），页脚线 2596px，无侵入。
- 日期星期 date -d（Asia/Shanghai）复核：12-17 周四、12-21 周一、
  12-26 周六、12-28 周一、12-31 周四、2027-01-01 周五、01-02 周六、
  01-03 周日、01-04 周一、01-05 周二、02-06 周六，与版面一致。
- 四 SHA（sha256sum 实测）：
  - text 2026-w53-zh-cn-pt.text.md：fb2c0071771b70455067c9df0a0ec1bdea4902425396ac4ca214d2bab86631e4（53,263 B）
  - print Lucerna-VOL10-zh-cn-pt.pdf：ed1c914548d5bf5b63482364a4096c05801ba01bacda6e616277bd32f1625a9b（897,541 B）
  - web Lucerna-VOL10-zh-cn-pt-web.pdf：4d2ec951f1acccd9d5af4d167a46d32f36eb12e0176207d64e1f5e854a4622f2（735,125 B）
  - ABSTRACT.txt：5b080aa13379356883da0ba5b52b87662a916aa10c134e55873436197e28a582（483 B，葡语单行，无 ASCII 双引号）

## Proofread record

builder 自校一轮见 proofread-round1.md（含 4 项修复与保留项）。
未自认证 FINAL，待独立校对整轮零问题。

## 红线合规

不碰中国国内政治、不碰国际政治；简繁独立（未参考/转换繁體版）；
无编造数字、比分、来信；TO-FILL-1 至 TO-FILL-7 逐项字面标记
（带到期日）；读者面无内部结构标签。

## 渲染锁记录

锁：/home/hatch/workspace/weekly-git/tools/render.lock.d，原子 mkdir
claim + owner.txt（w53-zh-cn-pt builder + pid），只删自己建的锁，
绝不碰他人锁。首渲 available ≥500MB 内存门通过，渲染+压缩管线全程
持锁，完后只释放自有锁；自校修复后终渲 claim available 800MB，
同样只释放自有锁。中间件在 scratch-fanout-zh-cn-pt（QC 抽帧在 qc/
子目录，无 f 前缀名）。
