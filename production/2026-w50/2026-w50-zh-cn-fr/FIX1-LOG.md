# FIX1-LOG — 2026-w50-zh-cn-fr P1 SPILL 修复（2026-12-05）

## 缺陷（6c5 遗留，KIT §8 未决缺陷 1 项）

- P1 日历框（`#f0eee5`，x=1439.5 y=588.0 w=422.5 h=770.0，底边 1358.0）末行法文
  `Toutes les heures sont à l'heure de Pékin.` 基线 y=1364.3，框底之下 +6.30px；
  目检裁定真缺陷（字形被框底横切，上半在奶油框内、下半在白纸上，Pékin 的 p 降部在框外）。
- 根因：法文译文比中文原文长一行，该段 5 行；核心同框 0 SPILL。

## 修法选择：缩短法文末段（未选加高框体）

- 二选一裁定：**缩短法文，改动最小、最不扰版面**。
- 加高方案被否的理由（已实测推演）：框高 +12px 即底边 1370，与目录框顶 1370 相接，
  目录框须下移；目录框下移 12px 则其底边 1722，与「本周词」标题（基线 1734，字形顶约 1719）
  重叠约 3px；再下移词框又逼近 1844 横线，属连锁扰动。
- 只改本版 `content12.py` 第 90 行一处；不动核心、不动框高、不动任何其他版面元素。
- 改动前后源码 SHA：`content12.py` d0066eb6…178f0 → 1b1de522…a9e5a；
  其余 `*.py` + `ABSTRACT.txt` 与 6c5 逐项 SHA 一致（`src-sha-fr-fix1.txt` 对
  `src-sha-fr-6c5.txt` 仅 content12.py 一行有差）。

### 原文（204 字符，5 行）

> Heure de bouclage : 30 novembre. Les résultats de la CBA (4–6 déc.) et les
> réactions au film (5 déc.) sont TO-FILL, à ajouter avant la date limite du
> 7 décembre. Toutes les heures sont à l'heure de Pékin.

### 改后（163 字符，4 行）

> Bouclage : 30 novembre. Résultats CBA (4–6 déc.) et réactions au film
> (5 déc.) : TO-FILL, à ajouter avant le 7 décembre. Toutes les heures
> sont à l'heure de Pékin.

- 保义说明：`Heure de bouclage`→`Bouclage`、`Les résultats de la CBA`→`Résultats CBA`、
  `les réactions`→`réactions`、`sont TO-FILL, à ajouter avant la date limite du 7 décembre`
  →`: TO-FILL, à ajouter avant le 7 décembre`，均为同一事实的压缩措辞；
  末句 `Toutes les heures sont à l'heure de Pékin.` **逐字未动**。
- 用构建库同款 `svglib.wrap` 事先验算：改后 4 行，末行基线 y=1339.325，
  距框底 1358.0 有 18.67px 余量；渲染后 SVG 实测一致（末行基线 1339.325）。

## 重渲染（全量，持单锁）

- 渲染锁：仅 goals 侧 `hidden_files/w50/render.lock.d`（mkdir + owner.txt token，
  验 token 后释放）；全程未查、未取 `weekly-git/tools/render.lock.d`。
- 取锁：前台 1 秒紧轮询；第一次 07:26:21–07:35:12Z（525 次，约 8m51s）取到，
  token `zh-cn-fr-fix1-2026-12-05T07:26:21Z-pid54029`；渲染前内存 available 1029MB。
- 流程：`run.py`（RC=0，overflow/wide 警告 0，TOTAL 150）→ `render.py`（RC=0）
  → `build_print_pdf_fr.py`（RC=0）→ `webpdf.py`（RC=0）→ `export_textmd.py`
  （RC=0；新导出与旧 `.text.md` 差 11 行，仅该段 5 行→4 行，已替换；旧文件备份于
  `scratch-zh-cn-fr-fix1/fr.text.md.pre-fix1`）。
- 6c5 成品备份于 `scratch-zh-cn-fr-fix1/backup-6c5/`（两 PDF + `.text.md` + `svg/` + KIT 6c5 版）。

## 三产物（新 SHA，2026-12-05 07:36 UTC）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `Lucerna-VOL7-zh-cn-fr.pdf` | 20,461,739 B | `ce69a43a567fec923e9c64646a2533e075a856065666020b4508173737f48b70` |
| web PDF `Lucerna-VOL7-zh-cn-fr-web.pdf` | 2,605,635 B | `c9a4efec4bd48796c6afa4d971f01caeb583107b159dfababaa130d75640712e` |
| `.text.md` `2026-w50-zh-cn-fr.text.md` | 52,647 B | `bf08144aa0efdb253673b06b1deae13020825d115400ee5b5a5180272d6dc38a` |

- 6c5 旧 SHA：print `d335711c…465907`、web `ad20c29f…77b2e5fb0`、text `f88f639f…01e55e5d6`（见 KIT §3 旧值）。

## 门禁（全量重跑）

- spill：`tools/spill_sweep.py` RC=0，**0 SPILL**（33 boxes，94 candidates，94 OBSERVE）；
  `sweep_one.py` RC=0，0 flags。
- 机械门禁 `gates.py`：**36 项通过 / 0 项失败**（`gates-fr.json`，FAILURES: none）。
  occlusion 0 flag（自检 6/6）；p8 150/150、compare CLEAN（keydiff=[]）；
  freeze baseline 8/8 SVG 字节一致、freeze diff 新增 CJK 0；
  print/web 文字 8/8 一致（pdftotext 50,623 B 逐字节一致，posdiff=0；P1 spans 372→363，
  系该段少一行所致）；P8 最小字号 9.98pt；P8 徽章与核心一致；
  boxtitle 53 titles / 521 body lines / 0 DEFECT；残留英文 0；
  `.text.md` 逐页行数与核心一致（2118 行）；registry 150 键与核心一致；
  附录 distinct-150（missing=[]、extra=[]）；ABSTRACT.txt 306 B 单行、无 ASCII 双引号。
- 过程插曲（非产品问题）：第一次 gates 运行 RC=1——fix1 scratch 里缺 `export_ed.py`
  （gates.py 从 GATES_SCR 取该脚本，6c5 时它就在同一 scratch 里），致两项 stub 导出
  FAIL、其余 34 项已 PASS、未写 `gates-fr.json`。补拷脚本后重取锁再跑 gates.py 全量，
  RC=0、36/36 PASS。重取锁：07:37:32–07:45:39Z（482 次，约 8m07s），
  token `zh-cn-fr-fix1-2026-12-05T07:37:32Z-pid70151`，跑后验 token 释放。

## 8 卡目检（fix1 成品 `cards/*.png`，2026-12-05 07:46 UTC）

- **P1 重点核验**：日历框放大裁图（`scratch-zh-cn-fr-fix1/qc/fr-p1-calbox-fix1.png`）
  ——该段 4 行全在奶油框内，末行 `heures sont à l'heure de Pékin.` 下方留有空隙，
  框底横线干净；像素探查 x=1500 列：奶油色至 y=1355，y=1360–1365 为纸色间隙，
  目录框奶油色自 y=1370 起，无字形跨框底。整版 P1 其余部分干净。
- P2–P8 干净：与 6c5 一致（本次仅改 P1 一段）；P3 “相井健三”在位；
  P4 “到2027年4月7日结束”在位；P7 “冬至快到了”在位；P8 答案 113–150 齐全。

## 结论

- P1 SPILL **已修复**：spill 0 确认，36 项门禁全过，8 卡目检干净。
- **修完 ≠ 定稿**：本版仍须 round1 版专属全量校对（另派），零问题后方算定稿。
