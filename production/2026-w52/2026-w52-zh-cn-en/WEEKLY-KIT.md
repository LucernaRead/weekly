# Lucerna 简体中文周报 VOL.9 — WEEKLY-KIT（2026-w52-zh-cn-en）

刊期：2026-12-21（周一）–2026-12-27（周日）。截稿基准：2026-12-14。
目标语：简体中文（核心 core-zh-cn 冻结）；讲解层：英语（核心形态版，
即核心自身的英语讲解层，逐项原生核验，零文字改动）。
状态：builder 自校一轮完成（proofread-round1.md），待独立校对；
未 insert、未 commit、未 push。未自认证 FINAL。

## Spec

- 8 版，A2–B2，共 150 题全报连续编号，答案由登记表（REG）生成印于 P8。
  页分布：P1 10 / P2–P6 各 18 / P7 12 / P8 38。级别：A2 59 / B1 65 / B2 26。
  题型：完成句子 69、单选 49、词汇配对 20、完形单选 11、写作 1
  （范文 142 字，要求 120–180 字）。
- 头条「冰雪大世界第28届，12月16日开园」；本周词：「数九」shǔjiǔ（P1）。
- CJK 字体分层：核心简体中文走 Noto Serif/Sans CJK SC 面（TTC 索引 2，
  JP=0/KR=1/SC=2/TC=3），英语讲解走 Newsreader；svglib.py 与核心逐字节
  相同（含 D1 前导空格与 D2 尾空格 run advance 修复）。pdffonts 实测
  print 为 NotoSerifCJKsc / NotoSansCJKsc + Newsreader +
  UnifrakturMaguntia，web 为 LucernaNotoSerifCJKSC /
  LucernaNotoSansCJKSC + LucernaNewsreader +
  LucernaUnifrakturMaguntia；无 TC/JP/KR 面。
- 家具：刊头徽章「简体中文正文　英语讲解 — SIMPLIFIED CHINESE TEXT
  EXPLANATIONS IN ENGLISH」；页脚「Lucerna　简体中文周报 VOL.9
  LUCERNA SIMPLIFIED CHINESE WEEKLY」+「第N版／共8版」；栏头中文栏名
  + 英语副题（Front page / Life / Culture / Sport / Youth / Deep read /
  Language focus / Test & keys）；词注前缀「Notes｜」。

## Contents

- P1 头版 A2（Q1–10）：冰雪大世界第 28 届头条、本周日历、目录、
  本周词「数九」、冬至小稿、快讯、闪电问答。
- P2 生活 A2→B1（Q11–28）：冬至到了：北饺子，南汤圆；平安夜送平安果；
  冬至词语卡。
- P3 文化 A2→B1（Q29–46）：贺岁档 35 天，国产片唱主角；跨年晚会先看
  官宣；星光大赏 TO-FILL-3。
- P4 体育 B1（Q47–64）：滑雪季正热，CBA 冬日赛程；本周赛程表；
  CBA/电竞 TO-FILL-5/6。
- P5 青年 B1（Q65–82）：十大流行语：手搓也是一种认真；游戏、新手机
  （vivo S70 3399 元起、12-18 开售）；考研考后 TO-FILL-7。
- P6 深读 B2（Q83–100）：冰雪经济：先算账，再出发；练习预算柱图
  （明确标注练习数据，英语图注带 328 yuan x 3 限定）。
- P7 词语 A2/B1/B2（Q101–112）：冬至量词、越…越…/友好型、手搓与
  大结果；易错诊所、句式框、读者园地（编辑示例 + 披露）、本周金句、
  VOL.10 预告。
- P8 测验（Q113–150）：判断对错 8、大测验 10、完成句子 10、阅读 6、
  情景 3、写作 1；全部答案 + 英语简析。

## 核心与事实口径（照核心 KIT，未新增事实）

核心 core-zh-cn 独立校对 round 4 整轮零问题（FINAL），四 SHA 复算一致：
text 61f6a388…（44,888 B）、print b2a6fdb3…（889,824 B）、
web df7ebce1…（739,621 B）、ABSTRACT a911424a…（307 B）。
关键事实：哈尔滨冰雪大世界第 28 届 12-16 10:00 开园，12-16 至 12-23
标准成人票 298 元，12-24 起 328 元（含 Q84/85/90 的 12月24日起限定）；
vivo S70 3399 元起、12-18 开售。键：Q2=16、Q4=328、Q7=C、Q9=B、
Q113=A、Q116=A、Q121=A、Q122=B。来源与口径见核心 WEEKLY-KIT.md 事实节。
红线：无中国国内政治、无国际政治（词扫 政治/选举/政府/主席/战争/外交
均 0）。

## TO-FILL（照核心 9 项，正文逐项字面标记，各恰出现 1 次）

1. TO-FILL-1（P1，到期 2026-12-28）：开园首日及 12-21 至 27 入园客流。
2. TO-FILL-2（P1，到期 2026-12-27）：《冰雪奇缘》主题区正式名称与开放状态。
3. TO-FILL-3（P3，到期 2026-12-21）：星光大赏 12-20 晚获奖名单与红毯看点。
4. TO-FILL-4（P3，到期 2026-12-28）：贺岁档截至 12-27 票房与观影人次。
5. TO-FILL-5（P4，到期 2026-12-28）：CBA 12-23 赛果、12-25 至 27 对阵/赛果。
6. TO-FILL-6（P4，到期 2026-12-21）：PMGC/PGC 冠军与中国战队名次。
7. TO-FILL-7（P5，到期 2026-12-21）：考研考后第一反应与考后安排。
8. TO-FILL-8（P3，到期 2026-12-31）：跨年晚会官宣嘉宾。
9. TO-FILL-9（P7，到期 2026-12-28）：真实读者来信与最佳 P8 作文
   （顺延 VOL.10，只有用户直接发送的真实来信才可刊登）。

## 图片授权（照核心，assets 逐字节拷自核心）

harbin.jpg CC0 / jiaozi.jpg CC0 / popcorn.jpg CC0 / ski.jpg Public
domain / phone.jpg CC0 / brush.jpg CC0 / writing.jpg CC0 /
lucerna-moth.svg 自有。逐张作者与尺寸见核心 KIT 图片表；Photo: 署名行
照核心惯例保留。

## 构建范围

核心形态版：讲解层即核心英语层，本版零文字改动。源文件与核心的差异
仅为输出路径重指向本版目录（content12/34/56/7/8.py 的 OUT、
render.py / dump_reg.py 的 BASE 与 text.md 文件名），逐文件 diff 核实；
8 张 SVG 与核心逐字节相同，text.md 与核心逐字节相同。

## Build 复现命令

```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-cn-en
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py          # TOTAL 150，零警告
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py --textmd
# 渲染须持 render 锁 + 内存门（available ≥500MB），中间件放 scratch：
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py       # cards/*.png + Lucerna-VOL9.pdf（raw，移 scratch）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw.pdf> <print-jpeg.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-jpeg.pdf> Lucerna-VOL9-zh-cn-en.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw.pdf> <web-jpeg.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <web-jpeg.pdf> Lucerna-VOL9-zh-cn-en-web.pdf
```

## Measurements（2026-12-14/15 takeover 实测）

- run.py：TOTAL 150（A2 59 / B1 65 / B2 26；P1 10 / P2–P6 各 18 /
  P7 12 / P8 38），零 FLOW OVERFLOW / HEAD TOO WIDE。
- freeze baseline（前任 takeover 复跑）：8/8 SVG 逐字节相同，核心 SVG
  未被改动。freeze diff --strict-cjk：8 页均 +0/−0 串，新增 CJK 0，
  新增 Latin 串 0。
- p8 compare：CLEAN，150/150，missing=[] extra=0 uncertain=[]
  keydiff=[]（note-set 与核心相等）。
- occlusion_audit（selftest 通过）：0 flags。boxtitle_check：56 titles、
  624 body lines，0 DEFECT / 0 OBSERVE / 0 marginal。
  spill_sweep：36 boxes，0 SPILL（100 OBSERVE 为邻框文本，与核心同）。
- cards 8 张逐张目检：无溢出/重叠/压页脚；CJK↔Latin 接缝（Notes 词注、
  栏头、P7 教学段、P8 简析）无粘连/豆腐块；7 图图注与图面相符、
  授权小字齐全；P1 开园/298/328、P5 vivo S70 3399、P8 键
  Q113 A / Q116 A / Q121 A / Q122 B 目视确认。
- print PDF：raw 5,750,108 B → flate_to_jpeg q80 3,625,000 B →
  font_dedup 889,824 B（<1MB）。web PDF：webpdf raw 1,855,356 B →
  flate_to_jpeg q80 1,231,933 B → font_dedup 739,616 B。
- pdftotext：print = web 逐字节一致，各 44,372 B（>0，文字层合格）。
  pdfinfo：print/web 均 8 页，1462.5×2025pt。
- 渲染差（pdftoppm 72dpi，web vs print 逐页平均绝对差/255）：8 页均值
  0.000426（≤0.0005）；逐页 P1 0.001861（大图降尺寸，与核心同值、
  核心 q80 已裁定）、其余 ≤0.000352。q80 保留，q85 未用（记此）。
- P8 答案字号 13.3px = 9.975pt（≥9.75pt 下限）；答案 flow 末行
  y=2475.7px（1950×2700 版面），页脚带 y>2580，无侵入。
- 日期星期 date -d（Asia/Shanghai）复核：12-16 周三、12-18 周五、
  12-21 周一、12-22 周二、12-23 周三、12-24 周四、12-25 周五、
  12-27 周日、12-31 周四、2027-01-01 周五、01-03 周日，与版面一致。
- 四 SHA（sha256sum 实测）：
  - text 2026-w52-zh-cn-en.text.md：61f6a388d6ebc04b072796e3debc39538646e8abb6cc327f7bcdaa8227f74bf7（44,888 B）
  - print Lucerna-VOL9-zh-cn-en.pdf：fd5f67fa822721bb3d857bfec4c7e901c0e57a825e73f529b28dd9f9fc6fbf98（889,824 B）
  - web Lucerna-VOL9-zh-cn-en-web.pdf：bef599b010c35c1e81c91f1162df588ecc3f020f04569556379f4bd406d860c9（739,616 B）
  - ABSTRACT.txt：a911424af79983f7823a471d2efd5f31f0b54bc874b00eeea0d7aca454dabd1a（307 B，英语单行，无 ASCII 双引号）

## Proofread record

builder 自校一轮见 proofread-round1.md（英语层逐页核对 + defect sweep）。
未自认证 FINAL，待独立校对。

## 红线合规

不碰中国国内政治、不碰国际政治；简繁独立（未参考/转换繁体版）；
无编造数字、比分、来信；TO-FILL-1 至 TO-FILL-9 逐项字面标记
（带到期日）；读者面无内部结构标签。

## 渲染锁记录

锁：/home/hatch/workspace/weekly-git/tools/render.lock.d，原子 mkdir
claim + owner.txt，只删自己建的锁，绝不碰他人锁。前任 driver 多轮
等待未抢到（restart drain）；takeover2 改 Python 0.005 秒紧轮询，
2026-12-15 00:53 UTC 抢到，available 1193MB ≥500MB，渲染完
01:02 UTC 只释放自有锁；中间件在 scratch-fanout-zh-cn-en。
