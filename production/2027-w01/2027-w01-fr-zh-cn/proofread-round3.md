FINAL — 独立校对 round3 2027-w01 fr-zh-cn VOL.11（整轮零问题）

## 范围与方法
- 读 brief-proofreader.md、SOP 全文、WEEKLY-KIT、SYNC-LOG、FIX-LOG、round1/2、trend-fr、w53-promises fr 条。
- text.md 全文逐版精读（P1–P8，150 题题面与全部答案简析逐题对原文复核）；8 张 cards 逐版看图。
- 核心源 content*/bslib4/svglib/run/dump_reg 与 core-fr cmp 逐一相同，差异只在 expl.py（+render.py PDF 名）。
## round2 修复复验
- P1 译注「une galette 国王饼，节日蛋糕。」同行，孤行句号消失（卡图目检）。
- P7 编辑说明「…并注明 不是读者来信。最佳《我的新年》…」句号回行内（卡图目检）。
- 同类全扫修项在位：P4「相近对手的比赛」、P8 注「新书7日星期四」「1月2日洛林打折季」。
- SVG 按基线分组行首中文标点扫描：0 处（余法语核心 :/? 行首为冻结核心原文，非本版缺陷）。
## 内容核验（无问题项）
- 法语正文/题面/答案键与核心一致；拼写重音性数变位无新问题；译注词均见于正文/同版栏目。
- 答案 1–150 编号连续、目录 p.2–p.8 与级别徽章对版；逐题复核无错位（含 35–37 否定、
  53–55/89–91 比较级、104/107/120/131 条件式、135–139 改写、145–149 对话、150 写作）。
- 讲解全简体中文、无他语讲解残留；繁体样本字扫描 0（仅简繁同形字）；未参 zh-tw。
- 徽章 P1「法语正文　简体中文讲解」可见；每版页脚配对 +「第n版／共8版」。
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
- boxtitle_check：49 titles / 390 body lines，0 DEFECT / 0 OBSERVE / 0 marginal。
- p8.py compare vs core：CLEAN，121/150 noted 两边相同，missing=[] extra=0，
  keydiff=[150]（写作键译文）；121/150 为 PRINT_NOTES 设计，裁决非缺陷。
- freeze.py diff core→本版：新增 CJK 2,733 字（简体讲解层）；删去为法语讲解层，
  新增 Latin 为重排答案键/术语，无核心正文丢失。
- pdftotext print=web 逐字节一致（48,451 B）；两 PDF 均 8 页、1462.5×2025 pt。
- pdffonts print+web：Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC +
  DejaVu Sans，均嵌入子集；无 TC/JP/KR 面，无错字形面。
- TO-FILL 9 处（text/print/web 各 9，与 KIT 清单逐处对上），设计内不阻塞，未填。
- ABSTRACT 单行简体、无 ASCII 双引号，主题/150 题/A2–B2/刊期齐全；web q90 已裁决非缺陷。
## 四 SHA 复算（与派单/KIT 一致）
- text 4b06556a536924eef00d4e5ab4b83f588e83a8a61afcb8688b9976cca358b68a / 48,400 B
- print 532968d02f275816a48d037b83991ee933cdfc7f0cf5592c99bf47a2ba3a6956 / 837,672 B
- web 77f7f37f1d78ea04c20f6d58ee9225e8801253d689aeac0233b2c6fbf529e4a9 / 738,224 B
- ABSTRACT 5e87a8609e04fc7b7bf53dae17279c39abe547545e152f8dba8a287261a9f7b1 / 370 B
- 核心 text 6eb8493913524116ccc57fabbe1cb657e86cc1b7fa3c4f67c5a034a3d42fdd11 复算一致。
未改任何文件（本报告除外），未 git，未发布。
