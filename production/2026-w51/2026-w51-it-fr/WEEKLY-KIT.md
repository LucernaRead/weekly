# WEEKLY-KIT — 2026-w51-it-fr

Edition `2026-w51-it-fr` — Italian target × French reader. W51 cycle, VOL.8,
issue Dec 14–20, 2026. Fan-out of the Italian core
(`production/2026-w51/core-it/`, round-3 independent proofread FINAL, 0 issues,
build 4). Target-language content (Italian articles, headlines, exercises)
byte-identical to the core; explanation layer (glosses, exercise instructions,
P8 answer notes, F-MAIL) fully in French.

## 构建

- 方法：字符串映射 fan-out（`map_w51_it_fr.py`，195 键，最长键优先）+
  AST 重写 `ex()`/`match_set()` typ 参数；反向裁决（值→键）还原核心逐字节相同。
  映射与机具在 `hidden_files/w51/scratch-fanout-it-fr-dec07/`（`map_w51_it_fr.py`、
  `apply_w51_it_fr.py`、`adjudicate_w51_it_fr.py`、`export_w51_it_fr.py`、
  `run_gates_w51_it_fr.py`、`adjudicate_freeze.py`、`d2_junctions.py`、
  `p8_last_baseline.py`）。
- 构建：`tools/run_build.py --steps run,render`（build 4 为最终态）。
  `run.py`：TOTAL 150，0 FLOW OVERFLOW / 0 HEAD TOO WIDE。
  P8-keys flow 终点 y=2546（bottom 2552）。
- 练习 150 题：页分布 {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}；
  级别 A2 46 / B1 71 / B2 33；model words 87。均与核心一致。
- TO-FILL 8 处原样保留（Sanremo 23 Big + Giovani 优胜者；Serie A MD14 周一
  7 日场次；Champions MD6 12 月 8–9 日；Serie A MD15 12 月 11–14 日结果；
  manovra 委员会投票 12 月 16 日）。
- svglib 变体 latin（读者法语，Newsreader 拉丁 + Noto Sans）；法语讲解层
  用 Newsreader/Noto Sans。`bslib4.py` 一处 it-fr 专属偏离（W50 fix2 延续）：
  `match_set` instr 字号 19.5→16.5pt（"Associe les mots à leur définition"
  在 19.5pt 下 294.7px 会与右栏重叠 40.2px；16.5pt 下 249.2px，清）。

## 文件与 SHA-256

- Print PDF `Lucerna-VOL8-it-fr.pdf`：290,767 B，
  sha256 `2cbe03fedce39de4aad27a7129680a79578d67858cc5c3237678676e7110fd1a`
  （JPEG passthrough A4×150 q80 + font-dedup；<1 MB 目标达成）。
- Web PDF `Lucerna-VOL8-it-fr.web.pdf`：961,360 B，
  sha256 `9d1ba203d53c482c9050679ea26750c4e8b9d63755729ee671ed42d88484ba58`
  （`tools/webpdf.py`，带真实文字层）。
- Text `2026-w51-it-fr.text.md`：47,121 B，
  sha256 `c927a06ff26acff0c2469f1d8049a9d70756e9c71a7796e75d2e19e23748de0d`
  （含 Answers 附录 1–150；登记表页分布与核心一致）。
- `ABSTRACT.txt`（法语单行，无 ASCII 双引号）：229 B，
  sha256 `25b2b10c13c2e4c59faf5457f75e42650f69a2136b687001dcd7186497b1387c`
  （"La Lucerna hebdomadaire italien VOL.8: le Dunesday au cinéma, le cher
  Noël, le cast de Sanremo 2027, la Serie A, Alex Fontana remporte X Factor
  et la loi de finances — 8 pages, niveaux A2–B2, 150 exercices avec corrigés."）。
- Cards：`cards/` P1–P8 PNG 1950×2700，合计 7,077,176 B。
- SVG sha256：
  - `p1-prima.svg` `061e7ded4cf71f70012ac2ea7b02760c082a2f901dbf591f9880166797665aa9`
  - `p2-vita.svg` `4f8d659383461f81885295c6c1fba41a976d5af08b0e721477f90fb2ad8c65e6`
  - `p3-cultura.svg` `534e773c30025d00c5e2d42798a5cf14eb902d2da9f7c40adc1d6b4af4359f7b`
  - `p4-sport.svg` `7ab8fc93df01282b51b8eab8dc290931306ef0b666571667601b446ce072f9e1`
  - `p5-giovani.svg` `8accf875604b43e1da98eeb3ef4ccacd40cca0d006d4e2253fe9c5449983222a`
  - `p6-approfondimento.svg` `1112a3bac6a4bd81935e6ce8e1d0f0bf2186abd9b05d5cbdc632bfba597f56b3`
  - `p7-lingua.svg` `6ee7fcfcdf5e1b1267f280ff06b3f72d1908f6187cbd5922d8f6de3b90bd0a3e`
  - `p8-valutazione.svg` `b72240c3d08235257a4378a53902f07721418bc32b59cddd944e1be9d0e55cb5`

## 门禁（最终态 build 4，2026-12-07 22:22 UTC；全部 rc=0）

- `run.py`：TOTAL 150，0 FLOW OVERFLOW / 0 HEAD TOO WIDE。
- `tools/freeze.py baseline`：**8/8 SVG byte-identical**。
- `tools/freeze.py diff`（core build-4 vs 本版）：rc=0；新增 CJK 45 字
  （全为 U+3000 家具分隔符）、新增 Latin 串 369。
- 冻结裁决 `adjudicate_freeze.py`：**PASS**（全部增删片段均可由录制的
  渲染字符串解释；"Nota — " 前缀的意/法差异已处理）。
- `tools/p8.py extract --total 150`：印出注记集 **150/150**。
- `tools/p8.py compare`（对核心 P8）：**CLEAN**，missing=[]、extra=[]、
  keydiff=[150]（信息性：Scrittura 键 `(tema aperto, testo modello sotto)`
  → `(sujet libre, texte modèle ci-dessous)`，讲解层翻译）。
- `tools/occlusion_audit.py`：自检 OK，**0 flags**（core 0，NEW 0）。
- `tools/boxtitle_check.py`：**0 DEFECT**，24 titles，210 body lines，
  0 OBSERVE，0 marginal。
- `tools/spill_sweep.py`：**0 SPILL**，29 boxes，72 candidates，72 OBSERVE。
- Print/Web 文字层：各 8 页，PyMuPDF 逐页相同；
  `pdftotext` plain 各 **47,831 B，逐字节相同**；
  `pdftotext -layout` 各 **104,839 B，逐字节相同**。
  （较 build 3 各 −1 B，即 `décembre` → `dicembre` 的 `é` → `e`。）
- P8 最小字号（PyMuPDF 实测）：print 与 web 均为 **9.75pt**。
- P8 最后基线（PyMuPDF span origin，LAST BASELINE 规则）：
  全部答案区键号中最低者为 37 号，**1902.30pt = 2536.40px**，
  在 2560 guide 之内；150 号基线 1886.71pt = 2515.62px。
  （flow cursor 终点 y=2546，仅作参考，不作验收。）
- D2 间隔测量（`d2_junctions.py`）：119 个 U+3000 间隔——
  纸面 98 个 PNG 实测墨迹间隙最小 **13px**，
  照片上 21 个 SVG 标称间隙最小 **18.0px**；
  **0 个零宽间隙**。
- `.text.md` 答案：distinct 150。
- 卡目检：P1–P8 逐张看过（见 `proofread-round1.md`），无重叠、无截断、
  无错图、无孤行；P1 IN BREVE 修正后重看，版面无回流。
- 门禁日志：`hidden_files/w51/scratch-fix-it-fr-r2-dec07/`（`run-build-run.log`、
  `render.log`、`gates-fr.json`、`gates-run4.log`、`freeze-baseline4.log`、
  `freeze-diff-fr.json`、`p8-extract-fr.json`、`p8-compare-fr.json`、
  `occlusion-fr.json`、`boxtitle-fr/`、`spill-fr/`、`adjudicate4.log`、
  `d2-4.log`、`export.log`、`record-strings.log`、`stale-lock-check.log`、
  `old-sha.txt`）。build 3 日志仍在
  `hidden_files/w51/scratch-fanout-it-fr-dec07/`。

## 修正记录（见 FIX-LOG.md）

- build 1：P8-keys flow 溢出（终点 y=2595，bottom 2552）——5 条法语答案注
  释比意大利文多绕一行；缩短 5 条注释放回一行，build 2 终点 y=2546，0 溢出。
- round 1 校对：IN BREVE SERIE A 一项的星期词用法语拼写不一致
  （domenica/sabato vs 同框 vendredi/dimanche/samedi）；已改，build 3 重渲，
  全部门禁重跑全绿。
- round 2 校对：P8 答案键 50/91 用了法语月份（13 décembre、15 octobre），
  违反本版日期惯例（法语星期 + 意大利月份）；已改，build 4 重渲，
  全部门禁重跑全绿，自校 round 3 FINAL — 0 issues（见 FIX-LOG.md Fix 3
  与 `proofread-round3.md`）。

## 校对

- 自校 round 1：`proofread-round1.md`，**FINAL — 0 issues**。
- 独立 round 2：`proofread-round2.md`，**NOT FINAL — 2 issues**。
- 自校 round 3（build 4）：`proofread-round3.md`，**FINAL — 0 issues**。
