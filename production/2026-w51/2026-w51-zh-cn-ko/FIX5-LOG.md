# FIX5-LOG — 2026-w51-zh-cn-ko · Method C 字体修正（CJK 双语分层：core SC / reader KR）

- 版：`2026-w51-zh-cn-ko`（简体中文目标语 × 韩语读者母语）
- 日期：2026-12-11（UTC 13:58–14:15，fix agent）
- 依据：Method C proof（2026-12-10/11，`hidden_files/w51/scratch-methodc-zh-cn-ko-proof-dec10/METHOD.md` + `CENSUS.md`， verdict PROVEN）。本版是 W51 CJK 修正战役的最后一版（21/21）。
- 缺陷（census v2 FINAL）：reader 层 7 个汉字（是×2、句×1、股×1、座×1、不×1、而×1），其中仅 座、股 2 个字形在 KR–SC 差异集里、肉眼可见；其余 5 个 KR 与 SC 字形相同、不可见。Sweep 报的 7 个（第 案 叫 影 版 没 售）全是 artifact（`答案见第8版` 与定义句 `电影还没上映，先买票，叫预售。` 均为 CORE），未追。
- 未做：未校对（另派独立校对）、未 commit、未 push、未碰 weekly-direct、未碰 core-zh-cn、proof scratch 未动、未删任何东西。

## 改动（7 个源文件，proof diff 原样应用）

Proof `build/` → installed copy，**不含** harness repoint（5 个 content 文件的 `OUT` 保持生产绝对路径；`render.py` / `render_pdf.py` 的 `BASE` 未动、那两个文件不在 fix 内）：

| 文件 | diff | 内容 |
|---|---|---|
| `bslib4.py` | +397 / −5 | Method C：SC_TERMS 56、KR_FORM 空、seg_title/seg_gloss/seg_note/seg_key/seg_prose + ". " 句切（v1→v2 关键修，reader 16→7）+ Flow 接线 |
| `svglib.py` | +99 / −7 | `_ko_index`（KR → TTC idx 1）、`_CMAP`/`_FAMILY`/`_PATH`/`_IDX2` KR 行、layer 标记、`_char_font(..., layer="core")`、marker-merge、space-restore 尾部 post-pass；core `_IDX` 仍为 SC（idx 2） |
| `content12.py` | 42 处 wrap | sans → seg_title、serif → seg_prose |
| `content34.py` | 23 处 wrap | 同上 |
| `content56.py` | 22 处 wrap | 同上 |
| `content7.py` | 15 处 wrap | 同上 |
| `content8.py` | 2 处 wrap | 同上 |
| 合计 | **104 处 wrap**，跳过 1 处（UnifrakturMaguntia masthead） | |

核验：installed 与 proof `build/` 逐文件 diff，只差 5 个 content 文件的 `OUT` 行（预期内）；installed 与 `build-pristine/` 的 diff 数与 proof 完全一致；7 文件均 parse 通过；`render.py` / `render_pdf.py` 与 pristine 逐字节相同。

## 构建（render lock 13:58 UTC 认领、完成后释放；内存门全程 AVAILABLE ≥ 500 MB，无清缓存）

- Freeze baseline（core-zh-cn，`tools/freeze.py baseline`）：**8/8 byte-identical**，core SVG 未动。
- `run.py`：**TOTAL 150，0 overflow，0 warning**。A2 60 / B1 64 / B2 26；页 1:10、2–6:18、7:12、8:38；单选 49 / 完形单选 11 / 完成句子 69 / 写作 1 / 词汇配对 20；writing model 132 字。
- SVG：p1–p6 与 published 逐字节相同；仅 p7-ciyu.svg、p8-ceyan.svg 各差 2 行；8 个 SVG 与 proof build 逐字节相同；cards 与 proof 相同。
- `render.py`：FAT print PDF 26,589,601 B，SHA 与 proof **逐字节相同**（见下表）。
- Print slim（`tools/jpeg_passthrough.py`，JPEG passthrough + A4 × 150 PPI q80）：7/7 图片替换、0 跳过，26,589,601 → **9,632,728 B**（36.2%）。文字层逐字节相同（pdftotext plain SHA `80be09bc44e506b616433099ce0009e1ae14552cb9f7f029ba58e144e67ce42f`、layout SHA `09acd56b6e3a7dc28e00051eba48a12e650fd5eac838b1a7e80c7cfdf5f7cde0`，slim 前后一致）。
- Web PDF（`tools/webpdf.py`）：raw 3,163,217 B。Proof raw 为 3,163,219 B、SHA 不同——已定位：仅 24 个 FontFile2 子集字体流字节不同，解压后长度相同、glyph 顺序与 cmap 相同，差异仅为字体 `head.modified` 时间戳 + 由此派生的校验和（6 字节级差异，obj 10 实测）；内容流、图片流、全部 308 个对象其余部分相同。属 webpdf.py 跨进程不可复现的 SHA，非构建差异。
- Web slim（`tools/flate_to_jpeg.py --quality 80`）：7/7 替换、0 跳过，JPEG 尺寸与 published 逐字节相同（46,260 / 17,123 / 25,498 / 14,861 / 14,041 / 23,321 / 11,146 B）；1,848,700 B（proof 1,848,702 B，同上 2 字节字体时间戳原因）。文字层与 raw 逐字节相同。

## 最终文件 SHA（installed 目录内）

| 文件 | 字节数 | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-zh-cn-ko.pdf`（print，slim 后） | 9,632,728 | `817c5be9e22b0a155abd7f1dba7170544110cd0f047e574175ec0bbaa7e91916` |
| `Lucerna-VOL8-zh-cn-ko.pdf`（FAT，scratch 参考） | 26,589,601 | `bbc3e1cd2b9a3ea3e06c2a1fab98c9c65d5a9bedec41fffdaaa7d6daf6a5460e`（= proof） |
| `Lucerna-VOL8-zh-cn-ko-web.pdf`（web，slim 后） | 1,848,700 | `677d8fc8c739a9839b46c74efaef1354637c8ef959f948dd5f88be7801f6bf9a` |
| `Lucerna-VOL8-zh-cn-ko-web.pdf`（raw，scratch 参考） | 3,163,217 | `a167384866247ef1578a444d7d05b3936b77b2537ae8afd1b4b383952af8572c` |
| `2026-w51-zh-cn-ko.text.md` | 50,661 | `88686a6b6fd812828e4c40685e266289f8a29b9b1626a5faff236cd1feb4a128`（**未变**，与 published 一致） |
| `ABSTRACT.txt` | 328 | `dfee8aee83c3cd9d104474dfc9b426781f71c393c3a18f73ca28457e3d9627cd`（未变） |

Print slim 后 9,632,728 B 仍超 1,000,000 B soft target——按既定规则 ACCEPTED as-is（print PDF 不进 commit），不作问题。

## 门禁结果（全过）

- Freeze diff（core → edition）：added CJK 3,464 occ / 373 distinct——**全部 Hangul，0 added Han**；added Latin 171（与 proof 同类：reader 层 Latin + 重排切分的 pinyin 片段，`--strict-latin` 不适用）。
- P8：`tools/p8.py compare` **CLEAN**（core 150、edition 150，missing/extra/uncertain/keydiff 全空）；three-way 150/150 ×3（registry vs core、registry vs 印出 keys、noted set edition/core 各 150/150；Q150 印出 key '✓'，by design）。Registry 与 proof registry.json 逐字节相同。
- Line scan：**1,090/1,090 行，0 mismatched，PASS**（零 adjudication）。新 family：Noto Serif CJK KR ×4、Noto Sans CJK KR ×2（p7：1 serif + 2 sans；p8：3 serif）。
- Kinsoku 行扫描（自写，1,090 行）：15 个候选，**全部与 published 逐字相同、0 个新增**——13 个 '·' 选项分隔符换行、1 个 p1 行首 '》'、1 个 p6 行首 '%'，均为 published 既有排版（0 行文本变化，故 fix 未引入任何新断行）。PASS。
- 文字 multiset（PyMuPDF，逐页）：FAT print vs published、slim print vs published、slim web vs published、FAT print vs raw web、slim print vs slim web——**5 组 × 8 页全部 0 diff**。
- Render diff（PyMuPDF，100 DPI）：FAT print vs published max **0.000004**（p7 0.000004、p8 0.000001、p1–p6 0.000000，与 proof 一致）；slim web vs published max **0.000004**（同 pattern）；print-vs-web parity（FAT print vs slim web）**与 published 自身 parity 8 页逐值完全相等**（0.001090 / 0.000559 / 0.000191 / 0.000137 / 0.000275 / 0.000002 / 0.000141 / 0.000190）。
- Slim print vs published：max 0.000570（p1）、mean 0.000239。已定位：**差异 100% 在照片框内**（p1 框外 mean 0.000000、max 0.000；p5/p7 框外 mean 0.000001，框外 max 为照片边缘 1 像素级抗锯齿）；p6（无照片）0.000000 作对照。属 JPEG q80 + A4×150 下采样效应，非文字退化。Slim parity 实测：0.001006 / 0.000415 / 0.000150 / 0.000118 / 0.000218 / 0.000002 / 0.000097 / 0.000137（比 published parity 小：slim 后 print 照片更接近 web 的 JPEG 照片，方向符合预期）。
- Occlusion：**0 flags**（selftest OK）；boxtitle：56 titles、876 body lines、**0 DEFECT、0 OBSERVE、0 marginal**；spill：36 boxes、157 candidates、**0 SPILL**（157 OBSERVE）。
- `pdffonts` 最终 print **与** web：仅 SC + KO，**0 TC、0 JP**；KR 面恰 3 个（NotoSerifCJKkr-Regular ×2、NotoSansCJKkr-Regular ×1，与 proof 一致）；published 为 0 KR 面（确认 published 缺陷仅在 reader 层）。
- Pixel check（FAT print 与 slim 后最终 print，两组数字完全相同）：座 serif core → SC（n=3，0/3 KR wins）、座 serif reader → KR（n=1，1/1）、股 serif core → SC（n=1，0/1）、股 serif reader → KR（n=1，1/1）；published 每行均为 SC（缺陷）。4 行全部 decisive。
- 目检（自渲 PNG）：p1/p5 FAT 渲染与 published **逐字节相同**；p7 FAT 仅 face 切换处不同；slim 版 p1/p5 照片干净、无可见 JPEG 退化；P8 key-103 特写（103. C — 유행어에는 句를 쓰고, 股나 座를 쓰지 않는다。）在 FAT 与 published 中坐标相同、无重排、无裁剪重叠；slim 与 FAT 的 key-103 特写逐字节相同。p1/p5/p7 均无 clipping/overlap/degradation。

## Scratch

`hidden_files/w51/scratch-methodc-zh-cn-ko-fix-dec11/`：published print/web 副本、FAT print、raw/slim web、全部 gate 脚本与日志（run/render/webpdf/freeze-diff/line_scan/kinsoku/text_identity/render_diff/pixel_check + slim 版 pixel_check、eye-*.png）。Proof scratch 未动。

## 下一步

由 coordinator 另派独立校对（不得由 fix agent 自校）；校对通过后走更正 commit（print PDF 不进仓，web PDF + text.md SHA 按上表）。
