# 校对第 6 轮报告 — 2026-w50-pt-ru（葡萄牙语目标 · 俄语读者）

**结论：定稿 (FINAL)——本轮零问题**

- R5-1 已修妥并在全部五层核实；R4-1、A/C/D/G、Stallone 勘误均在位；150 题逐题重推键全对；全部机械门禁绿。
- 唯一遗留：E 的 TO-FILL 仍正确保留（Unesp 结果 12 月 7 日 10h BRT 起公布，本轮核查时为 03:28 BRT，尚未公布）；填入后按 SOP §8 须再走一轮全量校对。
- 校对员：第 6 轮独立校对，2026-12-07（01:26–01:35 EST）。校对对象：`/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-pt-ru/`，fix5 终版产物。未改任何版文件，未跑 lint/insert，未取渲染锁，未 import 任何 `content*.py`。日志目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-ru-round6-dec06/`。Python：一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`。

## 一、三产物 SHA 核实（与任务书逐项一致）

| 产物 | 大小 | sha256 |
|---|---|---|
| print `A-Lucerna-VOL7.pdf` | 13,823,738 B · 8 页 | `901456b403fe761613da3c2008851e71ea769b2448a99178fb45197e051dce83` |
| web `2026-w50-pt-ru.web.pdf` | 1,315,921 B · 8 页 | `24ee389038354aee5b4e8ef8bdc46924f8632429b711187e62970fa91107c006` |
| `.text.md` | 43,959 B · 150 题 | `759cba4f0d099bbadc9056bd2f70548a512b1ce441bdb5a75353f6a8d3e01417` |

## 二、R5-1 核实（ex. 59 的 31 → 32，五层全过）

| 层 | 核实 |
|---|---|
| 源码 `content34.py:210–211` | 题干 «15 pontos são ___ do que 32 pontos»、俄语 подсказка «15 меньше, чем 32: menos»；全版 «31 pontos» 0 处 |
| SVG | «31 pontos» 0 处；«32 pontos» 在 `svg/p4-esporte.svg` |
| print 文字层 | «31 pontos» 0 处；«32 pontos» 1 处（ex. 59）；«Haas 32» 1 处（数字框 «Haas 32 × Audi 29»）；P8 «59. menos — 15 меньше, чем 32: menos» ✓ |
| web 文字层 | 与 print 逐项相同（见 §四） |
| `.text.md` | «32 pontos» 2 处（F1 段 + ex. 59）；«31 pontos» 0 处 |
| 键 | «menos» 不变且唯一正确（15 < 32）；P8 答案 «59. menos» 不变 |

## 三、逐项核实（任务书顺序）

1. **R4-1 ✓**：P4 “E VOCÊ?” 仍为 «O que você achou da queda do Internacional e do Botafogo?»；ex. 50 键 A 仍唯一正确（B 含未降级的 Grêmio、C 含未降级的 Mirassol）。P5 «Você fez a Fuvest no domingo — ou foi à CCXP?» 仍为过去时。
2. **A/C/D/G ✓**：文本层逐项在位——«Grêmio 1 × 2 Palmeiras»、«Verstappen vence»、Fuvest 两作文题 «O ser humano é mortal» / «A paixão segundo G.H.»、CCXP 闭幕（Harry Potter 面板、Percy Jackson S3 预览、Emicida/Crunchyroll show、«300 mil pessoas»、2027 年版 12 月 2–5 日）。事实已于 round5 新鲜核实，均为已发生的 12 月 6 日赛果/活动，无变动。
3. **Stallone ✓**：旧措辞 «Samuel L. Jackson e Sylvester Stallone no sábado, 5» 在 `.text.md`、print/web 文字层、源码、SVG 中均为 **0 处**；现行 «cancelou a viagem… Tulsa King… mandou um recado em vídeo» 各层 1 处。
4. **E ✓（仍待公布，TO-FILL 正确保留）**：全版 TO-FILL 恰好 **1 处**（仅 E，`.text.md` 与 print/web 文字层一致）。新查：各来源仍称“a partir de 7 de dezembro”/“seg 07/12”，无任何来源称已公布；本轮核查时为 03:28 BRT，距 10h BRT 公布尚有约 6.5 小时。**跟进**：10h BRT（08:00 EST）后填入 convocados 人数与二阶段考点查询方式，填后另轮复核——本轮不填。
5. **core-pt ✓（核心侧滞后，非本版缺陷）**：core-pt 仍含 **12 处 TO-FILL**（content12.py 2、content34.py 6、content56.py 4），与 round5 相同；其 content34.py 的 ex. 59 仍为 31（故 freeze diff p4 保持 +94/−87、拉丁 401，见 §四）。裁定不变。
6. **150 题全量重推 ✓**：`.text.md` 150 道编号连续；逐题核对题干—键：比较级 56–59（82>75 mais、25<41 menos、57>55 mais、**15<32 menos**）、选择/填空/匹配/改写/判断全部与正文数字、时态、性数一致；keydiff [5, 69, 81, 125] 逐项复核——ex. 5 Flamengo 82 分 ✓；ex. 69/81/125 的 Spotify Wrapped 2026 官方日期 12 月 2 日**本轮新鲜核实**（多家来源一致：周三 12 月 2 日上线），键 A / Verdadeiro / A 全对。

## 四、机械门禁（独立重跑）

| 门禁 | 结果 |
|---|---|
| `run.py`（副本目录跑，不碰 shipped SVG） | **TOTAL 150**（A2 48 / B1 71 / B2 31；页分布 10/18/18/18/18/18/12/38）；副本重生成的 SVG 与 shipped SVG **逐字节相同** |
| `gates_core.py`（17 检查） | **PASS 17/17**，FAILURES: none |
| `freeze.py baseline`（core-pt） | **8/8 OK**，core 未变 |
| `freeze.py diff`（core vs 本版） | rc=0；p1 +105/−42、p2 +51/−31、p3 +81/−34、**p4 +94/−87**、p5 +96/−52、p6 +33/−23、p7 +110/−46、p8 +1727/−187；新增 CJK 42（全 U+3000）；新增拉丁 **401**——与 fix5 逐项一致 |
| `p8.py extract --total 150` | **150/150** noted |
| `p8.py compare`（core vs 本版） | **CLEAN**：missing=[]、extra_count=0、**keydiff=[5, 69, 81, 125]**（fix2 有意键改，本轮未改任何键） |
| `occlusion_audit.py`（--core） | 自检通过；**0 flags**；core 0；NEW vs core: 0 |
| `boxtitle_check.py` | rc=0：24 标题、247 行正文，**0 DEFECT、0 OBSERVE、0 边缘** |
| `spill_sweep.py` | rc=0：31 框、77 候选，**0 SPILL、77 OBSERVE** |
| print vs web 文字层 | `pdftotext -raw` **0 行差异**，各 56,748 字节 |
| P8 最小字号（PyMuPDF，web PDF） | p1 11.625、p2 12.750、p3 11.625、p4 12.750、p5 11.625、p6 12.750、p7 11.625、**p8 9.750 pt**（≥9.75 下限，通过） |
| TO-FILL | `.text.md` **1 处**（仅 E）、print/web 文字层各 **1 处**（仅 E） |

## 五、目检

- P4（唯一改动页，终版 print PDF 导出 100 dpi）：数字框 «Haas 32 × Audi 29»、ex. 59 «15 pontos são ___ do que 32 pontos»、F1 段 «com 32 pontos contra 29 da Audi» 全部正常；«E VOCÊ?» 框完整；表 8 行 + 表注完整；无溢出/重叠/裁切。P8 改动仅答案 подсказка 一行（文字层已核），无版式影响。

## 六、问题清单

**无。0 项问题。**

## 七、后续待办（不阻定稿）

1. **E 跟进（12 月 7 日 10h BRT / 08:00 EST 后）**：Vunesp 公布后填入 convocados 人数（上限 40,950）与二阶段考点查询方式；填后重渲染 + 再走一轮全量校对（SOP §8 循环规则）。
2. **core-pt 同步**：核心侧按 FIX2-LOG §七 + FILL5-LOG §二逐字同步（含 ex. 59 的 31→32）；同步后 freeze diff p4 应回到 +93/−86、拉丁 400，p8 keydiff 应归零。
