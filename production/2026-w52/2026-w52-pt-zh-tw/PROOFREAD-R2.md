# PROOFREAD-R2 — 2026-w52-pt-zh-tw（独立校对）

NOT FINAL — 2 项问题（1 项冻结正文违规 + 1 项 text.md 首行）。

## 问题

1. **P8 阅读正文被译（冻结违规）**：C LEIA E RESPONDA 的 Marina 短文首两句印成繁中「Marina 住在 Recife。12月21日星期一，夏天第一天，她去了海灘。」，其后才接葡语「Na quinta, 24, ela fez a ceia…」。核心（core-pt content8.py / text.md）全文葡语：「Marina mora em Recife. Na segunda, 21, ela foi à praia no primeiro dia de verão. Na quinta, 24, …」；其余 pt 家族版（pt-en/pt-zh-cn/pt-ja 等）该短文亦全文葡语。成因疑似答案注 129/130 的同串替换波及正文（129/130 注本身正确）。应恢复正文首两句葡语原文，注 129/130 保持繁中。8 cards 目检 P8 同样可见，print/web/text.md 三处一致带此缺陷。
2. **text.md 首行标题**：首行仅「# 2026-w52-pt-zh-tw」（slug），不含刊名/VOL.9/主题。应改为含 A Lucerna／葡萄牙語週報 VOL.9／本期主题的标题行（其后 ## Capa 起正文不变）。

## 已核通过

- 四 SHA 复算与派单/KIT 一致：text 52,437B a711f7aa…0716；print 1,290,464B dd570b40…22d；web q85 905,789B 3f7b5627…e57；ABSTRACT 428B 6bb0216e…a7。ABSTRACT 繁中单行、无 ASCII 双引号，含刊名/學葡萄牙語/A2–B2/150 题。
- 葡语正文除问题 1 外逐字照核心（南半球夏日圣诞、夏至 12-21 周一 17h50 巴西利亚、圣诞 12-25 周五、连假三天）；日期星期 date -d 核：21一/24四/25五/26六/27日/29二/31四、1-1五、1-4一。
- 繁中讲解逐句对核心：限定保留（約/超過/預估/許多州/平均四份/不累積到下一期/免費不用買票）、feriado prolongado=連假、ano letivo=學年、gratuito=免費、aposta simples=基本單注（最小投注金額 R$ 6,00）；E VOCÊ 三版、P7 金句小注葡语为家族冻结惯例、预告 VOL.10 限定（29 德比/31 跨年与 22h 截止/1-1 11h 开奖/1-4 复课与转会窗）无误；数字/人称/时态（過去式/近未來/虛擬式未來）无误。简体-only 字扫描 0 命中。
- 150 题（10/18/18/18/18/18/12/38，A2 48/B1 71/B2 31，范文 86 词）；p8 compare CLEAN，noted 150/150、missing=[]、extra=0、keydiff=[]；答案逐题对题面/原文/图表复核（79+19=98、差 60 点、44.6/40.5、0.4%、76% 平均四份、1/50,063,860）。
- 机械门自跑：occlusion 0 flags（selftest 6 类触发）；boxtitle 20 titles/278 lines 0 DEFECT；spill 31 boxes 0 SPILL/73 OBSERVE；freeze diff 新增 CJK 3,216（繁中讲解层）。
- pdftotext print=web 逐字节一致（52,732B plain / 108,002B -layout），两 PDF 均 8 页 1462.5×2025pt，web 文字层在。
- pdffonts print/web：Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK **TC**，无 SC 面；8 cards 逐版目检无溢出/重叠/压页脚/豆腐块，右缘 ink 正常（SVG text max x 1845.2/1950），CJK↔Latin 交界无吃空格可见缺陷，图注与图相符、出处齐，盒标题齐。
- TO-FILL 2 处与核心/KIT 一致（P4 洲际杯决赛结果、P4 Liga Portugal 21/22/27 结果），无题依赖。

修问题 1–2 后须整轮重校（SOP §8.4），不得以本轮为 FINAL。
