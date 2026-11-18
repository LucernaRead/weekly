# WEEKLY-KIT — Le Lucerna · 法语周报 VOL.5 · 英语（en）讲解版

- 目标语：法语（fr）；读者母语：英语（en）；期号 VOL.5，总第 5 期。
- 刊期：2026 年 11 月 23 日（周一）至 11 月 29 日（周日）；slug 周 `2026-w48`；frontmatter 周 `2026-W48`；weekStart `2026-11-23`，weekEnd `2026-11-29`。截稿：2026 年 11 月 16 日。
- 刊名：`Le Lucerna`。版式：8 版，1950×2700，4 栏，页脚配对标识每版可见，P1 配对徽章可见。
- 练习：150 道（P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42），分级 A2 53 · B1 75 · B2 22。级别徽章 134 枚（P1 10 · P2 12 · P3 18 · P4 15 · P5 14 · P6 15 · P7 12 · P8 38；150 题 − 16 道配对共享题）。P8 答案全部由登记表生成；印出注记 121/150（`tools/p8.py extract` 实测，parse: joined）。翻译题方向为“读者语言题干 → 法语键”（与核心版一致）。
- 词汇表：6 组 gloss（四分之一决赛/黑五、黑五周/圣诞市集、热红酒/圣诞饼干、足球、折扣/电影、法案）+ 词表（圣诞、足球、电影）；金句 8 句，全部逐字出自本期 P1–P6 正文（核心版校验 8/8）；范文《Mon dimanche 29 novembre》100 词，在 80–100 词要求内。以上均与核心版相同；仅讲解层为英语（en）。
- 讲解层：`expl.py` 共 329 键：197 条复用 W47 英语版原文（W47 与 W48 核心值逐字相同），132 条本期新译（116 条核心值变 + 16 条新增键）；另 `OVERRIDE_EN` 25 条，其中 23 条缩短复用的 P8 注记（含 `chart_note` 的 VOL 陷阱修复：W47 复用值 "…follows in VOL.5" 改为 VOL.6，其余 2 条与 fresh 值相同）。`note_wrap` 为 `half`（核心版为 `full`），译注前缀 `gloss_prefix` 为 `NOTE　`（全角空格，SOP §1.1：印刷层无 `·`）。英文版 expl 含 CJK 字符 0 个（U+3000 分隔符除外，共 121 个）。

## 一、内容

各版内容与核心版相同（P1 蓝军进八强 + 都灵周日决赛 + 黑五周五；P2 一周四段；P3 斯特拉斯堡圣诞之都；P4 蓝军/都灵/法甲第 11 轮赛程；P5 黑五 27 日 + 周三电影 21 部新片 + 减废周；P6 参议院社保预算深读 + 截稿声明；P7 精讲/金句/诊所/读者园地/VOL.6 预告；P8 综合评估）。事实来源与图片（6 张公共领域图排入版面：P1 Atget、P2 Bruegel、P3 大教堂明信片、P5 Méliès、P7 Doré、P8 Hiroshige）见核心版 KIT §三、§四，本版不再重复。

## 二、兑现 W47 承诺

与核心版 KIT §二相同：都灵决赛结果部分兑现（15 日首战结果已兑现；半决赛 21 日与决赛 22 日在截稿时尚无结果，文中一律写作日程，P4 设“À SUIVRE”栏明示胜者见 VOL.6）；法国队两战已兑现（12 日 1-3 意大利、15 日 2-1 土耳其，小组第一 13 分，抽签 20 日尼翁），法甲第 11 轮（20–22 日）只登完整赛程预告、结果见 VOL.6；参议院正式投票定于 18 日周三，P6 设截稿声明，结果见 VOL.6；读者园地刊登标注明确的编辑部示例 + 法语说明 + 英语说明（截至付印未收到 VOL.5 投稿，VOL.6 兑现点评真实投稿的承诺；投稿只认用户直接发来的，不查邮箱）。

## 三、构建与复现

构建目录：`production/2026-w48/2026-w48-fr-en/`（由核心版 `core-fr` 复制 `*.py` + `assets/`，仅替换 `expl.py`；`content8.py`、`bslib4.py`、`run.py` 与核心版字节相同）。构建与门禁解释器均为 `~/workspace/weekly-git/tools/venv/bin/python`（Pillow 13.0.0；系统 python3 度量不同，禁用）。与核心版的差异：`svglib.py` 仅 `_D5_READER = "latin"`（核心为 `"cjk"`）一行不同；`content12.py` 1 行（`sommaire_title` 24→21）、`content34.py` 2 行（`head_dieppe_ex` 25→21、`head_mots_fetes` 23→21）、`content56.py` 1 行（`head_mots_photo` 23→21）、`content7.py` 1 行（`head_clinic` 23→22）；`render.py` 仅 BASE 路径与印刷 PDF 名两处不同。

复现：

```bash
cd ~/workspace/weekly-git/production/2026-w48/2026-w48-fr-en
~/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/*.svg
~/workspace/weekly-git/tools/venv/bin/python render.py      # -> cards/*.png + La-Lucerna-VOL5-fr-en.pdf
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL5-fr-en-web.pdf
```

`.text.md` 由源稿导出器从 `content*.py` 源稿导出（非 PDF 反抽），见工作记录 `hidden_files/w48/scratch-fanout-fr/export_lang.py`（复用 W48 核心版导出器 stub，含 P7 Doré 图注 stub-insert 修复）。

## 四、门禁输出（实测，2026-11-16 22:32–22:36 UTC，全绿）

- `run.py` exit 0（run7），零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`（`tools/head_check.py` PASS）；TOTAL 150（按版 10/15/18/18/17/18/12/42；按级 A2 53 · B1 75 · B2 22）。终值：P2 col3 1418.75、P7 B1 流 851.49（Doré 位 867.49）、P8 电池流 1513.52、P8 答案流 2106.15（Hiroshige 图已排入）。
- `tools/occlusion_audit.py`：**0 flags**（真实审计，不带 `--selftest`；自检 OK：6 类阳性对照全部触发，干净对照静默）。
- `tools/p8.py extract --total 150`：印出注记集 **121/150**（parse: joined）。`p8.py compare`（对核心版 P8）：**CLEAN**，missing=[] extra_count=0，keydiff `[150]`（仅写作题键为读者语言说明，属预期）。
- 冻结：`tools/freeze.py baseline`（`--build` 本版目录）：**8/8** SVG 字节一致（p1 `049e917b6943508e`、p2 `4951858ab18613a9`、p3 `d0be6082f647c385`、p4 `faeab13b0713d499`、p5 `abe6bd7a09eeab12`、p6 `7fec0e161ae738eb`、p7 `89a46c3561cdbbaa`、p8 `d83511370438a213`，前 12 位）；核心版 SVG 完整性复核通过（重跑未改动核心）。`freeze.py diff` 对核心版：新增 CJK 字符仅 7 个，全部为 U+3000 重排分隔符（W47 en 前例：14 个，属接受范围）。
- 印刷版 PDF：8 页，**17,614,609 字节**，SHA-256 `0fa8bfd9a59dd3cfe5620f125a3f5004d8a83c523565b50d6c61757d0c4441ea`。渲染：2026-11-16 22:31:49 UTC 抢到 `render.lock.d`（起渲前可用内存 1072MB，≥500MB 新门；owner.txt 已写），`render.py` rc=0（22:32，8 张 PNG + 印刷 PDF），`webpdf.py` rc=0（22:32），锁立即释放（先删自己的 owner.txt 再 rmdir）。
- 网页版 PDF（`tools/webpdf.py`）：8 页，**1,674,211 字节**（< 7 MB），SHA-256 `b171d9bcdc21f7e8794c39b4dea617fd1e68756593cc470250a8f0134604ffae`；`pdftotext` 印刷版/网页版文字层逐字节一致（默认模式各 47,735 字节，`-layout` 模式各 104,825 字节；词级多重集亦一致）。
- `.text.md`：`2026-w48-fr-en.text.md`，**47,694 字节**，SHA-256 `7c8afdc3a8c3a06cd09f4a47bf102a77a394d6a971e72e1f15546276af953934`（45,584 字符、549 条目、150 题；run7 后重导出）。
- `ABSTRACT.txt`：一行英文，无 ASCII 双引号。
- P8 最小字号：**11.62pt**（PyMuPDF 实测，≥ 9.75pt 下限；498 个 span）。
- §1.1 逐项：纸色、禁金色、禁 `·`、VOL.5 均 PASS（门禁脚本逐项实测）。
- 150 键复核（对核心版）：150 键逐项比对，仅 Q150 不同（写作题键为读者语言说明）；其余 149 键与核心版逐字相同。
- MCQ 完整性：45 个题体、1523 渲染行，0 缺陷、0 未定位。
- 奶油盒标题扫描：32 个标题、294 行正文，0 DEFECT、0 OBSERVE、0 marginal。溢出扫描：33 盒、110 候选，0 SPILL。引号普查：0 缺陷。PDF 边缘扫描：通过。
- 8 版卡面目视（印刷版 PDF 渲染卡，2026-11-16）：**零问题**。P1 导读条 "QUARTERS　TURIN FINAL SUNDAY" 与法文头条无重叠（实测 0 flags）；P3 圣诞词表、P4 评论员短语框、P6 日程图、P7 Doré 图 + 读者园地双语披露、P8 Hiroshige 图齐全；冻结事实完好（P1 "Dimanche, la finale de Turin."、P7 A2 例句 "Vendredi, nous allons visiter le marché de Strasbourg"、Q16 "Jeudi, nous (visiter) Strasbourg" 原样）。
- `.text.md` 全文通读：无中文残留、无错字，150 题答案注记逐条合理；仅发现 chart_note 的 VOL 陷阱（已修，见 §五）与 band_r2 措辞（已修，见 §五）。

## 五、修正记录（构建 run1→run7，2026-11-16）

- run1：P8 答案流终值 2227.05 > 2170 上限，Hiroshige 图未排入（P8 SVG 含 0 个 `<image>`）→ 缩短 P8 注记（fresh 新译 + `OVERRIDE_EN` 25 条），答案流终值降至 2106.15，图已排入。
- run2→run3：手动 sed 改的 content 文件标题字号被 `build_expl.py` 重建覆盖 → 标题字号补丁全部收进 `PATCHES_EN`（6 条），重建不再丢失。
- run6→run7：真实 occlusion 审计报 P1 导读条英文行与法文头条重叠（TEXTX，261px）→ `band_r1` 由 "LES BLEUS IN THE QUARTERS　TURIN FINAL SUNDAY" 缩短为 "QUARTERS　TURIN FINAL SUNDAY"，重跑 0 flags。另 `band_r2` "BLACK FRIDAY FRIDAY" 措辞改为 "BLACK FRIDAY, FRIDAY　SEE PAGES 4, 5"。
- 奶油盒标题溢出（occlusion 不可见无边框盒）：`sommaire_title` 24→21、`head_mots_fetes` 23→21 + "CHRISTMAS WORDS"→"CHRISTMAS"、`head_mots_tennis` 23→21 + "FOOTBALL WORDS"→"FOOTBALL"、`head_mots_photo` 23→21、`head_dieppe_ex` 25→21、`head_clinic` 23→22。
- 门禁脚本修复（工作记录 `scratch-fanout-fr/gates.py`，仅改我方脚本，不改共享工具）：`occlusion_audit.py` 误带 `--selftest`（只跑自检、不审计）已去掉；p8 extract/compare、occlusion、freeze diff 四处解析改读真实 JSON 键（`noted_set`/`status`/`flag_count`/`cjk_added_total`），此前 4 项误报 FAIL 均为解析问题、原始输出本身全绿。
- 渲染等待：2026-11-16 前台 2 分钟轮询至 22:31 UTC 抢到锁并渲染成功；此前锁与内存（旧 1.2GB 门）长期不满足，22:31 协调员将内存门改为 ≥500MB（实测 render.py 峰值约 281MB）。锁曾被他家连续持有约 30 分钟（21:34–22:04 UTC 创建，无 owner.txt），未删、只记录。

## 六、沿用说明（非缺陷，记入此处）

- 刊头标语 `READ THE FRENCH THE FRENCH READ`（`strapline_mid`）为 W47 英语版复用值，未动。
- P8 答案注记中配对键的格式混用 `=` 与 ` = `（如 22 题 `vote=vote a` 与 87 题 `vote = vote　c`），为 W47 复用值与本期新译的格式差异，内容均正确，未统一。
- 冻结事实（核心版 D9 返修定稿，fan-out 不得改回去）：P1 导读条 "Dimanche, la finale de Turin."（半决赛周六 21 日、决赛周日 22 日）；P7 A2 例句 "Vendredi, nous allons visiter le marché de Strasbourg"；Q16 "Jeudi, nous (visiter) Strasbourg" 原样保留；都灵决赛、法甲第 11 轮、参议院投票结果均按 prévu/à suivre 指向 VOL.6，未补填结果。

## 七、返修 FIX-LOG（2026-11-17，独立复校 round 1，D1 + D2）

- 改动（仅 2 处源码，均未动内容源文件以外的题目/键/讲解文本）：
  - `svglib.py` 第 303 行：`<text … text-anchor="start"{spattr}>{esc(t)}</text>` → 加 `xml:space="preserve"`，与 fr-ru/fr-ja/fr-ko 已验证的 fix-xmlspace 写法逐字相同（仅渲染层）。
  - `expl.py` 第 15 行：`band_r1` 由 `QUARTERS　TURIN FINAL SUNDAY` 缩短为 `QUARTERS　TURIN FINAL`（去尾词 "SUNDAY"，法文导读条为冻结核心文本未动）。
- `.text.md`：重导出后 diff 恰好 1 行（第 23 行 band_r1），其余全同；新 SHA `fb10c42b9cd2…`，47,687 B（原 47,694 B）。
- 新成品：印刷 PDF 17,614,585 B，SHA-256 `3c4e3742a9ec…`；网页 PDF 1,674,195 B，SHA-256 `f63dbe525776…`。
- D1 间隙实测（复校 proof_extra.py 方法重测）：23 对意向空格全部 > 0，零间隙 0 处——P2 "→ ___"×4 为 3.83–3.84pt；P3 "→ B1"×2 为 3.11/3.28pt、"→ ___" 4.21pt；P6 "→ vote, changer" 4.28pt；P7×6 为 3.28–4.12pt；P8×9 为 2.82–3.66pt。P1 "A2→B1/B2" 间隙 0.0 属源文本无空格，正常。
- D2 实测：法文 "LES BLEUS EN QUARTS, TURIN ATTEND SON ROI" 末字 x1=992.0pt，英文 "QUARTERS" 首字 x0=1086.8pt，间隙 94.8pt；300dpi 导读条放大目视两串清晰分离，不再读作 "ROIQUARTERS"。
- 门禁（run8，2026-11-17 07:41–07:42 UTC）：`run.py` rc=0 TOTAL 150 零 overflow；`gates.py` ALL PASS（freeze 直接 sha256 8/8、p8 121/150 joined CLEAN keydiff=[150]、occlusion 0 flags、boxtitle 0 DEFECT、spill 0、orphan_punct 0、印/网文字层逐页 8/8 一致、P8 最小字号 11.62pt）；`proof_extra.py` PASS（xmlspace 零间隙 0、文字层 8/8、### 48=48、REG 仅 Q150 不同）。
- 渲染：`render.lock.d` 07:41:49Z 抢到（可用内存 705MB ≥ 500MB），run/render/webpdf 均 rc=0，随即放锁（删 owner.txt 再 rmdir）。8 页联络图目视干净；P8 "→ ___" 300dpi 放大目视间隙清晰。
