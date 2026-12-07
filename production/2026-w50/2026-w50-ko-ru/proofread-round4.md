# 2026-w50-ko-ru 校对报告 round4

- 版：2026-w50-ko-ru（韩语目标 · 俄语读者）
- 刊期：2026-12-07–2026-12-13，VOL.7
- 校对日期：2026-12-06（UTC；fix6b 渲染完成 14:49 UTC 后）
- 校对方式：全量校对（SOP §8）——fix6/fix6b 改动逐项核实（源码 / SVG / print 文字层 / web 文字层 / .text.md）、独立重跑全部机械门禁、150 题三方重推（registry ↔ P8 ↔ .text.md Answers）、P3/P5/P8 卡片目检、关键事实新鲜来源再核实
- **结论：未定稿（NOT FINAL）**
- 问题数：**2 项**（F1 高，fix6b 新引入；F2 中，A6 §4.7 裁定成立）
- 校对员未改任何源码、未 commit、未 push、未跑 `lint --write`；两项问题均需核心层修复，另派。

## 校对产物（盘上现状，校对前核实，与 fix6b 基线逐字节一致）

| 产物 | 大小 | SHA-256（实测） | 基线 |
|---|---|---|---|
| `Lucerna-VOL7-ko-ru.pdf`（印刷版） | 67,581,651 B | `e8823ba94a4d8e6afecfc7da72dd24b454a2657d3273670b181bf75a2da62cb3` | 一致 ✓ |
| `Lucerna-VOL7-ko-ru-web.pdf`（网页版） | 3,811,850 B（< 7 MB） | `f5b5bdb1eade10c99d0e40154cd4f2b6b1002c4eceab3865d013538b09e29dd2` | 一致 ✓ |
| `2026-w50-ko-ru.text.md` | 44,569 B，1,154 行 | `58997155013fc1ee79d9791fb69ee974039b80edc257053665b3ae755c752307` | 一致 ✓ |

## fix6/fix6b 逐项核实

### E1–E5 时态修复：全部核实修好

| # | 位置 | 改动 | 核实 |
|---|---|---|---|
| E1 | content56.py:31 P5 专辑段 | 발매돼요→발매됐어요；나와요×3→나왔어요 | 源码 / freeze diff P5 `나왔어요` +6 / `발매됐어요` +1 / print 文字层 P5 / web / .text.md 全在位 |
| E2 | content34.py:20 P3 电影段 | 개봉해요→개봉했어요；개봉할 예정이에요→개봉했어요 | 源码 / freeze diff P3 `개봉했어요` +2 / print / web / .text.md 全在位；未来项未动：청어 12-09 개봉해요、듄/어벤져스 12-16 개봉해요 |
| E3 | content56.py:94 Q67 题干 | 언제 나와요?→언제 나왔어요? | 源码 / P5 卡片目检 / print P8 答案栏 67. A；键 A 不变 |
| E4 | content56.py:108 Q73 题干 | 12월 ___일에 나와요→나왔어요 | 源码 / P5 卡片目检；键 "3" 不变 |
| E5 | content56.py:127–128 Q81 | 键 + split hint 나와요→나왔어요 | 源码 / P8 卡片目检（`81. EXO-KASE의 앨범은 12월 1일에 나왔어요.`）/ print 文字层 / .text.md Answers 81. 项；p8 compare keydiff=[81] 唯一有意改动 |

其余 나와요/개봉해요 残留全部为未来合法项（12-07/09/11/16/18），.text.md grep 逐项核对无一漏改。

### E6–E7 AAA Day-1 填入 + fix6b P5 溢出修复：核实修好

- E6 标题 `content56.py:15`：现为 "AAA 2026 — 인기상과 1일 차 본상이 정해졌어요"，P5 卡片目检两行完整、无截断。
- E7 本상 box `content56.py:26–34`：现为 1 个 flowing tuple —— "대상: 앨범 ATEEZ · 무대 RIIZE · 뮤직 아이콘 ITZY · 배우 김선호 · 여배우 고윤정. 2일 차 결과는 인쇄 시점에 채워요." 卡片目检 3 个视觉行、框内完整；`flow[P5-feature] ended col 2/2 y=865 (bottom 1560)`，695px 余量；fix6 渲染日志 0 FLOW OVERFLOW / HEAD TOO WIDE；occlusion 0 flags；数字 bank（12월 청년 숫자，col 3）与练习区无任何重叠。
- Day-2 pending 行 "2일 차 결과는 인쇄 시점에 채워요" 在源码 / .text.md:621 / print P5 文字层 / web P5 文字层（print==web 逐字节）全在位，标记正确。
- Best Artist（가수/배우）与 신인상（LNGSHOT, OURBIRTHDAY）已从 box 中删去：grep 全版源码 + registry.json 0 命中；无任何题目考查被删内容（Q65 考 venue 가오슝、Q66 考 인기상 남자 그룹 스트레이 키즈，均仍在 box 内）。删减一致，无孤题。
- fix6b 其余三处删节无题目牵连：Disney+ 独播句（grep 全版 0 命中，无题考）、"EXO의 카이와 세훈이 만든 새 유닛"→"EXO의 새 유닛"（카이/세훈 grep 0 命中，无题考）、"HUI의 크리스마스 프로젝트"→"HUI의 'Christmas Recipe'"（无题考项目名）。但见 F1：其中一句删节有题目牵连，fix6 日志 "no exercise references them" 的说法对 여섯 是错的。

### 待填占位：均正确标记未填（本轮范围外，不计缺陷）

- Final A（content34.py:136）"12월 6일 파이널A — 점수와 순위는 인쇄 시점에 채워요"、ACL/강등（:137）"ACL 진출 팀과 강등 팀 — 인쇄 시점에 채워요"：源码 / .text.md:481–483 / print P4 文字层 / web P4 文字层全在位。
- AAA Day-2：见上。

## 机械门禁：独立重跑，全部通过

脚本 `run-gates-round4.sh`（fix6 门禁脚本的复刻，输出指向本轮 scratch，前缀快照仍读 fix6 scratch 的 `svg-prefix-ru`），`ALL GATES round4-ru DONE 2026-12-06T16:57:51Z`，**28 个 RC=0，无非零**。

| 门 | 结果（本轮独立重跑） |
|---|---|
| freeze baseline（自源码重建 SVG） | 8/8 SVG 与盘上 SVG 逐字节一致 |
| freeze diff（fix5 前 → fix6b 后） | 与 fix6 的 `freeze-diff-ru.json` 逐字节一致：P1/P2/P4/P6/P7 零变化；P3 +2/−6（仅时态）；P5 +32/−35（时态 + AAA box + 删节）；P8 +1/−1（Q81）。P5 latin_added 7 项均为重排断词 artefact（'Waking Up The City' 等），无新拉丁内容 |
| p8.py extract | 150/150（题号 1–150 连续） |
| p8.py compare（fix5 前 vs 后） | CLEAN，keydiff=[81]（有意改动） |
| p8.py self-compare | CLEAN，keydiff=[] |
| keycheck（registry vs P8） | 11 处 mismatch [81, 130–139]，与 fix6/round3 同集；本轮逐项核对：键本身全部一致，均为答注解析 artefact（Q81 答注截断、Q130–132 长俄语答注折行、Q133–136 折行、Q137–139 " — " 切分；见下文原始键比对） |
| occlusion_audit | 自测通过；0 flags |
| boxtitle_check | 98 标题、1,382 正文行，0 DEFECT、0 OBSERVE、0 marginal |
| spill_sweep | 53 框、456 候选，0 SPILL（456 OBSERVE 为框边正常近邻文本） |
| check_core.py | gloss fails 0；P7 短语 8/8 原文一致；orphan 0 |
| check_gloss.py | 11 项 miss，与 round1–3 同集误报（指示行与屈折形，字符串在 SVG 文本中连续存在） |
| f5_svgcheck | 190/190 选项整行在渲染 SVG 中，split 0 |
| f8_check2 | 51 处源码调用点字符串全部在场，0 缺失；答案键形行泄漏 0 |
| p8_fontsize | P8 最小 9.975pt（≥9.75pt 门） |
| sweep（overflow） | 0 flags |
| 文字层（print vs web） | pdftotext 三模式逐字节一致（default 59,371 B、-layout 109,303 B、-raw 58,349 B） |
| verify_products | ALL PRODUCT CHECKS PASS（web < 7MB；registry 150；P5 65–82、P6 83–100 连续；.text.md 8 页） |
| check_p8d | PASS：P8 "D 문장 만들기" 恰出现一次，C<D<E 顺序 |
| 泄漏扫描 | TO-FILL / TODO / FIXME / VOL.6 / 2026-w49 / W49 在 SVG 文本节点、print/web 文字层、.text.md 中均为 0 |

## 150 题重推导

- registry 150 条连续 1–150；页分布 10/18/18/18/18/18/12/38；级别 A2 51 / B1 72 / B2 27。
- **registry ↔ P8 键原始比对**（本轮独立脚本，直接比 key 字段）：147/150 逐字一致；仅 3 处表面出入，均为提取 artefact——Q137/Q138：P8 提取在 " — " 处截断（'11 декабря' / 'Лучшее время для кимчжана в Канныне'），print P8 文字层全文在位（"137. 11 декабря — пятница." / "138. Лучшее время для кимчжана в Канныне — 12 декабря."）；Q150：registry 为开放题描述，P8 印 "✓"，已知 artefact。
- **registry ↔ .text.md Answers**（本轮独立脚本 `reg-vs-textmd.txt`）：150/150 在位、0 缺失、0 多余；仅 Q150 一处表面出入（同上已知 artefact）。
- **独立重推抽查**（题面 ↔ 原文 ↔ 键）：Q65（A，가오슝 ✓）、Q66（A，스트레이 키즈 ✓）、Q67（A，12월 1일 ✓）、Q68（B，WINDMILL ✓）、Q69（A，12월 9일 ✓）、Q70（가오슝 ✓）、Q72（7 ✓）、Q73（3 ✓）、Q74（2 ✓）、Q75（10 ✓）、Q76（12 ✓）、Q77（44 ✓）、Q78（12 ✓）、Q79–82（造句 ✓，Q81 新键 ✓）、Q83–85（B/A/C ✓）、Q90（A，见 F2）、Q97–100（틀리다/맞다/맞다/틀리다 ✓）、Q113/114（A/B，강릉 12/광주 13 ✓）、Q118（B，12 ✓）、Q127（B，50% ✓）、Q137–140（翻译 ✓）。其余题目：fix6 只动 P3/P5/P8 的韩语串，round1–3 的逐题重推结论继续成立——但 Q71 除外，见 F1。

## 卡片目检

- P5（fix6b 改动页）：逐区看过——AAA box 3 行完整、无溢出、无重叠；数字 bank 干净；intro/comeback 段过去时正确；Q65–82 全部清晰；"당신은? А вы?" 框、"겨울방학 계획" 框、"12월 첫 주 노래 달력" 框均完整。无版式缺陷。
- P3（改动页）：电影段 "개봉했어요"（12-02/03/05）与 "개봉해요"（12-09 청어）正确；"12월 문화 달력" 框标题在位；Q29–46 清晰；照片图注完整。无版式缺陷。
- P8（改动页）：答案栏 81. 项新键在位；Q113–150 题面与答案栏全部清晰；H 写作范文 156 字标注在位。无版式缺陷。
- P1/P2/P4/P6/P7：freeze diff 证明自 round3 目检后零变化（SVG 逐字节同 fix5 前缀），本轮未重看，round3 目检结论继续成立。

## 事实：新鲜来源再核实（2026-12-06 当日，本轮独立检索）

- **专辑发行 E1**：EXO-KASE《Waking Up The City》12-01 18:00 KST、7 首；AKMU《The Guest》12-01；Apink/휘인/HUI《Christmas Recipe》12-01；IVE《Renegade》12-02 18:00；ONF《White》12-02；Code Kunst《Prankstar》12-03 18:00、14 首；Mark《WINDMILL》12-04 14:00、12 首（beautipin / theidol.ai / kpopping / gokoriam 多源一致）。过去时正确。
- **电影 E2**：'내일의 민재' + '러브 와이파이 궁' 12-02、짱구 극장판 12-03、'아기상어 크리스마스 스페셜' 12-05（KOBIS 表 tvpang.com、CGV 12 月 lineup、wikitv.kr 一致）；'청어' 12-09、'듄: 파트 3' + '어벤져스: 둠스데이' 12-16 仍为未来。过去时/现在时分界正确。
- **AAA Day-1 E7**：대상 앨범 ATEEZ（《GOLDEN HOUR : Part.5》）、대상 무대 RIIZE、대상 뮤직 아이콘 ITZY、대상 배우 김선호（OTT）、대상 여배우 고윤정（OTT）——Soompi "Winners Of 2026 Asia Artist Awards – DAY 1"、MoneyToday、todaystage 三源一致。Box 内容正确。Day-2 仪式 12-06 17:00 台湾时间（18:00 KST），本轮工作时尚未公布，pending 行诚实。
- **日期/星期**（`date -d`，Asia/Seoul）：12-01 二、12-02 三、12-03 四、12-04 五、12-05 六、12-06 日、12-07 一、12-09 三、12-11 五、12-12 六、12-13 日、12-18 五——全部与纸面一致。
- 其余事实沿用 round1/round3 结论（fix6 未动韩语正文其余部分，freeze diff 其余页零变化）。

## 问题清单

### F1（高，fix6b 新引入）—— Q71 的答案在纸面已无出处

- **位置**：`content56.py:104`（P5 练习 B，题号 71）；P8 答案栏 71. 项；registry.json n=71。
- **题面与键**："장원영은 ___번째로 AAA 사회를 봐요."，键 "6"，registry note «Чан Вонён в шестой раз ведёт AAA»。
- **缺陷**：fix6b 为修 P5 溢出，从 intro 段删去了 "장원영은 여섯 번째로 사회를 봤어요." 一句——这是全版唯一给出 "여섯 번째" 的句子。删后 "여섯" 在全版源码 / `.text.md` / print+web 文字层中出现 **0 次**（grep 核实；"번째" 的其余命中全是 FC서울 "일곱 번째" 夺冠，与本题无关）。学习者无法从纸面任何一处推出答案 6。
- **事实本身是对的**：AAA 官网（asiaartistawards.com，2026-12-04 文）"Jang Won-young … will serve as the MC … for the sixth consecutive year"；多家媒体一致。错的不是键，是出处被删了。
- **fix6 日志的说法是错的**：FIX6-LOG §5 称删节 "no exercise references them — grep confirms Disney+/여섯 only in the intro para"。该 grep 只查了正文，没查练习题干；Q71 恰恰考的就是 여섯。Disney+ 句与 카이/세훈删节经本轮核实确实无题牵连，只有这一句有。
- **处理**：核心层修复——把被删的句子恢复进 P5 intro 段（或把 "여섯 번째" 事实以其他方式放回正文），Q71 题干与键不动；修后重渲染、重跑全部机械门禁（尤其 occlusion，P5 feature 目前余量 695px，恢复一句约 1 行在余量内，但须实测）、再做一轮全量校对。附带注意：Q71 题干用 "봐요"（现在时），正文原句用 "봤어요"（过去时，12-06 主持已是过去事）；恢复时建议题干与正文时态一致，此为次要一致性问题，不另计。

### F2（中，A6 §4.7 裁定成立）—— 수시 최초 합격자 발표 "12월 18일 이전" 应为 "12월 18일까지"

- **位置**：`content56.py:150` P6 正文句 "수시 최초 합격자 발표는 12월 18일 이전에 나와요."；`content56.py:233` Q90 选项 A "12월 18일 이전"（键 A 不变）；registry.json n=90 note «Раннее поступление: до 18 декабря»。
- **证据（本轮新鲜检索）**：
  1. 官方规则：한국대학교육협의회《2027학년도 대학입학전형기본사항》——수시 합격자 발표 **"2026. 12. 18.(금)까지"**（울산진로진학지원센터转载大교협日程表；story-v.com / ipsipick.com 均引同一基本事项原文）。"까지"（截至、当日含）是官方措辞，不是 "이전"。
  2. 各大学实际日期：2027학년도主要大学首次合格发表**全在 12월 18일（금）当天**，只差时刻——KAIST/POSTECH 上午 10시、중앙대/한국외대 14시、고려대/서강대 17시、연세대/경희대/GIST 18시、서울대 18시 이후；仅 이화여대 12월 17일（목）提前一天（story-v.com 2026-12-02 核对各大学 모집요강）。"18일 이전에 나와요" 对绝大多数大学是假的——它们恰恰在 18일当天发表。
  3. 纸面自相矛盾：P8 答案栏 90. 项俄语答注写的是 "до 18 декабря"（截至 12 月 18 日，含当日），与韩语选项 "이전"（18 日之前，不含当日）意思不同。
- **定性**：措辞错误，不是风格差异。"이전" 把占多数的 12-18 当天发表排除在外；正确措辞是 A6 §4.7 所指的 "12월 18일까지"。ko-zh-cn round2 O6 曾将同一措辞判为"不计缺陷"，本轮以官方日程 + 各大学实际日期为据，推翻该裁定——"까지" 是官方原文，"이전" 与之抵触。
- **处理**：核心层修复——正文句改为 "수시 최초 합격자 발표는 12월 18일까지 나와요."，Q90 选项 A 改为 "12월 18일까지"，键仍为 A，registry note（"до 18 декабря"）已正确、不动；修后重渲染、重跑全部机械门禁、再做一轮全量校对。**本轮未改任何源码**（按任务要求，只裁定、不动手）。

## 非缺陷确认

- **（OTT) 限定词省略**：AAA box 写 "배우 김선호 · 여배우 고윤정"，未注 "(OTT)"。Soompi/MT 原奖项名为 Best Actor/Actress of the Year (OTT)；但 box 列的是 대상（Daesang）层级，奖项名 + 人名准确，B1 级 box 的简化不构成事实错误。Day-2 填入时如涉 OTT 奖项再一并斟酌。
- **Q150 «156자»**：去空格计数 156 字，与 registry note 一致；含空格 200 字仍在 150–200 范围内。
- **keycheck 11 处 mismatch**：全部为答注解析 artefact，键本身 150/150 一致（见上文原始键比对）。
- **P5 box 仅列 대상 5 项**：Day-1 全名单约 40 项，box 是 selection（fix6 日志已注明），标题 "1일 차 본상이 정해졌어요" 陈述的是"已决出"这一事实，本身为真；不计缺陷。
- **Q110 键 A（已裁定）**：沿用 core round5 裁定，非问题。
- **"А ты" 0 命中**：fix1 的 R1 修复保持完好（源码 / SVG / print / web / .text.md 全层 0）。
- **P4 配图**（20 世纪初美国足球队，Bain News Service PD）：图注诚实标明出处与年代，非缺陷。
- **泄漏扫描**：TO-FILL / TODO / FIXME / VOL.6 / 2026-w49 / 지남 / А ты 在 SVG 文本节点、print/web 文字层、`.text.md` 中均为 0；VOL.7 正常。

## TO-FILL 状态（诚实占位，印前填入 + fresh 校对轮）

- Final A（12 月 6 日）比分/顺位 + ACL 出线队/降级队：占位句仍在（`content34.py:136–137`），须待 12 月 6 日晚结果出炉后填。注意：fix6 日志 §6 已预核 Final A 数字（대전 3-1 울산、강원 1-1 서울、전북 2-1 인천；FC서울 74점 夺冠等），填入时须以 K 联赛官方为准再核一次；"강등 팀" 12-06 当日未定（12위 광주打附加赛），不得在晚间填入轮填"降级队"。
- AAA Day-2 本상：占位行仍在（`content56.py:27`），须待 12 月 6 日晚。**Box 预算警告**：P5 feature 现余量 695px，但 box 仍只容约 3 个视觉行——Day-2 须沿用同一 flowing 单句格式，不得恢复 8-tuple 列表；如需空间，照 fix6b 的做法删节正文词句、不得删事实且须记日志，并重跑 occlusion 门。
- 其余 TO-FILL（#5 韩史审议 12-07、#6 12-11 新闻、#8 12-07–13 实际天气、#9 读者来信）仍待定，沿用 round1。
- **KIT 缺失**：ko-ru 从未建 WEEKLY-KIT.md（round3 已记），入仓前须补建（另派专任，本轮未建）。

## 修正后须做

1. F1：核心层恢复 "장원영은 여섯 번째로 사회를 봤어요."（或等效事实句）进 P5 正文；Q71 题干时态与正文对齐（봐요→봤어요，建议）。
2. F2：核心层改 수시句 + Q90 选项 A 为 "12월 18일까지"；键 A 不变。
3. F1 + F2 改后重渲染、重跑全部机械门禁、重做一轮全量校对（SOP §8：定稿仅当一整轮全量校对零问题）。
4. TO-FILL 填入（12-06 晚 Final A / ACL + AAA Day-2），填后同样重渲染、重跑门禁、重做全量校对。
5. KIT 缺失：入仓前补建 ko-ru WEEKLY-KIT.md。

## 工作文件

- scratch：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-ru-round4/`（门禁重跑日志 `gates-round4-ru.log`、freeze/p8/keycheck/occlusion/boxtitle/spill 输出、print/web 三模式文本、`run-gates-round4.sh`、`reg-vs-textmd.txt`）
- fix6 依据：`../scratch-ko-fix6-dec06/`（`FIX6-LOG.md`、`products-fix6b.sha256`、`svg-prefix-ru` 快照、`freeze-diff-ru.json`、`gates-ru.log`）
