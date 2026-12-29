NOT FINAL — 独立校对 round2 2027-w01 fr-zh-cn VOL.11（2 项问题，均为 kinsoku 行首标点）

## 问题清单（逐条）
1. P1 译注框末行孤行句号：«une galette 国王饼，节日的蛋糕» 下一行只有 «。»
   （cards/p1-une.png 目检；svg/p1-une.svg y=1570 行首 «。»）。
   应为：句号随前行或缩短译注一字使 «蛋糕。» 同行。证据：brief §6 kinsoku 断行。
2. P7 LE COURRIER DES LECTEURS 编辑说明末段行首句号：
   «…不是读者来信» 换行后 «。最佳《我的新年》还在等真正的来信。»
   （cards/p7-langue.png 目检；svg/p7-langue.svg y=2209 行首 «。最佳…»）。
   应为：句号回上一行末（缩短前文或改标点）。证据：同上。
除此 2 项外整轮零问题；修后须整轮重校（SOP §8.4）。
## 范围与方法
- 读 brief-proofreader.md、SOP 全文、WEEKLY-KIT、SYNC-LOG、round1、trend-fr、w53-promises fr 条。
- text.md 全文逐版精读（P1–P8，含 150 题题面与全部答案简析逐题复核）；8 张 cards 逐版看图。
- 核心源 content*/bslib4/svglib/run 与 core-fr cmp 相同；render.py 仅 PDF 名不同，差异只在 expl.py。
## 内容核验（无问题项）
- 法语正文/题面/答案键与核心一致（源文件 identical）；拼写重音性数变位无新问题。
- 答案 1–150 编号连续、目录 p.2–p.8 与级别徽章对版；逐题对原文复核无错位
  （含 35–37 否定、53–55/89–91 比较级、104/107/120/131 条件式、135–139 改写、150 写作）。
- 讲解全简体中文、译注词均见于正文/同版栏目、无他语讲解残留；繁体样本字扫描 0
  （仅「面」简繁同形）；未参 zh-tw（KIT/SYNC 自述 + 文本无繁体特征）。
- 徽章 P1 «法语正文　简体中文讲解» 可见；每版页脚配对 + «第n版／共8版»。
- 日期星期 TZ=Europe/Paris date -d 复核：1/2 六、1/3 日、1/4 一…1/10 日、1/15 五、
  1/21 四、2/1 一、2/5 五、2/9 二、4/11 日、4/25 日、12/19 六，全对。
- 事实对 trend-fr 逐项对上（rentrée/soldes 五周至 2/9/Lorraine 1/2/Épiphanie/电影书目/
  Coupe 与 Champions Cup 赛程/游戏日期/预算与宪法委员会/民调样本 2059 与 1605）；
  W53 承诺兑现：rentrée、soldes 更正明示、Ligue 1 结果 TO-FILL、读者来信为编辑示例
  已披露并顺延 VOL.12，无虚构来信。
- 图片 4 张与图注/出处相符（Galeries Lafayette CC0 Joe deSousa、Serre Chevalier PD、
  galette CC0 Syced、Concarneau PD Paul Géniaux）；无溢出/重叠/压页脚/豆腐块。
## 机械门（自跑）
- occlusion_audit svg：selftest OK，0 flags。
- boxtitle_check：49 titles / 393 body lines，0 DEFECT / 0 OBSERVE / 0 marginal。
- p8.py compare vs core：CLEAN，121/150 noted 两边相同，missing=[] extra=0，
  keydiff=[150]（写作键译文）；121/150 为 PRINT_NOTES 设计，裁决非缺陷。
- freeze.py diff core→本版：新增 CJK 2,740 字（简体讲解层）；删去为法语讲解层，
  新增 Latin 为重排答案键/术语，无核心正文丢失。
- pdftotext print=web 逐字节一致（48,481 B）；两 PDF 均 8 页、1462.5×2025 pt。
- pdffonts print+web：Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC +
  DejaVu Sans，均嵌入子集；无 TC/JP/KR 面，无错字形面。
- TO-FILL 9 处（text/print/web 各 9，与 KIT 清单逐处对上），设计内不阻塞，未填。
- ABSTRACT 单行简体、无 ASCII 双引号，主题/150 题/A2–B2/刊期齐全。
## 四 SHA 复算（与派单/KIT 一致）
- text 8fbb5f134476c7f2a35109e5f0fdb784ba7fd292a92561a97150cef606a13362 / 48,425 B
- print 848c53d95158f854019d37702cf3a944b11a898a09429493a4456d33a8cba2fc / 837,687 B
- web f95d4cc67042ba5bbbc9df00b157fa35766eca33f3c0d6777700d83adf2719dc / 738,856 B
- ABSTRACT 5e87a8609e04fc7b7bf53dae17279c39abe547545e152f8dba8a287261a9f7b1 / 370 B
- 核心 text 6eb8493913524116ccc57fabbe1cb657e86cc1b7fa3c4f67c5a034a3d42fdd11 复算一致。
未改任何文件（本报告除外），未 git，未发布。
