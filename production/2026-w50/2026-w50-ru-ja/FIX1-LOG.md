# FIX1 Log — 2026-w50-ru-ja（round1 阻塞项 B1 修复）

- Edition: `2026-w50-ru-ja`（目标语俄语，读者日语），VOL.7，刊期 2026-12-07–2026-12-13
- 修复：2026-12-05（UTC 20:25–20:47），针对 `proofread-round1.md` 唯一阻塞项 B1
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ru-ja-fix1/`
  （等锁+渲染驱动 `wait-render-fix1.sh`、门禁脚本 `run_gates_fix1.sh`、裁图 `make_crops.py`、
  修复前 P1 卡片/SVG `p1-before-fix1.png` / `p1-before-fix1.svg`、全部日志与 JSON 均在其中）

## 1. 缺陷 B1（round1 已确认）

P1 右栏「СЛОВО НЕДЕЛИ」日语注释折成两行，第二行「合。」（基线 y=1869.95）被 y=1856 的全宽横线
穿过字身中部。occlusion audit 报：
`[LINEX] p1-pervaya.svg '合。' — later line box [87.4, 1855.4, 1862.6, 1856.6] crosses ink`。

## 2. 量测（修复前，用 audit 自身的 ink-box 函数量得）

- 「合。」ink box：`[1439.50, 1853.70, 1477.50, 1871.70]`——字墨顶 1853.70、字墨底 1871.70。
  1856 的线（线框 [1855.4, 1856.6]）落在字墨带内，穿字属实。
- 方案 (a) 单行注释「同じ街のチーム同士の試合。」：`wrap()` 为 1 行，宽 246.4/422.5（余量 176.1px）；
  单行 ink box `[1828.05, 1846.05]`，1856 的线让开 9.4px。几何上可行。
- 方案 (b) 下移横线+图片块：线须低于字墨底 1871.7；下移 24px（线 1880）让开 7.7px，
  下移 20px（线 1876）仅让开 3.7px——太紧。下移 24px 时：图片顶 1874→1898（线→图间距保持 18px）、
  КОРОТКО 框 1874→1898（框底 2328，quiz 横线间距保持 8px）、quiz flow 终点 2491→2515 < 2560、
  雪图 flow 终点 2161→2185 < 2300、页脚 2596 不动。全部在界内。

## 3. 选定方案：(b)——横线连同下方整块下移 24px

未选 (a) 的原因：(a) 要删掉注释里的「英語の derby から — 」词源前缀，是读者可见的解说内容损失，
且任务要求“不改任何文字内容”；(b) 零文字改动，只动几何，且保持全部相对间距不变。
（只移线不动图不可行：字墨带 1851–1870 间任何 y 都会穿字，且线下图顶 1874 无容身之地。）

`content12.py` 改动（仅此文件，仅 P1 下半块，7 处字面值 + 注释；文字内容零改动）：

| 位置 | 改前 | 改后 |
|---|---|---|
| 横线 `p.hline(MX, RIGHT, …)` | 1856 | 1880 |
| `iy = …`（雪图 + 图注） | 1874 | 1898 |
| `f2 = Flow(…, 1874, 2300, tag="P1-snow")` | 1874 | 1898 |
| `p.rect(bx, …, CW, 430)`（КОРОТКО 框） | 1874 | 1898 |
| `p.text(bx + 22, …, "КОРОТКО")` | 1914 | 1938 |
| `byy = …`（КОРОТКО 内文） | 1944 | 1968 |
| `qy = …`（quiz 横线 + quiz flow） | 2312 | 2336 |

每处均注 `# FIX1 (B1): was …, +24`；横线处另有整段注释说明根因与量测。
其余页、核心、其他版、TO-FILL 8 处、M4 时态切换（ex 4/55/64）一律未动。

## 4. 重渲染（持锁，全流程 rc=0，一次过）

- 锁：`hidden_files/w50/render.lock.d/owner.txt`，前台 1 秒轮询、90 分钟预算；
  2026-12-05 20:25:20 UTC 开始等，20:36:19 UTC 取到（638 次尝试，约 10.6 分钟；
  等待期间锁主依次为 ko-ja-slim、ko-pt-slim），token `ru-ja-fix1-20261205T202520Z-pid-31536`。
  取锁后 `free -m` available 3914MB（≥500MB 门）；未碰他人锁、无 stale 处理、无删文件。
- 渲染 20:36–20:39 UTC，`TMPDIR` 为本 scratch 目录；磁盘配额未触发（本次无重试）：
  - `run.py` rc=0——150 题（A2 46 / B1 79 / B2 25；按页 10/18/18/18/18/18/12/38；范文 89 词）；
    0 FLOW OVERFLOW / HEAD TOO WIDE。Flow 终点：P1-headline 1849（不变）、P1-snow **2185**（原 2161，+24）、
    P1-quiz **2515**（原 2491，+24）；其余各页 flow 终点与首轮逐字相同。
  - `gates.py` rc=0——17/17 PASS，FAILURES: none。
  - `render.py` rc=0——8 张卡片 1950×2700；print PDF 25,868,265 B。
  - `webpdf.py` rc=0——web PDF 3,094,085 B。
  - `ru_textmd.py` rc=0——`.text.md` 63,731 B，150 题，284 块。
- 锁 20:38:57 UTC 释放（仅当 owner.txt 仍为本 token 时删除，已验）。

## 5. 三产物（新值；旧值见 proofread-round1.md / WEEKLY-KIT.md）

| 产物 | 新大小 | 新 SHA-256 |
|---|---|---|
| Print `Lucerna-VOL7-ru-ja.pdf` | 25,868,265 B（原 25,868,270 B，−5 B） | `ade27f117be0b5197732fe0b720302a2a759c776a27db3969b3fc80b0a3846d4` |
| Web `Lucerna-VOL7-ru-ja-web.pdf` | 3,094,085 B（原 3,094,065 B，+20 B） | `e200fcdfcf4ab81c7630579097c8138082f614f37ea1b4aebfe31acf6e9c3c60` |
| Text `2026-w50-ru-ja.text.md` | 63,731 B（不变） | `ae2f878f7a1da4daddc2713de796b7be67572d39f09764cd635cc5f246cf7775`（**不变**） |

- `.text.md` SHA 与首轮逐字节相同——纯几何移动，零文字改动的有力旁证。
- 仅 `svg/p1-pervaya.svg` 变化（旧 `c15a7a1e…` → 新 `a1079e46…`）；其余 7 页 SVG 与首轮逐字节相同。
- `freeze.py diff` vs core-ru 的 JSON 与首轮逐字节相同（removed=615 added=386）。
- 卡片总计 8,877,605 B（原 8,877,469 B，+136 B，仅 P1 卡片变化）；ABSTRACT.txt SHA 不变。

## 6. 门禁重跑（`run_gates_fix1.sh`，全部在 scratch-ru-ja-fix1 内）

| 门 | 工具 / 方法 | 结果 |
|---|---|---|
| gates.py | `tools/venv/bin/python gates.py` | **17/17 PASS**，FAILURES: none |
| freeze baseline | `tools/freeze.py baseline` | **8/8 SVG byte-identical**，core SVG 不变 |
| freeze diff vs core-ru | `tools/freeze.py diff` + `adjudicate_diff.py ja` | removed=615 added=386，**bad_removed=0 bad_added=0**（与首轮 JSON 逐字节相同） |
| p8 compare | `tools/p8.py compare --total 150` | **CLEAN，150/150**，missing=[] extra=0 keydiff=[]（与首轮 JSON 逐字节相同） |
| **occlusion audit** | `tools/occlusion_audit.py` | 自检 OK；**0 flags**——B1 清零 |
| boxtitle check | `tools/boxtitle_check.py` | **0 DEFECT**；1 OBSERVE（P1 [BODY] over +16.7px，core 继承，与首轮相同） |
| spill sweep | `tools/spill_sweep.py`（`--json-dir` 写法，版目录参数） | **0 SPILL**，210 OBSERVE（与首轮同数；注：本轮脚本初版误传 `svg/` 子目录致 rc=1，已按工具用法改传版目录重跑，rc=0——工具本身期望版目录参数） |
| 文字层 print/web | pdftotext plain + layout | print=**58265 B** web=**58265 B，逐字节相同**（plain 与 layout 均同）；TO-FILL=8。注：较首轮 58266 B 少 1 B——仅少一个 pdftotext 空行（图注块下移 24px 后 pdftotext 读顺序变了，图注/quiz 两块位置互换；逐行比对：除该空行外内容逐行相同，无一字增减；`.text.md` SHA 不变亦证） |
| P8 最小字号 | PyMuPDF（tools venv） | P8 min **9.75pt**，max 34.5pt，spans=1211；8 页 max text y 均为 1971.7pt |
| PDF edge scan | `tools/pdf_edge_scan.py` | 8 页，**0 TOUCH，0 NEAR**；最小边距 ≥44.6pt |
| .text.md 导出 | `ru_textmd.py` 导出到 scratch 再比对 | 与盘上文件**逐字节相同**（SHA 一致） |
| 未翻译审计 | `audit_untranslated_ru.py`（ja 段） | 6 条标记，与首轮同一组（仅 content12.py 行号 260→267，因 FIX1 注释块加了 7 行）：P2 组合题日期 4 条 + P4 赛程表 2 条，**全部误报**（见 §8）；`content34.py:147/172` 行号不变 |
| P7 引文人工逐句复核 | 见 §7（gates.py 该项是 no-op，须人工） | 8/8 逐句核对通过 |

## 7. P7 引文 8 句人工逐句复核（本轮在新 SVG 上重做，非沿用首轮）

每句在源页与 P7 各出现一次（空白不敏感计数均为 2），标点与措辞逐字一致；
每句后的日语注释 +（Страница N）标注与源页相符：

| # | 引文 | 源页 | P7 注释 + 页标 |
|---|---|---|---|
| 1 | «Зенит» — первый после 16 туров | P1（…34 очка） | ゼニトが首位。34ポイント。(Страница 1) |
| 2 | 10 декабря — день трёх премьер | P1 | 1日に3つの初演：映画、アイス、グランプリ。(Страница 1) |
| 3 | Самый длинный каток — в Коломенском | P2（…1,7 километра） | コロメンスコエのリンクは1.7キロメートル。(Страница 2) |
| 4 | «Ёлки 13» — тринадцатая часть главного новогоднего фильма страны | P3 | 映画「ヨールキ」はもう16年。(Страница 3) |
| 5 | Глушенков забил два гола | P4（Максим Глушенков забил два гола） | CSKA戦でのグルシェンコフの2得点。(Страница 4) |
| 6 | Играть можно только на PS5 и Xbox | P5（…Xbox Series X\|S） | 遊べるのはゲーム機だけ。(Страница 5) |
| 7 | GigaChat 4 сам планирует работу | P6 | AIが自分で働く。(Страница 6) |
| 8 | 12 декабря — обычный рабочий день | P2 | 土曜日は仕事の日。(Страница 2) |

机械计数（`check_quotes.py`）：8 句 count 均为 2，源页 + P7 均命中；读者信原文与披露语逐字在位（True/True）。

## 8. 未翻译审计 6 条标记的裁定（round1 裁定，本轮重跑确认同一组）

全部误报，不改源码：

- P2 组合题日期（`content12.py:267`，4 条：`4 декабря` / `5 декабря` / `11 декабря` / `12 декабря`）：
  是组合题 D 的题干本身，必须留俄语（题面就是俄语日期）。
- P4 赛程表行（`content34.py:147` `ЦСКА — «Зенит» 1:4`、`content34.py:172` `«Зенит» — «Балтика»`）：
  是冻结赛程表内容，与 core 同行逐字相同。
- 工具假设“冻结正文不含整字面 map key”对组合题项与表格行不成立。KIT 里
  `audit_untranslated_ru.py` 的「待核」现改为已核。

## 9. 修复前后裁图对比（目检）

同一框取图（Box A：右栏 x 1420–1900、y 1800–1990，3× 放大；Box B：全宽条带 y 1830–1920，2× 放大）：

- 修复前 `p1-fix1-before-A.png`：1856 的线横穿「合。」字身中部与「。」——与 round1 裁图一致。
- 修复后 `p1-fix1-after-A.png`：横线干净地位于「合。」下方，字形完整无损；
  КОРОТКО 框随整块下移（框顶 1898），框内文字相对位置不变。
- 修复后 `p1-fix1-after-B.png`：横线横贯四栏干净无遮挡；雪图图顶在横线下方 18px 处完整无切；
  「ПОГОДА НА НЕДЕЛЕ?」栏位在图下正常。

## 10. 未做事项（按任务铁律）

- 未 commit、未 push、未跑 lint、未改 ledger.md / run-log.md、未碰 stash、未碰推循环、未碰其他版。
- 未代行 round2 校对：**修复后须另派 round2 全量校对，零问题方可定稿。**
- TO-FILL 8 处与 M4 时态切换（ex 4/55/64）未填、未改，仍按计划在 12 月 7 日生产日处理。

## 11. 结论

B1 已修复（方案 b，零文字改动），整期重渲染，全部门禁全绿，occlusion **0 flags**，
P7 引文 8 句人工逐句复核通过，修复前后裁图目检确认。待 round2 全量校对。
