# NOT FINAL — 独立校对 round 2，2027-w01-pt-zh-cn（6 处问题，均为 kinsoku 行首标点）

## 问题清单（位置/原文/应为/证据）
1. P3 译注框末行：«presépio — 耶稣诞生场景模型»后「。」独占下一行行首
   （cards/p3-cultura.png 目检；svg/p3-cultura.svg x=556.5 y=1298.4 行首「。」）。
   应为：句号随前行（缩短译注一字或调整断行）。
2. P3 图注第二行行首逗号：「…12月24日至1月6日 / ，各团体带着音乐和歌词走访人家。」
   （svg/p3-cultura.svg x=989 y=889.7）。应为：逗号随前行。
3. P7 B1 桥第二行行首顿号：「…pretérito perfeito：eliminou / 、fechou、diplomou…」
   （svg/p7-lingua.svg x=538.5 y=722.7）。应为：顿号随前行。
4. P7 B2 桥第二、三行行首冒号：「…将来虚拟式 / ：abrir、vencer、for、tiver。crase 表示时刻 / ：«às 20h15»。"
   （svg/p7-lingua.svg x=989 y=690.0、y=719.8，共2处）。应为：冒号随前行。
5. P8 H 节桥：「开放题（没有唯一答案）；范文共80词，见下 / 。」句号独占行首
   （svg/p8-avaliacao.svg x=1439.5 y=561.3）。应为：句号随前行。
证据：brief §6「CJK 版加查断行 kinsoku」；同周 fr-zh-cn round2 同类问题判 NOT FINAL。
修法提示：改讲解层措辞长度/断行后整版重渲染，再全量重校一轮。

## 其余全项通过（零其他问题）
- 全文精读：葡语核心层与 core-pt 一致（diff 删除行仅讲解层/家具/图注；核心 text
  4cbf72c8…f71d 与派单一致）；讲解层简体中文原生、未参 zh-tw（繁体样本扫描 0），
  5 处译注｜共25词条均带中文释义且词真实见于正文；无残留葡语讲解（Nota/Página
  仅核心事实框与跨版引用）；徽章 P1 可见、页脚每版「正文葡萄牙语　讲解简体中文」。
- 答案 1–150 逐题复核全对，编号连续、级别徽章与目录页码一致；算术验算：
  51,79−48,21=3,58、和=100；122/1621≈7,5%；35,95→12,99 约 −63,9%（印 −63%）；
  范文实数 80 词。TO-FILL 14 处与 KIT 清单逐项一致（设计内，不阻塞）。
- 事实/日期：与 trend-pt.md 及核心 round3 FINAL 一致；date -d 复核 2027-01-04 周一
  至 01-10 周日、11/18 周一、12 周二、19 周二、23 周六、25 周一、29 周五、
  2月1日周一、3月19日周五、2026-12-29 周二、12-31 周四、2027-01-01 周五，全对。
  VOL.10 读者来信承诺顺延 VOL.12 已在 P7 明示；下期预告与正文一致。
- 8 版逐版看图：无溢出/重叠/压页脚/豆腐；6 图与图注、出处相符；除上列 kinsoku 外
  CJK↔Latin 交界无吃空格。
- 机械门自跑：occlusion_audit 0 flags（自检6/6、NEW vs core 0）；boxtitle 20 题
  0 DEFECT；spill 31 框 0 SPILL；p8 compare CLEAN 150/150 missing=[] extra=0
  keydiff=[]；freeze diff 新增 CJK 2,851 字=讲解层、删除长行仅 P1 图注（已译）；
  pdftotext print=web=49,760B 逐字节一致、TO-FILL 14；pdffonts 双 PDF 均 SC-only
  （Noto Sans/Serif CJK SC，无 TC/JP/KR 面）；双 PDF 均 8 页。
- 四 SHA 自算与 KIT 一致：text 49,284B 9b7f1d93…b9b11c；print 898,536B
  75fcb7e9…473fe；web 709,724B 0f76618c…f1953；ABSTRACT 456B c3d02724…5854
  （简体单行、无 ASCII 双引号，含 VOL.11/A2–B2/150题/真实主题）。
- 未改任何文件（本报告除外）、未发布、未 git。
