# SYNC-LOG — 2027-w01-zh-cn-ja

- 2026-12-28：自 core-zh-cn（FINAL text SHA 9a90fed8…，49,534 B）
  拷版构建。核心层逐字不动，只译英文讲解层为日语。
- svglib.py 移植 W53 zh-cn-ja 双 CJK 面版（SC 核心 / JP 读者，
  Method C markers，D1/D2 修复在内）；bslib4.py 家具日语化
  （注釈｜、页脚、页码、seg_title/mark_reader）。
- 翻译 map.json 352 条 / 449 处，两阶段计数核验后应用；
  定点修正：P8 漏译注 1 条、P1 gloss 缩短（FLOW OVERFLOW）、
  P8 D 标题缩短（HEAD TOO WIDE）、P6 框题缩短（boxtitle +21.8px）、
  交界 8 处（金句页码空格、一文、byline レベル A2）。
- TO-FILL 7 项/8 处原样保留，未填、未编数。
- 渲染持锁两轮（21:11:48Z / 21:27:00Z，available 1367/1423MB），
  中间件在 scratch-fanout-zh-cn-ja；核心旧 PDF 与核心校对文件
  移至 scratch core-copies，未删。
- 未 insert、未 commit、未 push，未动 index.json。
