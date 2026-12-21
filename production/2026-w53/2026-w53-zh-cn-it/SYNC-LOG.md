# SYNC-LOG — 2026-w53-zh-cn-it

- 2026-12-21：自 core-zh-cn（独立复校 round6 FINAL，四 SHA 复算一致）
  拷版目录，翻译表 map.json 284 条 / 442 处替换（apply_map.py 先核
  次数后写，scratch-fanout-zh-cn-it）只译讲解层为意大利语，核心层
  逐字节不动。
- 自校修复 2 项（HEAD TOO WIDE ×6、occlusion LINEX ×1），整期
  重渲染，见 proofread-round1.md。
- 终渲：render 锁 claim 2026-12-21T19:10:26Z（MemAvailable 686MB），
  渲染+压缩管线全程持锁，完后只释放自有锁。
- 状态：builder 自校完成，未 insert、未 commit、未 push，
  待独立校对；未自认证 FINAL。
