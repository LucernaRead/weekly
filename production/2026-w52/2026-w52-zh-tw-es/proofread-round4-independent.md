# W52 zh-tw-es 独立校对 round4（全量，只读）

verdict: FINAL（整轮零问题）

范围：SOP 全文、仓 AGENTS、校对 brief、KIT/FIX-LOG/自校 round1/独立 round2–3；
P1–P8 西语讲解层逐条对繁中冻结正文与核心英文讲解；150 题与 P8 键逐题对照；
8 卡逐张目检；机械门自跑；四 SHA 亲算。前轮 2 项已修且复验无误：
ABSTRACT 香港假期作 `Navidad y el primer domingo después de Navidad, 27 dic.`
（25+27，非 26/Boxing Day，全版 `día siguiente`/`Boxing` 零命中）；
text.md 八页眉 stub 全西语（Página 1 — Portada … Página 8 — Prueba y claves，
与印刷栏目名一致，英文 stub 零命中）。print/web 未重渲、SHA 与 round3 相同，
与源时序相符（源 Dec 14、卡/PDF Dec 15），无陈旧。

## 通过项（亲测）

- 四 SHA/字节与派单/KIT 全符：text 36a62ca3… 51,259B、print 7eee813d…
  1,142,321B、web q80 4ce63585… 910,437B、ABSTRACT 090a29d4… 631B；
  ABSTRACT 单行西语、无 ASCII 双引号，含刊名/VOL.9/繁中/A2–B2/150 题；
  text.md 首行 `# Lucerna — Semanario en chino tradicional, VOL.9`。
- 150 题连续无缺重，A2 44/B1 74/B2 32，单选键 A27/B29/C23（text 实测），
  页分布与 KIT 同；答案逐题无错键，计算重算全合（500×2、10−3、45 天、
  1.280−180、1.800×2、111−82、82+74、111+139、9.000+19.000≈28.000）；
  范文 132 字。map.json 实测 246 对，与 KIT 一致。
- 机械门自跑：checks PASS（SIMP_ONLY_HITS []，无简体字形）；occlusion 0 flags
  （阳性对照触发）；boxtitle 46/0/0/0；spill 0 SPILL/158 OBSERVE；
  p8 CLEAN 150/150、missing[]、extra 0、keydiff[]；freeze diff 新增 CJK
  仅西班牙語家具 36 字（P1×2、P2–P8×1），冻结繁中未动、无同串替换漏入；
  TO-FILL SVG/text 各 19，与核心逐字同（P2×2、P3×1、P4×13、P5×3）。
- PDF print/web 均 8 页 1462.5×2025pt，pdftotext -layout 逐字节一致各
  108,853B，文字层非空；pdffonts 仅 TC 面（NotoSerif/SansCJKtc、
  LucernaNoto*TC），无 SC/JP；q80 压图 diff KIT 记 print 0.000140 /
  web 0.000204 ≤0.0005，无 q85（scratch 旧 raw 为修复前版，不作比对基准）。
- 西语层：tú 全版一致（指令/框题/金句/ABSTRACT，无 usted/vosotros）；
  puente、NT$ 后置、Museo del Palacio×3、八強 clasificados、HBL cierre
  非决赛、66 primer solista japonés en el Taipei Dome、trenes extra、
  台铁 TRA、官方 cifras oficiales、Asientos no numerados、banquete de
  Navidad、Dune parte tres、bolsas sorpresa、全/半马 9.000/19.000、
  Papá Noel 23–27/WinterFest 至 1:30 范围、4,8 millones de visitas（人次）、
  P7 Billete/examen 涵盖订票+考试，均合核心；截止 antes de las 17:00
  两家分日（23 T-Cat/22 7-ELEVEN）正确；金句/And-you/teaser/答案注缩略
  与核心同等、未丢新限定；残留英文讲解零（专名/出处除外）。
- 日期星期 Asia/Taipei date -d 全核（20 日/22 二/24 四/25 五/26 六/27 日/
  31 四、1/1 五、1/3 日）；来信披露完整（编辑範例、无真实来信、最佳作文
  未收到、VOL.10 刊登+新主题跨年）；VOL.9/VOL.10 不断行。
- 8 卡逐张目检：无溢出/重叠/压页脚，badge 与页脚线不压图，框题/subline/
  指令右缘不触边，CJK↔Latin 交界无墨迹重叠或负间隙，kinsoku 无孤标点，
  五图图注与图相符、图注西语出处齐。

结论：FINAL。未 insert/commit/push。
