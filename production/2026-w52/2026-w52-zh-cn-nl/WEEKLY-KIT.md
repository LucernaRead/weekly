# Lucerna 简体中文周报 VOL.9 — WEEKLY-KIT（2026-w52-zh-cn-nl）

刊期：2026-12-21（周一）–2026-12-27（周日）。截稿基准：2026-12-14。
目标语：简体中文（核心 core-zh-cn 冻结）；讲解层：荷兰语（原生重写，
人称一致 je/jij）。
状态：builder 自校一轮完成（proofread-round1.md），待独立校对；
未 insert、未 commit、未 push。未自认证 FINAL。

## Spec

- 8 版，A2–B2，共 150 题全报连续编号，答案由登记表（REG）生成印于 P8。
  页分布：P1 10 / P2–P6 各 18 / P7 12 / P8 38。级别：A2 59 / B1 65 / B2 26。
  题型：完成句子 69、单选 49、词汇配对 20、完形单选 11、写作 1
  （范文 142 字，要求 120–180 字）。
- 头条「冰雪大世界第28届，12月16日开园」；本周词：「数九」shǔjiǔ（P1）。
- CJK 字体分层：核心简体中文走 Noto Serif/Sans CJK SC 面（TTC 索引 2，
  JP=0/KR=1/SC=2/TC=3），荷语讲解走 Newsreader；svglib.py 与核心逐字节
  相同（含 D1 前导空格与 D2 尾空格 run advance 修复）。pdffonts 实测
  print 为 NotoSerifCJKsc / NotoSansCJKsc + Newsreader +
  UnifrakturMaguntia，web 为 LucernaNotoSerifCJKSC /
  LucernaNotoSansCJKSC + LucernaNewsreader +
  LucernaUnifrakturMaguntia；无 TC/JP/KR 面。
- 家具：刊头徽章「简体中文正文　荷兰语讲解 — TEKST IN HET
  VEREENVOUDIGD CHINEES　UITLEG IN HET NEDERLANDS」；页脚「Lucerna
  简体中文周报 VOL.9　简体中文正文　荷兰语讲解」+「Pagina N van 8」；
  栏头中文栏名 + 荷语副题（Voorpagina / Leven / Cultuur / Sport /
  Jeugd / Verdieping / Taalfocus / Toets en antwoorden）；词注前缀
  「Notities｜」。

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
  （明确标注练习数据，荷语图注带 vanaf 24 december 限定）。
- P7 词语 A2/B1/B2（Q101–112）：冬至量词、越…越…/友好型、手搓与
  大结果；易错诊所、句式框、读者园地（编辑示例 + 披露）、本周金句、
  VOL.10 预告。
- P8 测验（Q113–150）：判断对错 8、大测验 10、完成句子 10、阅读 6、
  情景 3、写作 1；全部答案 + 荷语简析。

## 核心与事实口径（照核心 KIT，未新增事实）

核心 core-zh-cn 四 SHA 复算一致：text 61f6a388…（44,888 B）、
print b2a6fdb3…（889,824 B）、web df7ebce1…（739,621 B）、
ABSTRACT a911424a…（307 B）。
关键事实：哈尔滨冰雪大世界第 28 届 12-16 10:00 开园，12-16 至 12-23
标准成人票 298 元，12-24 起 328 元；vivo S70 3399 元起、12-18 开售。
键：Q2=16、Q4=328、Q7=C、Q9=B、Q113=A、Q116=A、Q121=A、Q122=B。
来源与口径见核心 WEEKLY-KIT.md 事实节。
红线：无中国国内政治、无国际政治。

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
domain（图注荷语 Publiek domein）/ phone.jpg CC0 / brush.jpg CC0 /
writing.jpg CC0 / lucerna-moth.svg 自有。逐张作者与尺寸见核心 KIT
图片表；Foto: 署名行荷语化。

## 构建范围

拷核心到版目录，map.json（290 条）字面替换只译讲解层；核心层逐字节
不动。bslib4.py 仅页脚配对串/页码/Notities 前缀三处家具改动。

## Build 复现命令

```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-cn-nl
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py          # TOTAL 150，零警告
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py --textmd
# 渲染须持 render 锁 + 内存门（available ≥500MB），中间件放 scratch：
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py       # cards/*.png + Lucerna-VOL9-zh-cn-nl.pdf（raw，移 scratch）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw.pdf> <print-jpeg.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-jpeg.pdf> Lucerna-VOL9-zh-cn-nl.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw.pdf> <web-jpeg.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <web-jpeg.pdf> Lucerna-VOL9-zh-cn-nl-web.pdf
```

## Measurements（2026-12-15 takeover 实测）

- run.py：TOTAL 150（A2 59 / B1 65 / B2 26；P1 10 / P2–P6 各 18 /
  P7 12 / P8 38），零 FLOW OVERFLOW / HEAD TOO WIDE。
- freeze baseline（前任）：8/8 SVG 逐字节相同，核心 SVG 未被改动。
  freeze diff --strict-cjk：rc=1，新增 CJK 98 字逐串裁定——净新增仅
  家具配对串「　简体中文正文　荷兰语讲解」每页 1 次（P1 另加徽章同串，
  P1 净增 14、其余各 12）；无新目标语正文。
- p8 compare：CLEAN，150/150，missing=[] extra_count=0 uncertain=[]
  keydiff=[]（note-set 与核心相等）。
- occlusion_audit（selftest 通过）：0 flags。boxtitle_check：56 titles、
  630 body lines，0 DEFECT / 0 OBSERVE / 0 marginal。
  spill_sweep：36 boxes，0 SPILL（100 OBSERVE 为邻框文本）。
- cards 8 张逐张目检：无溢出/重叠/压页脚；CJK↔Latin 接缝（Notities
  词注、栏头、P7 教学段、P8 简析）无粘连/豆腐块；7 图图注与图面相符、
  授权小字齐全；P1 开园/298/328、P5 vivo S70 3399、P8 键
  Q113 A / Q116 A / Q121 A / Q122 B 目视确认。
- print PDF：raw 5,749,885 B → flate_to_jpeg q80 3,624,777 B →
  font_dedup 886,659 B（<1MB）。web PDF：webpdf raw 1,858,535 B →
  flate_to_jpeg q80 1,235,112 B → font_dedup 736,452 B。
- pdftotext：print = web 逐字节一致，各 45,260 B（>0，文字层合格）。
  pdfinfo：print/web 均 8 页，1462.5×2025pt。
- 渲染差（pdftoppm 72dpi，web vs print 逐页平均绝对差/255）：8 页均值
  0.000426（≤0.0005）；逐页 P1 0.001861（大图降尺寸，与核心同值）、
  P2 0.000223、P3 0.000352、P4 0.000220、P5 0.000200、P6 0.000002、
  P7 0.000276、P8 0.000275。q80 保留。
- P8 答案字号 13.3px = 9.975pt（≥9.75pt 下限）；答案 flow 末行
  y=2491.1px（1950×2700 版面），页脚带 y>2580，无侵入。
- 日期星期 date -d（Asia/Shanghai）复核：12-16 周三、12-18 周五、
  12-21 周一、12-22 周二、12-23 周三、12-24 周四、12-25 周五、
  12-27 周日、12-31 周四、2027-01-01 周五、01-03 周日，与版面一致。
- 四 SHA（sha256sum 实测）：
  - text 2026-w52-zh-cn-nl.text.md：116f6691da3ed3a5057727c049d1fdd2c648d208079f29645c96ca16b836b20a（45,894 B）
  - print Lucerna-VOL9-zh-cn-nl.pdf：7453de5c3b4c6b44f79864bb805fe90a94706b98cf692ee3ed066dad24c615cc（886,659 B）
  - web Lucerna-VOL9-zh-cn-nl-web.pdf：289e5657e389808d8fef951d75e0bcd67464b55ff827bb82f9a87527f0e34436（736,452 B）
  - ABSTRACT.txt：31b7dd41c16e8e8a9437d7c248f1591bd4493503d2a6423a4f5b5aa000d47312（655 B，荷语单行，无 ASCII 双引号）

## Proofread record

builder 自校一轮见 proofread-round1.md（荷语层全量精读 + 机械门）。
未自认证 FINAL，待独立校对。

## 红线合规

不碰中国国内政治、不碰国际政治；简繁独立（未参考/转换繁体版）；
无编造数字、比分、来信；TO-FILL-1 至 TO-FILL-9 逐项字面标记
（带到期日）；读者面无内部结构标签。

## 渲染锁记录

锁：/home/hatch/workspace/weekly-git/tools/render.lock.d，原子 mkdir
claim + owner.txt，只删自己建的锁，绝不碰他人锁。前任多轮等待未抢到
（restart drain）；takeover 10:12 UTC 抢到但 available 482MB 未过
内存门，释放重排；11:40 UTC 再抢到，available 936MB ≥500MB，渲染
cards + print/web 全链。11:52 UTC 锁被另一 agent 接管（owner 变更）
时我方仅剩 web font_dedup 尾段；为防驱动 finally 误删他人 owner，
止停驱动父进程、子进程完成 web PDF，未动他人锁。中间件在
scratch-fanout-zh-cn-nl。
