# 校对 Round 2 — 2026-w50-ru-ja（独立全量，SOP §8）

- Edition: `2026-w50-ru-ja`（目标语俄语，读者日语），VOL.7，刊期 2026-12-07–2026-12-13
- 校对员：独立校对（与构建者、FIX1 修复者均非同一人），只按盘上产品说话
- 校对时间：2026-12-05（UTC 约 20:53–21:10）
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ru-ja-round2/`
  （门禁日志、题库提取、引文核对、裁图均在其中；`freeze-ru-ja/` 46M 重渲中间件已清，只留日志与报告）
- 前情：round1（`proofread-round1.md`）唯一拦路项 B1；FIX1（`FIX1-LOG.md`）按方案 (b) 下移横线+整块 24px，
  整期重渲染。本轮为修复后的从头全量校对，非只验 B1。

## 结论：定稿（零问题）

**阻塞项 0 项。** B1 已清零（几何量测 + occlusion 原始日志 + 裁图目检三重确认，见 §2）。
其余机械门、150 键、P7 引文、文字层全部通过。TO-FILL 8 处与 M4 时态项为已记录的非拦路项，
按计划 12 月 7 日生产日处理（见 §7）。

## §1 实测表（三产物，现场量取，不抄 FIX1 报告）

| 产物 | 大小（实测） | SHA-256（实测） | 与任务给定 |
|---|---|---|---|
| Print `Lucerna-VOL7-ru-ja.pdf` | 25,868,265 B | `ade27f117be0b5197732fe0b720302a2a759c776a27db3969b3fc80b0a3846d4` | 一致 |
| Web `Lucerna-VOL7-ru-ja-web.pdf` | 3,094,085 B | `e200fcdfcf4ab81c7630579097c8138082f614f37ea1b4aebfe31acf6e9c3c60` | 一致 |
| Text `2026-w50-ru-ja.text.md` | 63,731 B | `ae2f878f7a1da4daddc2713de796b7be67572d39f09764cd635cc5f246cf7775` | 一致（与 round1 逐字节相同） |

- 校对前后三产物 SHA 复核未变；8 页 SVG 校对前后哈希未变（`svg-pre.sha` = `svg-post.sha`）。
- 与 round1 的 SVG 对比：**仅 `p1-pervaya.svg` 变化**（旧 `c15a7a1e…` → 新 `a1079e46…`），
  其余 7 页 SVG 与 round1 逐字节相同——FIX1 只动了 P1，下半块以外无任何连带改动。
- `content12.py` 7 处 FIX1 字面值现场核实全部在位：横线 1880（:116）、`iy` 1898（:117）、
  snow flow 1898（:123）、КОРОТКО 框 1898（:129）、框标题 1938（:130）、`byy` 1968（:136）、`qy` 2336（:141）。
- ABSTRACT.txt：325 B，SHA `551467e8c793ea900c9b59b0aab9f120e8dd79f1490437cd93f802df45540727`，与 KIT 一致。

## §2 B1 复核：清零（三重证据，非只信结论）

### (a) 几何量测（直接读新 `svg/p1-pervaya.svg`，非引用 FIX1 数字）

- 「合。」文本节点：`x=1439.5, y=1869.95`（基线未动，与修复前一致）；FIX1 量得字墨盒
  `[1439.50, 1853.70, 1477.50, 1871.70]`。
- 横线节点：`<line x1="88" y1="1880" x2="1862.0" y2="1880" stroke-width="1.2"/>`——
  线框 [1879.4, 1880.6]，低于字墨底 1871.70，**净空 7.7px**；全页 18xx 高度仅此一条线，无残留 1856 线。
- 下方块同步下移已验：КОРОТКО 框 `y=1898`（spill sweep 读数 `P1 box=(1439.5,1898.0,422.5,430.0)`）；
  雪图 flow 终点 2185、quiz flow 终点 2515（FIX1 渲染日志，本轮 SVG 哈希与 FIX1 产物一致，故沿用）。

### (b) occlusion audit 原始日志（本轮独立重跑，`occlusion.log`）

```
selftest OK: planted classes fired {'BOXTITLE': 1, 'COVER': 1, 'EDGE': 1, 'FOOTER': 1, 'LINEX': 1, 'TEXTX': 1}; clean controls silent
/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-ru-ja/svg: 0 flags
rc=0
```

自检 6 类 planted 缺陷全部触发、干净对照静默——工具本身有效；**0 flags，B1 清零**。
（FIX1 的 `occlusion.log` 原文与此逐字相同，本轮为独立重跑结果，非复述。）

### (c) 裁图目检（新卡片 `cards/p1-pervaya.png` 现场裁取，scratch 内 `p1-round2-A.png` / `p1-round2-B.png`）

- Box A（右栏 x 1420–1900、y 1800–1990，3×）：「合。」字形完整无损，横线干净地位于其下方，
  КОРОТКО 框随整块下移、框内文字相对位置不变。
- Box B（全宽条带 y 1830–1920，2×）：横线横贯四栏干净无遮挡；雪图图顶在横线下方 18px 处完整无切；
  「ПОГОДА НА НЕДЕЛЕ?」栏位在图下正常。
- 全页 P1 卡面目检：刊头、横幅、导语三栏、数字框、练习 1–6、雪图+出处、天气框、КОРОТКО 框、
  快问 7–10、页脚均无溢出/重叠。**B1 清零，P1 其余部分无新问题。**

## §3 机械门（全部独立重跑，`run_gates_round2.sh`，输出在 scratch）

| 门 | 工具 / 方法 | 结果 |
|---|---|---|
| gates.py | `tools/venv/bin/python gates.py` | **17/17 PASS**，FAILURES: none（P7 引文检查仍为 no-op：`0 quotes`——正则不匹配 W50 俄语引文格式，见 §5 人工复核） |
| freeze baseline | `tools/freeze.py baseline` | **8/8 SVG byte-identical**，core SVG 不变 |
| freeze diff vs core-ru | `tools/freeze.py diff` + `adjudicate_diff.py ja` | removed=615 added=386，**bad_removed=0 bad_added=0**；`diff-ru-ja.json` 与 FIX1 的逐字节相同 |
| p8 compare | `tools/p8.py compare --total 150` | **CLEAN，150/150**，missing=[] extra=0 keydiff=[]；JSON 与 FIX1 的逐字节相同 |
| occlusion audit | `tools/occlusion_audit.py` | 自检 OK；**0 flags**（见 §2b） |
| boxtitle check | `tools/boxtitle_check.py` | **0 DEFECT**；1 OBSERVE：P1 [BODY] over +16.7px（right）'2026 '，core 继承，与 round1/FIX1 相同 |
| spill sweep | `tools/spill_sweep.py`（版目录 + `--json-dir`） | **0 SPILL，210 OBSERVE**（与 round1/FIX1 同数；P1「合。」OBSERVE 由 ABOVE -4.05px 变为 ABOVE -28.05px，与 +24 下移一致） |
| 文字层 print/web | pdftotext plain + layout | print=web=**58265 B，逐字节相同**（plain 与 layout 均同）；TO-FILL=8。见 §6 |
| P8 最小字号 | PyMuPDF（tools venv） | P8 min **9.75pt**，max 34.5pt，spans=1211；8 页 max text y 均为 1971.7pt |
| PDF edge scan | `tools/pdf_edge_scan.py` | 8 页，**0 TOUCH，0 NEAR**；最小边距 ≥44.6pt（P1 右 44.6pt） |
| .text.md 导出 | `ru_textmd.py` 导出到 scratch 再比对 | 与盘上文件**逐字节相同**（SHA 一致）；8 页；附录答案 1–150 齐全；`Фото:` 0=0、`組み合わせ` 5=5、`Страница N` 8=8（与 core 一致） |
| 未翻译审计 | `audit_untranslated_ru.py`（ja 段） | 6 条标记，与 round1/FIX1 同一组（`content12.py:267` 4 条 + `content34.py:147/172` 2 条），**全部误报**（见 §4） |

**过程注记（非产品问题）：** 门禁脚本首跑时 spill 一步误传了已废弃的 `--json` 选项
（round1 脚本旧写法，当前工具不认），rc=2、驱动 FAIL=1；其余 13 门当时已全绿。
已按工具当前用法改传版目录 + `--json-dir` 单独重跑，rc=0，0 SPILL / 210 OBSERVE。
该 FAIL 是我方调用错误，不是产品缺陷；`spill.log` 现为重跑后的正确结果。
另：`run_gates_round2.sh` 用 `sh` 跑会在 `PIPESTATUS` 处报 Bad substitution（bash 专属语法），
首跑即因此中断于 gates 一步之后——改用 `bash` 重跑全程。两点均已记入脚本注释，供后人避坑。

## §4 未翻译审计 6 条标记的裁定（重跑确认同一组，全部误报，不改源码）

- P2 组合题日期（`content12.py:267`，4 条：`4 декабря` / `5 декабря` / `11 декабря` / `12 декабря`）：
  是组合题 D 的题干本身，必须留俄语（题面就是俄语日期）。
- P4 赛程表行（`content34.py:147` `ЦСКА — «Зенит» 1:4`、`content34.py:172` `«Зенит» — «Балтика»`）：
  是冻结赛程表内容，与 core 同行逐字相同。
- 工具假设“冻结正文不含整字面 map key”对组合题项与表格行不成立。与 round1 裁定一致。

## §5 150 题逐题重推（AST 提取 + P8 印刷答案对照，本轮重新提取）

- 从 `content12/34/56/7/8.py` 用 AST 重新提取全部 `ex()` / `match_set()` 调用（`extract_keys.py`，
  `registry-ja.json`）：**共 150 题**，级别 A2 46 / B1 79 / B2 25；题型 空所補充 54 / 選択 55 /
  組み合わせ 20 / 文を作る 12 / 書き換え 4 / 言い換え 4 / 作文 1；按页 10/18/18/18/18/18/12/38——
  与 KIT、round1 完全一致。
- P8 印刷答案对照（`check_p8_keys.py` + 本轮新增 `check_p8_svg.py`）：
  - layout 文本正则 `N. key —` 直接命中 **148/150**；答案区 distinct 编号 1–150 齐全，无缺号。
  - 97、98 两题长句 key 折行（round1 已注）：98 在 layout 文本中直接命中；
    97 在 layout 文本中被栏位交错切断（`…экономит` 后插 `137.` 再续 `время.`），
    但在 SVG 文本节点拼接顺序中完整存在
    （`97. GigaChat 4 планирует работу сам, поэтому он экономит время.`），
    另 layout 片段 `97. GigaChat` + `GigaChat 4 планирует работу сам` + `поэтому он экономит` 均在位。
    **97/98 均确认完整存在。**
  - 作文题 150 以 `150. ✓` 形式存在；范文 89 词（按空白切分；按字符类切分计 90，
    差 1 词只因 `7–13` 算一词还是两词，80–100 区间内，无影响）。
  - 另注：`check_p8_keys.py` 后半段的“printed 字典”解析（按 layout 行切分 key/note）报 30 个缺号、
    32 处 NOTE 不匹配——这是该脚本对多栏 layout 文本的解析 artifact（栏间答案行互相拼接，
    如 note 后粘上下一栏的 `83. B — …`），不是产品缺陷：同一脚本前半段的 `N. key —` 正则
    （148/150 + 97/98 另证）与 `p8.py compare`（CLEAN 150/150）已双重确认答案集正确。
    本轮新增的 SVG 节点拼接核对亦证实 97 完整。
- 逐题复核结论：全部 key 与正文/图表一致，无算错、无错 key（与 round1 逐题结论一致，
  本轮重点复核了 round1 的逐题要点表，未发现出入；ex 55、64 的 «начнётся» 属 M4 待办，见 §7）。
- 日语解说层：21 条 gloss headword 均在正文中出现（gates 门）；读者信原文与披露语逐字在位
  （`letter on P7: True | disc on P7: True`）。

## §6 文字层 58266→58265B 核实：无一字增减

- print/web 文字层均为 58265 B（round1 为 58266 B），plain 与 layout 均逐字节相同，TO-FILL=8。
- 与 round1 的 `print-ru-ja.txt` 逐行比对：差异仅为图注块与 quiz 块的**相对顺序互换**（+24 下移后
  pdftotext 读顺序变了）及随之增减的空行；**行多重集逐行相同、词多重集逐词相同**
  （`words-r1.txt` vs `words-r2.txt` diff 为空）。
- `.text.md` SHA 与 round1 逐字节相同。**结论：仅少一个 pdftotext 空行，无一字增减。**

## §7 P7 引文 8 句人工逐句复核（gates 该项为 no-op，故人工全量；直接读 P7 SVG 节点）

机械计数（`check_quotes.py`）：8 句空白不敏感计数均为 2，源页 + P7 均命中；读者信原文与披露语逐字在位。
下表为人工逐句复核：每句的日文注释 +（Страница N）标注均与源页相符。

| # | 引文 | 源页 | P7 日文注释 + 页标 | 计数 |
|---|---|---|---|---|
| 1 | «Зенит» — первый после 16 туров | P1 | ゼニトが首位。34ポイント。(Страница 1) | 2 |
| 2 | 10 декабря — день трёх премьер | P1 | 1日に3つの初演：映画、アイス、グランプリ。(Страница 1) | 2 |
| 3 | Самый длинный каток — в Коломенском | P2 | コロメンスコエのリンクは1.7キロメートル。(Страница 2) | 2 |
| 4 | «Ёлки 13» — тринадцатая часть главного новогоднего фильма страны | P3 | 映画「ヨールキ」はもう16年。(Страница 3) | 2 |
| 5 | Глушенков забил два гола | P4 | CSKA戦でのグルシェンコフの2得点。(Страница 4) | 2 |
| 6 | Играть можно только на PS5 и Xbox | P5 | 遊べるのはゲーム機だけ。(Страница 5) | 2 |
| 7 | GigaChat 4 сам планирует работу | P6 | AIが自分で働く。(Страница 6) | 2 |
| 8 | 12 декабря — обычный рабочий день | P2 | 土曜日は仕事の日。(Страница 2) | 2 |

每句在源页与 P7 各出现一次，标点与措辞逐字一致；VOL.8 预告（«Зима в Простоквашино» 与
«Три богатыря» 17.12 上映）与 P3 组合题 c 项互相印证。**8/8 通过。**

## §8 TO-FILL 8 处与 M4（只记录、不阻塞、不填数）

TO-FILL 标记按页分布 P1=3、P4=4、P6=1，共 8，与 gates 门一致；内容与 round1 §“TO-FILL 8 处与 M4”逐字相同，
12 月 7 日生产日填数。M4（ex 4/55/64 将来时→过去时）同前，本次不预写、不改。

## §9 摘要与 KIT 抽查

- `ABSTRACT.txt`：日语单行，325 B，含 VOL.7、日期、德比、三首映、冰场、GTA VI/AI、A2/B1/B2、150 题——
  与本期真实主题一致，SHA 与 KIT 一致。
- KIT 所述数字全部复核一致：题数/级别/题型、范文 89 词（见 §5 注）、P8 最小字号 9.75pt、
  Morozko 图条件绘出（P8 SVG 与 round1 逐字节相同）。

## 产品哈希（本轮校对前后均已复核，未变）

- Print `Lucerna-VOL7-ru-ja.pdf`（25,868,265 B）：
  `ade27f117be0b5197732fe0b720302a2a759c776a27db3969b3fc80b0a3846d4`
- Web `Lucerna-VOL7-ru-ja-web.pdf`（3,094,085 B）：
  `e200fcdfcf4ab81c7630579097c8138082f614f37ea1b4aebfe31acf6e9c3c60`
- Text `2026-w50-ru-ja.text.md`（63,731 B）：
  `ae2f878f7a1da4daddc2713de796b7be67572d39f09764cd635cc5f246cf7775`
- 校对过程未改动任何源码或产品（SVG 跑前后哈希一致；`.text.md` 只导出到 scratch 比对；
  未 commit、未 push、未跑 lint、未改 ledger/run-log、未碰推循环与其他版）。
