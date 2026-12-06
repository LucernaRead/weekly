# SYNC-LOG — W50 ru-it：新建扩散（2026-12-05）

**任务**：从 core-ru（round 4 定稿）新建 `2026-w50-ru-it`（目标语俄语，读者意
大利语）。执行：2026-12-05 11:42–13:12 UTC。工具：
`hidden_files/w50/scratch-ru-it/`（B 组 fan-out 工具的副本，`it` 翻译表新加；
见本日志 §1）。未 commit、未 push、未跑 lint --write、未发 Discord。

## 1. 做法（新建目录 + 讲解层意译；核心俄语一字未动）

| 步骤 | 内容 |
|---|---|
| 翻译表 | `map_ru.py` TR["it"]：153 键，与 pt/nl/de/ja 键集逐键相同（`verify_map.py` rc=0）；FURN it 取自 `tools/tables.py furniture it --target ru`（footer `Lucerna　SETTIMANALE RUSSO VOL.7　TESTI IN RUSSO　SPIEGAZIONI IN ITALIANO`，`Nota — `，`Pagina {n} di {total}`）。意译遵循 pt 版惯例：俄语词头保留西里尔原文、释义翻意语；人名/队名转写（Zenit、CSKA、Glushenkov、Kolomenskoe）；`ОТВЕТЫ`、`ФРАЗЫ НЕДЕЛИ` 栏目标题保留俄语原文、其余翻意语 |
| 扩散器 | `apply_fanout_ru.py it`（AST 位置替换；svglib latin 路由与 CJK 残留检查已扩展到 `it`）。结果：untranslated-at-expl-position=0，residual-CJK-literals=0，TO-FILL=8 |
| 手工补 | `content7.py:94` disc 变量赋值不在 AST 替换位置内，applier 漏掉——按 pt 轮同款手工补法翻成意语（见 KIT）。`audit_untranslated_ru.py` 余 6 项均为已裁定的假阳性（冻结俄语正文：match_set 日期选项 + P4 赛果表字符串，见 KIT） |
| 门禁生成 | `make_gates_ru.py it` 生成 `gates.py`（17 项） |
| 摘要 | `ABSTRACT.txt` 意语单行 284 B，无 ASCII 双引号，含 VOL.7 / A2–B2 / 150 题，练习 framing（`Per chi impara il russo`） |

## 2. 渲染

- 锁：W50 共享锁 `hidden_files/w50/render.lock.d`，5 秒紧轮询（`take_lock_5s.sh`），
  token `ru-fanout-B … pid-…`，只删自己写的 owner.txt。窗口 1 超时 20 分钟（锁在
  各版间轮转）；窗口 2 于 12:03:32Z 取到锁但可用内存 270 MB < 500 MB 门，立即释放、
  未渲染；窗口 3 于 12:29:07Z 取到（第 44 次尝试），739 MB，首渲 12:29–12:33；
  窗口 4 超时 20 分钟；窗口 5 于 12:58:27Z 取到（第 108 次尝试），997 MB，重渲
  12:58–13:08，driver rc=0。未动他人锁。
- 首渲发现 1 处真缺陷并修复：P1 词注 `Dall'inglese derby — partita tra squadre
  della città.`（437.0 px）折成两行，第二行 `città.`（基线 1869.95）被 y=1856
  全宽细线穿过——occlusion_audit LINEX 标记，裁图目视确认为真缺陷（线穿过字母
  上半部）。修法：缩短意语词注为 `Dall'inglese derby — squadre di una città.`
  （356.0 px，一行，语义与词源不变）；翻译表（`tr_it.json` + `map_ru.py`）与
  `content12.py:106` 三处同步改，重渲、重检 0 标记。未动核心版式与细线位置。
- `run.py` rc=0：TOTAL 150（A2 46 / B1 79 / B2 25）；FLOW OVERFLOW /
  HEAD TOO WIDE 0 条；P8 keys flow ends col 3 y 2246（核心 2359.91，Morozko 图
  本版画出，核心跳过）。
- `render.py` / `webpdf.py` rc=0；8 张卡片 1950×2700；web PDF 158 distinct chars。

## 3. 三产物 SHA（定稿版，2026-12-05 13:08–13:09 UTC 实测）

| 产物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `Lucerna-VOL7-ru-it.pdf` | 20,537,986 B | `e433b074f76043fd801d7a02f4781a8e358345a80a116c6165142c2e26cd4a4c` |
| web PDF `Lucerna-VOL7-ru-it-web.pdf` | 2,826,098 B | `5ee7200c9bf3bd90dd3df8f5b8e08356a228cd6ef347b76b3c1d0f488241d4a1` |
| `.text.md` `2026-w50-ru-it.text.md` | 64,691 B，284 blocks | `8165ecb66f0a1afe0312b7cdfc10b94476704418020170dccead17217d924d2b` |

修前三产物（首渲，LINEX 缺陷版）：print `79124d60…f93`（20,537,989 B）/
web `a1c867d1…4a1`（2,826,100 B）/ text `3cdff825…25`（64,702 B）。已废弃，
不交付。

## 4. 门禁结果（日志在 `hidden_files/w50/scratch-ru-it/`）

- gates.py：**17/17 PASS**（`render-2026-w50-ru-it.log`）。
- freeze baseline：**通过，8/8** SVG 字节一致（核心 SVG 未动）。
- freeze diff vs 核心：**通过**。removed 655 / added 308，
  bad_removed=0 bad_added=0；新增 Latin 342 条全为意语讲解层；新增 CJK 仅
  U+3000（23 个）。
- p8 compare：**通过**。CLEAN，150/150，missing=[] extra=0 keydiff=[]。
- occlusion audit：**通过，0 flags**（自检 6 类全触发；首渲 1 LINEX 已修，
  见 §2）。
- boxtitle：**通过，0 DEFECT**，1 OBSERVE：P1 [BODY] over +16.7px（'2026 '），
  与核心完全相同、继承自核心，非本版缺陷。
- spill sweep：**通过，0 SPILL**（35 boxes、197 candidates、197 OBSERVE）。
- print/web 文字层一致：**通过**。pdftotext 各 57,958 字节，`cmp` IDENTICAL
  （plain 与 layout 均一致），TO-FILL 8。
- P8 答案区字号：**通过**。999 个文字段，最小 9.75 pt。
- pdf edge scan：**通过**。8 页，0 TOUCH，0 NEAR。
- text.md 交叉核对：**通过**。8 页、答案 1–150 齐全；`Фото:` 0=0、
  `Картина:` 0=0、match label 5=5、`Страница N` 8=8。
- 目检：8 卡联板 `qc-sheet-it.png` 逐版看过，无溢出、无空白页；P1 词注修
  复处裁图 `qc-p1-gloss-fixed.png` 复核一行、细线让开。print 文本内标扫描：
  仅 `TO-FILL` ×8（既定占位），无 `2026-w50` / `ru-it` / `W50` / `SOP` /
  `proofread`。

## 5. 已知事项（留待校对，不属本次新建范围）

- gates.py 的 P7 quotes 检查在全部 ru fan-out 版（pt/nl 同款 `0 quotes; []`）
  均为空跑：正则不匹配本版 quotes 元组格式。本版 8 条金句已在终版 SVG 上
  独立核过：每条俄语原文出现 2 次（源页 + P7），P7 上意语说明 + 页码标签齐全。
  工具正则待修，不由本次新建顺手改。
- 本版尚未独立校对：须由独立校对从头再做一轮全量校对（SOP §8）零问题才算
  定稿；TO-FILL 8 项按核心 KIT §9 于 12-07 生产日填。
- `tr_it.json` / `map_ru.py` 的 `it` 表目前只在 scratch-ru-it 副本里；如需
  并入 B 组共享工具（scratch-ru-fanout-B），由协调员定。
