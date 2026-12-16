# W52 zh-tw-es 独立校对 round3（全量，只读）

verdict: NOT FINAL（2 项）

范围：SOP 全文、仓 AGENTS、校对 brief、KIT/FIX-LOG/自校 round1/独立 round2；P1–P8 西语讲解层逐条对繁中冻结正文与核心英文讲解；150 题与 P8 键逐题对照；8 卡逐张目检；机械门自跑；四 SHA 亲算。前轮 6 条 （finalistas、Museo del Palacio×3、Billete/examen、afrontan、 barra de TRA、presupuestos habituales）均已修并在卡上就位。

## 问题清单

1. **ABSTRACT 香港假期误作「Navidad y día siguiente」** ABSTRACT.txt:1 印作 `Hong Kong (Navidad y día siguiente)`， 「día siguiente」=12月26日；正文为「聖誕節和聖誕節後第一個周日 兩個公眾假期」，即 25 日 + 27 日（週日），不是 26 日 Boxing Day。 核心英文 ABSTRACT 的 `Christmas and Boxing Day` 同样与正文矛盾， 西语版照译并具体化为次日。应为如 `Navidad y el primer domingo después de Navidad (27 dic.)`；改后 ABSTRACT SHA/字节须更新入 KIT。
2. **text.md 八个页眉导出 stub 为英文，非读者语** 2026-w52-zh-tw-es.text.md:3/544/1419/2350/3265/4118/4803/5370 依次 `## Page 1 — Front` … `## Page 8 — Test and keys`，与首行 西语标题及正文西语家具（Completar/Relacionar 等练习标签已西语） 不一致。应改西语 stub（如 `## Página 1 — Portada` 等）后重导出， 并更新 text SHA/字节入 KIT。

## 通过项（亲测）

- 四 SHA/字节与派单/KIT 全符：text babee933… 51,213B、print 7eee813d… 1,142,321B、web q80 4ce63585… 910,437B、ABSTRACT f13b649e… 599B；ABSTRACT 单行西语、无 ASCII 双引号（内容见问题1）。
- 150 题连续，页分布 10/18/18/18/18/18/12/38，A2 44/B1 74/B2 32， 单选键 A27/B29/C23（源码实测）；答案逐题无错键，计算重算全合 （500×2、10−3、45天、1.280−180、1.800×2、111−82、82+74、 111+139、9.000+19.000≈28.000）；范文 132 字。
- 机械门：checks PASS（SIMP_ONLY_HITS []）；occlusion 0 flags； boxtitle 46/0/0/0；spill 0 SPILL/158 OBSERVE；p8 CLEAN 150/150、missing[]、extra 0、keydiff[]；freeze added CJK 仅 西班牙語家具 36 字（P1×2、P2–P8×1），冻结繁中未动；TO-FILL 19 逐字同核心；map.json 实测 246 对，与 KIT 一致。
- PDF print/web 均 8 页 1462.5×2025pt，pdftotext -layout 逐字节 一致各 108,853B；pdffonts 仅 TC 面（NotoSerif/SansCJKtc、 LucernaNoto*TC），无 SC/JP；q80 diff KIT 记 print 0.000140/ web 0.000204 ≤0.0005，无 q85。
- 西语层：tú 全版一致（指令/框题/金句/ABSTRACT）；puente、NT$ 后置、 八強 clasificados、HBL cierre、66 primer solista japonés en el Taipei Dome、trenes extra、Asientos no numerados、bolsas sorpresa、banquete de Navidad、4,8 millones de visitas（人次）、 Papá Noel/WinterFest 范围、P7 Billete/examen 均合；截止 antes de las 17:00 两家分日正确；残留英文讲解除问题2外无。
- 日期星期 Asia/Taipei date -d 全核（20日/22二/24四/25五/26六/ 27日/31四、1/1五、1/3日）；来信披露中文层完整（编辑範例、无真实 来信、最佳作文未收到、VOL.10 预告含来信与最佳作文）；VOL.9/10 不断行（卡上目检）。
- 8 卡逐张目检：无溢出/重叠/压页脚，badge 与页脚线不压图，框题/ subline/指令右缘不触边，CJK↔Latin 交界无墨迹重叠，kinsoku 无 孤标点，五图图注与图相符。

结论：NOT FINAL，仅上列 2 项；修复后须重导出 text/ABSTRACT、 更新 KIT SHA，并从头整轮复验。
