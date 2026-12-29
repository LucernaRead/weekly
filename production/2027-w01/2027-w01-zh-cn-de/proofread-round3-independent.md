FINAL
# proofread-round3-independent — 2027-w01-zh-cn-de（VOL.11，简体中文×德语讲解）
独立全量校对（round2 修复后）：text.md 全文精读、与 core-zh-cn 逐行 diff、
8 cards 逐版目检、150 题答案键/简析复核、事实日期核 trend-zh-cn 与
date -d、机械门独立重跑。整轮零问题；TO-FILL 按设计不阻 FINAL。

## round2 七项修复逐项核实（旧文全版 0 残留）
1. P8 F：`nicht nur eine richtige Antwort`，义同核心，不再反义。
2. P5：`Jugendtermine`，不再误指男孩。
3. P4 Anm./词语卡、P8 答案61/62：`Heimspiel`/`Auswärtsspiel`。
4. P4 赛程注：`Paarungen am amtlichen CBA-Spielplan zu prüfen`，
   不再断言对阵出自官方赛程，与 trend 一致。
5. P8 答案41：`6. Feb., Tag des chinesischen Neujahrs`，不再误指1月1日。
6. P7 B2：`Einer zieht … die andere gibt … zurück`，代词性一致。
7. P2 词语卡、P7 诊所、P8 答案119：`nicht die kälteste Zeit` 三处一致。

## 全量核查无误
- 四 SHA 复算与派单/KIT 一致：text 668c3bd5…b76bd（50,050 B）；print
  fb193ad1…bbb90（881,235 B）；web 88893db1…5c1cd（718,904 B）；
  ABSTRACT fa92fc22…9cb4（455 B，德语单行、无 ASCII 双引号、含刊名/
  目标语/A2–B2/150 题与本期主题）。核心 text 9a90fed8…9fcc 复算一致。
- 核心冻结：与核心 diff 仅德语讲解层替换（及随之换行）；freeze diff
  --strict-cjk 新增 CJK=0，简繁独立、未互译。pdffonts print/web 仅
  Noto Serif/Sans CJK SC 面 + Newsreader + UnifrakturMaguntia，
  无 TC/JP/KR；目检无错字形、断行违规、CJK↔Latin 吃空格。
- 德语讲解全量：拼写/性数/变位/标点无误，注释词均见于正文，英文
  讲解残留扫描 0 命中；目录/跨版引用/级别徽章/页脚 Seite n von 8
  与版面一致。
- 答案：题号1–150连续（10/18×5/12/38），p8 compare CLEAN 150/150
  keydiff=[]；验算 200减30=15%、实付170/340、返利1/1.5/2/3/4%、
  4%−1%=3百分点、范文133字，均合。
- 日期 date -d（Asia/Shanghai）：01-04 Mon、01-05 Tue、01-07 Thu、
  01-08 Fri、01-09 Sat、01-10 Sun、01-14 Thu、01-15 Fri、01-20 Wed、
  02-05 Fri、02-06 Sat，与版面一致；事实与 trend-zh-cn.md 一致，
  推算项均标注、以12306/官方为准，红线无触碰。
- TO-FILL-1..7 在版共8处（含 P6 回指），到期日与 KIT 一致，未预填
  编数；承诺（冰雪节头条、读者园地顺延 VOL.12 并披露）兑现。
- 机械门重跑：occlusion_audit selftest OK、0 flags；boxtitle_check
  62 titles/643 body lines、0 DEFECT/0 OBSERVE/0 marginal；
  pdftotext print=web 逐字节一致各49,401 B；pdfinfo 均8页
  1462.5×2025pt。8 cards 目检无溢出/重叠/压页脚，7图图注相符、
  CC0 出处齐全。未改任何文件（除本报告）、未发布。
