# Proofread round 1 (independent) — 2026-w51-de-fr

独立校对员第 1 轮（fresh 检查，不采信 builder 自校结论）。全部在渲染成品上验证；
`run.py` / `verify.py` 只在本人 scratch 拷贝里跑，未在 edition 目录里跑。
Scratch：
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-de-fr-dec07/`

对照：`core-de`（W51 核心，round-5 定稿）与 W50 `2026-w50-de-fr`。

## 1. 德语目标层 vs 核心

- `run.py`（scratch 拷贝，venv python）：TOTAL 150，0 FLOW OVERFLOW / TOO WIDE；
  P2-ex 2270、P4-main 1062、P8-keys 2327，均与 KIT 一致。
- Scratch 产出 8 张 SVG 与 edition 目录 SVG **逐字节相同**（sha256 全对）；
  edition SVG hash 与 KIT §5 一致；全部工作结束后重验 edition SVG 未变。
- `verify.py`（scratch 拷贝）：rc=0；TOTAL 150，编号连续 1..150，A2 69 / B1 68 / B2 13；
  registry freeze vs core **OK 150/150**（page/level/key/note 全同）；
  MUSTER 100 词；footer + `Page N sur 8` 8/8；P8 floor 9.75pt。
- `freeze.py baseline`（本人重跑核心）：**8/8** byte-identical，核心 SVG 未被改动。
- `freeze.py diff`（本人跑）：rc=0；added CJK 6 个全为 U+3000 分隔符；
  added Latin 259 / removed 206——已逐条审过 `freeze-added.txt` /
  `freeze-removed.txt`：新增全是法语解释层/家具；删除全是德语家具/德语解释
  （masthead、footer、德语 gloss/instr、P7 德语 intro/toolbox 解释）；
  无正文、无 key、无 note 被删；唯一例外是换行碎片 `vier Kerzen`
  （P3，registry freeze 150/150 已覆盖）。
- 核心 round-5 修复完好（print 文本实测）：
  ex. 116 `Am Freitag (116)___ sie die Darts-WM im Fernsehen`，key 116
  `B (schaut 3. Person)`；`Kurzzeitpflege` ×7（与核心同数）；
  `20.30 Uhr` ×1 / `18.30 Uhr` ×1；零 `Verhinderungspflege` /
  零 `Passiv-ähnlich`；零 `Am Dienstag (116)`；key 57
  `später (18.30 > 15.30)`、key 71 `Wrapped (Jahresrückblick)`、
  key 98 `Kurzzeitpflege (Kurzzeitpflege)` 均在。

### 星期核对（`date -d`，Europe/Paris，逐一核对上下文）

| 日期 | 星期 | 出现处 | 结论 |
|---|---|---|---|
| 2026-12-18 | Friday | ex.116 / PDC 赛程 / Bundesrat / handball 半决赛 | 正确 |
| 2026-12-08 | Tuesday | 4 处 `Am Dienstag`（手球 vs 斯洛伐克、欧冠、Sachsen-Anhalt 投票、MUSTER） | 全部正确 |
| 2026-12-20 | Sunday | 第四 Advent、手球决赛 | 正确 |
| 2026-12-11 | Friday | Hauptrunde 开始、Darts-WM 开始 | 正确 |
| 2026-12-21 | Monday | 圣诞假期开始、Wintersonnenwende | 正确 |
| 2026-12-13 | Sunday | Fahrplanwechsel | 正确 |
| 2026-12-02 | Wednesday | Spotify Wrapped、Bitcoin Tief | 正确 |
| 2026-12-24 | Thursday | Heiligabend | 正确 |
| 2026-12-15 | Tuesday | 第二轮投票、Dune Vorpremieren | 正确 |
| 2026-12-16/17 | Wed/Thu | Avengers / Dune 上映 | 正确 |
| 2026-12-19 | Saturday | Pietreczko–Klose、Leipzig–Dortmund | 正确 |
| 2026-12-09 | Wednesday | Champions League | 正确 |

两处无显式日期的 `Am Dienstag` 经上下文核实均为 8 Dec：
欧冠句后接 `dem 8. Dezember, spielen Bayern…`；P7 例信后接
`dem 8. Dezember, wählt der Landtag…`。

## 2. 法语解释层

- `.text.md` 全文 1501 行通读：解释层全部法语，正确、地道；
  gloss（`der Adventskranz : la couronne de quatre bougies`）、
  vocab（`der Pfeil — la fléchette`）、P7 toolbox
  （`die Kerze = la bougie`、`verfallen = être perdu si on ne l'utilise pas`）、
  clinic notes、phrases 第二行、UND SIE?、instr/type 标签
  （Texte à trous / Choix multiple / Vrai ou faux / Construction de phrases /
  Réécriture / Appariement / Dialogue / Rédaction）均正确。
- SVG 内英文残留扫描：0；应为法语的德语家具残留扫描
  （`Antworten auf Seite 8`、`Seite N von 8`、`ERKLÄRUNGEN AUF DEUTSCH` 等）：0。
- `ABSTRACT.txt` 法语，`14–20 décembre 2026`、VOL.8 正确。
- 法语形式与 W50 de-fr 一致（同款 `Citées mot pour mot…` 行、
  `HEBDO ALLEMAND`、`Texte modèle` 等）；初疑的
  `…est indiqué / le haut.` 经核实是两句切分
  （clinic note `steigen signifie : vers le haut.`），并非语法错误。
- P7 LESERBRIEFE 法语披露在位
  （`Aucune vraie lettre ni aucun texte n'était arrivé à la clôture de la
  rédaction — ils paraîtront dans le VOL.9.`），未发明读者来信。

## 3. 几何与目检（8 张卡片全看）

- `occlusion_audit.py`（本人跑）：**0 flags**（selftest OK）。
- P8 最后一行基线：从 P8 SVG 实测（非 flow cursor），排除 footer 后最大
  content 基线 **y=2559.10**（`— SEITE 6 —` 分隔符；最后 keys 文本基线
  2551.96），在 2560 引导线内；footer 规则线 y=2596。
- P2 RECHNEN 规则线：SVG 内全宽规则线 **y=1533**（x 88→1862）；
  `Jahr.` 基线 y=1518.1，墨底约 1525，规则线在其下约 8px；
  2× 放大目检确认规则线在 `Jahr.` 下方、留白干净，未切字。F2 已修。
- P4 gloss box 底 1050.05，在 results table（1140）之上，目检有清晰间隔。
- 8 张卡片逐张目检：无遮挡、无溢出、无断行孤字；P1 标题 20 字符；
  P3 词库分栏（N1）、P2 节标题在栏底（N3）与核心一致。
- P8 keys 尾部 2× 目检：150 条全在、顺序正确，末行
  `150. offene Aufgabe (frei bewerten)` 清晰可读。

## 4. boxtitle / spill

- `boxtitle_check.py`（本人跑）：**0 DEFECT**（28 titles，242 body lines）。
- `spill_sweep.py`（本人跑）：**1 SPILL，78 OBSERVE**。该 1 SPILL 为 P1
  KURZ & GUT 末行 `Mittwoch, 2. Dezember. (Seite 5)`，+10.40px，
  box=(1439.5,1874.0,422.5,416.0) bottom=2290.0——本人另跑核心与 de-es
  的 spill_sweep，三者 box、文本、偏移量**逐字节相同**，确为核心同款继承
  （N2），卡片上该行完整可读，不计为问题。

## 5. P8 / PDF / freeze / TO-FILL

- `p8.py extract`（本人跑）：150/150 noted。
  `p8.py compare` vs 核心：**CLEAN**，missing=[]，extra_count=0，
  uncertain=[]，**keydiff=[]**。
- print/web 两版 `pdftotext`（default 与 layout）：**byte-identical**
  （47,064 / 105,122 字节）；两版均为 8 页，1462.5 × 2025 pts。
- freeze baseline 8/8（见 §1）。
- TO-FILL ×6（手球决赛+半决赛、MD14、Darts-WM R1、Bundesrat Pflege 决定、
  Sachsen-Anhalt 投票、真实读者来信）：德语层与核心冻结一致，未发明任何
  结果/温度；法语层新增串中无比分/结果；P7 披露句在位；核心 P7
  `Es steht noch aus. = Le résultat manque encore.` 对应法语正确。
  渲染页内无字面 `TO-FILL` 字符串（verify.py 禁用词检查通过）。

## 6. D2 检查（法语/德语相邻处放大目检）

- P1 gloss 行、P7 toolbox、P3 FESTWÖRTER 框 2× 放大：
  `:`、`·`、`=` 两侧空格完整，德语词与法语释义无空格被吃、无字形相触。
  （截图存于 scratch `qc-d2-*.png`。）

## 继承性外观（与核心逐字节一致，记录、不修、不计问题）

- N1 — P3 习题 B 词库跨栏（栏 0 底 `Adventskranz · Glühwein · Preisdeckel ·`，
  栏 1 顶 `Wintersonnenwende · Pfand`），5 词全在。
- N2 — P1 KURZ & GUT 末行 +10.4px 溢出盒底（见 §4，已验核心同形）。
- N3 — P2 节标题落在栏底（B/C/D 标题在栏脚，习题起于下一栏）。

## 门禁汇总（本人独立重跑）

| 门 | 结果 |
|---|---|
| run.py（scratch） | TOTAL 150，0 overflow；SVG 与 edition 逐字节同 |
| verify.py（scratch） | rc=0；registry freeze OK 150/150 |
| freeze baseline | 8/8 |
| freeze diff | rc=0；added CJK 仅 U+3000 ×6；增删串已逐条审 |
| p8 extract/compare | 150/150；CLEAN，keydiff=[] |
| occlusion_audit | 0 flags |
| boxtitle_check | 0 DEFECT |
| spill_sweep | 1 SPILL（核心同款，已验） |
| pdftotext print vs web | byte-identical |
| P8 末基线（SVG 实测） | 2559.10 < 2560 |
| P2 RECHNEN 规则线 | y=1533，`Jahr.` 下约 8px 净空 |

未 commit、未 push、未改 edition 文件；edition SVG 在全部工作后重验未变。

**Verdict: FINAL — 0 issues.**
