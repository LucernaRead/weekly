# Lucerna 简体中文周报 VOL.9 — WEEKLY-KIT（2026-w52-zh-cn-ru）

刊期：2026-12-21（周一）–2026-12-27（周日）。截稿基准：2026-12-14。
目标语：简体中文（核心 core-zh-cn 冻结）；讲解层：俄语（原生撰写）。
状态：builder 自校一轮完成（proofread-round1.md，含 takeover 2 处
修复），待独立校对；未 insert、未 commit、未 push。

## Spec

- 8 版，A2–B2，共 150 题全报连续编号，答案由登记表（REG）生成印于 P8。
  页分布：P1 10 / P2–P6 各 18 / P7 12 / P8 38。级别：A2 59 / B1 65 / B2 26。
  题型：完成句子 69、单选 49、词汇配对 20、完形单选 11、写作 1
  （范文 142 字，要求 120–180 字）。
- 头条「冰雪大世界第28届，12月16日开园」；本周词「数九」shǔjiǔ（P1）。
- 字体分层：核心简体中文走 Noto Serif/Sans CJK SC 面（TTC 索引 2，
  JP=0/KR=1/SC=2/TC=3）；俄语讲解 sans 层走 Noto Sans
  （svglib _D5_READER="ru"），serif 层西里尔路由 Noto Serif
  （Medium/Bold 量，与 fontconfig weight=100 解析一致），西里尔
  词距不塌陷；D1/D2 run 修复照核心。pdffonts 实测 print 为
  NotoSerifCJKsc / NotoSansCJKsc + NotoSerif-Medium + NotoSans
  (Medium/Bold) + Newsreader + UnifrakturMaguntia，web 为
  Lucerna 前缀同族；无 TC/JP/KR 面。
- 家具：刊头徽章「简体中文正文　俄语讲解 — ТЕКСТ НА
  УПРОЩЁННОМ КИТАЙСКОМ　ПОЯСНЕНИЯ НА РУССКОМ」；页脚
  「Lucerna　简体中文周报 VOL.9　简体中文正文　俄语讲解」+
  「Страница N из 8」；栏头中文栏名照核心未改、俄语副题
  （Жизнь / Культура / Спорт / Молодёжь / Глубокое чтение /
  Языковой фокус / Тест и ответы）；词注前缀「Пояснения｜」。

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
  （明确标注练习数据，俄语图注带「с 24 декабря по 328»限定）。
- P7 词语 A2/B1/B2（Q101–112）：冬至量词、越…越…/友好型、手搓与
  大结果；易错诊所、句式框、读者园地（编辑示例 + 披露）、本周金句、
  VOL.10 预告。
- P8 测验（Q113–150）：判断对错 8、大测验 10、完成句子 10、阅读 6、
  情景 3、写作 1；全部答案 + 俄语简析。

## 核心与事实口径（照核心 KIT，未新增事实）

核心 core-zh-cn 独立校对 round 4 整轮零问题（FINAL），四 SHA 复算一致：
text 61f6a388…（44,888 B）、print b2a6fdb3…（889,824 B）、
web df7ebce1…（739,621 B）、ABSTRACT a911424a…（307 B）。
关键事实：哈尔滨冰雪大世界第 28 届 12-16 10:00 开园，12-16 至 12-23
标准成人票 298 元，12-24 起 328 元（含 Q84/85/90 限定）；冬至
12-22 周二 04:50；vivo S70 3399 元起、12-18 开售。
键：Q2=16、Q4=328、Q7=C、Q9=B、Q113=A、Q116=A、Q121=A、Q122=B。
来源与口径见核心 WEEKLY-KIT.md 事实节。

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

## 翻译范围

只译讲解层：刊头徽章、栏头副题、Пояснения 词注、题干说明、P7 教学段/
易错诊所/句式框/金句俄语注、读者园地披露句、图注讲解部、图表俄语注、
页眉页脚家具、P8 答案标题与 150 条简析。核心层（简体正文、题面、选项、
范文、图表标签、键）逐字节不动。翻译表 map.json 296 条
（scratch-fanout-zh-cn-ru，build_map.py → map.json → apply_map.py
先核次数后写）；takeover 另修 2 处性别中性（见 proofread-round1.md）。

## Build 复现命令

```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-cn-ru
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py          # TOTAL 150，零警告
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py --textmd
# 渲染须持 render 锁 + 内存门（available ≥500MB），中间件放 scratch：
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py       # cards/*.png + Lucerna-VOL9-zh-cn-ru.pdf（raw，移 scratch）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw.pdf> <print-jpeg.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-jpeg.pdf> Lucerna-VOL9-zh-cn-ru.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw.pdf> <web-jpeg.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <web-jpeg.pdf> Lucerna-VOL9-zh-cn-ru-web.pdf
```

## Measurements（2026-12-15 takeover 实测）

- run.py：TOTAL 150（A2 59 / B1 65 / B2 26；P1 10 / P2–P6 各 18 /
  P7 12 / P8 38），零 FLOW OVERFLOW / HEAD TOO WIDE。
- freeze baseline：8/8 SVG 逐字节相同，核心 SVG 未被改动。
  freeze diff --strict-cjk：rc=1，新增 CJK 89 字逐串裁定——净新增仅
  家具配对串「　简体中文正文　俄语讲解」每页 1 次（P1 另加徽章同串，
  P1 共 12、其余各 11）；其余含 CJK 的 added/removed 串为同一核心文字
  重新分段。无新目标语正文（与 zh-cn-de 同裁定）。
- p8 compare：CLEAN，150/150，missing=[] extra=0 uncertain=[]
  keydiff=[]。
- occlusion_audit（selftest 通过）：0 flags。boxtitle_check：56 titles、
  641 body lines，0 DEFECT / 0 OBSERVE / 0 marginal。
  spill_sweep：36 boxes，0 SPILL（105 OBSERVE 为邻框文本）。
- cards 8 张逐张目检：无溢出/重叠/压页脚；西里尔词距正常
  （Пояснения 词注、栏头、P4 赛程注、P7 教学段、P8 简析无粘连/
  豆腐块）；7 图图注与图面相符、授权小字齐全。
- print PDF：raw 5,977,753 B → flate_to_jpeg q80 3,852,645 B →
  font_dedup 1,115,527 B。web PDF：webpdf raw 2,084,451 B →
  flate_to_jpeg q80 1,461,028 B → font_dedup 962,410 B。
- pdftotext：print = web 逐字节一致，各 52,896 B（>0，文字层合格）。
  pdfinfo：print/web 均 8 页，1462.5×2025pt。
- 渲染差（pdftoppm 72dpi，web vs print 逐页平均绝对差/255）：
  8 页均值 0.000470（≤0.0005）；逐页 P1 0.001861（大图降尺寸）、其余 ≤0.000396。q80 保留，未用 q85。
- P8 答案字号 13.3px = 9.975pt（≥9.75pt 下限）；答案末行 baseline
  y=2523.7px，页脚线 2596px，无侵入。
- 日期星期 date -d（Asia/Shanghai）复核：12-16 周三、12-18 周五、
  12-21 周一至 12-27 周日、12-22 周二、12-24 周四、12-25 周五、
  12-31 周四、2027-01-01 周五至 01-03 周日，与版面一致。
- 四 SHA（sha256sum 实测）：
  - text 2026-w52-zh-cn-ru.text.md：9426cc52bfe7fb39c40ea0445c5ad13b618f24ab0cb3b3b209ec0ded3a88c62c（53,862 B）
  - print Lucerna-VOL9-zh-cn-ru.pdf：602894f8cdd2c995ad649b135345ba3f460a60938bba03795a042160ca5906f9（1,115,527 B）
  - web Lucerna-VOL9-zh-cn-ru-web.pdf：1411b238bbf15fd6c78b76dbefebfb7d37c2e9e8689595b452c099b30941dbd2（962,410 B）
  - ABSTRACT.txt：927cb7407f9512634f0bf8223102028a57aaa7554995f8c6afb3d0c1cd85c3f3（902 B，俄语单行，无 ASCII 双引号）

## Proofread record

builder 自校一轮见 proofread-round1.md（含前任进度核验、takeover
2 处修复与保留项）。未自认证 FINAL，待独立校对。

## 红线合规

不碰中国国内政治、不碰国际政治；简繁独立（未参考/转换繁体版）；
无编造数字、比分、来信；TO-FILL-1 至 TO-FILL-9 逐项字面标记
（带到期日）；读者面无内部结构标签。

## 渲染锁记录

锁：/home/hatch/workspace/weekly-git/tools/render.lock.d，原子 mkdir
claim + owner.txt，只删自己建的锁，绝不碰他人锁。前任首渲等待
1193 秒抢到（available 868MB）完成一轮；改源后三轮重渲未抢到锁
被 restart drain 杀。takeover 首轮 driver 等待约 1 小时 49 分未
抢到即被 runtime restart 杀（render5.log 空、PDF 未动）；重起
driver（0.05ms 紧轮询）等待 4125 秒，期间两次抢到但 available
459/406MB <500MB 按门释放，2026-12-15 10:33 UTC 抢到
（available 736MB）整期重渲，渲染完只释放自有锁；中间件在
scratch-fanout-zh-cn-ru。
