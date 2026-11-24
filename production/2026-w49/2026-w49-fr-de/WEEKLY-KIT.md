# WEEKLY-KIT — Le Lucerna · 法语周报 VOL.6 · 德语（de）讲解版

- 目标语：法语（fr）；读者母语：德语（de）；期号 VOL.6，总第 6 期。
- 刊期：2026 年 11 月 30 日（周一）至 12 月 6 日（周日）；slug 周 `2026-w49`；frontmatter 周 `2026-W49`；weekStart `2026-11-30`，weekEnd `2026-12-06`。截稿：2026 年 11 月 23 日。
- 刊名：`Le Lucerna`。版式：8 版，1950×2700，4 栏，页脚配对标识每版可见，P1 配对徽章可见。
- 练习：150 道（P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42），分级 A2 53 · B1 75 · B2 22。级别徽章 134 枚（P1 10 · P2 12 · P3 18 · P4 15 · P5 14 · P6 15 · P7 12 · P8 38；150 题 − 16 道配对共享题）。P8 答案全部由登记表生成；印出注记 121/150（`tools/p8.py extract` 实测，parse: joined）。翻译题方向为“读者语言题干 → 法语键”（与核心版一致）。
- 词汇表：6 组 gloss + 词表（节日、足球、电视电影）；金句 8 句，全部逐字出自本期 P1–P6 正文（核心版校验 8/8）；范文《Mon samedi 5 décembre》95 词，在 80–100 词要求内。以上均与核心版相同；仅讲解层为德语（de）。
- 讲解层：`expl.py` 共 341 键：166 条本期新译（fresh，原生德语写就，非经中文转译），173 条复用 W48 德语版原文（W48 与 W49 核心值逐字相同），2 条纯法语原文照用；另 P8 注记缩短与固定槽位缩短见 §五。`note_wrap` 为 `half`（核心版为 `full`），译注前缀 `gloss_prefix` 为 `HINWEIS　`（SOP §1.1：印刷层无 `·`）。德语版 expl 含 CJK 字符 0 个（U+3000 分隔符除外，共 125 个）。

## 一、内容

各版内容与核心版相同（P1 Téléthon 40 周年 + 都灵决赛 + 欧国联抽签 + 法甲第 11 轮 + 参议院社保预算 + 里昂灯光节；P2 Cyber Monday 与气象冬季、滑雪场、圣尼古拉节、斯特拉斯堡圣诞市场、世界艾滋病日；P3 里昂灯光节 + 圣尼古拉节 + 周三电影；P4 都灵总决赛 + 欧国联抽签 + 法甲第 11/12/13 轮 + 女手欧锦赛；P5 星学院 + Cyber Monday + 周三电影；P6 参议院社保预算深读 + 截稿声明 + 民调 + 日程图；P7 精讲/金句/诊所/读者园地/VOL.7 预告；P8 综合评估）。事实来源与图片（6 张公共领域图排入版面：P1 米勒《拾穗者》、P2 莫奈《喜鹊》、P3 里昂富维耶山 1932 年明信片、P5 德加《舞蹈课》、P7 多雷《拉封丹寓言》、P8 广重红枫）见核心版 KIT §三、§四，本版不再重复。

## 二、兑现 W48 承诺

与核心版 KIT §二相同：都灵年终总决赛结果已兑现（阿尔卡拉斯 6-2、7-6 胜兹维列夫，半决赛胜谢尔顿，双打法国组合夺冠）；法甲第 11 轮赛果已兑现（9 场 26 球）；参议院社保预算一读投票结果已兑现（201–124 通过）；真实来信未收到，沿用 W47/W48 做法（截至付印未收到 VOL.6 投稿，VOL.7 将点评真实投稿；投稿只认用户直接发来的，不查邮箱）。

## 三、构建与复现

构建目录：`production/2026-w49/2026-w49-fr-de/`（由核心版 `core-fr` 复制 `*.py` + `assets/`，仅替换 `expl.py`；`content12.py`、`content34.py`、`content56.py`、`content7.py`、`content8.py`、`bslib4.py`、`run.py` 与核心版字节相同，标题字号补丁除外，见下）。构建与门禁解释器均为 `~/workspace/weekly-git/tools/venv/bin/python`（Pillow 13.0.0；系统 python3 度量不同，禁用）。与核心版的差异：`svglib.py` 仅 `_D5_READER = "latin"`（核心为 `"cjk"`）一行不同；`render.py` 仅 BASE 路径与印刷 PDF 名两处不同。标题字号补丁（实测 `HEAD TOO WIDE` 后按 `text_w` 最大适配字号修）：
  - `content34.py`：`mf.head(E["head_micro"], 24)` → `mf.head(E["head_micro"], 22)`
  - `content56.py`：`e6.head(E["head_lire"], 25)` → `e6.head(E["head_lire"], 21)`
  - `content56.py`：`g2.head(E["head_micro6"], 25)` → `g2.head(E["head_micro6"], 22)`
  - `content7.py`：`cD.head(E["head_outils"], 27)` → `cD.head(E["head_outils"], 25)`
  - `content7.py`：`cf.head(E["head_clinic"], 23)` → `cf.head(E["head_clinic"], 21)`

构建器：`hidden_files/w49/scratch-fr-fix/build_fr_editions.py`（`fresh.py` 新译 166 键 + `overrides-de.json` 缩短 + `PATCHES` 字号；`fresh=166 reuse48=173 french_as_is=2 override=87 patches=5 total=341`）。

复现：

```bash
cd ~/workspace/weekly-git/production/2026-w49/2026-w49-fr-de
~/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/*.svg
~/workspace/weekly-git/tools/venv/bin/python render.py      # -> cards/*.png + La-Lucerna-VOL6-fr-de.pdf
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL6-fr-de-web.pdf
```

`.text.md` 由源稿导出器从 `content*.py` 源稿导出（非 PDF 反抽），见工作记录 `hidden_files/w49/scratch-fr-fix/export_lang.py`（复用 W49 核心版导出器 stub，含 P7 Doré 图注 stub-insert 修复）。

## 四、门禁输出（实测，全绿）

- `run.py` exit 0，零 `FLOW OVERFLOW` / `HEAD TOO WIDE` / `NOSPACE`；TOTAL 150（按版 10/15/18/18/17/18/12/42；按级 A2 53 · B1 75 · B2 22）。终值：P8 答案流 2106.15（Hiroshige 图已排入，y=2116.15）。
- `tools/occlusion_audit.py`：**0 flags**（自检 OK：6 类阳性对照全部触发，干净对照静默）。
- `tools/p8.py extract --total 150`：印出注记集 **121/150**（parse: joined）。`p8.py compare`（对核心版 P8）：**noted=121 status=CLEAN keydiff=[150] missing=[] extra=None**。
- 冻结：`tools/freeze.py baseline`（`--build` 本版目录）：**8/8** SVG 字节一致（p1 `7e0e34a1a2a3`、p2 `e299c737d1b4`、p3 `6bba40d6e495`、p4 `90e213cf23db`、p5 `9a58d564f708`、p6 `e84d6fa0b3a8`、p7 `a8a0e93be70c`、p8 `4b4053961a0b`）；`freeze.py diff` 对核心版：新增 CJK 字符 {'\u3000': 7}（拉丁/西里尔版仅 U+3000 分隔符；日/韩/繁体版新增 CJK 为新讲解层，残留扫描另验）。
- 印刷版 PDF：8 页，**21013723 字节**，SHA-256 `60354ec1c4474738e9174f0019874b2a55538bfe2c2f1e8c69c6f1d5028aad79`。
- 网页版 PDF（`tools/webpdf.py`）：8 页，**1651103 字节**（< 7 MB），SHA-256 `98f85f2b470b5b8448bec13449435bcc88db6d4d7a8c60b1a176a9f9e3dfc889`；`pdftotext` 印刷版/网页版文字层逐字节一致（默认模式各 49818 字节，`-layout` 模式各 104876 字节）。
- `.text.md`：`2026-w49-fr-de.text.md`，**49486 字节**，SHA-256 `fcde2db51ae6f0e354c652b2d7abeda8e084edfc2c5c1ffd479b1bd939151778`（553 条目、150 题）。
- `ABSTRACT.txt`：一行德语，无 ASCII 双引号：Der 40. Téléthon beginnt, Lyon leuchtet zur Fête des Lumières, Alcaraz gewinnt i……
- P8 最小字号：**{'print': 11.625, 'web': 11.625}**（PyMuPDF 实测，≥ 9.75pt 下限）。
- 残留语言扫描：clean。
- 词汇表核验：missing=[] checked=65。
- MCQ 完整性：rc=0 defects=0 unlocated=0。
- 奶油盒标题扫描：BOXTITLE .: 40 titles, 291 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal。
- 8 版卡面目视（印刷版 PDF 渲染卡）：**零问题**（逐页看过，无溢出/重叠/压页脚/孤儿标题；P8 Hiroshige 图在位）。

## 五、修正记录

- run1：9 版 P8 答案流终值超 2170 上限，Hiroshige 图未排入 → 缩短 P8 注记（`overrides-<lang>.json`，按组末行余量定点缩短；同值多键须整组展开，见工作记录），答案流终值降至 ≤2170，图已排入；de/ru 另有 P6-deep 溢出 → 缩短 `g6` 词汇注（de `parität. Aussch.`、ru `комиссия`），P6-deep 终值 1292.0 ≤ 1300。
- run2：固定槽位溢出（boxtitle/occlusion 实测）→ 缩短 `subtitle` / `strapline_mid` / `agenda_sub` / `agenda_note` / `sommaire_title` / `head_mots_fetes` / `head_mots_photo` / `head_chart` / `chart_note` / `mots_photo` 之 `un prime` 项 / `mot_gloss` / `dates3_note`（ru），字号补丁见 §三；重跑 boxtitle 0 DEFECT、occlusion 0 flags。
- 门禁脚本修复（工作记录 `scratch-fr-fanout/gates.py`，仅改我方脚本，不改共享工具）：`occlusion_audit.py` 输出解析改读 `N flags`；`freeze.py diff` 解析改读 `pages[].added_strings/removed_strings` + `cjk_added_total`；gloss 核验限已引用键（`m_gerbe` 等 28 个 `m_*` 死键未被任何 content 文件引用，不参与核验）+ 词条去尾空格。
- 独立校对第 2 轮（2026-11-24）F-S4：P1 刊头标语与日期行重叠 28.4px（标语右缘 x=1381.8，日期起 x=1353.4）→ 标语中心 975→923（`content12.py`），右缘现 x=1329.8，与日期行留 23.6px 间隙（P1 PNG 目检确认无交叠）；字串/字号/字距不变，text.md 不变。重渲染后门禁 13/13 全绿。

## 六、沿用说明（非缺陷，记入此处）

- 刊头标语第三段为核心版中文标语“读法国人正在读的法语”的德语意译（缩短版，定长槽位所限）。
- P8 答案注记为简写版（定长槽位所限，核心版中文注记原为 2–6 字短语； fan-out 注记取要点词/日期/数字，答案键本身与核心版逐字相同）。
- 冻结事实（核心版定稿，fan-out 不得改回去）：都灵决赛、法甲第 11 轮、参议院投票结果均按已兑现写；混合委员会 11 月 26 日、法甲第 12 轮结果、Téléthon 总额按 prévu/à suivre 指向 VOL.7/VOL.8，未补填结果。
