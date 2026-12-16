# FINAL — 2026-w52-zh-cn-pt 独立校对 round 2（修复后整轮复校）

独立校对员（新派、怀疑视角，只读，未改版、未 insert/commit/push）。
整轮全量复校零问题，判 FINAL。

## 四 SHA 复核（sha256sum + wc -c 实测，与派单/KIT 一致）

- text 46,986 B cf476b41a89776f36ca5edddf1440a28b32086425f25396a20016b9ced09453d
- print 895,404 B c184979332be8c1979aeb36efd4cc213e0fa36fb39782edf0b04a36b8b7636b2
- web q80 745,174 B df0dd07e56543ddfc28c998c3dc6d8bf2ea603aef6629de3fd12b7243636d6de
- ABSTRACT 385 B d47575dfb0f3f384f25077790ba121fee800c1bc337f212d0f88d9359b28e1ed

## 修复点与同类全版扫

- P7 诊所注已为 `Abriu a 16 de dezembro; 328 yuans desde 24 de dezembro.`
  （content7.py 与卡面一致），月份限定恢复。
- 全部数字/日期葡语串逐条对核心：328 各处均带 24 de dezembro
  （Q4/Q9/Q122、P6 图注、诊所），298 até 23 de dezembro inclusive、
  截至12月10日、quase 70、mais de、feriado oficial/China continental、
  segundo o relatório/número do relatório、dados de exercício 非真实
  价格、35 dias de 27 de novembro a 31 de dezembro、1 a 3 de janeiro
  três dias sem dia de compensação，限定无一丢失；金句 8 条、E tu? 5 处、
  Próxima semana (VOL.10) 短串逐条对核心，无添事实、无弱化强化。

## 全量核查无误

- 8 卡逐张目检：badge/页脚不压图、框右缘不触边、无溢出/重叠/豆腐块；
  CJK↔Latin 接缝、断行无孤字行首标点；7 图与图注相符、Photo 署名齐。
- 葡语：欧洲葡语一致（telemóveis/estância/bilheteira/equipa/Pequim/
  afluência/secção/desporto），巴西形式词扫 0；人称 tu 全版一致
  （E tu?/comes/ofereces/queres/esquiaste/fizeste/teu/tua、祈使
  Lê/Completa/Escreve/Memoriza，指令标签 Completar/Relacionar 照
  W51 先例），无 você；ABSTRACT 葡语单行、tu 口径、无 ASCII 双引号，
  含 VOL.9、21–27 dezembro 2026、A2–B2、150 exercícios 与真实主题。
- 简体层：pdffonts print NotoSerif/SansCJKsc、web Lucerna…CJKSC，
  无 TC/JP/KR 面；繁体字形词扫 0；assets 与核心逐字节相同。
- 核心冻结：哈尔滨 12-16 10:00 开园、298 元至 12-23、328 元自 12-24、
  vivo S70 3399 元起 12-18 开售，版面/简析一致；红线词扫
  政治/选举/政府/战争/外交 = 0。TO-FILL-1 至 9 各恰 1 次、与核心
  逐字同行、带到期日；读者来信披露完整（示例信/未收到/顺延 VOL.10
  不取消），VOL.10 不断行。
- 150 题：130 ex + 5 组配对，编号连续，级别 A2 59/B1 65/B2 26、
  页分布 P1 10、P2–P6 各 18、P7 12、P8 38 与 KIT 一致；键
  Q2=16、Q4=328、Q7=C、Q9=B、Q113=A、Q116=A、Q121=A、Q122=B
  复核无误；算术 328×3=984、358×3=1074、差 90、合计 3284、
  125÷2=62,5、240−125=115 均对。text.md 首行刊名/VOL.9/主题正确，
  8 节标题齐、无残留行。日期星期 date -d（Asia/Shanghai）全对。

## 机械门（自跑，tools/venv）

- freeze diff：新增 CJK 107 全为页脚/徽章家具重复，新增 Latin 521，
  与 KIT 一致。p8 compare --total 150：CLEAN，150/150 noted，
  missing=[] extra=0 uncertain=[] keydiff=[]。
- occlusion_audit（selftest 通过，--core）：0 flags，NEW 0。
  boxtitle_check：56 titles、629 body，0 DEFECT/OBSERVE/marginal。
  spill_sweep：36 boxes，0 SPILL（101 OBSERVE 为邻框文本）。
- pdftotext print = web 逐字节一致，各 46,305 B；pdfinfo 两版均
  8 页 1462.5×2025pt。渲染差自测（72dpi 灰度均值）0.000398，
  与 KIT 0.000426 同量级、≤0.0005。

## Verdict

FINAL：整轮零问题。
