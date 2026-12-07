# Proofread — round 4 — 2026-w50-ko-ja（POST-SYNCB CONFIRMATION，2026-12-07）

- 版：2026-w50-ko-ja（韩语目标语 × 日语读者语）
- 校对人：round4 agent（post-syncB 独立确认校对）
- 日期：2026-12-07（UTC 05:19–06:00 左右）
- 范围：syncB 后三产物 SHA 复核 + B1/B2 在产品中核验 + fill/fix6 存活核验 + 全量重校（150 题独立重推、机械门禁独立重跑、P4/P5 卡面目检、韩语核心串逐字对照）
- 方式：只读校对。未改源码、未渲染产品（freeze baseline 只在 scratch 副本里重建 SVG）、未 commit/push、未跑 `lint --write`、未碰 index.json、未碰推循环/stash/ledger。门禁前后三产物 SHA 复核无变化（`gates-round4.json` products_pre == products_post）。
- 前情：round3（2026-12-05）对瘦身后 pre-fill 产品给过定稿；其后 8-sync（fill/fix6 同步，2026-12-07 02:47–03:02）+ syncB（B1/B2 同步，2026-12-07 04:13–04:55）两次重渲染，round2/round3 的 FINAL 均不覆盖本产品。本轮为 syncB 后产品的全量重校，**本轮 FINAL（如授）即计入本产品的定稿**。

## 结论：定稿 ✅（POST-SYNCB）

- 缺陷数：**0**（新发现缺陷 0；B1/B2、fill、fix6 全部在位且逐字正确；150 题键全部正确）
- 观察项（非缺陷）：4 项（§7：ABSTRACT 措辞、M3/TO-FILL #4 余项、Q150 表示差异、check_gloss 11 项既有名目）
- 携带说明：无待填项。本版全部 TO-FILL 已由 fill 轮填入并经本轮核实；M3 时态修正 E1–E5 已落地（§4），余项 청어 将来时为填入日（12-06）时态判定，round3 与 core round4 均已裁决，不列为问题。

---

## 1. 三产物 SHA（实测，与任务令给定基线逐项一致）

| 产物 | SHA-256 | 大小 | 与任务令 |
|---|---|---|---|
| print `Lucerna-VOL7-ko-ja.pdf` | `23c51c9d1383f4c143766e0c8911f1d2839e8b427367175eb726f6f93c409d52` | 14,415,296 B | ✅ 一致 |
| web `Lucerna-VOL7-ko-ja-web.pdf` | `0bf5990bf5fd3986f6372bd537e824e46b28141bf085f37249bf56792ca6bf65` | 3,587,956 B | ✅ 一致 |
| text `2026-w50-ko-ja.text.md` | `ce79f1e659d69e86f5732195ad00191c9a212e8750fdf8659db831f74a87e89d` | 42,825 B / 1,158 行 | ✅ 一致 |
| core-ko print（对照） | `de39456d1019b928296e0497d7cc1c24a7eba9be0e90d0cb1e505fcd8b049a16` | 68,918,710 B | ✅ 与任务令一致 |

## 2. B1/B2 在产品中核验（全部 ✅）

| 项 | 核查 |
|---|---|
| B1 P4 intro 句 `FC서울은 이미 일곱 번째 우승을 확정했어요.` | ✅ P4 正文在位（pdftotext 层，跨行换行属提取伪影，行合并后逐字一致；P4 卡面目检亦见）；P7 引文 `「FC서울은 이미 일곱 번째 우승을 확정했어요」` 恰 1 处，配日语 gloss `FCソウルはすでに7回目の優勝を決めた。`（content7.py:123） |
| B2a :138 `본선 진출권 확정` | ✅ P4 ACL 行在位；旧式 `본선 직행 확정` 全版 0 残留 |
| B2b :139 `광주 잔류 — 승강 플레이오프 뒤에 정해져요` | ✅ P4 在位；旧式 `강등 팀 — …` 全版 0 残留 |
| check_core | ✅ gloss fails 0、phrases verbatim True、orphan 0；日期星期全对（12-07 周一、12-09 周三、12-11 周五、12-12 周六、12-13 周日；另以 `date -d` Asia/Seoul 独立核验一致） |

## 3. Fill / fix6 存活核验（全部 ✅，逐项对 PDF 文字层 + 源码 + core 逐字）

| 项 | 核查 |
|---|---|
| F1 `장원영은 여섯 번째로 사회를 봤어요` + Q71 键 6 | ✅ 正文 P5 在位；Q71 题干 `장원영은 ___번째로 AAA 사회를 봤어요.`，registry 键 6、P8 键 6 |
| F2 `12월 18일까지` 5 处 + 键 A | ✅ 5 处齐全：P6 正文、P6 日期框、Q90 选项 A、Q90 日语注 `12月18日までに`、P8 键 `90. A`；无他处错日期。注：Q90 选项原文为 `12월 18일 까지`（词间空格），与 core-ko content56.py:233 逐字相同，非缺陷 |
| Final A 比分/排名 | ✅ `대전 3-1 울산, 강원 1-1 FC서울, 전북 2-1 인천`；排名 `FC서울 1위(74점), 대전 2위(59점), 울산 3위(57점), 강원 4위(55점·50득점), 전북 5위(55점·49득점), 인천 6위(52점)`；Final B 排名亦在位（제주 7위(54점)…광주 12위(29점)） |
| AAA Day-2（7 대상） | ✅ `2일 차 대상: 가수 TXT · 노래·뮤직 프론티어 CORTIS · 퍼포먼스 NMIXX · 배우 박지훈 · 여배우 김유정 · 남배우 변우석`——`노래·뮤직 프론티어` 为授予 CORTIS 的两项，合计 7 项；Day-1 대상（ATEEZ/RIIZE/ITZY/김선호/고윤정）亦在位；与 core-ko content56.py:27 逐字相同 |
| ACL pending 行 | ✅ `울산·강원의 출전 대회는 코리아컵 결승 뒤에 정해져요` 措辞未变（3 轮裁决正确，本轮只核对未变、不重议） |
| fix6 时态修正 E1–E5 | ✅ `개봉했어요`（12-02/03/05 三片）、`발매됐어요`（12-01 EXO-KASE）、`나왔어요`（12-01–04 专辑）全在位；Q67/Q73/Q81 题干已是过去时，键不变；Q81 键文本本身已改为过去时句 |
| P5 标题 | ✅ `AAA 2026 — 인기상과 본상이 정해졌어요` |
| fix6b P5 溢出修复 | ✅ P5 卡面目检：本상框完整无溢出；Disney+ 全版 0 残留；EXO/HUI 短语已按 fix6b 修剪 |
| M3 余项 | 见 §7 观察 2：E1–E5 已落地；청어 12-09 仍为 `개봉해요`（填入日将来时，已裁决） |

## 4. 门禁独立重跑（全部 PASS）

Runner：`scratch-ko-ja-confirm/run_gates_round4.py`，日志 `gates-round4.log`，`gates-round4.json`。

| 门禁 | 结果 |
|---|---|
| freeze_baseline | PASS（源码重建 8/8 SVG 逐字节复现；shipped SVG 未变） |
| freeze_diff_core | PASS（rc=0；新增 CJK 2,894 字全为日语假名/汉字 gloss，无新增韩语串；新增拉丁 11 条全为既有家具 AAA/VOL.8/NMIXX/H/答案键片段；P8 较 round3 +1 字，系 core FIX-B 改 Q81 键所致，版与 core 一致） |
| p8_extract | PASS（150/150） |
| p8_compare_core | PASS（CLEAN，keydiff=[137, 138, 139]，见 §5 裁决） |
| p8_self | PASS（CLEAN，keydiff=[]） |
| keycheck（syncB 同款工具重跑） | 10 项，与 syncB 集合逐项相同 [14, 81, 92, 97, 133, 134, 135, 136, 139, 150]，见 §5 分类；另以 p8.py extract 键比对 registry：仅 Q150 一项表示差异，其余 149 项逐字一致 |
| occlusion | PASS（自检 6 类全触发，flags=0；core 对照 NEW 0） |
| boxtitle | PASS（95 titles，1301 body lines，0 DEFECT，0 OBSERVE） |
| spill | PASS（53 boxes，444 candidates，0 SPILL；最大 y=1231.2 `있어요`，与 round3 同值） |
| check_core | PASS（gloss 0、verbatim True、orphan 0、日期全对） |
| check_gloss | PASS（fails 11，为韩语指示句缺日语 gloss 的既有项，与 round3/syncB 同值，见 §7 观察 4） |
| print_web_text_pymupdf | PASS（8/8 页逐页文字相同，文字 87,228 B 两版相等） |
| pdftotext 3 模式 | PASS（print==web：default `5feda825…`、layout `915b2e5b…`、raw `d7c4cea3…`，三模式各自相等） |
| p8_fontsize | PASS（print/web 均为最小 9.975 pt，1,345 spans） |
| textmd_answers | PASS（150/150；朴素正则得 142、缺 [1, 11, 29, 47, 65, 83, 101, 113]，8 条逐条 grep 证实在文件内，为页首 `— N. ` 形式的正则漏计，KIT §9 已载明） |
| leakage | PASS（print 文本无 TO-FILL/TODO/FIXME、无 VOL.6/W49 泄漏；text.md 1,158 行） |
| products_unchanged | PASS（门禁前后三产物 SHA 不变） |
| （汇总） | **ALL GATES PASS** |

注记：本轮 [sync] 初查有 8 项在 PyMuPDF sort 文本上误报 False（B1 句、F2 正文、Final A/B、ACL 行、专辑句、P5 标题、P7 引文计数）——均为跨栏排序/跨行提取伪影（round3 §5 已载明同类伪报）；已逐项以 pdftotext 层重验，全部 True（专辑句两半分跨 P5 两栏，源码 + 卡面目检双重证实）。P4/P5 目检 PNG（100dpi）亦逐字复核。

## 5. 150 题键独立重推

- **p8.py extract**：150/150；**compare core**：CLEAN，missing=[]，extra=[]，keydiff=[137, 138, 139]；**self**：CLEAN。
- **抽查验算（23 题，跨 8 页各题型，逐题对照题面与原文，与 round3 样本不重叠）**：Q2=10、Q5=2、Q12=B、Q18=11、Q25=b、Q33=B、Q40=1.2、Q52=5、Q60=`최종전이 동시에 시작했어요.`、Q66=A、Q71=6、Q75=10、Q81=`EXO-KASE의 앨범은 12월 1일에 나왔어요.`、Q85=C、Q90=A、Q95=`기준`、Q105=`예정`、Q112=B、Q120=A、Q130=B、Q137=`12月11日は金曜日です。`、Q142=c、Q148=B——**全部正确**。
- **keycheck 10 项逐项分类（注侧/折行伪影，键本身全部正确）**：
  - Q14/Q92/Q97：印刷注在行尾截断（`14时`→`14`、`置き換え`→`置き`、`ではない`→`では`），键 A/A/`틀리다` 正确在位；
  - Q81/Q133–Q136：作文/造句键印为 `KEY —`（注空），registry 注为语法提示、本不印刷；键逐字正确；
  - Q139：键逐字正确，注侧空（与 Q81 类同）；
  - Q150：registry 键为描述性注记，印刷键为 ✓（见 §7 观察 3）。
- **keydiff=[137, 138, 139] 裁决（沿用 round2/round3 与 nl-de/nl-pt 先例）**：三题为 E「翻訳」日语翻译句；edition 键为日语句、core 键为同一句的中文版，语义逐句对应，仅读者语不同，属 fan-out 固有差异，**非缺陷，接受**。
- **韩语核心串逐字对照**：edition 五个 content 文件的韩语串与 core-ko 逐文件逐条比对（157/148/141/72/76 条），差异仅为读者语 gloss 部分（日语 vs 中文），韩语正文零新增、零改动——B1/B2/fill/fix6 的韩语串与 core 逐字相同。

## 6. 卡面目检（P4/P5 全页 + 余页抽查）

- P4：intro 含 B1 恢复句 ✅；Final B/A 框比分+排名 ✅；ACL 行 + 광주 잔류行 ✅；gloss 行 `解説 – 진출권 = 出場権 · 잔류 = 残留 · 동시 = 同時 · 확정 = 確定。` ✅；왜 框 + gloss 完整（已知 `FLOW OVERFLOW [P4-feature] y=1181` 警告：gloss 框 clamp 于 y=1180，目检文字完整、无截断、无重叠，与 syncB 记录一致）；K리그 달력框 ✅；老照片 + 图注 ✅；Q47–64 练习区干净、无溢出、页脚干净 ✅
- P5：标题 ✅；F1 句 ✅；인기상框（6 项）✅；본상框（Day-1 5 项 + Day-2 7 项）完整入框 ✅；发售/上映过去时 ✅；`12월 첫 주 노래 달력`、`12월 청년 숫자`、`겨울방학 계획`、`당신은?` 各框完整 ✅；Q65–82 练习区干净、页脚干净 ✅；无图页，无 Disney+ ✅

## 7. 观察项（非缺陷）

1. **ABSTRACT 措辞（round3 已记，本轮未变）**：日语摘要写「AAA授賞式の結果」——授赏式确已举行且人气奖已定，措辞可解为授赏式的结果，不构成 flat contradiction（P5 明说本상已公布——注：fill 后 P5 已改为「本상이 정해졌어요」，摘要与 P5 现已一致，措辞问题实际已弱化）。不报为缺陷。
2. **M3/TO-FILL #4 余项（已裁决携带）**：청어 12-09 仍为 `개봉해요`（将来时）。填入轮（12-06）时该片尚未上映，将来时正确；core round4 对此状态授 FINAL。E1–E5（12-01–05 已发售/已上映项）已改过去时，M3 可行动部分已清零。
3. **Q150 表示差异（round3 已裁决）**：registry 键为描述性注记「(作文問題、模範文は次のとおり）」，印刷键为 ✓；core 的 Q150 键同样为 ✓。表示差异，非不匹配。
4. **check_gloss 11 项（既有名目）**：韩语指示句（`빈칸에 알맞은 말을 넣으세요` 等）缺日语 gloss，与 round3/syncB 同值，文字未变，非本轮引入。

## 8. 证据

- 门禁：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-ja-confirm/`（`run_gates_round4.py`、`gates-round4.log`、`gates-round4.json`、`freeze-diff-ko-ja.json`、`p8-extract-ko-ja.json`、`p8-compare-ko-ja.json`、`p8-compare-self.json`、`keycheck-round4.json`、`occlusion-ko-ja.json`、`boxtitle-ko-ja/`、`spill-ko-ja/`、pdftotext 三模式提取 `txt-*.txt`、P4/P5 目检 PNG `p4p5-4.png`/`p4p5-5.png`、`freeze-baseline/`）
- 引用（未动）：`hidden_files/w50/scratch-ko-syncB-dec06/SYNC-LOG.md`（syncB 基线 + 门禁）、`hidden_files/w50/scratch-ko-ja-round3/`（round3 报告与门禁）、core-ko `proofread-round4.md`（core post-fix6 FINAL）
- 附注：keycheck-fix6.py 重跑时运行时重启中断过一次；输出 `keycheck-round4.json` 已完整写入（10 项集合与 syncB 逐项相同），无需重跑。
