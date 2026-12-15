# NOT FINAL — 独立校对第 1 轮（W52 es-nl，VOL.9）

整轮全量校对（渲染卡 8 版 + PDF + text.md 2,047 行逐句对冻结西语核心，
荷语限定/情态/截止/时态/人称/荷式数字、首行、KIT 实测、盒右缘）发现
2 类缺陷，均为缩短丢限定。修复后须整轮重校。

## 缺陷

1. **P7 金句 7 荷译丢「para presidir」限定（金句短串）**
   - 西语金句：「Para presidir en la primera votación hacen falta 176
     votos, la mayoría absoluta de 350.»（Pagina 6）
   - 现印荷译：「176 stemmen nodig in ronde 1: de absolute meerderheid
     van 350. (Pagina 6)」
   - 问题：176 票是「首轮当选主席」所需，荷译只说「ronde 1 需要 176
     票」，丢了 presidir（当选主席/voorzitter worden）这一限定，读者
     不知 176 票是干什么用的。核心中文译为「首轮当选主席需要 176
     票」，限定在。
   - 应为（示例）：「Om in ronde 1 voorzitter te worden zijn 176
     stemmen nodig: de absolute meerderheid van 350.」

2. **décimo 限定多处丢失：「per lot / een lot」代替「per tiende lot」**
   - 本版自己在 P1 讲解与答案 145 把 décimo 定为「tiende lot」
     （十分之一张），但金额/价格处多处只写 lot，按本版自己的术语
     lot = 整张，金额即错位（整张头奖为 400.000×10，整张价 200）：
     - P1 LOS PREMIOS：「400.000 — euros, El Gordo (hoofdprijs per
       lot)」西语为 por décimo；
     - P1 EL SORTEO EN CIFRAS：「20 — euros cuesta un décimo (een
       lot kost 20 euro)」；
     - P7 金句 1 荷译：「De hoofdprijs is 400.000 euro per lot.」
       西语为 por décimo；
     - P8 答案 3「Hoofdprijs per lot: 400.000 euro」、4「Een lot kost
       20 euro」、87「De eerste 40.000 euro per lot is
       belastingvrij」（西语 por décimo）、126「Een lot kost 20
       euro」、146「20 euro per lot」。
   - 应为：上述各处改「per tiende lot / een tiende lot kost 20 euro」
     （或统一用 décimo 并保留 tiende 限定），与 P1 讲解、答案 145
     一致。构建者 addendum 称已恢复 décimo 限定，实只恢复 2 处，
     以上各处未恢复。

## 已核无误（整轮其余部分）

- 四 SHA 复算与派单/KIT 一致：text
  3b9b2a14fde30f4acfae7b8ec8a0e78ee08e7516e23fa8a23476fcfb81dd4b59
  54,767B；print
  324ca3b8b765c41a4f66fcf0d4b7ed35ef8b2a10fe2bc95f21d4ae9ac1a04c91
  466,104B；web q80
  cb3cb2697602186492b50426024cb0b67fbad97fa73ee46732eec9e966e756c5
  282,922B；ABSTRACT
  5f1b1f935345d4bae0acb86fb4c162278d39a055a8ed9fc4a9c31b8b6f36c534
  289B（荷语单行、无 ASCII 双引号、含刊名/150 题/A2–B2）。
- TO-FILL 10 处，位置与核心一致；29-N 未填、无政党席位作官方结果，
  荷语注「Op 14 dec. was de proclamatie nog niet afgerond」与西语
  「al cierre… aún no estaba completada」一致。
- 情态未弱化：se plantea → overweegt ×4（P5 盒、答案 65/79/126），
  无一处写成确定将来。截止含界：tot en met（Plaza Mayor 31 dec.、
  Santa Llúcia wo 23 dec.、21–27 dec.、speelronde 17 19–21 dec.、
  winterstop 22 dec.–1 jan.、Vallecana inschrijven tot en met wo 23
  dec. 23.00 uur，答案 51）；uiterlijk op ma 22 maart 2027（答案
  95）；binnen vijf dagen na de constituering（答案 92，非时点）。
  alleen Catalonië en Balearen 限定在（答案 22）。
- 时态：ging op 6 november in première（过去）、zal kleding of
  accessoires geven（regalará 将来）、wordt getrokken（预定抽奖），
  无时态漂移。人称：指令全 jij/祈使（Lees/Vul in/Kies/Schrijf、
  Nu jij、En jij?），u/uw 零处。
- 荷式数字：小数逗号 8,6/42,7/70,4/24,6，千分点
  400.000/328.000/15.304/7.227；无 8.6% / 328,000 形式。时间
  9.00/21.00/23.00 uur 荷式点号。
- 日期星期 date -d（Europe/Madrid）复核：21 Mon–27 Sun、28 Mon、
  31 Thu、1月2 Sat、5 Tue、6 Wed、2027-03-22 Mon，荷语星期全对。
- 答案 150 逐题复核：编号 1–150 连续无缺重；计算复核 96 题
  125.000−(85.000×20%)=108.000 ✓、88 题 360.000×20%=72.000 ✓、
  176=350/2+1 ✓；keydiff=[137,138] 与派单一致（139/140 荷语题干、
  西语键不变）。金句 8/8 西语逐字、body+P7 各出现一次（checks.py
  PASS），页码标注对（缺陷 1、2 除外）。
- KIT 实测复核：scratch 副本重跑 run.py，TOTAL 150、A2 48/B1 74/
  B2 28、分页 10/18/18/18/18/18/12/38、题型计数、MODELO 89 词，
  与 KIT 一致；零 FLOW OVERFLOW / HEAD TOO WIDE；重建 SVG 8/8 与
  版目录逐字节一致。flow 末端 P1-headline 1743/1828、P1-quiz
  2491/2560、P8-keys 2471/2560 与 KIT 一致。
- 机械门自跑全绿：occlusion_audit selftest OK、0 flags、NEW vs
  core 0；boxtitle_check 47 titles/345 body lines/0 DEFECT/0
  OBSERVE/0 marginal；spill_sweep 38 boxes/0 SPILL；p8.py compare
  CLEAN missing=[] extra_count=0 keydiff=[137,138]；freeze.py diff
  新增 CJK 9（全 U+3000）、新增 Latin 492（荷语讲解层）；style_check
  rc=0（8 页、纸色 #fbfaf6、徽章 138 mismatch 0、CJK 可见 0、P8
  最小字 10.12pt）；pdf_edge_scan 8 页 0 TOUCH/0 NEAR（盒右缘无
  触边）；pdftotext print/web 逐字节一致 55,735B；checks.py PASS。
- 8 版渲染卡逐版目视 + P1 右上/P7 金句/P8 答案裁图：无溢出、重叠、
  压页脚；图注与图相符（Teatro Real 1890 版画、bombo 插图注
  「no una fotografía」、书时/天鹅羽笔公版注）；报头 La Lucerna
  VOL.9、徽章 TEKSTEN IN HET SPAANS / UITLEG IN HET NEDERLANDS、
  页脚 Pagina n van 8 ×8 全荷语；首行/栏目条无截断。

## Verdict

NOT FINAL：缺陷 2 类（P7 金句 7 丢 presidir 限定；décimo 限定
8 处丢失）。修复后整轮重校，零问题才可 FINAL。
