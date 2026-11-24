# WEEKLY-KIT.md — W49 Japanese (ja) fan-out, Traditional Chinese reader edition (ja-zh-tw)

## 1. 来源与定稿状态

- 目标语：日语（ja），VOL.6，2026年11月30日（月）〜12月6日（日）。
- 来源核心：`production/2026-w49/core-ja/`（ja-zh-cn，核心已定稿，r2/r3 两轮完整独立校对渲染成品零问题）。
- 核心成品 SHA-256（动工前已验）：
  - print `Lucerna-VOL6.pdf`: `53f45aabf0204f076317d76a93d4841ee27a584a348da1aa8ceafd32b052396d`（19,267,433 字节）
  - web `Lucerna-VOL6-web.pdf`: `c08d2d834a0c91acc1280c82cbe592a478f0d768a7bea2a08f64c069ccbe728e`（3,444,827 字节）
  - text.md `2026-w49-ja-zh-cn.text.md`: `71ba091d495ea8c7475dbf8b1fb433c1f19fbc656d6befb8780c01800da9d60b`（49,455 字节、4570 行）
- 本版：`production/2026-w49/2026-w49-ja-zh-tw/`。
- 字体变体修正（2026-11-24，见 §4）：初版误嵌日文变体（JP），已改繁體變體（TC）并重渲染；正文与讲解文字内容未变（新版文字层字符多重集与已发行版完全一致）。

## 2. 机制（学 W48 ja-de/ja-es 先例）

- 整棵复制 core-ja（排除 svg/、cards/、__pycache__、WEEKLY-KIT.md、ABSTRACT.txt、PDF、text.md；SVG 由构建重跑生成）。
- 目标语日文正文、标题、题干、答案、答案键全部冻结；只换讲解层（简体中文 → 繁體中文原生重寫，絕不拿簡體版轉碼生成；簡繁是兩個獨立版本）。
- 分类：475 个 T 单元替换、438 个 FROZEN 单元逐字节一致、18 SKIP、7 STRUCT、4 TOFILL（原样带入）。
- 重用：W48 ja-zh-tw 的 224 个已译单元直接重用；164 条新译（fresh-zh-tw.json，逐条写就、wrap 预量，含 7 条繁简同形恒等映射：完成句子、全部、填空、造句×2、写真：lumoplank credit×2）。
- 家具（以 W48 出版版为准，VOL.5→VOL.6）：页脚 `Lucerna　日語週報 VOL.6　正文日語　講解繁體中文`；页码行 `第 {n} 版 / 共 {total} 版`（用「版」不用「面」）；gloss 前缀 `譯註｜`；P8 分隔符 `— 第 {pg} 版 —`。
- ABSTRACT.txt：繁體中文原生一段，单行、无 ASCII 双引号。
- 字体变体（SOP §1.1，2026-11-24 修正）：讲解层按读者语种选变体，zh-tw 读者用 TC。`svglib.py` 用 `_tc_index`（TTC 下标 TC=3，tools/tables.json：JP=0/KR=1/SC=2/TC=3/HK=4），`_FAMILY` 为 `Noto Serif CJK TC` / `Noto Sans CJK TC`（SVG 内共 2311 处 TC 引用、0 处 JP 引用）。初版误用 JP 路由（`_jp_index` + `CJK JP`），见 §4。

## 3. 门禁（全部重跑，全部达标）

| 指标 | 结果 |
|---|---|
| run.py TOTAL 150（A2 47 / B1 74 / B2 29；页 10/18/18/18/18/18/12/38；范文 160 字） | TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE |
| freeze baseline 8/8 byte-identical | 8/8（本版自重现：`freeze.py baseline --build <本版> --core-svg svg/`，核心 SVG 完整性复核通过） |
| freeze diff vs core（CJK added / removed，字符级多重集） | added 888 / removed 826（`freeze.py diff` 实测；新增字符库存 175 字、简体-only 0 字，OpenCC STCharacters 3810 字集验）。注：初版 KIT 所记 412/414 以 8 种计数法（字符级、字符串级、去重、逐页去重求和、字符串数、P1–P7、text.md diff、整新字符加权）均无法从已发行文本复现，应为建版者计数口径差异或中间态数字，非文本变化——新版文字层字符多重集与已发行版完全一致（见下行），内容文件哈希亦未变 |
| p8.py extract 150/150 | 150/150 |
| p8.py compare vs core | CLEAN，keydiff [137, 138, 139, 140]（E 节翻译题，预期） |
| occlusion_audit.py（阳性对照先过） | 0 flags（selftest 通过） |
| boxtitle_check.py | 0 DEFECT |
| footer（teaser 框底 ≤2596，无页脚区侵入） | 0 intrusions；P7 col3_end 1769.7，teaser 框底 2553.7 |
| gloss（10 调用、30 headwords） | 0 missing |
| residual（简体字残留扫描） | 0 hits：39 字集（ko 先例）SVG 全文 0 命中、print 文字层 0 命中；OpenCC 3810 字集全版扫描仅 19 字命中且全为核心已有的冻结日文汉字（号/学/横/会等日文常用字）；新增字符库存 175 字中简体-only 0 字；植入陽性測試（植入「发读见测」4/4 被抓到） |
| web PDF 文字层（pdftotext 字节 print = web，> 0；web < 7MB） | print = web = 46599 字节（逐字节一致）；web 3,536,902 字节 < 7MB；新版 print 文字层字符多重集与已发行版（46592 字节）完全一致（17548 字；7 字节差为 pdftotext 断行/排序 artefact，内容相同） |
| print PDF SHA-256 / 字节 | `f5a55c5dea7e7bb4ebb1de2150516c29e40db82d4042de1509a9546ae8b2704c` / 19,299,006 |
| web PDF SHA-256 / 字节 | `0b2123998445be7f759b9fddd83675758ae8fd7d72fe8e9e8bfccef8f8ddaa4e` / 3,536,902 |
| pdffonts（print + web） | print TC=31、JP=0、SC=0、KR=0；web TC=31、JP=0、SC=0、KR=0（初版为 JP=31、TC=0） |
| text.md | `2026-w49-ja-zh-tw.text.md`，49,573 字节、4580 行（修正前后哈希未变，未重导出） |
| 修正后全部门禁汇总 | 37/37 PASS，FAILURES: none（`gates-ja-zh-tw-fix.py`，日志见 scratch-ja-zh-tw-fontfix/gates.log） |

## 4. 修复记录

- 本版第一轮门禁即全过，无 P7 页脚缺陷（col3_end 1769.7），无修復。
- 注：P7 圖說 credit「歌川國芳 — パブリックドメイン（Wikimedia Commons）」為 W48 已出版的重用值（僅 國→國轉換），非本輪新譯，沿用 W48 定稿。
- 字体变体修正（2026-11-24，font-variant FIXER，0 视频）：
  - 缺陷（协调员于已发行版以 pdffonts 验出，2026-11-24 ~14:40 UTC）：已发行 `issues/2026-w49/2026-w49-ja-zh-tw/2026-w49-ja-zh-tw.pdf` 只嵌日文 CJK 面（LucernaNotoSans/SerifCJKJP，JP=31、TC=0）；读者语为繁體中文，讲解层渲染为日文变体字形。同 W48 已发行版的同类缺陷、ko fixer 已修的 ko-zh-tw/ko-ja 同类缺陷。文字码点正确（简体-only 0 字），只嵌错字体变体。
  - 改动（仅本版 `svglib.py`，5 行；未用 W47 时代 `apply_variant.py`）：L25 `def _jp_index` → `def _tc_index`；L29 `endswith("JP")` → `endswith("TC")`；L39 `_IDX = {p: _jp_index(p) ...}` → `_tc_index(p)`；L90 `"serif": "Noto Serif CJK JP"` → `"Noto Serif CJK TC"`；L91 `"sans": "Noto Sans CJK JP"` → `"Noto Sans CJK TC"`。先例：`2026-w49-nl-zh-tw/svglib.py`（`_tc_index`）与 ko fixer 5 行法。改后验：四 TTC 下标全为 3（TC），`_FAMILY` 为 TC，`_jp_index`/`"JP"`/`CJK JP` 无残留（仅 L117 注释列举四变体 `SC/JP/TC/KR`，非路由，与 nl-zh-tw 先例相同）。
  - 重渲染（render lock 12:58:24–13:00:18 UTC，2469MB 可用；`render-fix.sh`）：`run.py`（TOTAL 150）→ `render.py`（print PDF）→ `tools/webpdf.py svg/ Lucerna-VOL6-JA-ZH-TW-web.pdf`。旧版：print `8d15da8f…` / 19,283,456 B，web `4965ef39…` / 3,536,810 B；新版见 §3。
  - 门禁重跑：37/37 PASS（见 §3；`gates-ja-zh-tw-fix.py`）。一次服务重启中断了首轮门禁重跑（13:17），已完整重跑，日志以第二轮为准。
  - 目视：新版 print PDF 8 页逐页看过（110dpi）：无 tofu、无缺字、无版式移位；讲解层为繁體字形（P1 奪冠/譯註、P2 發放/中位數/領錢的日子、P7 易錯診所/讀者園地等）。审阅 PNG 已删（可由 PDF 复现）。
  - 改动文件（修正前哈希快照 `before.sha256` 对比）：仅 `svglib.py` + 2 个 PDF + 8 个 SVG + 8 张 cards PNG + `__pycache__/svglib.cpython-312.pyc`（字节码缓存）+ 本 KIT。内容源（content*.py、bslib4.py、render.py、run.py、.text.md、ABSTRACT.txt、assets/）哈希全未变。未提交、未推送、未插仓、未跑 lint。

## 5. 校对记录

- 自校（2026-11-23）：渲染图目視——P1、P7、P8 在最終渲染上逐頁看過，P2–P6 版式與已全頁目視的英語版同構（同一套日文正文與幾何，僅講解語言不同），其幾何由 run.py 零溢出 + occlusion 0 flags + footer 0 侵入全量覆蓋；無溢出、重疊、壓頁腳。全文精读（fresh-zh-tw.json 164 条新译逐条重读，台灣自然寫法：天皇盃、東京鐵塔、級距、週三等皆正確），零问题；150 题答案逐题复核（p8 compare CLEAN + E 节 key 逐条看）。
- 字体修正后目视（2026-11-24）：新版 print PDF 8 页逐页看过，见 §4；版式数字与初版一致（P7 col3_end 1769.7、teaser 框底 2553.7、run.py 流量端点全同），唯一有意变化为字形。
