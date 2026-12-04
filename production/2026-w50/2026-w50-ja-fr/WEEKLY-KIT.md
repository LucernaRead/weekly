# WEEKLY-KIT.md — W50 Japanese (ja) fan-out, French reader edition (ja-fr)

## 1. 来源与定稿状态

- 目标语：日语（ja），VOL.7，2026年12月7日（月）〜12月13日（日）。
- 来源核心：`production/2026-w50/core-ja/`（ja-zh-cn，核心已定稿，round4 全量校对零问题，填数前）。
- 核心成品 SHA-256（动工前已验）：
  - print `Lucerna-VOL7.pdf`: `b14f191b813fcf86574525015ab4d1a66045f007175be72f909e11f81e4001bb`（19,560,702 字节）
  - web `Lucerna-VOL7-web.pdf`: `9dd572c7b9aa7e9503667d864c22c4890707442fc4ec06b182b023ec106ac60b`（2,548,666 字节）
  - text.md `2026-w50-ja-zh-cn.text.md`: `51e559ecbdc33e97f1984d90c02ecc17bed59a3e50b9dd5e7907044aeda0956f`（51,245 字节、4638 行）
- 本版：`production/2026-w50/2026-w50-ja-fr/`。

## 2. 机制（学 W49 ja-en 先例，B 组）

- 整棵复制 core-ja（排除 svg/、cards/、__pycache__、WEEKLY-KIT.md、ABSTRACT.txt、PDF、text.md；SVG 由构建重跑生成）。
- 目标语日文正文、标题、题干、答案、答案键全部冻结；只换讲解层（简体中文 → 法语原生重写）。
- 替换工具：`scratch-ja-fanout-B/apply_fanout_ja.py`（AST 位置精确替换，非全局 str.replace；冻结角色 level/key/body/lefts/rights/keys/title/byline/caption/box-item 永不碰）。apply：replaced=468，missing-role-literals=253（冻结日文正文/家具等不在译表内，预期），problems=0；verify-only 复核（`verify_fanout_ja.py fr`）0 问题：无残留中文讲解串、冻结角色逐字节一致、角色序列 1:1。
- 家具（以 W49 ja-en 出版版为准，VOL.6→VOL.7）：页脚 `Lucerna　HEBDOMADAIRE JAPONAIS VOL.7　Texte en japonais　Explications en français`；页码行 `Page {n} sur 8`；gloss 前缀 `Note — `；P8 分隔符 `— Page {N} —`；PDF 名 `Lucerna-VOL7-JA-FR.pdf` / `Lucerna-VOL7-JA-FR-web.pdf`。
- ABSTRACT.txt：法语原生一段，单行、无 ASCII 双引号。
- .text.md：`scratch-ja-fanout-B/export-textmd-fanout.py fr`（与 core 同法：逐页 SVG `<text>` 逐行导出，P8 印刷 Answers 附录随 P8 SVG 自动带入）。

## 3. 门禁（全部重跑，全部达标）

| 指标 | 结果 |
|---|---|
| run.py TOTAL 150（A2 48 / B1 75 / B2 27；页 10/18/18/18/18/18/12/38；范文 175 字） | TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE |
| freeze repro（clean dir 重跑 run.py，8 SVG sha256） | 8/8 |
| freeze diff vs core（CJK added / removed） | added CJK 13 字（U+3000 ×10、語 ×1、ま ×1、す ×1，皆可解释，见 §5）；CJK 总量 core 13073 → edition 10594（removed 全是中文讲解层）；Latin added 422（讲解层法文 + 家具；fix1 后回落——round1 对当前核心曾记 423，多出的 1 个即 F1 的 `6` 数字串，现已消除） |
| p8.py extract 150/150 | 150/150（parse: lines） |
| p8.py compare vs core | CLEAN，keydiff [137, 138, 139, 140]（E 节翻译题，预期；与 W49 一致） |
| 单选键分布（51 三选 + 13 二选） | 64 个单字母键 A24/B23/C17 = 三选 A17/B17/C17 + 二选 A7/B6，未回退 |
| occlusion_audit.py（阳性对照先过；--core 比对） | 0 flags；core 0 flags；NEW vs core 0 |
| boxtitle_check.py | 0 DEFECT |
| spill_sweep.py | 0 SPILL，129 OBSERVE |
| web PDF 文字层（pdftotext 字节 print = web，> 0；web < 7MB） | print = web = 51330 字节；web 2,326,058 字节 < 7MB |
| print/web 文字逐位比对（PyMuPDF 位置排序） | 8/8 页，posdiff=0，msdiff=0 |
| P8 答案区最小字号 | 9.975 pt（785 个跨度，0 个低于 9.75 pt 下限） |
| P8 level-chip 计数 vs core | A2 9 / B1 24 / B2 2，两边一致 |
| §1.1 SVG 审计 | off-palette 0、无金色、无描边页框、VOL.7 10 处（= core）、纸色 #fbfaf6 在位、页脚无「·」 |
| print PDF SHA-256 / 字节 | `ca32f79e33387d113aa7af89393fddf01fb57a606d727733d826ea88b79ff971` / 19,419,719（fix1 重渲染，2026-12-02 10:41） |
| web PDF SHA-256 / 字节 | `cff8add5c2bef2d6580ed1ec448bd26e4517c25283821f0527cfbe460fa9e461` / 2,326,058（fix1 重渲染，2026-12-02 10:42） |
| text.md | `2026-w50-ja-fr.text.md`，53,600 字节、3995 行，SHA-256 `0be9cf34dd2e487f3caf42faa96425c021fc61faa8f9e6e57dd045b1bd08f258`，含 P8 Answers 附录（1–150 全；fix1 重导，2026-12-02 10:42） |
| ABSTRACT.txt | 260 字节，SHA-256 `0c96bd41bcdc66f323c29969bcaabdb460b9a283df847d8f2cf71a217e2726ed` |

## 4. 修复记录

- P7 溢出（首轮 P7 col3 末 1911.1，teaser 末 2671.1 越页脚线）：`fix_fr_p7.py`——诊所讲解 2 行→1 行（`Mets le mot de temps en début de phrase — c’est plus naturel.` → `Mets le mot de temps en début de phrase.`）、读者来信 6 行→3 行、框架盒标题 `今週のフレーム　Structure de la semaine` → `今週のフレーム　Structure`。三处同改写进 `translations.json` + `translations_ja.py`（fr 值）。
- P8 答案简析溢出（首轮 run.py：[P8-keys] col 3 y=2585 vs bottom 2540，4 处 FLOW OVERFLOW）：`fix_fr_p8.py` 缩短 2 条高频简析（Sanseido 新词、27 日寄卡，各出现 3 次，省 5 行）；`fix_fr_p8b.py` 再缩短 7 条（6 日终盘、GP 决赛末日、J 联赛秋春制、天皇杯 16 强、Chiikawa 票房、公务员年奖等）。FLOW 4 → 4 → 1 → 0（run/run2/run3/run4），run5 与本次 fresh run 均为 0。
- 框题超框（boxtitle 首轮 2 DEFECT）：`fix_fr_boxtitle.py`——P1 数字盒 `数字で見る今週　La semaine en chiffres`（+28.5px）→ `数字で見る今週　Semaine en chiffres`；P7 诊所 `まちがい診療所　Clinique des erreurs`（+9.5px）→ `まちがい診療所　Clinique`。复跑 0 DEFECT。
- 每次修复后均重跑 run.py + freeze diff + p8 compare + occlusion + boxtitle，全绿后重渲染。
- **fix1（2026-12-02，round1 唯一根因 F1）**：上一任 fix1 员 07:47 改源码三处——`content56.py:155` P6 定义框、`content8.py:80` P8 F 组右项 a、`content8.py:85` 答案 143 法语简析，`6戦`/`6 compétitions` → `2戦`/`2 compétitions`；接续员核验源码零残留、与 core-ja 逐字一致、`verify_fanout_ja.py fr` problems=0 后，取渲染锁全量重渲染 print+web、重导 .text.md，全部门禁通过（详见 `FIX1-LOG.md`）。三产物新 SHA 见 §3。修完 ≠ 定稿，须 round2 从头全量校对。

## 5. 校对记录

- 自校（2026-12-01）：8 页渲染图逐页目视（最终渲染），无溢出、重叠、压页脚；P8 答案 1–150 与题面逐页分组一致（p8 compare CLEAN）。
- freeze diff 裁定：新增 CJK 13 字皆可解释——U+3000 ×10 为页脚/刊头全角分隔符与日文栏目名残留；語 ×1（P1 `流行語`，法文注中引用的日文词）；ま/す ×1（P7 `Pattern: please post it by … .` 句式示例中的 `ます` 形引用）。无新增中文讲解残留（verify-only 0 问题）。
- 渲染锁：`render.lock.d` 协议取锁（noclobber，5 秒轮询），渲染 + webpdf 后释放；webpdf 的 TMPDIR 设在 workspace scratch，未用 /tmp。
- **校对 round1（2026-12-02，独立校对）**：未定稿，唯一问题为 F1 三处（见 §4 fix1 记录与 `proofread-round1.md`）；除 F1 外 150 题逐题重推、20 个日期、事实新鲜核查、8 版目检、法语讲解层审计全部通过。**fix1（同日）**：三处已改 + 全量重渲染 + 全部门禁通过（见 `FIX1-LOG.md`），待 round2 从头全量校对。

## 6. 复现构建

```sh
cd production/2026-w50/2026-w50-ja-fr
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # -> svg/ (TOTAL 150)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # -> cards/*.png + Lucerna-VOL7-JA-FR.pdf（须取渲染锁）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL7-JA-FR-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-B/export-textmd-fanout.py fr
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ja-fanout-B/gates_post_ja.py fr
```
