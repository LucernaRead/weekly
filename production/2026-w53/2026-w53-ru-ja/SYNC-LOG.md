# SYNC-LOG — 2026-w53-ru-ja

- 核心：production/2026-w53/core-ru（proofread-round4-independent.md 首行
  FINAL，整轮独立复校零问题）。核心四 SHA 与核心 KIT 一致（见 WEEKLY-KIT.md）。
- 做法：拷核心真源至本版目录，翻译 map（scratch map.json，352 条/546 处，
  两阶段 count 核数后写盘）只译讲解层；俄语正文/题干/keys/match/范文/
  golden 引文/TO-FILL 逐字节保留（#150 label 除外）。
- 家具承袭 W52 ru-ja 同槽位（VOL.9→10）；CJK 面 SC→JP 分层
  （svglib _jp_index + Noto Serif/Sans CJK JP），kinsoku 移植进 svglib。
- fix1（scratch fix1.py，count 断言）：缩 5 框题、缩 P7 披露、7 条 P8 注改
  俄语词首形。未用 append_answers.py；单进程只建本版。
- 渲染锁：原子 mkdir render.lock.d，owner
  "ru-ja-builder 2026-12-22T03:43:12Z"，avail 581MB 抢锁、569MB 渲染、
  751MB webpdf，锁内 render.py + webpdf.py，owner 读回核验后只删自己锁。
  锁外 print jpeg_passthrough（A4 150PPI）→ font_dedup，web flate q80。
- 未发布：未 insert、未 commit、未 push、未动 index.json、未做 git 操作。
  待独立校对。
