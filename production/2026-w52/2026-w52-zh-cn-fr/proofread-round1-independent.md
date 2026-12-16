# FINAL — W52 zh-cn-fr 独立校对 round 1（整轮零问题）

对象：简体中文核心（core-zh-cn 冻结）+ 法语讲解层，VOL.9，8 版 150 题。
版目录无前任独立校对草稿（仅 builder proofread-round1.md）；本轮独立复验。

## 四 SHA（sha256sum 实测，与派单/KIT 一致）
- text b180c7181458… 46,562 B；print a9bb94ccf5f2… 887,472 B
- web q80 a9261b504ce9… 737,267 B；ABSTRACT ec0c0ec3212e… 619 B

## 法语讲解层（与核心 text 全量 diff 逐项核，557 行新增）
- 限定全保留：dès le 24 déc. / jusqu'au 23 déc.（298 含界、328 起）、
  plus de 500 millions、près de 70、selon le rapport / pas une
  statistique officielle、données d'exercice seulement、officiel(le)、
  cette année、sur le continent、en premier sur cette liste、
  35 jours en tout、au 10 déc.、dès 3 399 yuans（ABSTRACT）。
- 金句 8 条法语注、À toi de jouer / À toi、Et toi ?×5、接续短串
  （Dis-le/Essaie/Encore un/Plus d'exercice 等）均对核心，无核心外事实。
- tu 人称全版一致（tu/toi/ton/ta；vous/votre/vos 扫描 0，含 ABSTRACT、
  盒标题 Clinique des erreurs/Coin des lecteurs/Structure de la
  semaine、指令 Lis/Choisis/Écris/Vérifie/Fais）。
- 残留英文扫描 0（Photo:/CC0/CBA/vivo 等专名除外）；页眉法语副题齐
  （Vie/Culture/Sport/Jeunesse/Lecture approfondie/Focus langue/
  Test et corrigés），无英文 stub。
- 锚点：冰雪大世界 12-16 10 h 开园、298（16–23）/328（24 起）、
  冬至 12-22 周二、vivo S70 3399 元起 12-18 开售；date -d 星期全对；
  TO-FILL-1…9 各恰 1 次、到期日对 KIT；红线无中国国内/国际政治。

## 150 题与机械门（自跑）
- 键逐题核：p8 compare CLEAN，150/150，missing=[] extra=0
  uncertain=[] keydiff=[]（note-set 与核心相等）；text 键抽取比对
  keydiff=[]，编号 1–150 连续，简析限定（Q9/Q84/85/90/Q122 等）对正文。
- occlusion_audit selftest 通过、0 flags；boxtitle 56 titles/626 行
  0 DEFECT/0 OBSERVE/0 marginal；spill 36 boxes 0 SPILL（104 OBSERVE）。
- freeze diff --strict-cjk：新增 CJK 89 = 家具串「简体中文正文
  法语讲解」每页 11（P1 另徽章共 12），无新目标语正文，对 KIT。
- pdftotext print=web 逐字节同，各 45,877 B；pdfinfo 8 页
  1462.5×2025pt；pdffonts 仅 SC 面（NotoSerif/SansCJKsc +
  Newsreader + UnifrakturMaguntia；web Lucerna 前缀同集），无 TC/JP/KR。
- text.md 首行刊名/VOL.9/主题法语；ABSTRACT 法语单行、无 ASCII 双引号，
  含刊名/目标语/A2–B2/150 题/真实主题与票价含界。

## 8 卡逐张目检
徽章（P1 TEXTE EN CHINOIS SIMPLIFIÉ / NOTES EN FRANÇAIS）与页脚
（简体中文正文 法语讲解 + Page N sur 8）对图齐；无溢出/重叠/压页脚/
右缘触边；CJK↔Latin 交界无粘连（P7「快照 (un」文字层空格在、渲染
间距收窄，保留）；无孤标点；VOL.9/VOL.10 均不断行（读者园地披露
「aucune vraie lettre reçue au 14 déc. Reporté au VOL.10」整行）；
7 图图注与图面相符、授权小字齐。

结论：整轮零问题，FINAL。未 insert/commit/push。
