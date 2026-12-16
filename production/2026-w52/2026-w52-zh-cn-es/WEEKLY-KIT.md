# Lucerna 简体中文周报 VOL.9 — WEEKLY-KIT（2026-w52-zh-cn-es）

刊期：2026-12-21（周一）–2026-12-27（周日）。截稿基准：2026-12-14。
目标语：简体中文（核心 core-zh-cn 冻结）；讲解层：西班牙语（原生撰写）。
状态：builder 自校一轮（proofread-round1.md）完成，整期已渲染；
未 insert、未 commit、未 push。未自认证 FINAL，待独立校对。

## Spec

- 8 版，A2–B2，共 150 题全报连续编号，答案由登记表（REG）生成印于 P8。
  页分布：P1 10 / P2–P6 各 18 / P7 12 / P8 38。级别：A2 59 / B1 65 / B2 26。
  题型：完成句子 69、单选 49、词汇配对 20、完形单选 11、写作 1
  （范文 142 字，要求 120–180 字）。
- 头条「冰雪大世界第28届，12月16日开园」；本周词「数九」shǔjiǔ（P1）。
- CJK 字体分层：核心简体中文走 Noto Serif/Sans CJK SC 面（TTC 索引 2，
  JP=0/KR=1/SC=2/TC=3），西语讲解走 Newsreader；svglib.py 与核心逐字节
  相同（含 D1 前导空格与 D2 尾空格 run advance 修复）。pdffonts 实测
  print 为 NotoSerifCJKsc / NotoSansCJKsc + Newsreader +
  UnifrakturMaguntia，web 为 LucernaNotoSerifCJKSC /
  LucernaNotoSansCJKSC + LucernaNewsreader +
  LucernaUnifrakturMaguntia；无 TC/JP/KR 面。
- 家具：刊头徽章「简体中文正文　西班牙语讲解 — TEXTOS EN CHINO
  SIMPLIFICADO　EXPLICACIONES EN ESPAÑOL」；页脚全西语
  「Lucerna　SEMANARIO CHINO SIMPLIFICADO VOL.9　TEXTO EN CHINO
  SIMPLIFICADO　EXPLICACIONES EN ESPAÑOL」+「Página N de 8」
  （与前任 checks 设计一致，待独立校对裁定）；栏头中文栏名照核心未改、
  西语副题（Vida / Cultura / Deporte / Juventud / Lectura profunda /
  Lengua / Test y respuestas）；词注前缀「Notas｜」；全版 tú 称呼。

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
  （明确标注练习数据，西语图注带「desde el 24 dic.」限定）。
- P7 词语 A2/B1/B2（Q101–112）：冬至量词、越…越…/友好型、手搓与
  大结果；易错诊所、句式框、读者园地（编辑示例 + 披露）、本周金句、
  VOL.10 预告。
- P8 测验（Q113–150）：判断对错 8、大测验 10、完成句子 10、阅读 6、
  情景 3、写作 1；全部答案 + 西语简析。

## 核心与事实口径（照核心 KIT，未新增事实）

核心 core-zh-cn 独立校对 round 4 整轮零问题（FINAL），四 SHA 复算一致：
text 61f6a388…（44,888 B）、print b2a6fdb3…（889,824 B）、
web df7ebce1…（739,621 B）、ABSTRACT a911424a…（307 B）。
关键事实：哈尔滨冰雪大世界第 28 届 12-16 10:00 开园，12-16 至 12-23
标准成人票 298 元，12-24 起 328 元（含 Q84/85/90 限定）；冬至 12-22
04:50；vivo S70 3399 元起、12-18 开售。键：Q2=16、Q4=328、Q7=C、
Q9=B、Q113=A、Q116=A、Q121=A、Q122=B。来源与口径见核心
WEEKLY-KIT.md 事实节。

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
lucerna-moth.svg 自有。逐张作者与尺寸见核心 KIT 图片表；7 图注已译
西语（Foto: …；Dominio público）。

## 翻译范围

只译讲解层：刊头徽章、栏头副题、Notas 词注、题干说明、P7 教学段/
易错诊所/句式框/金句西语注、读者园地披露句、图注讲解部、图表西语注、
页眉页脚家具、P8 答案标题与 150 条简析。核心层（简体正文、题面、选项、
范文、图表标签、键）逐字节不动。翻译表 map.json 301 条 / 443 处替换
（scratch-fanout-zh-cn-es，apply_map.py 先核次数后写）；takeover 修复
见 FIX-LOG.md（F1 盒题缩短、F2 三处西语限定）。

## Build 复现命令

```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-cn-es
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py          # TOTAL 150，零警告
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py --textmd
# 渲染须持 render 锁 + 内存门（available ≥500MB），中间件放 scratch：
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py       # cards/*.png + Lucerna-VOL9-zh-cn-es.pdf（raw，移 scratch）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw.pdf> <print-jpeg.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-jpeg.pdf> Lucerna-VOL9-zh-cn-es.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw.pdf> <web-jpeg.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <web-jpeg.pdf> Lucerna-VOL9-zh-cn-es-web.pdf
```

## Measurements（2026-12-15 takeover 实测）

- run.py：TOTAL 150（A2 59 / B1 65 / B2 26；P1 10 / P2–P6 各 18 /
  P7 12 / P8 38），零 FLOW OVERFLOW / HEAD TOO WIDE。
- freeze baseline：8/8 SVG 逐字节相同，核心 SVG 未被改动。
  freeze diff：新增 CJK 仅徽章「西班牙」各 1 + 每页全角空格 1
  （TOTAL added CJK 11），无新目标语正文；checks.py CJK 新增仅
  {西,班,牙}，ENGSCAN 23 词 0 命中，TO-FILL-1..9 各 1 次。
- p8 compare：CLEAN，150/150，missing=[] extra=[] uncertain=[]
  keydiff=[]（note-set 与核心相等）。
- occlusion_audit（selftest 通过）：0 flags。boxtitle_check：56 titles、
  628 body lines，0 DEFECT / 0 OBSERVE / 0 marginal。
  spill_sweep：36 boxes，0 SPILL（100 OBSERVE 为邻框文本）。
- cards 8 张逐张目检：无溢出/重叠/压页脚；CJK↔Latin 接缝（Notas
  词注、栏头、P7 教学段、P8 简析）无粘连/豆腐块；7 图图注与图面相符、
  授权小字齐全。
- print PDF：raw 5,741,311 B → flate_to_jpeg q80 3,616,203 B →
  font_dedup 893,088 B（<1MB）。web PDF：webpdf raw 1,849,674 B →
  flate_to_jpeg q80 1,226,251 B → font_dedup 742,894 B。
- pdftotext：print = web 逐字节一致，各 46,016 B（>0，文字层合格）。
  pdfinfo：print/web 均 8 页，1462.5×2025pt。
- 渲染差（pdftoppm 72dpi，web vs print 逐页平均绝对差/255）：8 页均值
  0.000426（≤0.0005）；逐页 P1 0.001861（大图降尺寸）、其余 ≤0.000352。
  q80 保留，未用 q85。
- P8 答案字号 13.3px = 9.975pt（≥9.75pt 下限）；答案末行 baseline
  y=2523.7px，页脚文字 y=2624px，无侵入。
- 日期星期 date -d（Asia/Shanghai）复核：12-16 周三、12-18 周五、
  12-21 周一至 12-27 周日、12-22 周二、12-24 周四、12-25 周五、
  12-31 周四、2027-01-01 周五至 01-03 周日，与版面一致。
- 四 SHA（sha256sum 实测）：
  - text 2026-w52-zh-cn-es.text.md：792617834f9161548f21b59d738b4a0215b0bda95ca0a3d3ec1a7ef083ae2b67（46,557 B）
  - print Lucerna-VOL9-zh-cn-es.pdf：0329806cb851449155d933fb800e7fcb313cc122667a57730bd510df5bf5c7ee（893,088 B）
  - web Lucerna-VOL9-zh-cn-es-web.pdf：91310b10bfdc7ca5d8222b887a09028271c597f7b9f8ab9c6609d998b286eac8（742,894 B）
  - ABSTRACT.txt：79902742e871d79e85da703fe12e15fffdec6e33e872756a833f6dab12630a20（369 B，西语单行，无 ASCII 双引号）

## Proofread record

builder/takeover 自校一轮见 proofread-round1.md（含 takeover 核验、
F1/F2 修复与保留项：页脚全西语待独立校对裁定）。未自认证 FINAL，
待独立校对整轮零问题。

## 红线合规

不碰中国国内政治、不碰国际政治；简繁独立（未参考/转换繁体版）；
无编造数字、比分、来信；TO-FILL-1 至 TO-FILL-9 逐项字面标记
（带到期日）；读者面无内部结构标签。

## 渲染锁记录

锁：/home/hatch/workspace/weekly-git/tools/render.lock.d，原子 mkdir
claim + owner.txt，只删自己建的锁，绝不碰他人锁。前任多次因内存门
（available 463–468MB <500MB）释放重试并被 restart drain 杀；本轮
takeover 紧轮询约 2 小时 47 分（多轮 driver 超时/重起），2026-12-15
16:05:48 UTC 抢到，available 743MB ≥500MB，渲染完只释放自有锁；
中间件在 scratch-fanout-zh-cn-es。
