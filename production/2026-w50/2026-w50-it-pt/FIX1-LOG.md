# FIX1-LOG — 2026-w50-it-pt（意大利语版 · 读者葡萄牙语）

Fix1 收尾核验记录。刊期 2026-12-07–2026-12-13，VOL.7。
Fix1 员改源码、重渲染（2026-12-02 07:18–07:25）后被取消，
KIT 于 07:54 更新，但 FIX1-LOG.md 未落盘。
本轮（2026-12-02，收尾员）独立逐项核验两项修复五层落地 +
全部机械门禁独立重跑，未改任何源码、未重渲染、未 commit/push、
未跑 lint --write。

## 结论

两项修复全部落地，门禁全绿。核验通过，无需重渲染。
本版仍未定稿：定稿须另派独立全量校对一整轮零问题（round1）。

## 修复项 1 — P8 答案键 Q45、Q134 被译成葡语 → 恢复意大利语原键

五层逐层核验（源码 / SVG / print / web / .text.md）：

- 源码（与核心逐字节一致）：
  - `content34.py:105`：`e.ex("A2", "Riordina", "Santa Lucia è domenica 13 dicembre.", "Soggetto + verbo + data", …`
    ＝核心 `content34.py:105` 同行。
  - `content8.py:62`：`f.ex("B1", "Riordina", "Il sorteggio è a Belfast.", "Soggetto + verbo + luogo", …`
    ＝核心 `content8.py:62` 同行。
  - 同句的葡语注解未动（按 KIT 既定做法）：
    `content34.py:70` Scegli 注解仍为 `Santa Luzia é domingo, 13 de dezembro`；
    `content12.py:59` Completa 注解仍为 `O sorteio é em Belfast`。
- SVG `svg/p8-valutazione.svg`：
  - `45. Santa Lucia è domenica 13 dicembre. — Soggetto + verbo + data`
  - `134. Il sorteggio è a Belfast. — Soggetto + verbo + luogo`
  - P8 内残留的葡语 `Santa Luzia …` / `O sorteio …` 均属其他题的注解行
    （Q32、Q5、Q121 等），不是 45/134 的键。
- Print / web 文字层（PyMuPDF 逐页 + pdftotext）：
  两版均含意大利语两键；`Associa palavras` 计 3 处，长版 0 处。
- `.text.md`：
  - L1103：`45. Santa Lucia è domenica 13 dicembre. — Soggetto + verbo + data`
  - L1291：`134. Il sorteggio è a Belfast. — Soggetto + verbo + luogo`
  - L1077 / L1019 的葡语同句为 Q32 / Q5 注解行，非键。
- 目检（fix1 渲染 cards，07:24–07:25）：
  `crop-pt-p8-q45-fix1.png`、`crop-pt-p8-q134-fix1.png` 两键确为意大利语原文。

## 修复项 2 — P4/P8 配对题指引溢出跨栏 → 缩短为 `Associa palavras`

- 源码三处（与核心同行位一一对应）：
  - `content12.py:269`、`content34.py:211`、`content8.py:86` 均为
    `instr="Associa palavras"`（核心同位为 `instr="Abbina le parole"`）。
  - `map_it.py:120` 映射条目同步改短
    （`'instr="Abbina le parole"': 'instr="Associa palavras"'`），
    adjudicate 仍能反向还原核心（见门禁，PASS）。
  - 长版 `Associa palavras e definições` 在三处源码 + 两 SVG + 两 PDF
    文字层中均为 0 处。
- SVG：P4 `Associa palavras`（x=734.5, y=1710）与右栏正文
  `della giornata. (bella)` 无互压；P8 `Associa palavras`（x=1185,
  y=637.9）与 `Texto modelo: Venerdì 11 dicembre resto a casa…` 无互压。
- 目检：`crop-pt-p4-fix1.png`、`crop-pt-p8-fix1.png` 指引与右栏正文间
  有清晰空隙，无互压。
- 机械门：`occlusion_audit.py` 自检 OK，**0 flags**（核心 0，NEW vs core 0）；
  fix1 前 2 × TEXTX（P4 + P8，各 4.2px）已消除。

## 门禁结果（本轮独立重跑，gates-pt-fix1.log / gates-pt-fix1.json）

- `freeze.py baseline`（核心自复现）：**8/8 SVG byte-identical**，
  核心 SVG 跑后复核未动。
- `freeze.py diff` 核心 vs 本版：**rc=0**；新增 CJK 36 字，全为 U+3000
  （家具分隔符）；新增 Latin 串 292 条（fix1 前 294 条——恢复意大利语的
  两键不再计入新增），均为葡语讲解层。
- `p8.py extract`：150/150 noted。
- `p8.py compare` vs 核心：**CLEAN**，150/150，missing=[]，extra=[]，
  keydiff=**[150]**（仅 Q150 Scrittura 注解改向，信息性，与 it-ja 先例相同）。
- `occlusion_audit.py`：自检 OK，**0 flags**。
- `boxtitle_check.py`：**0 DEFECT**，24 titles，208 body lines。
- `spill_sweep.py`：**0 SPILL**，29 boxes，62 candidates，62 OBSERVE。
- 冻结裁决 `adjudicate_it_B.py`：**PASS**。
- Print/Web 文字层：各 8 页，逐页逐字节相同；pdftotext 各 **45,567 B**，
  逐字节相同。
- P8 最小字号：print 与 web 均为 **9.75pt**（恰为下限，与核心同）。
- `.text.md` 答案：distinct 150，missing=[]，extra=[]，共 1323 行。

## 三产物 SHA（本轮实测，与 KIT 一致）

- Print PDF `La-Lucerna-VOL7-it-pt.pdf`：12,075,735 B，8 页，
  sha256 `539d3cae8b16efe97e06b9ec6015cc45ae1ddeda52e2bf2f8aee401dc06ed819`
- Web PDF `La-Lucerna-VOL7-it-pt-web.pdf`：1,076,339 B，8 页，
  sha256 `87842b1dd8274781cbccce345f5cfb480bc459d635af6e3100bc6eaee3dce489`
- Text `2026-w50-it-pt.text.md`：44,811 B，1323 行，
  sha256 `c3ca80d99aed93b8aad90fcabf5140340f29952b78bb17ce593a354d7327ee67`
- SVG sha256（本轮实测，与 KIT 一致；p1/p3/p5/p6/p7 与 fix1 前相同，
  只 p2/p4/p8 变了）：p1 `548cb1818a386abdf33e1a376c010ac525d740d00e90328b12b7d5197e96c2bd`、
  p2 `b4e6f6f2a7230d322f031c1e61e23d6a6d1a9f274bf91201b7654a92580cac0c`、
  p3 `1aed01c7f6065dc0f23399a1339e1f9115e7921c822f6ce0ce25d16e5720494e`、
  p4 `5f3cdac33ee53dab02e0329a3bc79da2108fd200cbcf88ed9d94dd142750ef4f`、
  p5 `8dda7895fcba8ef2ba6051d1b32d3114962f6cd427c24e8f97325572e5e2336e`、
  p6 `d8e5bcdea2b3a5b976998985dccbc9f3349a27ac4e6ee48fc1ba472728afb42a`、
  p7 `c0c7389e5ad6ec40ab504f2ccef0c22ba9ac5832bdff1740719518b922986978`、
  p8 `1d0b86749bd8671dc4867658dc1df186bc8b27662b19ce875000fc1256af01ff`。
- 核心指纹复核未动：print 12,066,157 B
  `5b7787f438b63a360620c19b4f354ba0f02ea4a99579f50d03360425991d2602`；
  web 1,066,914 B
  `bde9d824a97efba5ae2c7a4a26c14dcbade41f8e0f011cbc92ddc99f9fa3d3c8`；
  text.md 43,671 B
  `199bf83e219c3453e2a7cd2d9122b080c5d7137217e748053bb21e3d3e494de7`。

## KIT 一致性核对

- WEEKLY-KIT.md（07:54 版）所载三产物字节数/SHA、8 个 SVG SHA、
  核心指纹、门禁结论（freeze 292、keydiff [150]、occlusion 0、
  boxtitle 0、spill 0、pdftotext 45,567 B、P8 9.75pt、text.md 44,811 B /
  1323 行）与本轮独立实测逐项一致。
- 38 条动词范式注解原样留意大利语：本轮抽查核实——P8 答案行与核心
  逐行比对，全行相同（注解留意大利语）恰为 38 条，另 111 条注解已译葡语，
  键部 0 处不同；余 1 条为 Q150（Scrittura 注解改向，keydiff [150]）。
  38+111+1=150，与 KIT 所述一致，未改动，留 round1 裁定。
- KIT 引用的 `gates-pt-fix1.log` 在 fix1 员被取消时未落盘；
  本轮以同名文件在
  `hidden_files/w50/scratch-it-fanout-B/gates-pt-fix1.log`（及
  `gates-pt-fix1.json`、`freeze-diff-pt-fix1.json`、`p8-compare-pt-fix1.json`、
  `occlusion-pt-fix1.json`、`boxtitle-pt-fix1/`、`spill-pt-fix1/`、
  `freeze-baseline-core-fix1/`）重新落地为本次核验的证据；
  KIT 引用的四张 fix1 裁图亦于同目录补齐
  （`crop-pt-p4-fix1.png`、`crop-pt-p8-fix1.png`、
  `crop-pt-p8-q45-fix1.png`、`crop-pt-p8-q134-fix1.png`）。
  fix1 渲染日志 `render-pt-fix1.log` 同样未落盘；渲染本身由产物时间戳
  （print 07:25:27、web 07:25:53、cards 07:24–07:25）与 SHA 链验证，
  未补造日志。

## 未做事项

- 未改源码、未重渲染（核验通过，按任务不重渲染；未取渲染锁）。
- 未跑 insert.py，未 commit，未 push，未发 Discord；
  未跑 `node lint.mjs --write`，未手改 index.json。
- 未做校对（round1 另派）；38 条注解未动。

---

# FIX1b — round1 后修复（2026-12-02 10:14–10:28 UTC）

本节记录 round1（proofread-round1.md，结论未定稿，3 项）后的修复。
修复员改源码、持锁重渲染、重导 .text.md、全部机械门禁独立重跑、
目检裁图。修完 ≠ 定稿：定稿须另派 round2 全量校对一整轮零问题。
工作日志：`hidden_files/w50/scratch-it-pt-fix1/FIX1-WORKLOG.md`；
渲染日志 `render-pt-fix1b.log`、门禁 `gates-pt-fix1b.log` /
`gates-pt-fix1b.json`、裁决 `adjudicate-pt-fix1b.log`、
freeze baseline `freeze-baseline-core-fix1b/` 均在该目录。

## 修复项（只改这 3 项，全部葡语讲解层）

1. **R1-1 — P1 IN BREVE MANOVRA 条目漏译**。`content12.py:135`：
   `Dal 9 dicembre i lavori riprendono in commissione. (Pagina 6)` →
   `A partir de 9 de dezembro, os trabalhos recomeçam na comissão. (Página 6)`。
2. **R1-2 — P5 E TU? 征集句漏译**。`content56.py:48`：
   `E tu? Quale giovane cantante ti piace di più? Scrivi due frasi in italiano.` →
   `E tu? De que jovem cantor gostas mais? Escreve duas frases em italiano.`
   （与 P2–P4 的 `Escreve…` 句式一致）。
3. **R1-3 — P1 IN BREVE 盒内意大利语残留**。`content12.py:133–134`：
   SCALA 条 `ore 18` → `às 18h`，三处 `(Pagina 3/5/6)` → `(Página 3/5/6)`。
   SANREMO 条内 `sei finalisti, un posto` 未动（round1 未列为问题，不属本轮 3 项）。

冻结项未动：Q45/Q134 意语原键（content34.py:105、content8.py:62）、
三处 `Associa palavras` 指引、38 条意语动词范式注解（见下文裁定）。
`content12.py:28/73/190/213` 的 `ore 18…` 均为意大利语核心层正文（头条/日历），未动。

## 落地核验（源码 / SVG / print / web / .text.md 五层）

- SVG（空白归一化后检索）：p1 三条新句全在，`(Pagina` / `Dal 9 dicembre` 为 0；
  p5 新句在，`Quale giovane cantante` 为 0。p1 残留的 1 处 `ore 18:` 为核心层头条，未动。
- Print/web 文字层（原始提取）：p1 新 MANOVRA 句、`às 18h`、`(Página 5)` 均在；
  p5 E TU? 新句完整在。旧句 0 处。（`sort=True` 提取会跨栏打断长句，属提取顺序伪报，
  以原始提取为准。）
- `.text.md`：L157 SCALA 新句、L165 MANOVRA 新句、L567 E TU? 新句；旧句 0 处。
- 目检：`crop-pt-p1-inbreve-fix1b.png` 三条全对、无溢出；
  `crop-pt-p5-etvous-fix1b.png` 新句两行、框内无溢出。
- 仅 p1、p5 两 SVG 变化，其余 6 个 SVG SHA 与 fix1 后一致。

## 渲染

- 渲染锁 token `it-pt-fix1-2026-12-02T10:15:14Z`：10:22:01Z 轮询 82×5s 见空、
  noclobber 原子取锁、验 token 后持锁；`run.py` rc=0（150 题，页分布不变），
  `render.py` rc=0，10:23:02Z 验 token 后释放。锁曾先后被
  ja-en-fix1、fr-es-sync 持有，均未逾 30 分钟、无 stale 处理。
- 渲染前复核：磁盘 105G/150G（45G 可用），内存可用 1028MB（>500MB 门）。
- `.text.md` 由 `export_it_B.py pt` 从源码重导（未直接 import content*.py）：
  44,824 B，150 题，660 记录串，1323 行。

## 38 条意语动词范式注解 — round1 裁定（非缺陷，记入 KIT 备查）

round1 §7 已裁定：38 条动词范式注解（不定式与时态名本身即被学对象，
译成葡语会失真；读者 P7 刚学过这些意语术语；150 条答案键全部与核心一致；
其余 111 条注解已译葡语；it-ja 的截断/清空做法会丢失教学信息）不构成缺陷，
原样保留。本轮未改动其中任何一条，KIT“门禁结果”一节已由“请 round1 校对裁定”
更新为该裁定。

## map 同步（仅为本次 3 项补映射条目，未改版面内容）

`scratch-it-fanout-B/map_it.py` 的 TR["pt"] 补 4 条整句映射（fix1 同步 map 的先例做法；
`apply_fanout_it.py` 与裁决均按长度降序应用，整句条目优先于旧子串条目，
正向重跑亦得同一文本）：
`Dal 9 dicembre…(Pagina 6)`、`La Prima è lunedì 7 dicembre, ore 18…(Pagina 3)`、
`«Sarà Sanremo» è venerdì 11 dicembre: sei finalisti, un posto. (Pagina 5)`、
`E tu? Quale giovane cantante…`。初跑裁决 FAIL 恰在 3 项处（新译句不在表里），
补表后重跑 PASS。

## 门禁结果（本轮全部独立重跑，gates-pt-fix1b.log / gates-pt-fix1b.json）

- `freeze.py baseline`（核心自复现）：**8/8 SVG byte-identical**，核心 SVG 跑后复核未动；
  核心 print/web 指纹与 KIT 一致（未动）。
- `freeze.py diff` 核心 vs 本版：**rc=0**；新增 CJK 36 字，全为 U+3000；
  新增 Latin 串 **296 条**（fix1 后 292 条，+4 条为本次新译句换行所致），均为葡语讲解层。
- `p8.py extract`：150/150 noted。
- `p8.py compare` vs 核心：**CLEAN**，150/150，missing=[]，extra=[]，
  keydiff=**[150]**（不变，Q150 Scrittura 注解改向，信息性）。
- `occlusion_audit.py`：自检 OK，**0 flags**（核心 0，NEW vs core 0）。
- `boxtitle_check.py`：**0 DEFECT**，24 titles，208 body lines。
- `spill_sweep.py`：**0 SPILL**，29 boxes，62 candidates，62 OBSERVE。
- 冻结裁决 `adjudicate_it_B.py`：**PASS**（补 map 后重跑）。
- Print/Web 文字层：各 8 页，逐页相同；pdftotext 各 **45,580 B**，逐字节相同
  （fix1 后 45,567 B）。
- P8 最小字号：print 与 web 均为 **9.75pt**（恰为下限，与核心同）。
- `.text.md` 答案：distinct 150，missing=[]，extra=[]，共 1323 行。

## 三产物 SHA（本轮实测）

- Print PDF `La-Lucerna-VOL7-it-pt.pdf`：12,075,802 B，8 页，
  sha256 `9bf4904b0322e5df62b7e645254ebb799e40dd0ca54eeb0686335496cdc80cd6`
  （fix1 后 12,075,735 B，`539d3cae…`）。
- Web PDF `La-Lucerna-VOL7-it-pt-web.pdf`：1,076,399 B，8 页，
  sha256 `4236548fde61df7f78b7f93168fbe4597d6cafca8b2e85623eaf1c254b8bdbfe`
  （fix1 后 1,076,339 B，`87842b1d…`）。
- Text `2026-w50-it-pt.text.md`：44,824 B，1323 行，
  sha256 `32445e57ed064d711c077ed806e0f395b8d6f1eadb8eab76cfbe6bde4b990c24`
  （fix1 后 44,811 B，`c3ca80d9…`）。
- SVG sha256（本轮实测；只 p1/p5 变了）：p1
  `95660120fb63243cbb2211fa343a765aa8475aeb3f513cf3688553335e1e7904`、
  p2 `b4e6f6f2a7230d322f031c1e61e23d6a6d1a9f274bf91201b7654a92580cac0c`、
  p3 `1aed01c7f6065dc0f23399a1339e1f9115e7921c822f6ce0ce25d16e5720494e`、
  p4 `5f3cdac33ee53dab02e0329a3bc79da2108fd200cbcf88ed9d94dd142750ef4f`、
  p5 `2577402c71f3789b6aac3390da2499e6175e3044bbd7a05ee489b34db59c3af9`、
  p6 `d8e5bcdea2b3a5b976998985dccbc9f3349a27ac4e6ee48fc1ba472728afb42a`、
  p7 `c0c7389e5ad6ec40ab504f2ccef0c22ba9ac5832bdff1740719518b922986978`、
  p8 `1d0b86749bd8671dc4867658dc1df186bc8b27662b19ce875000fc1256af01ff`。
- Cards：`cards/` P1–P8 PNG 1950×2700，共 6,949,833 B。

## 未做事项

- 未做校对（round2 另派）；未跑 insert.py，未 commit，未 push，未发 Discord；
  未跑 `node lint.mjs --write`，未手改 index.json。
- 未动核心、未动其他周、未动冻结项与 38 条注解。
