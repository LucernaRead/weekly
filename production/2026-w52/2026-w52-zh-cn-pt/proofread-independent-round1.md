# NOT FINAL — 2026-w52-zh-cn-pt 独立校对 round 1

独立校对员（新派、怀疑视角，只读，未改版）。对象四 SHA 与派单一致，
复算无误：text f314133f57da78d916ae1fc1d9884876e74d6ca05e4e913a2229e60398d0045b
（46,974 B）、print 134ee6e7f68db77ab48f08a874004073f36e3e1c5d8ca5b4c39a0b7a081a550d
（895,397 B）、web e52e0c3d8817661fa6b1632dfd8b5cc62be99fafc11b7630a7da16096c23f15a
（745,164 B）、ABSTRACT d47575dfb0f3f384f25077790ba121fee800c1bc337f212d0f88d9359b28e1ed
（385 B）。

## 问题清单（1 项）

1. **P7 易错诊所第 3 条葡语注缩短丢限定**（content7.py，卡 p7 右栏）：
   现文 `Abriu a 16 de dezembro; 328 yuans desde 24.`
   核心英文注为 "It opened Dec 16; 328 yuan from Dec 24."，中文纠正句为
   「12月16日10时开园，24日起票价328元。」葡语把月份丢掉后只剩裸数字
   `desde 24`：葡语日期省略须作 `desde o dia 24`，裸 `desde 24` 不成
   日期短语，且紧跟 `328 yuans` 可误读为价格「从 24（元）起」。
   应为 `Abriu a 16 de dezembro; 328 yuans desde 24 de dezembro.`
   （或 `a partir de 24 de dezembro`，与全版 Q4/Q9/Q122 及 P6 图注
   口径一致）。其余各处 328 限定均完整，唯此一处缩短丢限定。

## 已核无误（全量）

- **8 卡目检**：P1–P8 逐张看图，无溢出、重叠、压页脚、豆腐块；
  CJK↔Latin 接缝无粘连；7 图图面与图注相符、Photo 署名齐全
  （harbin/jiaozi/popcorn/ski/phone/brush/writing，授权照核心）。
- **葡语逐句对简中/核心讲解层**：P1–P8 家具、Notas 词注、侧栏、
  E tu?、P7 三栏教学段/诊所/句式框/读者园地、金句 8 条短串、预告、
  P8 全部简析逐条对核心。限定保留：法定假日=feriado oficial（大陆=
  China continental）、12月24日起=a partir de 24 de dezembro、
  298 至 12-23 inclusive、截至12月10日=até 10 de dezembro、
  近70部=quase 70、破/超=mais de、报告口径=segundo o relatório/
  número do relatório 非官方统计、练习数据=dados de exercício 非真实
  价格。金句 8 条与本期文章对应页码无误，葡语短串无添事实。
  欧葡一致（telemóveis/estância/bilheteira/equipa/Pequim/afluência/
  secção），无巴西形式（词扫 você/celular/tela/ônibus/equipe 等 0）；
  人称 tu 全版一致（E tu?/comes/ofereces/queres/esquiaste/fizeste/
  teu/tua/祈使 Lê/Completa/Escreve），无 você。残留英文仅 Level、
  Photo: 署名与专名，照 W51 先例。
- **简中冻结**：哈尔滨 12-16 10:00 开园、298 元至 12-23、328 元自
  12-24、vivo S70 3399 元起 12-18 开售，版面与简析一致；text.md
  首行标题行正确；assets 8 文件与 core-zh-cn 逐字节相同（sha256
  逐张对过）；TO-FILL-1 至 9 各恰出现 1 次、带到期日，与 KIT 清单
  一致。红线词扫 政治/选举/政府/战争/外交 = 0。
- **150 题逐题**：130 个 ex 调用 + 5 组配对（各 4 题）= 150，编号
  连续；与核心逐题比对级别/题型/键/题干零差异（程序 AST 对照）；
  级别 A2 59 / B1 65 / B2 26、页分布 P1 10、P2–P6 各 18、P7 12、
  P8 38 与 KIT 一致。键抽核 Q2=16、Q4=328、Q7=C、Q9=B、Q113=A、
  Q116=A、Q121=A、Q122=B 与派单一致；算术复核 328×3=984、
  358×3=1074、差 90、预算合计 984+1200+600+200+300=3284、
  125÷2=62.5、240−125=115 均对。P8 note-set 150/150。
- **ABSTRACT**：葡语单行（385 B，1 个换行符结尾），无 ASCII 双引号；
  含 VOL.9、21–27 dezembro 2026、A2–B2、150 exercícios 及本期真实
  主题，无模板套词、无新事实。
- **KIT 实测抽验**：四 SHA、pdftotext 46,293 B、答案字号 13.3px
  =9.975pt、级别/页分布、TO-FILL 清单均与实测一致。
- **日期星期** date -d（Asia/Shanghai）：12-16 周三、12-18 周五、
  12-21 周一、12-22 周二、12-23 周三、12-24 周四、12-25 周五、
  12-27 周日、12-31 周四、2027-01-01 周五、01-03 周日，与版面一致。

## 机械门（自跑，tools/venv）

- freeze diff（core-zh-cn → 本版）：新增 CJK 107 字，逐字全为页脚/
  徽章家具「简体中文正文　葡萄牙语讲解」逐页重复（含全角空格），
  无新增正文 CJK；新增 Latin 串 520 为葡语讲解层。与 KIT 一致。
- p8 compare --total 150：CLEAN，core 150 noted / edition 150 noted，
  missing=[] extra_count=0 uncertain=[] keydiff=[]。
- occlusion_audit（selftest 通过，--core 对照）：0 flags，NEW 0。
- boxtitle_check：56 titles、629 body lines，0 DEFECT / 0 OBSERVE /
  0 marginal。spill_sweep：36 boxes，0 SPILL（101 OBSERVE 为邻框文本）。
- pdftotext print = web 逐字节一致，各 46,293 B（>0）；pdfinfo 两版
  均 8 页 1462.5×2025pt。pdffonts：print NotoSerifCJKsc /
  NotoSansCJKsc + Newsreader16pt + UnifrakturMaguntia，web
  LucernaNotoSerifCJKSC / LucernaNotoSansCJKSC + LucernaNewsreader +
  LucernaUnifrakturMaguntia；无 TC/JP/KR 面，SC 双层字体正确。

## Verdict

NOT FINAL：仅上列 1 项（P7 诊所葡语注丢月份限定）。修后重渲染并
整轮复校。
