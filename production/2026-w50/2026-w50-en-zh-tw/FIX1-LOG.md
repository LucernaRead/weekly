# FIX1 记录 — 2026-w50-en-zh-tw（round1 六处孤标点修复的收尾核验）

- 版：`2026-w50-en-zh-tw`（目标语英语，读者繁体中文，VOL.7，刊期 2026-12-07–13）
- round1 结论（`proofread-round1.md`，2026-12-02）：未定稿，6 处同一类问题——中文行首禁則孤标点（繁体中文讲解层），其余检查全部通过。
- fix1 改动：fix1 员改源码 6 处（见下表），2026-12-02 07:53–55 在渲染锁下整期重渲染（`run.py` → `render.py` → `webpdf.py` → `.text.md` 导出），产物 SHA 见下表。
- 本收尾核验（2026-12-02 10:02–10:06 UTC）：逐项核验 6 处修复在源码、SVG、print、web、`.text.md` 五层落地；全版同类残留扫查；全部机械门禁独立重跑。
- **结论：6/6 全部落地，门禁全部通过，无需重渲染。修完 ≠ 定稿，不做校对——round1 的其余结论（已知继承项）未复核，定稿须待 round2 整轮全量校对。**

## 产物 SHA（fix1 前 → fix1 后，本次核验复测一致）

| 产物 | fix1 前（round1） | fix1 后（本次复测） |
|---|---|---|
| 印刷 PDF `The-Lucerna-VOL7-en-zh-tw.pdf` | 17,888,669 B `b48b7bc7b268d564340588508e80b5e7ed3ac8ffcfe44d9e607e4a0735d8d4ef` | **17,889,785 B `1d1cab68e41090936fa7b579e8fb9feb28c36b489b086de84f105ae86496ee99`** |
| 网页 PDF `The-Lucerna-VOL7-en-zh-tw.web.pdf` | 2,038,402 B `f07a64a04fbd0eec7c98a8d078a2d368c41324172555df2c2b0ea0743f6082d9` | **2,039,558 B `d40cbe258fe2c048c2b9f40f7339ebd060e720c4e427a4d983f3e9a796e7d11f`** |
| 文本 `2026-w50-en-zh-tw.text.md` | 52,433 B `034099eb6b01760f339d5c2b6a2df625becd3e8a6dbcc68c7ac9bddf36fe1e92` | **52,454 B（1,333 行）`b529ec0c0526d220d956b60deec67dfde9243c3bffa516954e6f3cd3f78f745c`** |
| 卡片 `cards/` P1–P8 PNG | 9,633,184 B（8 文件，fan-out-C  build） | **9,638,776 B（8 文件，07:51–52 随 fix1 渲染重出）** |

## 六项逐项核验（全部落地）

修复手法分两类：(a) 加字改换行（#1、#2、#3、#5），(b) 删禁則标点改标点（#4 删 `——`、#6 `——`→`：`）。五层逐项核对：源码字符串、SVG 文本节点坐标与行文、print PDF、web PDF（去空白全文检索）、`.text.md` 行号。旧字符串在两版 PDF 全文检索中均已消失。

1. **P1 提示孤儿「。」**——源码 `content12.py:48`：`a shortlist = 最終名單。` → `a shortlist = 最終入圍名單。`。SVG `p1-front.svg`：y=1040.05 行末 `最終入圍`，y=1069.78（x=989.0，round1 原坐标）`名單。`——「。」已贴住 `名單` 同行。print/web：`最終入圍名單。` 在；旧 `最終名單。`（无入圍）不在。`.text.md:55`。
2. **P6 提示孤儿「。」**——源码 `content56.py:176`：`直到你不得不付它。` → `直到你不得不付它為止。`。SVG `p6-deep.svg`：y=880.58 `提示：帳單只是一個數字——直到你不得不付它`，y=910.31（round1 原坐标）`為止。`——「。」已贴住 `為止` 同行。print/web：`不得不付它為止。` 在；旧 `不得不付它。` 不在。`.text.md:757`。
3. **P7 金句引言孤儿「。」**——源码 `content7.py:48`：`你也能這樣寫。` → `你也能這樣寫出來。`。SVG `p7-lang.svg`：y=1197.26（round1 原坐标）`出來。`——「。」已贴住 `出來` 同行。print/web：`這樣寫出來。` 在；旧 `這樣寫。` 不在。`.text.md:825`。
4. **P7 譯註行首「——」**——源码 `content7.py:29`：`時刻表、電影和節目用現在簡單式——即使說的是未來。` → `時刻表、電影和節目都用現在簡單式，即使說的是未來。`（删 `——`，改 `，`）。SVG `p7-lang.svg`：y=1500.36 `譯註｜時刻表、電影和節目都用現在簡單`，y=1530.08（round1 原坐标）`式，即使說的是未來。`——第二行以 `式` 开头，无 `——`。print/web：`現在簡單式，即使說的是未來。` 在；旧 `——即使說的是未來` 不在。`.text.md:795`。
5. **P7 讀者來信行首「：」**——源码 `content7.py:103`：`截稿時未收到來信。本版繼續兌現承諾` → `截稿時未收到任何來信。本版繼續兌現承諾`（加 `任何` 改换行，`：` 本身未动）。SVG `p7-lang.svg`：y=1068.5（round1 原坐标）`承諾：請把你的來信、三句話或五句話影評`——行首为 `承諾`，`：` 已回到行中。print/web：`兌現承諾：請把你的來信` 在；旧 `截稿時未收到來信。本版` 不在。`.text.md:903`。
6. **P8 答案 150 行首「——」**——源码 `content8.py:130`：`開放題——見寫作框；範文在框內` → `開放題：見寫作框；範文在框內`。SVG `p8-test.svg`：y=2524.0 `150.` `開放題：`，y=2543.5（round1 原坐标）`見寫作框；範文在框內（按內容要點評分）`——第二行以 `見` 开头，无 `——`。print/web：`開放題：見寫作框；範文在框內` 在；旧 `開放題——見寫作框` 不在。`.text.md:1333`。

## 全版同类残留扫查（同坐标同类，SVG 行为准）

- `scan_orphans.py`（与 fix1 同款扫描器，行首禁則：`。．、，；：！？）］｝」』》〗…`，`——`/`—` 行首仅当该行含 CJK 才算）：本版 1,413 行，**DEFECT 0**；core-en 对照 1,438 行，DEFECT 0。
- 排除类（非缺陷，与 core 模式一致）：P8 页分隔 `— 第N頁 —` ×8；`·` 开头行 ×5（P1/P3 选择题分隔换行、P8 答案分隔换行，core 亦有 5 行同类）。
- 两版 PDF `pdftotext` 全文行首扫查：CJK 禁則标点行首 0 行（`—— From page N of this issue.` 为英文 P8 分隔行，core 同有，非缺陷）。

## 机械门禁（本次独立重跑，全部通过）

重跑环境：`hidden_files/w50/scratch-en-zh-tw-fix1-verify/gates/`；生产产物未动（freeze repro 仅在 scratch 重建，见下）。

- `freeze.py diff`：rc=0；新增 CJK 1,733 字（round1 为 1,722；+11 = 六处改动所加：入圍、為止、出來、都、任何、：、，各 +1/2），新增拉丁串 184（与 round1 一致）。
- `freeze.py` repro（determinism：源码 + assets 拷至 scratch 重跑 `run.py`，逐字节比对）：**8/8 SVG byte-identical**。
- `occlusion_audit.py`：自检通过（6 类植入全部触发，干净对照静默）；**0 flags**，core 0，NEW vs core 0。
- `sweep_one.py`（右缘 >1890 或 y>2690）：**0 flags**。
- `boxtitle_check.py`：20 标题，233 正文行，**0 DEFECT，0 OBSERVE**。
- `spill_sweep.py`：34 boxes，155 candidates，**1 SPILL**（已知继承项，见下），154 OBSERVE。
- `gates_post.py`：**OVERALL ALL PASS**（9/9）。run_log_clean（HEAD=0 FLOW=0 BOXTITLE=0，total150=True）；p8_extract 96/150；p8_compare EXTRA_ONLY，missing=[]，extra 22 = [1,2,3,4,6,8,11,14,15,19,41,47,65,68,71,73,90,92,95,96,100,101]，keydiff=[150]（与 KIT 一致）；print_web_text 8/8 页 posdiff=0 msdiff=0（P1 802/802，P2 866/866，P3 1007/1007，P4 828/828，P5 925/925，P6 1043/1043，P7 814/814，P8 1714/1714）；pdftotext 两版完全一致（48,178 B）；**P8 答案区最小字号 11.25pt，中位 11.25pt，spans=398**（round1 为 399，减 1 系 #6 答案行重排所致；SOP §1.1 目标 11.25pt，下限 9.75pt）；p8_chips core=edition={A2:6, B1:12, B2:4}；§1.1 SVG 审计 off-palette={}，gold=False，stroked_rects=0，VOL.7=11（core 11），paper_fills=8，footer_dot=0。
- 注：fix1 员自己的 `gates_post.py` 一轮未完成——其 `gates-zh-tw-run.log` 仅有 fitz FutureWarning 一行，未写出 `gates-zh-tw.json`；本轮为独立完整重跑，结果如上。

## 已知继承项（未变，不阻 fix1 核验，留待 round2）

1. **P1 spill +10.40px**：独立重跑复现，同一 box／同一行／同一数值（`P1 box=(1439.5,1874.0,422.5,416.0) bottom=2290.0 / BELOW +10.40px … 'Palace. (p. 5)'`），与 round1 一致。
2. **Q126 双正确答案**：未动（core 继承，keydiff=[150] 仅 Q150 翻译键）。
3. **TO-FILL T1–T4**：`.text.md` 中各 ×1，全部在位（本次未逐项复核内容，round1 已核）。
4. **core-en 指纹未动**：print `d7ae494e51476a95e45f412b02c474ab687463311cf5917c532fa7b6fbbeaf4d`、web `70fe3cccc12881556a40bf06d5e58326a0aee7ba4d09acf18b02b2a71e68ae26`、text `e253ba972730401b8c895e88e4fd523710ebd48854086937d04083c910f52f88`，与 KIT 一致。

## 工作记录

- fix1 原始 scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-zh-tw-fix1/`（`do_fix1.sh`、`build-zh-tw.log`、`render-zh-tw.log`、`webpdf-zh-tw.log`、`export-zh-tw.log`、`gates/`）。
- 本次核验 scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-en-zh-tw-fix1-verify/`（`run_gates_verify.sh`、`gates_post.py`、`gates/`、`repro/`）。
- 本轮只核验，未改源码、未重渲染生产产物、未取渲染锁、未 commit、未 push、未跑 `node lint.mjs --write`、未手改 `index.json`、未碰其他周。渲染锁在核验期间由另一 fix1（de-nl-fix1）持有，未争夺。
- 磁盘核验时 104G/150G（46G 可用）；内存核验时可用 798–820MB。
