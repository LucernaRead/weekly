# FIX-LOG — W52 core-es（VOL.9）独立校对第 2 轮修复

日期：2026-12-14。依据：`proofread-round2-independent.md`（NOT FINAL，4 个问题）。
只修报告 4 项，不改其他内容；未做 git 操作。不自认证 FINAL，修复后须整轮复校。

## 修复逐项

1. **P7 B2 虚拟式误用**（`content7.py:50`）：«es seguro que toque el Gordo»
   → «es seguro que toca el Gordo»（es seguro que 后接直陈式；同段
   «Es probable que toque la pedrea»、«Quizá nos toque algo» 虚拟式不变）。
2. **P7 B1 语法术语错误**（`content7.py:34,36`）：«el imperativo suave de
   la carta» → «el condicional de cortesía de la carta»；中文讲解同步：
   「me gustaría + 名词 = 我想要（礼貌说法）」→「me gustaría + 名词 =
   我想要（condicional de cortesía，礼貌条件式）」。
3. **P4 练习 B（52–55）释义 a/c 越栏重叠**（`content34.py:201,203`）：
   a「el número que lleva el corredor en el pecho」→「el número que lleva
   en el pecho」；c「sin entradas ni dorsales: ya no queda ninguno」→
   「no quedan entradas ni dorsales」。两行均在本栏内单行结束（行尾距栏
   右缘 a 34.6px、c 37.4px），渲染卡 `cards/p4-deporte.png` 裁图目视确认
   与邻栏（Q58/59、D 节中文说明）之间留白清楚、无相触。配对答案字母不变
   （52-b、53-d、54-a、55-c）。
4. **P1 数字口径不一致**（`content12.py:51`）：EL SORTEO EN CIFRAS 框
   「100.000 números y 1.807 premios（205 组；10 万个号码、1807 个奖项）」
   →「100.000 números y 1.807 bolas de premios（205 组；10 万个号码、
   1807 个奖金球）」，与 P1 正文「las 1.807 de los premios」及 P6
   「15.304 premios」口径统一。

改源方式：exec 跑 Python 精确替换脚本（每处断言恰好 1 次命中）。
`2026-w52-es-es.text.md` 由新 SVG 可见文本源序重新导出（导出法已验可
逐字节复现修复前文件）。

## 重渲

- run.py：零 FLOW OVERFLOW / HEAD TOO WIDE 警告，TOTAL 150
  （A2 48 / B1 74 / B2 28；MODELO 89 词）。
- render.py：持渲染锁 `tools/render.lock.d`（owner w52-core-es-fix，
  获取时 available 1196MB ≥ 500MB 内存门），渲染完释放自己的锁。
  print/web 均经 `flate_to_jpeg.py --quality 80` 重新压图：
  print 3,006,086 → 2,429,198 B；web 849,150 → 711,879 B。
  （首轮渲染曾被运行时重启打断于 web 步，持锁整轮重跑完成。）

## 全部门（修复后复跑）

- occlusion_audit：阳性对照自检 OK，**0 flags**。
- boxtitle_check：47 titles / 479 body lines，**0 DEFECT**（0 OBSERVE）。
- spill_sweep：38 boxes，**0 SPILL**（181 OBSERVE）。
- p8.py extract：**150/150**。
- pdftotext：print 与 web 均 53,795 B，`cmp` 逐字节一致。

## 新四 SHA（SHA-256）

- text `2026-w52-es-es.text.md`（53,052 B）：
  `57d9c792bc17a8eaffed6ba498c9e71b91292115230386fb1b37d2d1b20ede5f`
- print `La-Lucerna-VOL9.pdf`（2,429,198 B）：
  `b0b9ba23aa110bccb6ee51c4ec0d2f7c37c8cfc45970235587d2abbd894a9c57`
- web `La-Lucerna-VOL9-web.pdf`（711,879 B）：
  `be76b5d67fc5e7172164686d1b8d77dd6e0e96989926e2cd90f0a84ef2927e86`
- ABSTRACT `ABSTRACT.txt`（244 B，未改）：
  `4d55d5eb1ba4064da3cf2415c33486a6e30af5c0bc7538f3248f7e995a1ae988`

`WEEKLY-KIT.md` §9 实测与 SHA、§10 校对记录已同步更新为修复后值。
