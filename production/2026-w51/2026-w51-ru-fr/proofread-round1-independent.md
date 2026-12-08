# Independent proofread, round 1 — 2026-w51-ru-fr (2026-12-07)

独立校对（第 1 轮），从头 fresh 检查，不采信 builder 自校结论。所有渲染/门检查均用
`tools/venv/bin/python`；`run.py` 只在 scratch 拷贝里跑，未动 edition 目录。
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ru-fr-dec07/`
（`build/`、`run.log`、`gates.log`、`boxtitle.log`、`spill.log`、`occlusion.log`、
`p8compare.log`、`freeze-baseline.log`、`freeze-diff.json`、`freeze-diff.log`、
`cards/*.png`（自 scratch SVG 新渲）、`j1–j4-*.png`（D2 接点 3× 放大）、
`p7-katok2.png`（P7 孤字放大）、`p8-bottom.png` 均在其中）。

## 方法

- Scratch 拷贝 edition 后跑 `run.py`：TOTAL 150（A2 41 / B1 84 / B2 25；
  按页 10/18/18/18/18/18/12/38），0 warnings / 0 FLOW OVERFLOW / 0 HEAD TOO WIDE。
  重建的 8 个 SVG 与 edition 的 `svg/` 逐字节相同；自 scratch SVG 新渲的 8 张卡片
  与 edition 的 `cards/*.png` 逐字节相同（SHA-256 比对）。
- `.text.md` 全文 878 行逐行读完；与 core-ru 的 `.text.md` 做全量 diff，
  并用脚本逐条比对 150 道题的题干与答案键。
- 工具重跑：`gates.py`、`boxtitle_check.py`、`spill_sweep.py`、
  `occlusion_audit.py`、`p8.py compare`、`freeze.py baseline/diff`；
  `boxtitle_check.py` 另在 core-ru 上单独跑一遍以核实继承性（不信工具的
  "regression vs core" 行——本次两边均以 `core=None` 跑，直接比对数值）。
- 8 张卡片逐张目检；P8 末行基线在 SVG 文本元素上实测（非 flow cursor），
  并在 P8 卡片底部放大核对；4 个 D2 接点在卡片上 3× 放大目检；
  全版做单 token 行扫描（按基线 y + 列分段），筛查断行孤字。

## 核查结果（通过项）

### 1. 目标层（俄语正文）与 core-ru 一致

- 页数 8；习题 150 道；脚本比对：150/150 题干逐字相同、答案键值逐字相同、
  匹配组字母键 20/20 相同。ex. 71 键 `трилогия`（`2026-w51-ru-fr.text.md:444`）。
- P5 标题「«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО」已回到 **24 pt**
  （`content56.py:51`；SVG 元素与 core 逐项相同：x=1475.6, y=738.5,
  Noto Sans 24, 700——与核心同形）。
- P1 标题 22 pt（`content12.py:49`, `tsize=22`）、P6 标题 22 pt
  （`content56.py:156`）修复保留完好。
- `freeze.py baseline`：**8/8** byte-identical（core 重跑；core 完整性复核无改动）。
- `freeze.py diff`：added CJK 51 个全为 U+3000（法语层分隔符）；added Latin 381
  条全为法语解释层；removed 的西里尔长词全部是俄语解释层（指令词、gloss、
  答案注）——除 P6 钯句碎片（见下「Palladium date」一节，已知问题）。
  Added Cyrillic 除 P6「Работа」（钯句旧文案，已知）与 P8 Morozko 图注
  （图只在法语版画出，见 KIT 既有说明）外为 0。
- `p8.py compare --total 150`：**CLEAN**（150/150, missing=[] keydiff=[]）。
- `gates.py`：**17/17 PASS**（TO-FILL == 10；P7 quotes 8/8；P8/Morozko 等）。

### 2. 解释层法语

- `.text.md` 全文读完：全部 gloss、note、bridge、题型标签、答案注、P7 clinic
  与 P8 答案注均为法语，正确、地道；无俄语/英语残留（freeze-diff added Latin
  扫描：仅 "page" 一词系法英同形假阳性；无 "the/and/for" 等英语词）。
- `ABSTRACT.txt`（442 B，SHA 与 KIT 一致）：法语、练习框架表述、周次日期正确
  （17–20 décembre、VOL.8、150 exercices、A2–B2）。
- P7 disclosure 法语正确：「Aucune vraie lettre n'est arrivée : voici des
  exemples de la rédaction. La promesse est reportée au VOL.9.」
  （`2026-w51-ru-fr.text.md:621`）。
- 星期–日期全部用 `date -d`（Europe/Paris）重验：14 周一、15 周二、16 周三、
  17 周四、18 周五、19 周六、20 周日；10 周四、11 周五、12 周六、13 周日；
  30 Dec 周三、11 Jan 2027 周一——与正文、P4 表格、P6 日历条、P8 试题、
  范文（86 词，与 core 逐字相同）一致。
- 法语细节抽查无误：`le 1600e match`、`1er et 2 janvier`、`27 %`（细空格）、
  `Troussova`、`Macha`、`au Théâtre Bolchoï`、`à la patinoire de la VDNKh`、
  `l'aspect perfectif`、`le datif`、`«a» marque une opposition` 等。

### 3. 几何遮挡与卡片目检

- `occlusion_audit.py`：**0 flags**（selftest 正常触发）。
- 8 张卡片逐张看过：文字无遮挡、无溢出；页脚 + `Page N sur 8` 8/8 齐全；
  P1 masthead badge（`TEXTES EN RUSSE　EXPLICATIONS EN FRANÇAIS — L'ÉDITION
  POUR LES LECTEURS FRANCOPHONES`）可见。
- **P8 最后基线实测：y=2547.28**（ex. 120「120. B — 10 janvier」），在 SVG
  文本元素中取的最大非页脚基线（页脚在 y=2624）；引导线 2560，余量 12.7 px。
  P8 卡片底部放大核对：末键行与 Morozko 图注均在页脚线之上，图注完整。
- P6 日历条星期与日期对应（14 пн…20 вс）；图表 34/27/21/18% 与正文一致。

### 4. boxtitle / spill

- `boxtitle_check.py`（edition）：2 DEFECT——P1 [BODY] `2026 ` **+16.7 px**、
  P5 [TITLE] `КТО` **+40.3 px**；0 OBSERVE。
- 同工具在 **core-ru 上单独跑**：同样的 2 DEFECT、同样的数值（P1 +16.7 px、
  P5 +40.3 px）。两项均为核心继承、与核心同形；P5 +40.3 px 是
  observe-do-not-fix 的正确结果（标题 24 pt 已回退，元素与 core 相同），
  P1 +16.7 px 同理（P1 卡片放大核对：「По российским СМИ, ноябрь — декабрь
  2026 г.」贴着盒边，与 core 同形）。
- `spill_sweep.py`：**0 SPILL**（35 boxes, 200 candidates，全部为 [observe]）。

### 5. D2 检查（俄语↔法语接点）

- 4 个 <4 px 的 PIL 读数全部在卡片上 3× 放大目检：`XVIII века`（P3 y=369.9）、
  `XXVI зимний`（P3 y=622.8）、`IX–XIII веков`（P6 y=403.9）、`GTA VI и`
  （P7 y=1546.9）——均为清晰正常的词间空格，无字形相触、无空格被吃。
  **0 真缺陷**；读数系整数 getbbox 舍入噪声（与 FIX-LOG 结论一致，本次独立验证）。
- 全版单 token 行扫描：除下述 Issue 1 外，无其他断行孤字。P8 的 `15)` / `18)` /
  `21)` 独立成段与 core 完全相同（core P8 同位置同形），系继承版式，非缺陷；
  行末短词（俄语 в/и/на、法语 le/la/de/et）遍布全版且 core 正文同样如此，
  属本版式正常换行，非孤字。

### 6. P8 / PDF / freeze / TO-FILL

- P8 150/150 键全在、顺序正确（`p8.py compare` CLEAN + 全文目读答案区）。
- print 与 web 两版 PDF 的 `pdftotext`（plain 与 layout）**byte-identical**；
  各 8 页；TO-FILL 在 print 文本层中 ×10。
- KIT 所列 4 个 SHA-256（print / web / `.text.md` / `ABSTRACT.txt`）实测全部一致。
- Freeze baseline 8/8（见 §1）。

## Issues found（计入 verdict）

### Issue 1 — P7 法语 gloss 断行孤字： lone "?" 独占一行

- **位置：** P7「ОШИБКИ · LES ERREURS」盒，第 2 条（`content7.py:70`；
  `2026-w51-ru-fr.text.md:599`；SVG `p7-yazyk.svg` y=600.52 / y=627.04；
  卡片 `cards/p7-yazyk.png` 右栏约 y=600–627）。
- **证据：** 法语 gloss「«На каток» — où aller ? «На катке» — où ?」过长换行，
  末尾的 "?" 单独落在下一行行首（SVG 中为独立文本元素 `x=1461.5 y=627.04 '?'`；
  卡片 3× 放大 crop `scratch-proof-ru-fr-dec07/p7-katok2.png` 目视确认：
  第一行以 "…— où" 结尾，第二行只有一个 "?"）。
  Core 同位置的俄语行「«На каток» — куда? «На катке» — где?」为单行；
  W50 ru-fr 同条 gloss 为「…où être ?」，换行落在 "être ?"（两 token），
  无孤字——本版是新引入的法语层缺陷。
- **修复建议：** 改用 W50 的措辞「«На каток» — où aller ? «На катке» — où être ?」
  （W50 已验换行干净），或以其他方式缩短该 gloss 使末尾 "?" 不独占一行。
  只动法语解释层，不动俄语正文；改后重跑 run.py + 全套门并重验 P7 卡片。

## Palladium date (known, cascade pending)——不计入 verdict

- **位置与表述：** P6 首段末句（`content56.py:130`；
  `2026-w51-ru-fr.text.md:469`；P6 卡片左栏可见）：现文案为
  「Работа вышла 2 декабря в журнале Nature Communications.」
- **正确应为：** 「О работе сообщили 2 декабря: она вышла в журнале
  Nature Communications 11 сентября.」（论文 2026年9月11日发表于
  Nature Communications，12月2日是 Skoltech 新闻日。）
- **核对：** 本版 P6 该句与 core-ru 的新句逐词比对，差异恰为 freeze-diff
  中 P6 removed 的三个词（`работе`、`сообщили`、`сентября`）+ 首词格变化；
  除此句外 P6 无其他俄语正文差异。属已知级联待修，不计入 N。

## Observations（非阻塞，不计入 verdict）

- P7 普希金肖像为 band crop（画作顶部裁切）——与 core 同形，继承自核心
  （core KIT §10 round-1 observation 已记），不动。
- P5 标题 +40.3 px 与 P1 正文 +16.7 px——均为核心继承（§4 已用 core 实测核对），
  observe-do-not-fix，不动。
- P8 选项 `(A. 14 · B. 15)` 等的 B 选项换行成段（`15)` / `18)` / `21)`）——
  与 core P8 同位置逐字节同形，继承版式，不动。

**Verdict: NOT FINAL — 1 issue.**
