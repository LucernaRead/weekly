# WEEKLY-KIT — Le Lucerna · 法语周报 VOL.5 · 俄语（ru）讲解版

- 目标语：法语（fr）；读者母语：俄语（ru）；期号 VOL.5，总第 5 期。
- 刊期：2026 年 11 月 23 日（周一）至 11 月 29 日（周日）；slug 周 `2026-w48`；frontmatter 周 `2026-W48`；weekStart `2026-11-23`，weekEnd `2026-11-29`。截稿：2026 年 11 月 16 日。
- 刊名：`Le Lucerna`。版式：8 版，1950×2700，4 栏，页脚配对标识每版可见，P1 配对徽章可见。
- 练习：150 道（P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42），分级 A2 53 · B1 75 · B2 22。级别徽章 134 枚。P8 答案全部由登记表生成；印出注记 121/150（`tools/p8.py extract` 实测，parse: joined）。翻译题方向为“读者语言题干 → 法语键”（与核心版一致）。
- 词汇表：6 组 gloss（四分之一决赛/黑五、黑五周/圣诞市集、热红酒/圣诞饼干、足球、折扣/电影、法案）+ 词表（圣诞、足球、电影）；金句 8 句，全部逐字出自本期 P1–P6 正文（核心版校验 8/8）；范文《Mon dimanche 29 novembre》100 词，在 80–100 词要求内。以上均与核心版相同；仅讲解层为俄语（ru）。
- 讲解层：`expl.py` 共 329 键：197 条复用 W47 俄语版原文（W47 与 W48 核心值逐字相同），132 条本期新译（116 条核心值变 + 16 条新增键）；另 `OVERRIDE_RU` 24 条，其中 23 条缩短复用的 P8 注记（含 `chart_note` 复查：W47 复用值无 VOL 号，安全）+ 1 条 `n_gp4/gp5` 去重。`note_wrap` 为 `half`（核心版为 `full`），译注前缀 `gloss_prefix` 为 `Пояснение — `。俄语版 expl 含 CJK 字符 0 个（U+3000 分隔符除外，共 130 个，以 `\u3000` 转义形式写入 expl.py）。
- 字体：`_D5_READER = "ru"`，拉丁字母 → Newsreader、西里尔字母 → Noto Sans（W47 fix-xru：已删 `_D5_READER == "ru"` 死分支；本版 svglib.py 另含 fix-xmlspace，见 §五）。西里尔字母渲染完整，无豆腐块。

## 一、内容

各版内容与核心版相同（P1 蓝军进八强 + 都灵周日决赛 + 黑五周五；P2 一周四段；P3 斯特拉斯堡圣诞之都；P4 蓝军/都灵/法甲第 11 轮赛程；P5 黑五 27 日 + 周三电影 21 部新片 + 减废周；P6 参议院社保预算深读 + 截稿声明；P7 精讲/金句/诊所/读者园地/VOL.6 预告；P8 综合评估）。事实来源与图片（6 张公共领域图排入版面：P1 Atget、P2 Bruegel、P3 大教堂明信片、P5 Méliès、P7 Doré、P8 Hiroshige）见核心版 KIT §三、§四，本版不再重复。

## 二、兑现 W47 承诺

与核心版 KIT §二相同：都灵决赛结果部分兑现（15 日首战结果已兑现；半决赛 21 日与决赛 22 日在截稿时尚无结果，文中一律写作日程，P4 设“À SUIVRE”栏明示胜者见 VOL.6）；法国队两战已兑现（12 日 1-3 意大利、15 日 2-1 土耳其，小组第一 13 分，抽签 20 日尼翁），法甲第 11 轮（20–22 日）只登完整赛程预告、结果见 VOL.6；参议院正式投票定于 18 日周三，P6 设截稿声明，结果见 VOL.6；读者园地刊登标注明确的编辑部示例 + 法语说明 + 俄语说明（截至付印未收到 VOL.5 投稿，VOL.6 兑现点评真实投稿的承诺；投稿只认用户直接发来的，不查邮箱）。

## 三、构建与复现

构建目录：`production/2026-w48/2026-w48-fr-ru/`（由核心版 `core-fr` 复制 `*.py` + `assets/`，仅替换 `expl.py`；`content8.py`、`bslib4.py`、`run.py` 与核心版字节相同）。构建与门禁解释器均为 `~/workspace/weekly-git/tools/venv/bin/python`（Pillow 13.0.0；系统 python3 度量不同，禁用）。与核心版的差异：`svglib.py` 有三处——`_D5_READER = "ru"`（核心为 `"cjk"`）、fix-xru（删死分支）、fix-xmlspace（见 §五）；`content7.py` 1 行（`head_outils` 27→23）、`content34.py` 1 行（`head_mots_fetes` 23→21）；`render.py` 仅 BASE 路径与印刷 PDF 名两处不同。`build_expl.py`（工作记录目录）重建本版时自动打上全部三处 svglib.py 补丁与 4 条 content 补丁（`PATCHES_RU`）。

复现：

```bash
cd ~/workspace/weekly-git/production/2026-w48/2026-w48-fr-ru
~/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/*.svg
~/workspace/weekly-git/tools/venv/bin/python render.py      # -> cards/*.png + La-Lucerna-VOL5-fr-ru.pdf
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL5-fr-ru-web.pdf
```

`.text.md` 由源稿导出器从 `content*.py` 源稿导出（非 PDF 反抽），见工作记录 `hidden_files/w48/scratch-fanout-fr/export_lang.py`（复用 W48 核心版导出器 stub，含 P7 Doré 图注 stub-insert 修复）。

## 四、门禁输出（实测，2026-11-17 02:07–02:14 UTC，全绿）

- `run.py` exit 0（run5），零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`（`tools/head_check.py` PASS）；TOTAL 150（按版 10/15/18/18/17/18/12/42；按级 A2 53 · B1 75 · B2 22）。终值：P2 col3 1389.75、P7 B1 流 851.49（Doré 位 867.49）、P8 电池流 1513.52、P8 答案流 2146.45（Hiroshige 图已排入）。
- `tools/occlusion_audit.py`：**0 flags**（真实审计，不带 `--selftest`；自检 OK：6 类阳性对照全部触发，干净对照静默）。**注意**：band 标题与 “Le Lucerna” 的亚像素相接低于 occlusion 阈值、检不出（nl 版前例），本版 P8 页眉标题由目视核查（见 §五）。
- `tools/p8.py extract --total 150`：印出注记集 **121/150**（parse: joined）。`p8.py compare`（对核心版 P8）：**CLEAN**，missing=[] extra_count=0，keydiff `[150]`（仅写作题键为读者语言说明，属预期）。
- 冻结：`tools/freeze.py baseline`（`--build` 本版目录，`--out` 在版外 scratch 目录）：**8/8** SVG 字节一致（p1 `9056d4e3fd29`、p2 `852e421dec57`、p3 `5592cb5b1d76`、p4 `3ca6708b2a30`、p5 `00c9afbc07c3`、p6 `e2b8680973d9`、p7 `40310b7fa8ab`、p8 `ec28ff5f826e`，前 12 位）；核心版 SVG 完整性复核通过（重跑未改动核心）。`freeze.py diff` 对核心版：新增 CJK 字符仅 6 个，全部为 U+3000 重排分隔符（W47 en 前例：14 个，属接受范围）。freeze diff 新增拉丁字符串 204 条（读者语言讲解层，属预期）。
- 印刷版 PDF：8 页，**17,807,719 字节**，SHA-256 `dd439efeb32d8477fc1e2f4a79538301ab21d44e0954802514ae56da2e100383`（run5 修复后重渲；run4 版为 17,807,775 B，SHA `f3dbffcacc24b20e5ecb4b565c9cbb35c89c5ee236c30df6016328790118a86e`，已作废——仅 svglib.py 一行之差）。渲染：2026-11-17 02:12:26 UTC 抢到 `render.lock.d`（起渲前可用内存 1147MB，≥500MB 新门；owner.txt 已写；抢锁前等锁约 20 分钟，nl-ja 渲染先占），`render.py` rc=0（02:12，8 张 PNG + 印刷 PDF），`webpdf.py` rc=0（02:12），锁立即释放（先删自己的 owner.txt 再 rmdir）。
- 网页版 PDF（`tools/webpdf.py`）：8 页，**1,827,659 字节**（< 7 MB），SHA-256 `1716cdc8e801e9a9c56f7e7d197a043aab0256393d812967543bce35cb71d0f8`；`pdftotext` 印刷版/网页版文字层逐字节一致（默认模式各 53,413 字节，`-layout` 模式各 109,340 字节；词级多重集亦一致）。文字层较 run4 增加 129 字节——正是 fix-xmlspace 补回的空格。
- `.text.md`：`2026-w48-fr-ru.text.md`，**52,733 字节**，SHA-256 `685ab315a0e7f39741c43fccbd381bef09396cfac3fbfb12d7f028bf93d5211b`（44,936 字符、549 条目、150 题；run5 后重导出，SHA 与 run4 相同——补丁只改渲染，不改文本）。
- `ABSTRACT.txt`：一行俄语（317 字符），无 ASCII 双引号。
- P8 最小字号：**11.62pt**（PyMuPDF 实测，≥ 9.75pt 下限；857 个 span）。
- §1.1 逐项：纸色、禁金色、禁 `·`、VOL.5 均 PASS（门禁脚本逐项实测）。
- 150 键复核（对核心版）：150 键逐项比对，仅 Q150 不同（写作题键为读者语言说明）；其余 149 键与核心版逐字相同。
- MCQ 完整性：45 个题体、1535 渲染行，0 缺陷、0 未定位。
- 奶油盒标题扫描：48 个标题、553 行正文，0 DEFECT、0 OBSERVE、0 marginal。溢出扫描：33 盒、152 候选，0 SPILL。引号普查：0 缺陷。PDF 边缘扫描：通过。
- 8 版卡面目视（印刷版 PDF 渲染卡，2026-11-17；P8 在 run5 修复后重看）：**零问题**。P1 副标题 “ФРАНЦУЗСКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.5　ЧЁРНАЯ ПЯТНИЦА” 在版内，导读条 “ЧЕТВЕРТЬФИНАЛ　ВОСКРЕСЕНЬЕ” 与法文头条无重叠；P2 日期表俄语星期与数字之间空格恢复（“Понедельник 23 ноября”，见 §五）；P3 圣诞词表（“un bredele — печенье” 一行贴合）、P4 评论员短语框与 “À SUIVRE　ПРОДОЛЖЕНИЕ”、P6 日程表（“LE CALENDRIER　КАЛЕНДАРЬ БЮДЖЕТА (ГОЛОСОВАНИЕ В СР.)”）、P7 Doré 图 + “BOÎTE À OUTILS　ИНСТРУМЕНТЫ”（23pt）+ 读者园地双语披露（已缩短、框内完整）、P8 页眉标题 “EXERCICES & RÉPONSES　УПРАЖНЕНИЯ И ОТВЕТЫ” 与 “Le Lucerna” 之间有明确间隙、Hiroshige 图齐全；Q108 注记括号经 8 倍放大核实存在（“novembre. (Чёрная”，15.5pt 括号细、贴 Ч，属正常字形）；冻结事实完好（P1 “Dimanche, la finale de Turin.”、P7 A2 例句 “Vendredi, nous allons visiter le marché de Strasbourg”、Q16 “Jeudi, nous (visiter) Strasbourg” 原样）。
- `.text.md` 全文通读：无中文残留，俄语讲解层母语正确，无目标语/另一母语讲解残留；P8 答案注记末尾字母（如 “22. a (remise=скидка a)”）为配对题既定记法，核心版亦然。

## 五、构建轮次与修复记录

- run1：P8 答案流 2186.75 → **HIROSHIGE NOSPACE**；P7 `head_outils` “BOÎTE À OUTILS　ИНСТРУМЕНТЫ” 25pt=439.5px > 422.5 栏宽；occlusion 3 flags（副标题超出版边；导读条 “ЧЕТВЕРТЬФИНАЛ　ФИНАЛ В ВОСКРЕСЕНЬЕ” 与头条重叠 70.3px）。
- run1→run2：副标题 → “ФРАНЦУЗСКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.5　ЧЁРНАЯ ПЯТНИЦА”（1713.6px）；导读条 → “ЧЕТВЕРТЬФИНАЛ　ВОСКРЕСЕНЬЕ”（457.7px）；`head_outils` 补丁 27→23（404.3px；注：W47 补丁集无此项，逐项实测宽度后补）；缩短 12 条最长 P8 注记（P8 流 2186.75 → 2146.45，Hiroshige 图排入）。
- run2→run3：boxtitle 3 DEFECT + spill 1 SPILL。`agenda_note` → “Жеребьёвка — в пятницу.”；g3 释义去 “(эльзасское) ”；披露缩短约 37 字符；`PATCHES_RU` 增 `head_mots_fetes` 23→21（“LES MOTS DE NOËL　РОЖДЕСТВО” 23pt=411.9px > 400px 盒内宽）。
- run3→run4：boxtitle 仍 1 DEFECT——P3 `[BODY] 'печенье' over +4.5px`，元凶不是 g3 释义，而是 `mots_fetes` 词表项 “un bredele — рождественское печенье”。词表项 → “un bredele — печенье”。run4：SVG 门禁全绿（occlusion 0、boxtitle 0、spill 0、freeze 8/8、diff 仅 6×U+3000、keys PASS）。
- run4→run5（**fix-xmlspace，模板级缺陷**）：run4 目视发现系统性缺空格——P2 日期表 “Понедельник23 ноября”、页脚 “ЕЖЕНЕДЕЛЬНИКVOL.5”、P1 “Пояснение— un quart”、P7 “→a réduit”。根因：`svglib.py` 的 `p.text` 把混合文字按字体拆成多个 `<text>` run，CairoSVG 按 XML 默认空白规则剥离 run 首尾空格；空格恰好落在 run 边界时（西里尔词 → 拉丁数字/标点，空格属拉丁 run）视觉间隙归零。最小 SVG 实验证实：无 `xml:space="preserve"` 时 “ DEF” 的 D 提前 6px（恰为空格宽），有则保留。修复：本版 `svglib.py` 副本的混合 run 分支加 `xml:space="preserve"`（x 坐标已含空格进位，无版式位移；`.text.md` SHA 不变；freeze diff 不变；web PDF 文字层 +129 字节）。补丁已写入 `build_expl.py`（全部 10 版重建自动带上；ja/ko/zh-tw 自首建即含）。**注意**：同一缺陷存在于核心版（129 处）与已完成的 en/de/es/it/pt/nl 六版（各约 25 处，主为 P7 “→词”、P3 “→ B1”、P2 “→ ___”），核心版与六版不在本版修面内（核心只读、六版 SHA 已报），见最终回报的共性问题，由协调员定重建次序。
- run5：重建、重跑 SVG 门禁、重导出、重渲、gates.py **ALL PASS**、8 卡重看零问题。P8 Q108 注记括号经 8 倍放大核实存在。

## 七、返修 FIX-LOG（2026-11-17，独立复校 round 1，D1 轻）

- 改动（2 处源码）：
  - `expl.py` 第 71 行：`head_micro6` 由裸 `MICRO-DRILLS` 补俄语 gloss 为 `MICRO-DRILLS　МИНИ-ДРИЛЛЫ`（与 P4 `head_micro` 一致）。
  - `content56.py` 第 183 行：P6 该标题字号 25→24——补 gloss 后 25pt 字宽 436.9 > 栏宽 422.5，`head_check` 报 HEAD TOO WIDE；24pt 字宽 419.4 ≤ 422.5，与 P4 同标题同字号一致（run6 先报此门、重渲 run7 后过）。本版 `svglib.py` 未动（xmlspace 修复已在 run5）。
- `.text.md`：重导出后 diff 恰好 1 行（第 785 行 `### MICRO-DRILLS` → `### MICRO-DRILLS　МИНИ-ДРИЛЛЫ`）；新 SHA `b759a8a24d60…`，52,757 B（原 52,733 B）。
- 新成品：印刷 PDF 17,807,838 B，SHA-256 `ad740fa4cecc…`；网页 PDF 1,827,761 B，SHA-256 `27d263b4a9f7…`。
- D1（轻）实测：印刷 PDF 全文检索 P6 `MICRO-DRILLS`=1、`МИНИ-ДРИЛЛЫ`=1（修前为 1/0）；P4 仍为 1/1。P6 标题 300dpi 放大目视 "MICRO-DRILLS　МИНИ-ДРИЛЛЫ" 完整、间隙清晰、无溢出。xmlspace 复测：21 对意向空格全部 > 0，零间隙 0 处（2.76–4.28pt，与 run5 一致）。
- 门禁（run7，2026-11-17 11:08–11:09 UTC）：`run.py` rc=0 TOTAL 150 零 overflow/零 HEAD TOO WIDE；`gates.py` ALL PASS（freeze 直接 sha256 8/8、p8 121/150 joined CLEAN keydiff=[150]、occlusion 0 flags、boxtitle 0 DEFECT、spill 0、orphan_punct 0、印/网文字层逐页 8/8 一致、P8 最小字号 11.62pt）；`proof_extra.py` PASS（xmlspace 零间隙 0、文字层 8/8、### 48=48、REG 仅 Q150 不同）。
- 渲染：`render.lock.d` 11:08:30Z 抢到（可用内存 1226MB ≥ 500MB），run/render/webpdf 均 rc=0，随即放锁（删 owner.txt 再 rmdir）。8 页联络图目视干净。
