# WEEKLY-KIT — Die Lucerna VOL.7 · DE 扩散 C 组 · 读者简体中文 · 2026-W50

Edition：`2026-w50-de-zh-cn`（目标语 de，读者母语 zh-cn）。
刊期：2026-12-07–2026-12-13。VOL.7。
核心：`production/2026-w50/core-de/`（已定稿，填数前 round7 零问题）。
核心指纹（de-sync-C 同步时实测，未动）：
print `Die-Lucerna-VOL7-de.pdf` 14,186,574 B，sha256
`ca9f8cdc29655ba35d3dc1571e1812244e99d736dd19c15c4e4af4f2f2467248`；
web `Die-Lucerna-VOL7-de-web.pdf` 1,672,388 B，sha256
`896e6717ac40999c29769bf0a08b3c4a354f78d1bc4a14f86daea54f604c243c`；
text `2026-w50-de-zh-cn.text.md`（核心目录内同名文件）45,813 B，sha256
`370a0feb64f4c245dc499cf951d6c7c48eef5fa6c646809b90a3db3df72fd568`。
德语正文、数字、事实与答案键全部冻结自核心——只把讲解层按简体中文
原生重写（繁体中文版各自原生，绝不互译；本版与 zh-tw 版无任何互译关系）。

制作：`hidden_files/w50/scratch-de-fanout-C/`（transform_de.py +
tables_zh_cn.py + furniture.py + export_de_c.py + adjudicate_de_c.py，
W50 DE 扩散机具）。上一任 attempt4 已定位并修复全部几何缺陷，
本轮（接续）独立重跑全部机械门禁并重新渲染，不重做已核实的翻译。

## 交付物

- Print PDF：`Die-Lucerna-VOL7-de-zh-cn.pdf`，15,658,941 B，8 页，sha256
  `998866036ccea99cd765e8c32aa39dbbb98cc8771876aa2b2e4eaa1ade511d59`（fix3 重渲染，2026-12-05 04:38）。
- Web PDF：`Die-Lucerna-VOL7-de-zh-cn-web.pdf`，2,002,611 B，8 页，sha256
  `04ab91da9382afb67e00a9aa0c7fe21e00ea9fd58a67102fe7b58c258a2ff7ba`（fix3 重渲染，2026-12-05 04:39）。
- Text：`2026-w50-de-zh-cn.text.md`，46,087 B，1195 行，sha256
  `c26b9697013d1bdfd86bdaeda40d6ef6f039915e73cdf25cd67e424b71e7ea17`
  （含 Answers 附录 1–150 与 6 幅图片说明 + 出处；fix2 重导出，含 etvous 翻译句；fix3 重导出 SHA 不变——内容串未动，换行只在 SVG 渲染层）。
- Cards：`cards/` P1–P8 PNG 1950×2700，共 8,964,340 B（fix3 重渲染）。
- ABSTRACT.txt：简体中文单行，无 ASCII 双引号，334 B，sha256
  `b87ca80ca87a2d7814fad067554fca8edff24bae8092de1e12b667294aec398f`。
- TO-FILL 9 项原样保留（见下文“TO-FILL 9 项”一节）。

## 制作经过（attempt4 遗留缺陷 → 本轮验证）

- 前任 attempt4（2026-11-30 23:00–23:57）核查：3 版 8 SVG 已渲染，
  0 张 PDF；定位 3 处几何缺陷并修复（fix_boxes.py）：
  (1) P2 练习 25–28 溢出页外（Und-Sie 盒译文 +90/+119px 推后练习区，
  末行 y=2927）：三版 content12.py 删除 Und-Sie 译文段；
  (2) ko P5 末题溢出 88px（同源 +61px）：仅 ko 版 content56.py 删除
  该译文段，**本版 P5 实测 2465 fit，译文保留**；
  (3) content34.py §5 replace_nth bug：P3 eh 含两条译文 term、P4 eh 无 term
  （P4 末行译文溢出盒底 26px）：#2 term 从 P3 eh 移到 P4 eh，
  译文段本身不动。
- 本轮接续（2026-12-01 02:0x UTC）独立重跑 `run.py`：rc=0，
  TOTAL 150，0 FLOW OVERFLOW / TOO WIDE；8 张 SVG 与 attempt4 修复后
  渲染逐字节相同（SHA 汇总 `4a1abb107ffe7639` 不变）。
  逐版重渲染取渲染锁串行（render_de_c.sh：noclobber 取锁、读回验 token、
  每 10 秒轮询、释放前验 token；本版直接取锁成功，每次渲染前查内存
  ≥500MB，实测 932–1142MB）。

## 门禁结果（全部独立重跑）

- `freeze.py baseline`（本版自复现）：**8/8 SVG byte-identical**
  （freeze-baseline-zh-cn.log，de-sync-C 重跑）。
- `freeze.py diff` 核心 vs 本版（freeze-c-zh-cn.json）：
  新增 CJK 2140 字（简体中文讲解层），新增 Latin 串 231，
  全部为讲解层；旧德语串（Mittwoch / Entwurf-ist-falsch /
  stand nicht fest / spielte / Darts-Wurf / stehen noch aus）0 残留。
- 冻结裁决 `adjudicate_de_c.py`：工具 **FAIL**，人工裁决 **PASS**
  （adjudicate-zh-cn.log）。Layer B 渲染串 0 未解释；Layer A 仅
  3 删 + 4 增未解释，全部是本次同步有意的新译文（TR 表未收）：
  删 `560,92 ist nicht der Beschluss.` → 增 `560,92 不是决议。`；
  删 `Der Termin steht fest`（核心 Q91 注）→ 增 `日期已定`；
  删 `der Wurfpfeil`（核心 Q75 注一次）→ 增 `飞镖`；
  增 `die Kerze = 蜡烛`（round1 问题 2）。
  旧译文（`草案还不是决议。`/`掷镖`/`日期未定`/`蜡做的光`）均为
  TR 表值，删方已解释。CODE-DIFF 2 项（仅 PDF 文件名两处：
  `Die-Lucerna-VOL7-de-zh-cn.pdf` vs 核心 `Die-Lucerna-VOL7-de.pdf`；
  本版与核心同用 SC 字体，无字体字面差异——de-sync-C 独立重跑实测）。
- `p8.py compare` vs 核心：**CLEAN**，150/150 noted，missing=[]，
  extra=0，keydiff=[]（p8-compare-zh-cn.json，de-sync-C 重跑；Q91 键
  现为 A，与核心一致）。
- `occlusion_audit.py`：自检 OK（6 类 planted 全触发，干净对照静默）；
  **0 flags**，核心 0 flags，NEW vs core 0（occlusion-zh-cn.json）。
- 栏头出框扫查 `sweep_de_c.py`（es 版 sweep_text_overflow.py 改编，
  只改版名列表）：**0 flags**（right>1890 或 y>2690）。
- `boxtitle_check.py`：**0 DEFECT**，0 OBSERVE（35 titles, 300 body
  lines；fix4 已修 P5 `WRAPPED & DSCHUNGELCAMP` 24→23pt）。
- `spill_sweep.py`：**0 SPILL**，84 OBSERVE（均为已裁定非 spill 类别）。
- Print/Web 文字层：各 8 页，各 **46,757 B，逐字节相同**（pdftotext）。
- P8 最小字号：print 与 web 均为 **9.75pt**（PyMuPDF 实测，恰为下限，
  与核心同）。
- `.text.md` 重导出：SHA `3dd069b9…`，登记表页分布
  {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}，与核心 verify.py 一致。

## 冻结裁决（逐项）

- P6 数字框（`DIE ZAHLEN` 5 行：555,94 / 316 : 260 / 0,1 / 4,98 / 66,80）
  与图表 bars（49/58/63/66.80）与核心**逐字相同**，三行 recap 数字
  一律留德语原文，绝不翻译（源码级 diff 验证）。
- P8 简析逐条核对（audit_notes.py）：149 条 notes，flagged 6 条，
  全部合法——德语词本身作答案（`Deutschland + Ticket`）或可分动词
  词干引用（`zündet … an`、`denkt … nach`、`an-`）；**无漏译**。
- Q75 核对：题干 `Bei Darts wirft man einen ___.`、键 `Pfeil`、
  答案注 `Pfeil (飞镖)` 三方一致；核心注为 `der Wurfpfeil`
 （de-sync-C 已按核心 fix2 E4 改，旧注 `掷镖` 指投掷动作，不准确）。
  不定式一致性另查 Q93–96：题干括号原形 (werden)/(suchen)/(beginnen)
  与键 wurde/sucht/beginnt 及注 `suchen → sucht`、`beginnen → beginnt`
  逐题一致。
- 6 幅图片说明全部进 `.text.md`（P1 纽伦堡圣诞市场、P3 银烛台、
  P4 头球、P5 1903 年降临节日历、P7 国会图书馆阅览室、P8 1905 年足球），
  图说为简体中文，credit 行保留原文。

## TO-FILL 9 项（核心 KIT §8，填数前原样保留）

源码级计数与核心完全相同（披露句为冻结德语正文，一字未动）：

1. Bundesliga MD12 结果（P4 `stehen noch aus — sie erscheinen in VOL.8`，
   表格注 `nach dem 11. Spieltag`）——核心 2 处，本版 2 处。
2. DFB-Pokal 16 强结果（P4 `alle acht Ergebnisse erscheinen in VOL.8`）——1/1。
3. 手球欧锦赛结果（P4 `die Ergebnisse erscheinen in VOL.8`）——1/1
   （de-sync-C 已按核心 fix3 改措辞；结果本身仍未出）。
4. Spotify Wrapped：全期只写预测（`voraussichtlich` 8 处，与核心同数）。
5. 飞镖世锦赛抽签：正文完全未提（`Auslosung` 0 处），静默结转 VOL.8。
6. 冬季两项 Hochfilzen 结果（`stehen noch aus`，全期 3 处）——3/3
   （de-sync-C 后手球句不再含该短语，核心同数）。
7. 联邦参议院日期：**已填**——核心 fix2 定为 2026 年 12 月 18 日
   （周五）全会，`ein Termin stand nicht fest` 已 0 处；Q91 键现为 A
   （`Der Termin steht fest` / `日期已定`）。
8. 真实读者来信：P7 披露句已按简体中文译出（`编辑部说明：…`，在 P7 SVG 在位）。
9. MD12 后积分榜（P4 表格明确标注 `nach dem 11. Spieltag`）——2/2。
（注：pdftotext 栏间穿插会把跨行披露句拆开，文字层核对以源码计数
为准；freeze Layer B 已证无冻结串丢失。）

## 图片授权（assets/CREDITS.md，三版相同）

6 幅入版图片全部明确公版/CC0，图说出处印在图下：

- christmarkt.jpg（P1，W50 新图）：19 世纪纽伦堡圣诞市场石版画，
  未知作者，PUBLIC DOMAIN（Wikimedia Commons API 2026-11-30 核验）。
- chanukkia.jpg（P3，W49 复用）：Pietro Borrani 银烛台，都灵约 1830，
  CC0（大都会博物馆藏品照）。
- kopfball.jpg（P4，W45/W48 复用）：美军足球锦标赛头球，DVIDS，
  PUBLIC DOMAIN（图说不声称是德甲/欧战画面）。
- christkind.jpg（P5，W47/W48 复用）：Richard Ernst Kepler《基督之子
  的国度》1903 年降临节日历，PUBLIC DOMAIN。
- lesesaal.jpg（P7，W47/W48 复用）：Carol M. Highsmith 国会图书馆
  主阅览室，PUBLIC DOMAIN。
- fussball1905.jpg（P8，W47/W48 复用）：1905 年瑞士首场国际赛，
  未知摄影师，PUBLIC DOMAIN。
- 未入版：nikolaus.jpg、weihnachtsmarkt1930.jpg、fussball.jpg 仅存
  于 `assets/`，本期未用。

## 同步（de-sync-C，2026-12-01 UTC）

- 基线：core-de round7 定稿（print `ca9f8cdc…`、web `896e6717…`、
  `.text.md` `370a0feb…`）。同步员 de-sync-C，工作日志
  `hidden_files/w50/scratch-de-sync-C/SYNC-LOG.md`。
- 改动（`apply_sync_C.py`，每处 old 恰出现 1 次，断言通过）：
  fix1 Mittwoch→Donnerstag ×3；fix2 E1 560,92 新定性句 + P7 引句
  `Wer 560,92 zitiert, zitiert einen alten Stand.`；fix2 E2
  `wird … gespielt`；fix2 E3 Bundesrat 18. Dezember + Q91 键 B→A；
  fix2 E4 `der Wurfpfeil`；fix3 手球 `spielt`（整句按核心，
  含 `die Ergebnisse erscheinen in VOL.8`）；fix4 P5 框题 24→23pt；
  round1 问题 2：P7 工具箱 `die Kerze = 蜡烛`。
  读者语注按 B 组先例译出（不用德语原文）：Q75 注 `飞镖`、
  Q91 注 `日期已定`、P7 gloss `560,92 不是决议。`。
- 重渲染：`run.py` rc=0、TOTAL 150、零 OVERFLOW；`render.py` +
  `webpdf.py` 取渲染锁串行（首轮 3 分钟取锁成功；锁协议见 SYNC-LOG）。
- 同步完不等于定稿：重校由协调员另派（SOP §8.4）。

## fix2（etvous 翻译补齐，2026-12-02；详见 FIX2-LOG.md）

- 问题：round3 唯一问题——P2 UND SIE 写作提示无中文翻译（`content12.py:204–210`）。
- 修法：加翻译段落 `你有德国月票吗？取消还是继续？想买什么礼物？用德语写两句话发给我们。`（20pt sans GREY）+ 框高按两段计（`-60` 修正多预留）。
- 三产物（重渲染后）：print 15,658,945 B `715ab5d0…`；web 2,002,602 B `e9ff3203…`；`.text.md` 46,087 B `c26b9697…`。
- 门禁全绿：freeze 8/8、occlusion 0、p8 150/150 CLEAN、boxtitle 0 DEFECT、spill 0 SPILL、print/web 文字层各 103,243 B 差 0、P8 最小字号 9.75pt；五层核查通过；8 卡目检通过。
- 独立核验（2026-12-05 01:0x UTC，本核验员重跑 `gates_fix2.py` + boxtitle/spill，日志 `scratch-de-c-etvous-verify/gates/zh-cn/`）：三产物 SHA 与上文逐字节一致，未重渲染。freeze 8/8、occlusion 0、p8 150 keys / noted 150 / compare EXTRA_ONLY（extra=[150]，第 150 题 `offene Aufgabe` join 边界抖动；上一任跑为 CLEAN，missing/keydiff 两次均为 []，门禁口径 CLEAN 或 EXTRA_ONLY 均满足）、boxtitle 0 DEFECT（35 titles / 302 body）、spill 0 SPILL（85 OBSERVE）、print/web 文字层各 103,243 B 差 0、P8 最小字号 9.75pt。**核验结论：修复已落地，门禁全绿。**
- 修完 ≠ 定稿：round4 由协调员另派。

## fix3（kündigen 断词修复，2026-12-05；详见 FIX3-LOG.md）

- 问题：round4 唯一问题——P2 `译注｜` 注释框内 `kündigen` 被无连字符断成 `kü / ndigen`。
- 根因：`svglib.py` 的 `wrap()` 词完整性修复只认 ASCII `[A-Za-z]` 为拉丁字母，`kündigen` 被看成 `ndigen`，kinsoku 拆开的碎片未被接回。
- 修法（治本）：拉丁定义扩到带重音拉丁字母（`svglib.py:365–366,395–396`，`_LATIN = "A-Za-zÀ-ÖØ-öø-ÿĀ-ſ"`；`×`/`÷` 排除）。内容文字一字未改（`content12.py:174` gloss 原文不动）；核心未动。
- A/B 核验：旧逻辑 vs 新逻辑重跑，仅 P2 一处不同（5 个文本 run：L1 行末 `· kü`→`·`，L2 行首 `ndigen`→`kündigen`），其余 7 页逐字节相同；行数 6 行不变、框高不变。
- 三产物（重渲染后）：print 15,658,941 B `99886603…`；web 2,002,611 B `04ab91da…`；`.text.md` 46,087 B `c26b9697…`（与 fix2 相同）。
- 门禁全绿：freeze 8/8（本版与核心各 8/8）、occlusion 0、p8 150/150 EXTRA_ONLY（extra=[150]，与 round4 一致）、boxtitle 0 DEFECT、spill 0 SPILL、print/web 文字层逐页逐字节相同（各 103,245 B）、P8 最小字号 9.75pt、`.text.md` 附录 distinct 150；五层核查通过；8 卡目检通过（P2 修复处放大核验）。
- 修完 ≠ 定稿：round5 由协调员另派。

## 附注

- 摘要数字：本版 ABSTRACT 写 2027 年联邦预算为 5559.4 亿欧元
  （€555.94bn 的正确换算，与日语版摘要 5559.4億ユーロ一致）；
  核心 ABSTRACT.txt 写的是 `555.94 亿欧元`（少 10 倍），那是核心文件
  的旧写法，本版未照抄——核心文件绝不动，留待核心方处理。
- 本版**未定稿**：交付的是可校对的成品，定稿须另派独立全量校对
  一整轮零问题（fix3 已修 round4 唯一问题，待 round5）。本轮未跑 insert.py，未 commit，未 push，未发 Discord。
