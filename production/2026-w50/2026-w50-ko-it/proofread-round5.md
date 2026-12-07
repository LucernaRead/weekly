# Proofread — round 5 — 2026-w50-ko-it（独立校对，2026-12-07）

- 版：2026-w50-ko-it（韩语目标语 × 意大利语读者语）
- 校对人：W50 ko-it POST-SYNCB 确认校对 agent（本轮）
- 日期：2026-12-07（UTC 00:17–00:4x）
- 范围：syncB 后产物全量重校 — B1/B2 落位 + fill/fix6 存活 + 150 题重推 + 共享工具门禁全套重跑 + P4/P5 卡面目检
- 方式：只读校对。未改源码、未渲染产物、未 commit/push、未跑 `lint --write`、未碰 index.json / 推循环 / stash。
- 前情：round4（2026-12-05 17:53）定稿的是 pre-fill 产品；其后 evening-fill（02:47–03:02）+ syncB（04:43:56）两次重渲染使 round4 的 FINAL 失效。本轮为 syncB 后首轮独立全量重校。pre-syncB freeze 前缀基线已被另一 agent 误删（见 SYNC-LOG；AGENTS.md 2026-12-07 补充：清理 agent 00:54 删了 scratch-ko-sync/fixB/fill-dec06），故 freeze diff 改为 core-vs-edition + P4-only 替代检查，与 syncB 门禁同一做法。

## 结论：定稿 ✅ FINAL

- 缺陷数：**0**（新发现缺陷 0；B1/B2、fill、fix6、fix6b 全部在位；门禁全绿）
- 观察项（非缺陷）：3 项（§7：keycheck 7 处既有 artefact 类；check_gloss 11 处既有名义误报；P4-feature FLOW OVERFLOW 警告，core 同款、occlusion 0 为准）
- 携带项：无。TO-FILL 已全部填入（Final A / ACL·강등 / AAA 본상 / M3 时态），本轮即 post-fill 定稿。

## 1. 三产物 SHA（实测，与任务书基线 + KIT FIX-B 节一致）

| 产物 | SHA-256 | 大小 | 一致 |
|---|---|---|---|
| print `Lucerna-VOL7-ko-it.pdf` | `4c204732ea1722e0ffd5aad3d40d8559455378b70cdc75540def4046d959a8c7` | 8,905,244 B | ✅ |
| web `Lucerna-VOL7-ko-it-web.pdf` | `5a78d55b2e3c7f2fef607b63b3a428ffd5b41227723720a2a24f86814620f09b` | 3,171,861 B | ✅ |
| text `2026-w50-ko-it.text.md` | `cbe0659bf27907e193f995e3ab6e113bfd0dc13d8f42f3d35f21ee474ae5130c` | 42,619 B / 1158 行 / 560 项 | ✅ |

- 源核心复核：core-ko print `de39456d1019b928`（68,918,710 B），与任务书 + SYNC-LOG 一致。

## 2. B1/B2 落位（全部在位）

- B1：P4 intro 恢复句「FC서울은 이미 일곱 번째 우승을 확정했어요.」在位（print/web 文字层 + P4 卡面 + SVG）；P7 引文 `content7.py:123` 同句在位（「」引号形式）。全书该句共 2 处（intro + P7 引文），P4-only 检查 9/9 PASS（B1 仅 P4 + P7 引文，余页无）。
- B2a :138：「ACL — 서울·대전 본선 진출권 확정」在位；旧文「본선 직행 확정」全书 0 命中。
- B2b :139：「광주 잔류 — 승강 플레이오프 뒤에 정해져요」（1 行式）在位；旧文「강등 팀」全书 0 命中。
- check_core：gloss fails 0、P7 短语 8/8 原文（phrases verbatim True）、orphan 0。

## 3. Fill / fix6 存活（全部在位）

| 项 | 核查 |
|---|---|
| F1 | P5 正文「장원영은 여섯 번째로 사회를 봤어요.」+ Q71 题干同句 + registry 键 `71. 6` 全部在位 |
| F2 「12월 18일까지」5 处 | P5 正文「발표는 12월 18일까지 나와요」✓；P5 日期框「12월 18일까지 — 수시 최초 합격자 발표」✓；Q90 选项 A「12월 18일 까지」✓；Q90 注「entro il 18 dicembre」✓；P8 键「90. A — …entro il 18 dicembre」✓ |
| Final A | P4 框：대전 3-1 울산、강원 1-1 FC서울、전북 2-1 인천；顺位 FC서울 1위(74점)…인천 6위(52점)，含 강원/전북 同 55 分得失球区分（50/49）✓ |
| Final B（fix5 存活） | P4 框：안양 1-0 광주、제주 3-0 부천、김천 4-1 포항 + 顺位 제주 7위(54점)…광주 12위(29점) ✓ |
| AAA Day-1 box | 「대상: 앨범 ATEEZ · 무대 RIIZE · 뮤직 아이콘 ITZY · 배우 김선호 · 여배우 고윤정」✓ |
| AAA Day-2 box（7 대상） | 「2일 차 대상: 가수 TXT · 노래·뮤직 프론티어 CORTIS · 퍼포먼스 NMIXX · 배우 박지훈 · 여배우 김유정 · 남배우 변우석」✓（노래 + 뮤직 프론티어分计 2 项，合计 7；与 core-ko 逐字一致） |
| ACL pending 行 | 「울산·강원의 출전 대회는 코리아컵 결승 뒤에 정해져요」措辞未变 ✓（不重裁，3 轮已裁定） |
| fix6 时态 | 발매됐어요 / 나왔어요 / 개봉했어요（×2）全部过去时 ✓；P5 标题「본상이 정해졌어요」✓；Q81 键文「EXO-KASE의 앨범은 12월 1일에 나왔어요.」✓ |
| fix6b P5 overflow 修复 | 본상 box 两行 대상完整收进框内，卡面无溢出、无截断（§6）✓ |
| fix5 存活 | Q55 键 12、Q64 键 a、Q118 键 B、Q92 新注 `Dal 2027: storia coreana = HanNeungGeom livello 3+`（print/web/registry 三处，旧注 0 命中）✓ |

## 4. 门禁独立重跑（全部 PASS，RC=0）

Runner：`hidden_files/w50/scratch-ko-it-confirm/run-gates-ko-it-r5.py`（共享工具 + syncB 助手脚本），日志 `gates-r5.log`，结果 `gates-r5.json`。

| 门禁 | 结果 |
|---|---|
| freeze baseline | PASS（8/8 SVG 逐字节复现） |
| freeze diff core-vs-edition | PASS（rc=0；CJK 净增 0，新增 Latin 均为意大利语讲解层；p5–p8 含 CJK 的新增串均为讲解层引用的韩语词头/标题，与 round2/round4 同类裁定） |
| p8 extract | PASS（150/150） |
| p8 compare core | PASS（CLEAN，keydiff=[137, 138, 139]，写作题翻译豁免，与 round2/round4 一致） |
| p8 compare self | PASS（CLEAN，keydiff=[]） |
| keycheck | 7 mismatches [81, 82, 134, 135, 138, 139, 150]，与 8-sync 集完全一致，均为注截断/换行/开放题 artefact 类，韩文键文本本身一致 |
| occlusion | PASS（selftest 全触发，flags=0） |
| boxtitle | PASS（102 titles，1203 body lines，0 DEFECT） |
| spill | PASS（53 boxes，422 candidates，0 SPILL） |
| check_core / check_gloss | rc=0 / rc=0（gloss 11 处为既有名义误报集，与 round4 一致：说明行 ×8、`사회를 보다`、`다음 주`、`방청 신청`） |
| F5 SVG / F8 | PASS（8/8 OK；51 源码串 text.md 缺 0） |
| p8 fontsize | PASS（775 spans，最小 9.975pt，print/web 一致） |
| sweep / leakage | PASS（0 flags；TO-FILL/TODO/FIXME/VOL.6/W49 全 0） |
| print/web 文字层 | PASS（PyMuPDF 8/8 页相同，84,397 B；pdftotext 三模式逐字节相同：default 53,008 B、layout 104,356 B、raw 51,987 B） |

## 5. 150 题重推

- registry 150/150，缺号 []；text.md Answers 宽松解析 142（缺 [1,11,29,47,65,83,101,113]，为已知正则局限——页组首题带 `— N. ` 前缀，与 round4 一致）；p8 extract 150/150 覆盖。
- 抽查重推：Q55 键 12、Q64 键 a、Q71 键 6、Q81 键文（过去时）、Q90 键 A、Q118 键 B、Q92 键 A、Q150 模范文本 156 字（P8 印 `✓`，registry 为描述性标签，已知名义项，与 round1/round2/round4 一致）。
- 日期/星期：check_core 日期表全过（2026-12-18 星期五等）；round1/round2 已用 `date -d`（Asia/Seoul）全量核实，本轮沿用，抽查 P1 日历与 P8 答案区日期键一致，无矛盾。

## 6. 卡面目检（P4/P5 全尺寸，无溢出、无错位、无截断）

- P4：intro 恢复句在位；Final A/B 框（比分 + 顺位）完整；ACL 行 + 광주 잔류行 + Nota gloss（진출권 = qualificazione · 잔류 = salvezza · 동시 · 확정）干净；왜 段 + Nota（결과 = risultato）框完整无重叠；赛程四格（12월 5/6/9/12일）齐全；Q47–64 完整；页脚 Pagina 4 di 8。
- P5：AAA 인기상框（6 项）+ 본상框（Day-1 5 项 + Day-2 7 대상）完整收框；F1 句在位；발매됐어요/나왔어요 过去时；Q65–82 完整；页脚 Pagina 5 di 8。
- 注：卡面目检时疑似见到的 `요..` 双句点为图片分辨率伪影——文字层核实为单句点 `요.`，源码亦无 `..`，非缺陷。

## 7. 观察项（非缺陷，不阻塞定稿）

1. **keycheck 7 处**：[81, 82, 134, 135, 138, 139, 150]，注截断/换行/开放题 artefact 类，韩文键一致；与 8-sync 集完全相同，syncB 未动 P8。
2. **check_gloss 11 处**：既有名义误报集（§4），与 round4 一致。
3. **P4-feature FLOW OVERFLOW 警告**：run.py 1 条（왜 gloss box clamp 在 y=1180），与 core FIX-B run 2 同款；occlusion 0、卡面无重叠无截断，为外观性警告。
4. **方法注**：首轮 content 检查曾因 PyMuPDF 抽取韩文词间空格丢失而出现假阴性；已改用去空白 pdftotext 比对重验，26/26 全过（`content-checks-r5.json`），P4-only SVG 检查 9/9 亦独立印证。
