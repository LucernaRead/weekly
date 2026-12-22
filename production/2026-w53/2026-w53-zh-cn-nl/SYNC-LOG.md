# SYNC-LOG — 2026-w53-zh-cn-nl

- 2026-12-21：自 core-zh-cn（独立复校 round6 FINAL，四 SHA 复算一致）
  拷版目录，翻译表 map.json 285 条 / 449 处替换（先副本逐条核次数
  后写，scratch-fanout-zh-cn-nl）只译讲解层为荷兰语，核心层逐字节
  不动；家具逐字取 tables.py furniture nl --target zh-cn。
- 已知核心注音缺陷 in-map 修正：P5 shàitu → shàitú（协调员裁定，
  核心与冻结中文未动）。
- 自校修复 4 项（HEAD TOO WIDE ×2、boxtitle DEFECT ×1、P1 badge
  蛾图遮挡 + 金句措辞），整期重渲染，见 proofread-round1.md。
- 终渲：render 锁 claim 2026-12-21T22:20:55Z（MemAvailable 877MB），
  渲染+压缩管线全程持锁，完后只释放自有锁。
- 状态：builder 自校完成，未 insert、未 commit、未 push，
  待独立校对；未自认证 FINAL。
