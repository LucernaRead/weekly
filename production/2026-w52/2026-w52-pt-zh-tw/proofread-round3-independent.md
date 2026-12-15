FINAL — 2026-w52-pt-zh-tw 独立校对整轮零问题（SOP §8.4）。

## 四 SHA 复核（亲自复算，与 KIT 一致）
- text 52,519B ef076977bf594289cdd021b9d2d8cfe0e67b6d5fa1c6f56c138f2eb0af6bcba8
- print 1,290,412B e25b7b0b05b4b3157ae4d0a4fa705272a9522a62cfc447e03ae52c9854987e0c
  （派单串少「4fa」三字、仅 61 位，系派单笔误；实盘与 KIT 全串一致，非版本缺陷。）
- web q80 891,415B 6ac942346de0a1de7e369674671ae4aa4cdb7963091f4f36e18f89714768f81f
- ABSTRACT 428B 6bb0216e77824b1703be49457ad50bbb8346954a871fcfc0898364114a0b4aa7
  繁中单行、无 ASCII 双引号，含刊名/學葡萄牙語/A2–B2/150 题，事实与本期一致。

## 修复点与同类扫
- P8 Marina 篇章全文葡语（卡面+text.md+双 PDF 一致），注 129/130 繁中；text.md 首行
  「# A Lucerna 葡萄牙語週報 VOL.9 — 穿拖鞋的聖誕節…」刊名/VOL/主题齐，## Capa..Avaliação
  e respostas 八页题与 box 标题齐、无残留 slug 行。
- 同类扫：核心↔本版 text.md 全量 diff 逐行核，葡语正文/题面/键/金句/预告冻结无 CJK 泄漏
  （残留葡语讲解仅 P7 金句小注家族惯例与练习定义项）；讲解残留串 Vamos praticar/Nota —/
  Leia o texto 等 0。

## 全量核查（零问题）
- 繁体层：pdffonts print/web 均 Newsreader+UnifrakturMaguntia+Noto Sans/Serif CJK TC，
  无 SC/JP/KR 面；CJK 字表逐字目检简体残留 0，人称全版「你」一致（您/妳 0）；
  CJK↔Latin 接缝、断行无行首闭合标点/孤右括，VOL.10 不断行。
- 讲解逐句对核心：限定保留（約/超過/預估/許多州/平均四份/不累積到下一期/免費不用買票/
  到 2 月為止/到 3 月 2 日為止），feriado prolongado 連假、ano letivo 學年、gratuito 免費、
  aposta simples 基本單注（最小投注金額 R$ 6,00）；E VOCÊ 三处、金句 8 条、VOL.10 预告
  （29 德比/31 跨年与 22h 截止/1-1 11h 开奖/1-4 复课与转会窗）、读者来信披露
  （範例非真信、真信与 VOL.8 佳作未到、承諾延到 VOL.10）完整，无核心外事实、时态情态不弱化强化。
- 日期星期 date -d 核：12-21 一（夏始 17h50 巴西利亚）、24 四、25 五、26 六、27 日、
  29 二、31 四、1-1 五、1-4 一，及 12-2/6/9/16/17/18、11-29 均符；88 天含首尾
  （10-22→1-17）、连假三天、79+19=98、差 60 点、44.6/40.5、0.4%、76% 平均四份、
  1/50,063,860 验算无误。
- 150 题逐题对题面/原文/图表（10/18/18/18/18/18/12/38，范文 86 词）；TO-FILL 2 与核心
  逐字同（P4 洲际杯决赛、Liga Portugal 21/22/27），无题依赖。

## 门禁摘要（自跑）
- occlusion_audit 0 flags（selftest 6 类触发）；boxtitle 20 titles/278 lines 0 DEFECT；
  spill 31 boxes 0 SPILL/73 OBSERVE；p8 compare CLEAN noted 150/150 missing=[] extra=0
  keydiff=[]（note-set 相等）；freeze diff 新增 CJK 3,195（繁中讲解层）。
- pdftotext print=web 逐字节一致（52,731B plain / 107,985B -layout），双 PDF 均 8 页
  1462.5×2025pt，web 文字层在。
- 8 卡逐版目检：badge 葡萄牙語正文/繁體中文講解 P1+每页页脚可见，无溢出/重叠/压图压脚/
  豆腐块，框右缘不触边，图注与图相符、出处齐。

结论：FINAL，可交付（本轮未 insert/commit/push，未改任何文件，仅写本报告）。
