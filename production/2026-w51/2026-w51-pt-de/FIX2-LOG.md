# FIX2-LOG — 2026-w51-pt-de (ABSTRACT 一词修复)

- 日期：2026-12-08
- 依据：proofread-round2.md（verdict NOT FINAL — 1 issue），Coordinator 已核实缺陷属实
- SOP：SOP-2026-w51.md §8 校对闭环（发现问题 → 改源码 → 重校对至零问题）

## 缺陷

`ABSTRACT.txt` 把 P6 主题标错：`die Grippewelle`（流感波）。

## 依据（已核实）

- P6 主标题（text.md:117）：`A covid volta a subir`；P6 栏目标题（text.md:655/657）：`NÍVEL B2 · A covid volta a subir` / `A covid volta a subir — e a vacina volta à conversa`。
- core-pt 摘要原文：`a volta da covid`。
- `Grippe` 在全版正文（2026-w51-pt-de.text.md）中出现 0 次；`Grippewelle` 在全版交付件中仅出现在 ABSTRACT.txt 一处（proofread-round2.md 中的引用除外，属校对报告原文，不动）。
- 德文摘要把 `a volta da covid` 误译成了流感波。

## 修复

- 位置：`ABSTRACT.txt`，仅一处。
- 改动：`die Grippewelle` → `die Covid-Welle`（其余文字、标点、格式一字未动）。
- 不需重建 SVG/PDF/text.md（ABSTRACT.txt 不进渲染）。

修复后全文：

> Lucerna VOL.8 — Portugiesisch für deutschsprachige Leser: Kino (Avengers, Dune), das 13. Gehalt, die Mega da Virada, die Fuvest und die Covid-Welle; 150 Übungen (A2–B2) mit allen Antworten auf Seite 8. 14. bis 20. Dezember 2026.

## 修复后全版复扫

- `Grippewelle`：交付件中 0 次（仅 proofread-round2.md 报告原文引用，属历史记录）。
- `Covid-Welle`：ABSTRACT.txt 中 1 次，在位。
- ABSTRACT.txt：单行（`wc -l` = 1），无 ASCII 双引号（`grep -c '"'` = 0），235 B。
- Q150 修复未动；core-pt 未动。

## 新 ABSTRACT.txt SHA（入仓时重 pin）

- SHA-256：`c5d626994fdf3840bf888bc6f3f2b2247fdfcdd14bd19ada7c939e73677ec87d`
- 字节数：235 B
- 旧 SHA-256：`52d9782828ce661f831b501c1c0255a7a8aca903aa6b9a53c820b09eba8cbb1d`（235 B；`Grippewelle` 与 `Covid-Welle` 同为 11 字符，字节数不变）

## 三件未变 SHA 复核（改后实测，与任务给定值逐项一致）

| 文件 | SHA-256 | 字节数 |
|---|---|---|
| 2026-w51-pt-de.text.md | `fb7a3f3b27f9612d1204663a9fe247c539d666d3843aaa1f050056ec2f1f006c` | 51,640 |
| Lucerna-VOL8.pdf（print） | `21ab40c913a28ffee95add0a45dc1aa924da389dcd1fc2374f099f9a574d3c42` | 9,430,376 |
| Lucerna-VOL8.web.pdf（web） | `9ca92e5f31d340069713cdd932b7e7f0b98e275bfb6095303d6a79159de2a8fc` | 937,923 |

## 状态

- 未发布、未 commit、未碰 /home/hatch/workspace/weekly-direct。
- 本轮 round-2 唯一 issue 已修；待 coordinator 安排下一轮全量校对（按 SOP §8，修复后须从头再做一轮全量校对至零问题才算定稿）。
