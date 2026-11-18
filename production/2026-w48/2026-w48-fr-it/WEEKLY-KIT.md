# WEEKLY-KIT — Le Lucerna · 法语周报 VOL.5 · 意大利语（it）讲解版

- 目标语：法语（fr）；读者母语：意大利语（it）；期号 VOL.5，总第 5 期。
- 刊期：2026 年 11 月 23 日（周一）至 11 月 29 日（周日）；slug 周 `2026-w48`；frontmatter 周 `2026-W48`；weekStart `2026-11-23`，weekEnd `2026-11-29`。截稿：2026 年 11 月 16 日。
- 刊名：`Le Lucerna`。版式：8 版，1950×2700，4 栏，页脚配对标识每版可见，P1 配对徽章可见。
- 练习：150 道（P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42），分级 A2 53 · B1 75 · B2 22。级别徽章 134 枚（P1 10 · P2 12 · P3 18 · P4 15 · P5 14 · P6 15 · P7 12 · P8 38；150 题 − 16 道配对共享题）。P8 答案全部由登记表生成；印出注记 121/150（`tools/p8.py extract` 实测，parse: joined）。翻译题方向为“读者语言题干 → 法语键”（与核心版一致）。
- 词汇表：6 组 gloss（四分之一决赛/黑五、黑五周/圣诞市集、热红酒/圣诞饼干、足球、折扣/电影、法案）+ 词表（圣诞、足球、电影）；金句 8 句，全部逐字出自本期 P1–P6 正文（核心版校验 8/8）；范文《Mon dimanche 29 novembre》100 词，在 80–100 词要求内。以上均与核心版相同；仅讲解层为意大利语（it）。
- 讲解层：`expl.py` 共 329 键：177 条复用 W47 意大利语版原文（W47 与 W48 核心值逐字相同），132 条本期新译（116 条核心值变 + 16 条新增键）；另 `OVERRIDE_IT` 24 条，其中 22 条缩短复用的 P8 注记（含 `chart_note` 的 VOL 陷阱修复：W47 复用值无 VOL 号，复查安全；其余 2 条与 fresh 值相同）。`note_wrap` 为 `half`（核心版为 `full`），译注前缀 `gloss_prefix` 为 `Nota — `（SOP §1.1：印刷层无 `·`）。意大利语版 expl 含 CJK 字符 0 个（U+3000 分隔符除外，共 121 个）。

## 一、内容

各版内容与核心版相同（P1 蓝军进八强 + 都灵周日决赛 + 黑五周五；P2 一周四段；P3 斯特拉斯堡圣诞之都；P4 蓝军/都灵/法甲第 11 轮赛程；P5 黑五 27 日 + 周三电影 21 部新片 + 减废周；P6 参议院社保预算深读 + 截稿声明；P7 精讲/金句/诊所/读者园地/VOL.6 预告；P8 综合评估）。事实来源与图片（6 张公共领域图排入版面：P1 Atget、P2 Bruegel、P3 大教堂明信片、P5 Méliès、P7 Doré、P8 Hiroshige）见核心版 KIT §三、§四，本版不再重复。

## 二、兑现 W47 承诺

与核心版 KIT §二相同：都灵决赛结果部分兑现（15 日首战结果已兑现；半决赛 21 日与决赛 22 日在截稿时尚无结果，文中一律写作日程，P4 设“À SUIVRE”栏明示胜者见 VOL.6）；法国队两战已兑现（12 日 1-3 意大利、15 日 2-1 土耳其，小组第一 13 分，抽签 20 日尼翁），法甲第 11 轮（20–22 日）只登完整赛程预告、结果见 VOL.6；参议院正式投票定于 18 日周三，P6 设截稿声明，结果见 VOL.6；读者园地刊登标注明确的编辑部示例 + 法语说明 + 意大利语说明（截至付印未收到 VOL.5 投稿，VOL.6 兑现点评真实投稿的承诺；投稿只认用户直接发来的，不查邮箱）。

## 三、构建与复现

构建目录：`production/2026-w48/2026-w48-fr-it/`（由核心版 `core-fr` 复制 `*.py` + `assets/`，仅替换 `expl.py`；`content8.py`、`bslib4.py`、`run.py` 与核心版字节相同）。构建与门禁解释器均为 `~/workspace/weekly-git/tools/venv/bin/python`（Pillow 13.0.0；系统 python3 度量不同，禁用）。与核心版的差异：`svglib.py` 仅 `_D5_READER = "latin"`（核心为 `"cjk"`）一行不同；`content12.py` 1 行（`sommaire_title` 24→22）、`content3.py` 1 行（`head_chart` 24→20）、`content56.py` 1 行（`head_lire` 25→23）、`content7.py` 1 行（`head_clinic` 23→22）；`render.py` 仅 BASE 路径与印刷 PDF 名两处不同。

复现：

```bash
cd ~/workspace/weekly-git/production/2026-w48/2026-w48-fr-it
~/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/*.svg
~/workspace/weekly-git/tools/venv/bin/python render.py      # -> cards/*.png + La-Lucerna-VOL5-fr-it.pdf
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL5-fr-it-web.pdf
```

`.text.md` 由源稿导出器从 `content*.py` 源稿导出（非 PDF 反抽），见工作记录 `hidden_files/w48/scratch-fanout-fr/export_lang.py`（复用 W48 核心版导出器 stub，含 P7 Doré 图注 stub-insert 修复）。

## 四、门禁输出（实测，2026-11-17 00:20–00:22 UTC，全绿）

- `run.py` exit 0（run3），零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`（`tools/head_check.py` PASS）；TOTAL 150（按版 10/15/18/18/17/18/12/42；按级 A2 53 · B1 75 · B2 22）。终值：P2 col3 1389.75、P7 B1 流 851.49（Doré 位 867.49）、P8 电池流 1484.52、P8 答案流 2126.3（Hiroshige 图已排入）。
- `tools/occlusion_audit.py`：**0 flags**（真实审计，不带 `--selftest`；自检 OK：6 类阳性对照全部触发，干净对照静默）。
- `tools/p8.py extract --total 150`：印出注记集 **121/150**（parse: joined）。`p8.py compare`（对核心版 P8）：**CLEAN**，missing=[] extra_count=0，keydiff `[150]`（仅写作题键为读者语言说明，属预期）。
- 冻结：`tools/freeze.py baseline`（`--build` 本版目录）：**8/8** SVG 字节一致（p1 `01c74d21120b`、p2 `b8198191077a`、p3 `0d76677c4a92`、p4 `5039a61fc834`、p5 `74be67e7c4d6`、p6 `831bf3e9677c`、p7 `3dba3bf73f39`、p8 `484b7f5d547e`，前 12 位）；核心版 SVG 完整性复核通过（重跑未改动核心）。`freeze.py diff` 对核心版：新增 CJK 字符仅 12 个，全部为 U+3000 重排分隔符（W47 en 前例：14 个，属接受范围）。
- 印刷版 PDF：8 页，**17,611,942 字节**，SHA-256 `300d4c19e7e9892aec59ae0bea6510ffc880beebfbbeb4a07d205c1b928a8045`。渲染：2026-11-17 00:20:07 UTC 抢到 `render.lock.d`（起渲前可用内存 830MB，≥500MB 新门；owner.txt 已写），`render.py` rc=0（00:20，8 张 PNG + 印刷 PDF），`webpdf.py` rc=0（00:21），锁立即释放（先删自己的 owner.txt 再 rmdir）。
- 网页版 PDF（`tools/webpdf.py`）：8 页，**1,671,554 字节**（< 7 MB），SHA-256 `4c8253499825fe37ab2a6d777aa796b795144f90501fe002ba223218438392d8`；`pdftotext` 印刷版/网页版文字层逐字节一致（默认模式各 48,312 字节，`-layout` 模式各 105,964 字节；词级多重集亦一致）。
- `.text.md`：`2026-w48-fr-it.text.md`，**48,144 字节**，SHA-256 `9119cfc7421dba11d4d2ec2e3f7c33fe170d022b50707e56fff7563ea6650409`（45,973 字符、549 条目、150 题；run3 后重导出）。
- `ABSTRACT.txt`：一行意大利语，无 ASCII 双引号。
- P8 最小字号：**11.62pt**（PyMuPDF 实测，≥ 9.75pt 下限；508 个 span）。
- §1.1 逐项：纸色、禁金色、禁 `·`、VOL.5 均 PASS（门禁脚本逐项实测）。
- 150 键复核（对核心版）：150 键逐项比对，仅 Q150 不同（写作题键为读者语言说明）；其余 149 键与核心版逐字相同。
- MCQ 完整性：45 个题体、1523 渲染行，0 缺陷、0 未定位。
- 奶油盒标题扫描：38 个标题、284 行正文，0 DEFECT、0 OBSERVE、0 marginal。溢出扫描：33 盒、111 候选，0 SPILL。引号普查：0 缺陷。PDF 边缘扫描：通过。
- 8 版卡面目视（印刷版 PDF 渲染卡，2026-11-17）：**零问题**。P1 副标题 "SETTIMANALE IN FRANCESE　VOL.5　BLACK FRIDAY" 在版内，导读条 "QUARTI　FINALE DOMENICA" 与法文头条无重叠（实测 0 flags）；P3 圣诞词表（"un sapin — un abete, un albero di Natale" 一行贴合）、P4 评论员短语框与 "À SUIVRE　CONTINUA"、P6 日程图、P7 Doré 图 + 读者园地双语披露（已缩短、框内完整）、P8 Hiroshige 图齐全；冻结事实完好（P1 "Dimanche, la finale de Turin."、P7 A2 例句 "Vendredi, nous allons visiter le marché de Strasbourg"、Q16 "Jeudi, nous (visiter) Strasbourg" 原样）。
- `.text.md` 全文通读：无中文残留、无错字，150 题答案注记逐条合理；意大利语讲解层母语正确，无目标语/另一母语讲解残留。

## 五、修正记录（构建 run1→run3，2026-11-17）

- run1：1 处 HEAD TOO WIDE（P7-clinic "CLINIQUE DES ERREURS　ERRORI" 23pt=423.4px，仅超栏宽 0.9px）→ `head_clinic` 23→22（405.0px；W47 补丁集未含此项，须逐项实测标题宽度，不可盲信补丁集）。
- run1→run2：真实 occlusion 审计 2 flags：P1 副标题过长（"SETTIMANALE IN FRANCESE　VOL.5　I BLEUS E LA SETTIMANA DEL BLACK FRIDAY" 2419.1px，居中超出左缘）→ 缩短为 "SETTIMANALE IN FRANCESE　VOL.5　BLACK FRIDAY"（1514.8px）；P1 导读条 band_r1 与法文头条重叠 60.3px → "QUARTI　FINALE A TORINO, DOMENICA"（583.3px）改为 "QUARTI　FINALE DOMENICA"（427.9px，距头条约 95px）。
- run2→run3：溢出扫描 1 SPILL：P7 读者园地披露段末行溢出框底 2.6px → 披露缩短（"…Il VOL.6 commenterà gli invii reali."），重跑 0 SPILL。
- **freeze 事故**：run2 后在版目录内跑 `freeze.py baseline --out freeze-it`，`--out` 落在 `--build` 目录内，copytree 把输出目录递归复制进自身（路径爆炸、20 万字符报错）→ 立即 `rm -rf` 版内 `freeze-it/` 清除（版目录恢复 8.3MB），改在工作记录目录下跑 `--out freeze-it`，8/8 通过。教训：`freeze --out` 永远放在 build 目录之外。
- 渲染等待：2026-11-17 前台 2 分钟轮询一轮即抢到锁并渲染成功。

## 六、沿用说明（非缺陷，记入此处）

- W47 意大利语版的 `sommaire_title`（24→22）、`head_chart`（24→20）、`head_lire`（25→23）字号补丁沿用，实测本期仍适用。
- P2 "LE SAVIEZ-VOUS ?" 框无意大利语译注行，与核心版设计一致（en 版同）。
- W47 it expl 的 `head_debat` 值为 "LE DÉBAT　DIBATTITO"（U+3000 分隔），字节已核实无乱码，复用安全。

## 七、返修 FIX-LOG（2026-11-17，独立复校 round 1，D1）

- 改动（仅 1 处源码）：`svglib.py` 第 303 行加 `xml:space="preserve"`，与 fr-ru/fr-ja/fr-ko 已验证的 fix-xmlspace 写法逐字相同（仅渲染层，未动任何内容源文件）。
- `.text.md`：SHA 与修前一致（`9119cfc7421d…`，48,144 B），未重导出。
- 新成品：印刷 PDF 17,611,924 B，SHA-256 `46de6b9b4ddc…`；网页 PDF 1,671,540 B，SHA-256 `b3e355d55f8b…`。
- D1 间隙实测（复校 proof_extra.py 方法重测）：23 对意向空格全部 > 0，零间隙 0 处——P2 "→ ___"×4 为 3.83–3.84pt；P3 "→ B1"×2 为 3.11/3.29pt、"→ ___" 4.21pt；P6 "→ vote, changer" 4.28pt；P7×6 为 3.28–4.12pt；P8×9 为 2.82–2.91pt。P1 "A2→B1/B2" 间隙 0.0 属源文本无空格，正常。
- 门禁（run4，2026-11-17 10:25–10:29 UTC）：`run.py` rc=0 TOTAL 150 零 overflow；`gates.py` ALL PASS（freeze 直接 sha256 8/8、p8 121/150 joined CLEAN keydiff=[150]、occlusion 0 flags、boxtitle 0 DEFECT、spill 0、orphan_punct 0、印/网文字层逐页 8/8 一致、P8 最小字号 11.62pt）；`proof_extra.py` PASS（xmlspace 零间隙 0、文字层 8/8、### 48=48、REG 仅 Q150 不同）。
- 渲染：`render.lock.d` 10:25:49Z 抢到（可用内存 768MB ≥ 500MB），run/render/webpdf 均 rc=0，随即放锁（删 owner.txt 再 rmdir）。8 页联络图目视干净；P8 "→ ___" 300dpi 放大目视间隙清晰。
