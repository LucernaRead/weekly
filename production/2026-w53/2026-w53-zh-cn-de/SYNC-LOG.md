# SYNC-LOG — 2026-w53-zh-cn-de

- 2026-12-21：自 core-zh-cn（独立复校 round6 FINAL，四 SHA 复算一致）
  拷版目录，翻译表 map.json 283 条 / 435 处替换（apply_map.py 先核
  次数后写，scratch-fanout-zh-cn-de）只译讲解层，核心层逐字节不动。
- 自校修复 4 项（HEAD TOO WIDE ×7、occlusion LINEX ×2、P8 Q125
  残留英文、P4 末段孤行），整期重渲染，见 proofread-round1.md。
- 终渲：render 锁 claim 2026-12-21T14:03:23Z（available 1606MB），
  渲染+压缩管线全程持锁，完后只释放自有锁。
- 状态：builder 自校完成，未 insert、未 commit、未 push，
  待独立校对；未自认证 FINAL。
