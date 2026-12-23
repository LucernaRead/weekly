# FIX-LOG — W49 es-it

## 2026-12-23 修复轮（独立校对 proof-es-it.md FAIL，5 项）

修法（只改讲解/排版层，西语冻结层与答案键未动）：

1. P8 答案 2 注（content12.py 练习 2 注记）：「Seggi chiusi alle 20:00
   (Peninsula)」→「(Penisola)」。
2. P8 答案 85 注（content56.py 练习 85 注记）：「Senza maggioranza bisogna
   pactar」→「Senza maggioranza bisogna fare un patto」（按校对报告建议的
   意语 fare un patto）。
3. P8 答案 135 注（content8.py）：「Soggetto + verbo + oggetto」→
   「Tempo all'inizio, verbo secondo, soggetto dopo」（与 133/134 口径一致；
   la jornada 15 为主语）。
4. P7 Marta 示例信（content7.py）：全角括号 （ejemplo, escrito por la
   redacción）→ 半角括号 (ejemplo, escrito por la redacción)。
5. P1「LA SEMANA EN CIFRAS」框（content12.py）：「en el 29-N(38,7 milioni
   di elettori)」括号前补空格 →「en el 29-N (38,7 milioni di elettori)」。

重渲染：渲染锁协议（owner.txt 原子创建＋读回 pid 9954，验本人后释放；
等活锁 8768 释放后取锁），渲染前可用内存 992 MB、render 前 803 MB
（≥500 MB 门）；run.py / render.py 分开进程、单版单进程，整期重渲。

门禁（2026-12-23 实测，日志在 hidden_files/w49/scratch-es-it/fix-*.log）：

- run.py exit 0，FLOW OVERFLOW / HEAD TOO WIDE 0 条；TOTAL 150
  （A2 47 / B1 75 / B2 28；分版 10/18/18/18/18/18/12/38）；MODELO 99 词。
- occlusion_audit.py：自检 OK，0 flags。
- p8.py extract：noted set = 150 of 150；compare 对核心：CLEAN，
  missing=[] extra=0，keydiff=[137, 138]（E 组西→it 合法改向）。
- print/web 文字层：pdftotext -layout 两版均 103,758 字节、7,636 词，
  词级多重集 diff 双向均为 0；web 414,694 字节 <7 MB，文字层 45,481 字节。
- P8 最小字号：print/web 均 10.125 pt（各 406 spans，≥9.75 pt 下限）；
  print/web 均 8 页 1462.5×2025 pt。
- text.md 重新导出（extract_text.py，SVG 生产源）：45,067 字节、1,477 行；
  5 处修复在 text.md/SVG 中逐项核到，旧串（Peninsula / bisogna pactar /
  全角括号 / 29-N(38）为 0；TO-FILL 在 print/web/text.md 均为 0。
- 8 版渲染图（cards/*.png）逐版目视：无溢出、无重叠、无压页脚、无豆腐块；
  P1 cifras 空格、P7 半角括号、P8 答案 2/85/135 注在图上可见正确。

新哈希（实测，KIT §7 已同步更新）：

- print `La-Lucerna-VOL6-es-it.pdf`：1,546,002 字节，
  SHA-256 1f8789514267592d805d461b7e0c8d4d96d90d168d3afa2e6a9d94c7a4890210
- web `La-Lucerna-VOL6-es-it-web.pdf`：414,694 字节，
  SHA-256 7e6add60501728e2ccdc85e90e4024bbc52db565a887e72a004f154238ac8bca
- `2026-w49-es-it.text.md`：45,067 字节，
  SHA-256 c89b911c1f4012b2f193e4bfb3b26245c199542e94d0b57fb73ec75e917c7857
- `ABSTRACT.txt`：427 字节（未改），
  SHA-256 c6f7c911ee55e3ee55018f105c0f59658618a78f301ed6e4a7f59a5d6b87ea52
- SVG：p1 9a2d0c80…（35,181 B）、p2 23c7ff9c…（34,145 B）、
  p3 90ab3bd6…（482,257 B）、p4 0976096c…（31,834 B）、
  p5 a0cb7d1d…（29,099 B）、p6 c3e3c80e…（35,101 B）、
  p7 a3f9aace…（93,746 B）、p8 39ed969b…（260,512 B）。

未 insert、未推送、未改核心。待独立复校从头全量校对。
