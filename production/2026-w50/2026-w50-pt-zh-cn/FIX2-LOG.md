# FIX2-LOG — 2026-w50-pt-zh-cn（M6：`.text.md` 导出丢内容）

- 版：`2026-w50-pt-zh-cn`（pt 核心 × 简体中文读者），VOL.7，刊期 2026-12-07–2026-12-13
- 收尾员：pt-zh fix2 收尾，2026-12-01 UTC
- 依据：`proofread-round2.md` §1 M6（中等 1 项，4 处子项：5 条图注 + 出处、3 个配对词、2 处金句页码、`O TETRA` 小标题缺失）。印刷成品（print/web PDF）round2 零问题，问题只在交付物 `.text.md`
- 红线遵守：只做核验与日志；未重渲染、未改 `.text.md` 以外任何版文件、未跑 insert.py、未 commit、未 push、未发 Discord、未跑 lint --write、未手改 index.json、未取渲染锁；未直接 import 任何 `content*.py`；工作日志均在 `hidden_files/w50/scratch-pt-zh-fix2/`，未用 /tmp

## 1. 修复经过（修复方已完成，本收尾只核验）

- 根因：共享导出工具 `production/2026-w50/core-ko/textmd.py` 的全局去重把后出现的配对词（`a taça`、`a vela`）与金句页码标注当重复丢掉；图注根本未被采集（见 round2 M6「根因」）。
- 修法：修共享导出工具——`caption()` 随正文导出；模块级配对词表与金句页码标注按调用点保留，不参与全局去重；短标题准入（修复脚本 `scratch-pt-zh-fix2/export_textmd_fix2.py` 头注）。
- 两版 `.text.md` 均于 2026-12-01 02:53 UTC 由修复方重生成（修复前旧版备份在 `scratch-pt-zh-fix2/2026-w50-pt-zh-cn.text.md.orig`，865 行）。
- 本收尾未动 `.text.md`，只核验。

## 2. M6 逐项核验（本收尾独立重跑，`scratch-pt-zh-fix2/verify_fix2.py` → `verify_fix2-fix2closeout.log`，ALL PASS）

新 `.text.md`：**36,097 B，897 行**（旧 35,063 B，865 行；diff **+32 行、−0 行**，纯新增）。计数：`O TETRA` 1×、`a taça` 12×、`a vela` 14×（旧版分别为 0×/10×/13×）。

### (a) 5 条图注 + 出处行——全部恢复（.text.md 与 print 双侧核对）

| # | 图注（.text.md 行号） | 出处行 | .text.md | print |
|---|---|---|---|---|
| 1 P1 | 巴西利亚马内·加林查体育场（L101） | Foto: Luis Dantas / Wikimedia Commons — Domínio público | ✓ | ✓ |
| 2 P3 | 格拉德·范·洪特霍斯特《朝拜圣婴》（1619–1620 年）（L269） | Pintura: Gerard van Honthorst / Wikimedia Commons — Domínio público | ✓ | ✓ |
| 3 P5 | 图书馆里的学生（L487） | Foto: Gary Todd / Wikimedia Commons — CC0 | ✓ | ✓ |
| 4 P7 | 路易斯·德·卡蒙斯《卢济塔尼亚人之歌》初版，里斯本，1572 年（L677） | Domínio público / Wikimedia Commons | ✓ | ✓ |
| 5 P8 | 圣保罗三月二十五日街，安东尼奥·费里尼奥绘（1894 年）（L873） | Pintura: Antonio Ferrigno / Wikimedia Commons — Domínio público | ✓ | ✓ |

源码行佐证：版内 `gates.py`「images embedded + credits 5/5」PASS（SVG 层 5 处 `<image` + 出处串齐全），本收尾重跑 17/17（见 §3）。

### (b) 两组配对题缺词——全部恢复

| 组 | 恢复的词（.text.md 行号） | .text.md 词数 | print 对照 |
|---|---|---|---|
| P4 B 组（52–55） | `a taça`（L413） | 4 词齐全（o rebaixamento / a rodada / o piloto / a taça） | `55. a taça` ✓ |
| P8 F 组（141–144） | `a taça`（L839）、`a vela`（L843） | 4 词齐全（a taça / o 13º salário / a vela / o rebaixamento） | `141. a taça`、`143. a vela` ✓ |

答案附录未动：150 条，1–149 与 P8 SVG 答案键逐键一致，150 为写作题注（见 verify_fix2.log「appendix 1-149 keys == P8 SVG keys」PASS）。

### (c) P7 金句缺 2 处页码标注——全部恢复

金句区 8 条页码标注顺序为 `1 / 1 / 2 / 3 / 4 / 5 / 6 / 3`（.text.md L719/725/737/761 等行），与 print 一致；其中恢复的两处：

| 金句 | 恢复的标注（.text.md 行号） |
|---|---|
| 第 2 条 «o Palmeiras venceu o Estudiantes por 1 a 0» | `(Página 1)`（L725） |
| 第 8 条 «A árvore do Ibirapuera tem 57 metros» | `(Página 3)`（L761） |

print 侧：`(Página 1)` ×2、`(Página 3)` ×2，计数一致。

### (d) P1 快讯缺 `O TETRA` 小标题——已恢复

`.text.md` L113 `O TETRA`（1×），print 侧 1×；`EM POUCAS PALAVRAS` 第一项小标题齐全。

## 3. 门禁只读重跑（现盘 PDF/SVG，未重渲染；日志在 `scratch-pt-zh-fix2/`）

| 门禁 | 结果 | 日志 |
|---|---|---|
| `gates.py`（版内） | **17/17 PASS**，FAILURES: none | `gates-fix2-cn.log` |
| `tools/p8.py compare`（与 core-pt 比对） | **CLEAN**，150/150 noted，missing=[]，extra=0，keydiff=[] | `p8-compare-fix2-cn.log` / `.json` |
| `tools/occlusion_audit.py` | **0 flags**（自检阳性对照通过，六类全触发） | `occlusion-fix2-cn.log` / `.json` |
| `tools/freeze.py baseline` | **8/8** SVGs byte-identical | `freeze-baseline-fix2.log` |
| `tools/freeze.py diff` | exit 0；新增 CJK **2937** 字（与 fix1 后数值一致）；新增 Latin 299 串（round2 已裁定：全部为讲解层碎片，无新增葡语正文句） | `freeze-diff-fix2-cn.log` / `.json` |
| print/web 文字层一致 | 逐字相同（`cmp` 一致，各 102,679 B）；各 8 页；TO-FILL 各 12 处 | `print-fix2-2026-w50-pt-zh-cn.txt` / `web-fix2-2026-w50-pt-zh-cn.txt` |
| P8 最小字号（PyMuPDF，web P8） | **10.125 pt**（≥ SOP §1.1 让步下限 9.75 pt；最大 34.5 pt） | `p8fontsize-fix2.log` |
| 溢出扫查 `sweep_text_overflow_pt_zhcn.py` | **0 flags**（右缘 >1890 或 y>2690） | `sweep-fix2-cn.log` |

## 4. 产物 SHA（fix2 未动印刷成品，print/web 与 KIT §3 一致）

| 文件 | 尺寸 | SHA-256 |
|---|---|---|
| print `A-Lucerna-VOL7.pdf` | 15,370,112 B（2026-11-30 21:20 UTC，fix1 版，未变） | `82101c28fbeaddc16dab87a2ac11d1adac573dafa49480e381f05cf2f578962f` |
| web `2026-w50-pt-zh-cn.web.pdf` | 1,415,084 B（2026-11-30 21:22 UTC，fix1 版，未变） | `fa7775f09856cdd2dc32ae994bb41303ac31144d46d168d6c6233716a5587dc9` |
| `.text.md`（旧，865 行） | 35,063 B | `b0ddd011e90fdb1f291e41cbe299a838156c6e3c32036b564a29f56f9bbe9bb0` |
| `.text.md`（新，897 行，02:53 UTC） | 36,097 B | `08e1adfb938ac777f19f8ec79a03e4bde4eb01d2ae06cbbb3122c84988cd6372` |

## 5. 结论

M6 4 处子项（5 图注 + 出处、3 配对词、2 金句页码、`O TETRA`）逐项核验全部恢复；门禁 8 项全部重跑通过；印刷成品未动。fix2 收尾完成，待协调员按 SOP §8 安排第 3 轮全量校对（.text.md 再生不触动印刷成品，重校以 .text.md 核对 + 门禁重跑为主）。
