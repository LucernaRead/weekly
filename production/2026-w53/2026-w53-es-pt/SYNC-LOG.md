# SYNC-LOG — 2026-w53-es-pt

- 2026-12-22 构建：拷 core-es（FINAL，round6）到本目录，map.json
  281 条两阶段核次数替换讲解层为欧葡（家具/ABSTRACT 框架照
  W52 es-pt，VOL.9→VOL.10）。核心层逐字节不动；唯一 in-map 更正
  P8 note 148 la plaza → Puerta del Sol（已裁定）。
- 排版适配（只动讲解层）：P2/P4 gloss 与框内括注缩短消 FLOW
  OVERFLOW；8 处框题缩短过 boxtitle（Cinco chaves / Segunda,
  brincadeiras; quinta, uvas. / Quinta, dia 31 / Jovens / Três
  planos / Os números / Preços / A evitar）；刊头 spacing 11.5→1.0；
  P1 顶部中央行缩短消与日期行重叠。每次改后整期重跑 run.py，
  最终零警告后持渲染锁（available ≥500MB）渲染 print+web，
  flate_to_jpeg q80 压图。
- 全部门实测见 WEEKLY-KIT §7。TO-FILL 11 处与核心等值同序未预写。
- 未发布：不 insert、不 commit、不 push、不动 index.json。
  待独立校对；填数轮按 KIT §5 填 TO-FILL 后重跑全部门。
- 2026-12-22 round2 修复：独立校对 NOT FINAL 3 处照裁定改讲解层
  （P4 elite em duas vagas de partida、P8 注96 uma diferença de
  0,1 pontos … é normal、P2 a branca mais barata online），全书
  同类扫无新发现，note148 保持、la plaza 0 次。整期重渲（持锁、
  内存门 1564MB）、各门全重跑全过，8 卡目检。详见
  FIX-LOG-round2.md；KIT §7 已更新新 SHA。未发布，待新一轮
  独立校对。
