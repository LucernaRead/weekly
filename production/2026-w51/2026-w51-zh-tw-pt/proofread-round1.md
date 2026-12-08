# W51 zh-tw-pt 自校报告 — round 1

- **版次：** 2026-w51-zh-tw-pt（繁體中文正文 × 葡萄牙語講解，VOL.8）
- **产品：** build 4，2026-12-07 15:10–15:18 UTC 渲染（print 15:10，web 15:18）
- **校对员：** 自校 round 1（builder 自校；独立 round 2/3 由协调员另派）
- **校对日期：** 2026-12-07（UTC 下午 / EST 上午）
- **标准：** 全量通读已渲染产品：8 页正文逐字读 + 150 题答案逐项核对 + 8 页 PNG 目检；门禁日志复核。
- **工作日志 / 脚本：** `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-zh-tw-pt-dec07/`（`run-build4.log`、`checks-build4.log`、`freeze-build4.log`、`p8-build4.log`、`occlusion-build4.log`、`boxtitle-build4.log`、`spill-build4.log`、`render-build4.log`、`webpdf-build4.log`、`webpdf-text.txt`、`png/p-1.png` … `p-8.png`、`map6.json`）

## §1 产品与 SHA-256

| 产品 | 字节 | SHA-256 |
|---|---|---|
| print `Lucerna-VOL8-zh-tw-pt.pdf` | 11,687,323 | `36386cf5982d10e2fc52eb6faf7e260c268acb4d59584dc28fd42650d9a1decf` |
| web `Lucerna-VOL8-zh-tw-pt-web.pdf` | 2,089,229 | `223d1a9a1c0c1c5da3827983431be8315ff0c8175226aa9043ff832198547f7c` |
| text `2026-w51-zh-tw-pt.text.md` | 56,769 | `b2083462df2a21bd9a5005b9c54b77a2b716757d1b7e11d6dfea0f4852e305f8` |

- 8 页（PyMuPDF 实测 print 与 web 均为 8 页）；web PDF 有真实文字层（提取 32,892 字符；P8 11,018 字符）。
- 每页最小字号（PyMuPDF，print = web）：P1 12.0 · P2–P5/P7 11.62 · P6 12.75 · P8 9.75；全刊最小 9.75pt（P8 keys 区，SOP §1.1 下限），无低于 9.75pt 的 span。

## §2 门禁（build 4，全部通过）

- **run.py：** rc=0，TOTAL 150；零 FLOW OVERFLOW / HEAD TOO WIDE。各 flow 终点均在底线内（P3-main 2357/2560，与 core 逐字相同；P8-keys 2487/2560，余 73px）。
- **checks.py：** PASS。P4 时间轴圆点 `[188.0, 483.88, 1075.62, 1371.5]`、P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`，与 core 完全一致。
- **freeze：** 8/8 SVG byte-identical（`freeze-build4.log`）。
- **p8.py extract：** 150/150（`p8-build4.log`）。
- **occlusion audit：** 0 flags（`occlusion-build4.log`）。
- **boxtitle：** 0 DEFECT（49 titles，810 body lines）。
- **spill sweep：** 0 SPILL（42 boxes，171 candidates，171 OBSERVE——OBSERVE 为工具噪音，core 同样存在）。

## §3 全文通读（web PDF 提取文本，`webpdf-text.txt`，1338 行）

8 页全部逐字读过：

- **P1：** masthead `繁體中文週報 VOL.8 流星雨 雙片對決 馬拉松`；badge `TEXTO EM CHINÊS TRADICIONAL　EXPLICAÇÕES EM PORTUGUÊS`；kicker `TAIWAN E HONG KONG`；日期 `2026年12月14日至12月20日`；lead + 双片故事 + PT glosses；`Ficha meteoros`、`Os factos da semana`、`A palavra`；quick quiz A2 1–10（题干/选项中文，`Completar` 标签）；页脚 `Página 1 de 8`。无问题。
- **P2：** band `Vida Life`；三篇文章 + PT glosses；`Exercício Practice example`；`Percebeste?`；A2 11–28；`Caixa de factos`；`E tu?` 盒（缩短后 3+2 行，贴合）；`O tempo　Weather（待補）` 盒：中文段 + PT 灰字以 `TO-FILL após a previsão semanal da CWA.` 结尾，未编造气温。无问题。
- **P3：** 双片/莫内/演唱会/台中嘉年华/德国市集五篇文章 + PT glosses；A2 29–30、B1 31–34、Completar 35–40、Calcula 41–42、Relacionar 43–46；`Ficha dois filmes` / `Ficha Monet` / `Ficha concertos`；`E tu?` 盒。无问题。
- **P4：** 马拉松/职篮/HBL 文章 + PT glosses；时间轴图（`Calendário de 16 a 20 de dezembro`，圆点与 checks 一致）；B1 47–64；`Ficha maratona`；`Os jogos da semana` + PT 灰字；`E tu?` 盒（缩短后 3 行，贴合）。无问题。
- **P5：** Wrapped/蓝莓/动漫展/福袋四篇文章 + PT glosses；B1 65–82；`Retrospetiva Wrapped file`；`Ficha anime`；`Sacos da sorte Lucky-bag file` + PT 灰字（3 行，贴合）；`E tu?` 盒。ex. 71 `年度回顧本地榜單，___稱霸。` key 周杰倫，按任务指令原样保留（round 3 注明的歧义不是缺陷，未“修”）。无问题。
- **P6：** 深读两篇文章 + PT glosses；时间轴图（`Linha do tempo de 14 a 20 de dezembro`）；B2 83–100；`Os números`；`3 perguntas Three questions` 盒（标题缩短后贴合，灰字 3 行）。无问题。
- **P7：** A2/B1/B2 三栏词卡（栏头 `A2　Meteoros` / `B1　Preços e sacos` / `B2　Corrida`，宽度合规）；101–112；`Clínica de erros`（三组 ✗/→ + PT 讲解）；`Estrutura` 句型框（`越……越……` 例句中文原样保留）；`Canto dos leitores`：编辑范例信 + 披露（`Aviso: o VOL.7 prometeu… A promessa passa para o VOL.9.`）原样承接；`As frases da semana`（8 句 + PT 译 + 页码）；`Antevisão do próximo número Next week (VOL.9)`。无问题。
- **P8：** A 真假 113–118、B 大测验 119–128、C 填空 129–138、D 阅读 139–143、E 情境 144–149、F 写作 150（`Escrever`，範文 140 字）；答案区 `Respostas — in page order, with a short note for every item`，`Todas as notas em português ✓ = a tarefa de escrita`。无问题。

## §4 150 题逐项核对（P8 keys vs 题干）

P8 答案区 1–150 逐项与各页题干核对，全部一致。抽查要点：

- 1. B（22h00）、2. C（150）、3. A（15日）、4. B（16日）、9. 18、10. 2。
- 13. C（31日）、14. A（只绑 FB）、15. B（1000）、16. C（30日）、23. B（15）、24. A（45）。
- 31. C（IMAX 给沙丘）、32. A（57）、33. B（20）、41. B（1 天）、42. A（100）。
- 47. C（20日）、48. A（6:30）、49. B（2.8 万）、50. C（4–0）、59. C（19 日 3 场）、60. B（4 天）。
- 65. A（12 月 2–3 日）、66. B（超 6 万）、70. C（台积电 1 张）、71. 周杰倫（按指令保留）、76. 2月19日、77. B（498）、78. C（50）。
- 83. A（流星雨最早）、84. B（1 天）、86. A（6 天）、89. A（12 月 8 日）、90. B（三分之一）、92. A（先看时间轴）。
- 102. A（3200 法厄同）、104. C（肉眼）、108. A（12 月 31 日）、111. B（9000）、112. 金標籤。
- 113. A（錯：极大在 22h00 不在白天）、114. A（錯：249 非 231）、115. B（錯：IMAX 给沙丘）、116. A（對）、117. A（錯：19 日是早餐跑）、118. B（對：57 件）。
- 119. A（150）、120. A（21:33）、123. C（十万袋）、126. C（6 天）、127. C（17 公尺）、133. 四、139. C（圆山河滨公园）、140. C（22:00）、142. A（先流星雨后马拉松）、144. B（22:00）、149. B（越晚越多）、150. ✓（範文 140 字）。

全部 150 题：key 与题干一致，key note（PT）与事实一致，无错 key、无漏 key。

## §5 PNG 目检（8 页，72 DPI 渲染）

`png/p-1.png` … `p-8.png` 逐页看过：无重叠、无溢出、无裁切、无文字压图。重点复核的修补处全部贴合：

- P2 `E tu?` 盒、P2 `O tempo` 盒（含 TO-FILL 灰字）、P4 `E tu?` 盒、P5 `Sacos da sorte` 盒灰字、P6 `3 perguntas` 标题、P7 三栏栏头、P8 keys 区（四栏，止于页脚上方，有余量）。
- 照片 + 图注：P2 雨滴、P3 睡莲、P4 骑马篮球、P5 维多利亚港、P7 旧书、P8 铅笔笔记，图注完整。
- 时间轴图：P4、P6 圆点与日期标签对齐，无错位。

## §6 TO-FILL（与 core 逐项核对）

本版 TO-FILL = core TO-FILL = **1 处**（`grep -rn TO-FILL|待補` 核对 core 与本版）：

- **P2 天气盒：** 12 月 14–20 日逐日气温，待 CWA 一週预報公布后补（约 12 月 13 日）。标题带 `（待補）`，灰字以 `TO-FILL após a previsão semanal da CWA.` 结尾。未编造任何气温数字。

无其他 TO-FILL。F-MAIL 编辑范例 + 披露已承接（P7）。

## §7 说明（非缺陷）

- **PDF 文本提取的空格丢失：** `pdftotext` 会在拉丁文与中文相邻处丢空格（如 `26.張杰em Kai Tak`、`A feira工展會é`、`Primeiro aprende漲價, depois福袋`），源 SVG/渲染 PDF 中空格都在。这是提取 artifact，不是产品缺陷；PNG 目检中相应位置空格正常。
- **Key note 措辞差异：** 同一事实在不同题的 note 中措辞可不同（如 ex. 19 `O prazo para a LINE apagar contas é 31 de dezembro.` vs ex. 124 `A LINE apaga as contas a 31 de dezembro às 23h59.`），均为正确 PT，非不一致。
- **ex. 71：** 按任务指令保留 core key（周杰倫），不作改动。

## §8 结论

**Round 1：0 findings。** 全文、150 key、门禁、目检全部通过，无需修改。产品即 build 4（§1 SHA 为准），可交独立 round 2。
