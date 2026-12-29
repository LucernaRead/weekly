NOT FINAL
# proofread-round2-independent — 2027-w01-zh-cn-de（VOL.11，简体中文×德语讲解）

独立校对全量（text.md 全文精读、与 core-zh-cn 逐行 diff、8 cards 目检、
150 题答案键/简析复核、事实日期核 trend 与 date -d、机械门独立重跑）。
核心层与机械门零问题；德语讲解层 7 项，逐条如下，修后须整轮重校。

## 问题清单（位置/原文/应为/证据）
1. P8 F 节：`Schreiben — keine einzige richtige Antwort.`
   应为 `nicht nur eine richtige Antwort` 类。现文义为「一个正确答案都没有」，
   与核心 `there is no single right answer`（不止一个正确答案）相反。
2. P5 右栏题：`Termine für Junge`。应为 `Termine für Jugendliche`/`Jugendtermine`。
   `Junge` 作名词复数指男孩，不指青年（核心 `Youth dates`）。
3. P4 Anm. 与 P8 答案 61/62：主场=`Heimhalle`、客场=`Auswärtshalle`。
   应为 `Heimspiel`/`Auswärtsspiel` 类。配对选项 b=自己城市的球场、
   c=去别人城市比赛，正文「主场热闹，客场安静」亦非指场馆建筑；
   `Auswärtshalle` 非德语常用词，教错词义。
4. P4 赛程注：`Paarungen laut amtlichem CBA-Spielplan.`
   应为 `Paarungen am amtlichen CBA-Spielplan zu prüfen` 类。核心为
   `Fixtures to be confirmed by the CBA official schedule`，trend 亦明
   对阵来源非官方、以官方为准；现文断言对阵出自官方赛程，强于证据。
5. P8 答案 41：`6. Feb., Neujahrstag.` 应加限定，如
   `Tag des chinesischen Neujahrs`。核心 `Lunar New Year's Day`（大年初一
   2月6日）；裸 `Neujahrstag` 德语默认指1月1日，误导。
6. P7 B2 栏：`Eins zieht an der Kasse ab, eins gibt später Geld zurück.`
   指代 der Rabatt / die Rückvergütung，代词性不一致；应为
   `Einer zieht … ab, die andere gibt … zurück` 类。
7. P2 词语卡与 P7 诊所：`kalt, nicht am kältesten` /
   `Kleine Kälte ist kalt, nicht am kältesten.`
   应为 `nicht die kälteste Zeit` 类（与 P8 答案 119 自身写法一致）；
   现文表语最高级用法不合德语习惯。

## 已核无误
- 四 SHA 复算与派单/KIT 一致：text ebc3864e…a9fc1e (50,010 B)；
  print 684c329f…ff8a9 (881,424 B)；web 9bf34ef5…f66 (719,099 B)；
  ABSTRACT fa92fc22…cb4 (455 B，德语单行、无 ASCII 双引号、含刊名/
  目标语/A2–B2/150 题与本期主题)。核心 text 9a90fed8…9fcc 复算一致。
- 核心简体冻结：freeze diff --strict-cjk 新增 CJK=0；繁体字抽查 0 命中，
  简繁独立、未互译。pdffonts print/web 仅 Noto Serif/Sans CJK SC 面 +
  Newsreader + UnifrakturMaguntia，无 TC/JP/KR；目检无错字形、断行违规。
- 答案：题号 1–150 连续（10/18×5/12/38），键与核心一致，p8 compare
  CLEAN 150/150 keydiff=[]；验算 200减30=15%、实付170/340、返利
  1/1.5/2/3/4%、4%−1%=3百分点、范文实测133字，均合。
- 日期 date -d (Asia/Shanghai)：01-04 Mon、01-05 Tue、01-07 Thu、
  01-08 Fri、01-09 Sat、01-10 Sun、01-14 Thu、01-15 Fri、01-20 Wed、
  02-05 Fri、02-06 Sat，与版面一致；事实与 trend-zh-cn.md 一致，
  推算项均标注、以12306/官方为准，红线无触碰。
- TO-FILL-1..7 在版共 8 处（含 P6 回指），到期日与 KIT 一致，
  按裁定不阻 FINAL，未预填编数；承诺（冰雪节头条、读者园地顺延
  VOL.12 并披露）兑现。
- 机械门重跑：occlusion_audit selftest OK、0 flags；boxtitle_check
  62 titles/642 body lines、0 DEFECT/0 OBSERVE/0 marginal；
  pdftotext print=web 逐字节一致各 49,361 B；pdfinfo 均 8 页
  1462.5×2025pt。8 cards 目检无溢出/重叠/压页脚，7 图图注相符、
  CC0 出处齐全。英文讲解残留扫描 0 命中。
- 除上列 7 项外，德语讲解（注释词均见于正文、目录/跨版引用/徽章/
  页脚 Seite n von 8）无误。未改任何文件（除本报告）、未发布。
