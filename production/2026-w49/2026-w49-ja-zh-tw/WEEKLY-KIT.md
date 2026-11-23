# WEEKLY-KIT.md — W49 Japanese (ja) fan-out, Traditional Chinese reader edition (ja-zh-tw)

## 1. 来源与定稿状态

- 目标语：日语（ja），VOL.6，2026年11月30日（月）〜12月6日（日）。
- 来源核心：`production/2026-w49/core-ja/`（ja-zh-cn，核心已定稿，r2/r3 两轮完整独立校对渲染成品零问题）。
- 核心成品 SHA-256（动工前已验）：
  - print `Lucerna-VOL6.pdf`: `53f45aabf0204f076317d76a93d4841ee27a584a348da1aa8ceafd32b052396d`（19,267,433 字节）
  - web `Lucerna-VOL6-web.pdf`: `c08d2d834a0c91acc1280c82cbe592a478f0d768a7bea2a08f64c069ccbe728e`（3,444,827 字节）
  - text.md `2026-w49-ja-zh-cn.text.md`: `71ba091d495ea8c7475dbf8b1fb433c1f19fbc656d6befb8780c01800da9d60b`（49,455 字节、4570 行）
- 本版：`production/2026-w49/2026-w49-ja-zh-tw/`。

## 2. 机制（学 W48 ja-de/ja-es 先例）

- 整棵复制 core-ja（排除 svg/、cards/、__pycache__、WEEKLY-KIT.md、ABSTRACT.txt、PDF、text.md；SVG 由构建重跑生成）。
- 目标语日文正文、标题、题干、答案、答案键全部冻结；只换讲解层（简体中文 → 繁體中文原生重寫，絕不拿簡體版轉碼生成；簡繁是兩個獨立版本）。
- 分类：475 个 T 单元替换、438 个 FROZEN 单元逐字节一致、18 SKIP、7 STRUCT、4 TOFILL（原样带入）。
- 重用：W48 ja-zh-tw 的 224 个已译单元直接重用；164 条新译（fresh-zh-tw.json，逐条写就、wrap 预量，含 7 条繁简同形恒等映射：完成句子、全部、填空、造句×2、写真：lumoplank credit×2）。
- 家具（以 W48 出版版为准，VOL.5→VOL.6）：页脚 `Lucerna　日語週報 VOL.6　正文日語　講解繁體中文`；页码行 `第 {n} 版 / 共 {total} 版`（用「版」不用「面」）；gloss 前缀 `譯註｜`；P8 分隔符 `— 第 {pg} 版 —`。
- ABSTRACT.txt：繁體中文原生一段，单行、无 ASCII 双引号。

## 3. 门禁（全部重跑，全部达标）

| 指标 | 结果 |
|---|---|
| run.py TOTAL 150（A2 47 / B1 74 / B2 29；页 10/18/18/18/18/18/12/38；范文 160 字） | TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE |
| freeze baseline 8/8 byte-identical | 8/8 |
| freeze diff vs core（CJK added / removed） | added 412 / removed 414（繁體講解層所致：added 為繁體講解字、removed 為簡體講解字；殘留掃描另證零簡體殘留） |
| p8.py extract 150/150 | 150/150 |
| p8.py compare vs core | CLEAN，keydiff [137, 138, 139, 140]（E 节翻译题，预期） |
| occlusion_audit.py（阳性对照 6/6 先过） | 0 flags |
| footer49.py（teaser 框底 ≤2596，无页脚区侵入） | 0 intrusions；P7 col3_end 1769.7，teaser 框底 2553.7 |
| gloss49.py（10 调用、30 headwords） | 0 missing |
| residual49.py（简体字残留扫描，139 字残留集） | 0 hits；另做植入陽性測試（植入「发读见测」全被抓到，乾淨文本零命中），掃描器靈敏度已驗 |
| web PDF 文字层（pdftotext 字节 print = web，> 0；web < 7MB） | print = web = 46592 字节；web 3,536,810 字节 < 7MB |
| print PDF SHA-256 / 字节 | `8d15da8fe7ae0b4a033fca1885517308eaddc3329123a8ef4377c3135451d013` / 19,283,456 |
| web PDF SHA-256 / 字节 | `4965ef39e297c1ee6d831695490ffdc9f3a9decc913a10ae29bbaebf624eb1ad` / 3,536,810 |
| text.md | `2026-w49-ja-zh-tw.text.md`，49,573 字节、4580 行 |

## 4. 修复记录

- 本版第一轮门禁即全过，无 P7 页脚缺陷（col3_end 1769.7），无修復。
- 注：P7 圖說 credit「歌川國芳 — パブリックドメイン（Wikimedia Commons）」為 W48 已出版的重用值（僅 國→國轉換），非本輪新譯，沿用 W48 定稿。

## 5. 校对记录

- 自校（2026-11-23）：渲染图目視——P1、P7、P8 在最終渲染上逐頁看過，P2–P6 版式與已全頁目視的英語版同構（同一套日文正文與幾何，僅講解語言不同），其幾何由 run.py 零溢出 + occlusion 0 flags + footer49 0 侵入全量覆蓋；無溢出、重疊、壓頁腳。全文精读（fresh-zh-tw.json 164 条新译逐条重读，台灣自然寫法：天皇盃、東京鐵塔、級距、週三等皆正確），零问题；150 题答案逐题复核（p8 compare CLEAN + E 节 key 逐条看）。
