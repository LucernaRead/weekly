# 独立校对报告 — 第 2 轮（2026-W50 ko-en）

**版本：** 2026-w50-ko-en（韩语 × 英语）· VOL.7 · 刊期 2026-12-07–2026-12-13
**校对员：** 独立校对员（第 2 轮）· **校对日期：** 2026-12-02（13:48–14:05 EST / 18:48–19:05 UTC）
**结论：定稿** —— 本轮全量校对零问题。round1 的 2 项轻问题（f1、m1）已在 fix4b 同步中正确落地；keycheck 11 处与 check_gloss 11 处差异经独立复核，裁定为假阳性成立；全部机械门禁独立重跑通过。唯一中途事件：校对进行中（18:48 UTC）本版 P5/P6 SVG 被并行进程短暂改写为重起编号，18:55 UTC 已由源码重建恢复，本轮在最后一次改动之后对全部 SVG 门禁重新跑过，最终状态 freeze 8/8（详见 §2）。

## 0. 产物核对（本轮首尾两次实测，SHA 未变）

| 产物 | 字节 | SHA-256 |
|---|---|---|
| 印版 `Lucerna-VOL7-ko-en.pdf` | 67,486,489 | `8624f3d81481474baff556e9f860a042bf6f135e28719bdfd8a51053dbbf43eb` |
| 网版 `Lucerna-VOL7-ko-en-web.pdf` | 3,710,015（< 7 MB） | `1e620921283c02d02396a4c18c6585db61019c0807d8db2a860c24ba206d7733` |
| 文本导出 `2026-w50-ko-en.text.md` | 41,475 / 1,129 行 / 546 项 | `6fe8ab773a4ed4bb20fc5ca376a7e83ae26856bfe38849ef87789e0fd7cbfc77` |

- 与 KIT §3、SYNC-LOG §五一致。ABSTRACT.txt 351 B 单行，无 ASCII 双引号，含刊名、目标语名、150 题与本期真实主题——符合 SOP §9。
- 练习总数 150 题；级别 A2 51 / B1 72 / B2 27；按版 10/18/18/18/18/18/12/38；题型完成句子 48、单选 52、词汇配对 16、完形单选 13、造句 8、句型转换 4、判断 4、翻译 4、写作 1——与 KIT 一致。
- 印版/网版 pdftotext 三模式逐字节一致（default 50,439 / -layout 102,784 / -raw 49,415，`cmp` 全 RC=0）。
- print/web 文本与 `.text.md` 中 TO-FILL/TODO/FIXME/VOL.6/2026-w49/W49 均 0 命中；VOL.7 ×9。
- P8 最小字号 9.975pt（775 spans；答案区 329 spans 最小/中位均为 9.975pt；门槛 9.75pt）。

## 1. fix4b 三处改动五层落地核查（源码 → SVG → 印版 PDF → 网版 PDF → .text.md）

| 改动 | 源码 | SVG | 印版 PDF | 网版 PDF | .text.md |
|---|---|---|---|---|---|
| P2 正文：웰리힐리 12월 5일 → 12월 4일；엘리시안강촌由“12월 4일 목표”改为与 알펜시아同日 11월 28일已开业 | `content12.py:178` ✓ | freeze diff P2 新增 `알펜시아와`、`11`、`28` ✓；P2 卡片目检 ✓ | 归一化文本含 `알펜시아와엘리시안강촌은11월28일`、`웰리힐리는12월4일에문을열었어요` ✓ | 同印版 ✓ | 第 193 行 ✓ |
| P2 日历框：`12월 4일 — 엘리시안강촌 개장 목표` → `11월 28일 — 엘리시안강촌 개장` | `content12.py:186` ✓ | P2 卡片“스키장 개장 달력”框 ✓ | 含该行 ✓ | 同印版 ✓ | ✓ |
| P6 Note 行：`확률 = chance` → `probability`（与 P2 统一） | `content56.py:148` ✓（行尾注释内 `'chance'` 仅为改动注释，正文 0 残留） | Note 行 3 行：y=387.5 / 417.2 / 447.0，`= probability · ` / `방심하다` / `= to drop your` / `guard` ✓；P6 卡片目检 3 行完整入框 ✓ | 含 `확률 = probability` ✓ | 同印版 ✓ | ✓（全版 `확률 = probability` ×2） |
| 纯版式补偿：`content56.py:150` w 374→400（文字未动） | ✓ | P6-feature 终版 y=1092 < 1180，0 溢出；末行完整短语“이상으로 대체돼요.” ✓ | P6 卡片：“수능 뒤의 시간표”段与下方 Note 框、`Dates after the CSAT` 框均无压线/重叠 ✓ | — | — |

- 残留旧串核实为非漏改：`content12.py:258` 的 `12월 5일` 是 P2 Q13 选择题干扰项（正确答案 B. 12월 11일），按设计保留；P1 Q10 的 `12월 4일` 同为 오크밸리干扰项，答案 C. 12월 11일正确。
- 事实复核（fix4b 两项均为 round1 f1 的延伸修正，本轮新鲜检索）：
  - 웰리힐리 2026–27 赛季 12월 4일（周五）09:00 开业：일간스포츠（`isp202612010099`）、글로벌이코노믹（2026113017074724159ae5042aca_1）、hantabi、akoreanstake、KoreaSnowWatch 一致；12월 5 日为上赛季开业日。✓
  - 엘리시안강촌 11월 28일开业（原定 12월 4일，提前一周）：스포츠서울、더퍼블릭、마이데일리、hantabi、ivisitkorea 一致；“스위트 홀리데이”主题。✓
- 刊期 12-07–12-13 时，12월 4 日已过，正文过去时“문을 열었어요”时态正确。

## 2. 本轮中观察到的 SVG 波动事件（已解决，无残留问题）

时间线（UTC，2026-12-02）：

- 16:17–16:18 fix4b 渲染写 SVG（连续编号）；16:24–16:27 卡片与 PDF 渲染；18:40–18:43 同步门禁 freeze baseline 8/8。
- **18:48:34/38 本版 `svg/p5-cheongnyeon.svg`、`p6-gipi.svg` 被并行进程改写**：题号由连续编号（P5 65–82、P6 83–100）改为重起编号（P5 1–18、P6 19–36）；除题号外无任何内容差（逐字比对，仅 18+18 个题号串不同）。同期 core-ko 的 p5/p6 也被同样改写（18:48:58/18:49:01）。
- 18:51–18:53 本轮门禁重跑当场捕获：freeze baseline **6/8**（p5 shipped `18eb61ba…`、p6 `46d98970…` vs 源码重建 `42be0ff8…`/`e4cd756b…`）。
- **18:55:34–18:56:18 本版 8 个 SVG 全部由源码重建**（题号恢复连续编号；p5/p6 哈希回到同步期 `42be0ff8…`/`e4cd756b…`，与 16:17 渲染一致）。
- 18:58 本轮重跑 freeze baseline：**8/8**；随后对全部 SVG 依赖门禁（freeze diff、p8 extract/compare、occlusion、boxtitle、spill、f5、sweep）针对最终文件重跑一遍，全部通过（§8）。
- 19:01 终验：本版目录 18:56:30 之后无任何文件改动；三产物 SHA 与本轮开始时一致。

定性：该波动未触及任何交付物——PDF（印版/网版）、`.text.md`、登记表在全程均未变，题号始终连续；改写只发生在 SVG 中间件，且已在校对结束前由源码重建恢复。SOP §5 要求“全报统一编号、连续无缺重”，重起编号本身是错的，但它没有进入成品。本轮结论以最终状态为准；建议协调员查清 18:48 改写的来源（疑似另一并行任务把核心侧 P5/P6 重起编号的残留状态同步到了本版），避免在入仓前再次发生。

## 3. 150 题逐题独立重推

全部 150 题对照正文/图表独立重推，**全部正确**；三方键核对（登记表 vs P8 印刷键 vs Answers 附录）0 出入。配对题字母对照 P8 印刷注与卡片右列顺序双重核实（Q25–28：b/a/c/d；Q43–46：b/d/c/a；Q61–64：b/d/c/a；Q141–144：a/c/d/b），与登记表一致。

抽查难点（均已确认）：Q102 A 唯一（B “까지”错、C “12월 9일”错）；Q103 → 9；Q105 → 예정；Q107 → 결과；Q109/Q111 → 목표；Q112 → B；Q133–136 造句词序正确；Q137–139 英译正确（“11 December is a Friday.” / “The best kimjang day in Gangneung is Dec 12.” / “The Seoul Winter Festival lasts 52 days.”）；Q140 韩译正确；Q148 → B 쯔위；Q150 写作题登记表占位串 vs 印刷 `✓`（范文在 H 区、156 字），与核心版体例一致；P6 表格合计 12 月 50/40/10、1 月 40/40/20 均为 100%。

## 4. 日期星期（`date -d`，Asia/Seoul，全量）

12-07 周一、12-09 周三、12-11 周五、12-12 周六、12-13 周日、12-05 周六、12-06 周日、12-01 周二、12-02 周三、12-03 周四、12-04 周五、12-16 周三、12-18 周五、12-24 周四、12-25 周五、12-29 周二、12-31 周四、11-26 周四、11-28 周六、11-30 周一、11-22 周日、11-24 周二、11-27 周五、11-19 周四、11-07 周六、11-08 周日、11-05 周四、2027-01-02 周六、2027-01-07 周四、2027-01-04 周一、2027-01-31 周日、2027-01-10 周日、2027-02-09 周二、2027-02-20 周六——与正文全部一致。

## 5. 事实逐项新鲜核实（2026-12-02 检索；round1 已核实项本轮抽查复核，无出入）

| 事实 | 核实结果 |
|---|---|
| 웰리힐리 12월 4일开业、엘리시안강촌 11월 28일开业 | ✓ 见 §1（多来源一致） |
| CSAT 成绩 12-11（周五）通知：再校生学校当日、在线毕业生/检定 09:00、再校生在线 14:00、证书 18:00、在线 발급至 2027-01-07 18:00；정시 2027-01-04–07 | ✓（round1 已验 KICE 计划；本轮复核正文表述一致） |
| 한능검 제81회 11-28（周六，仅 심화）、异议 심의 결과 12-07（周一）16:00、成绩 12-11（周五）10:00；심화 1급 80+、2급 70–79、3급 60–69；2027 年起 9급 공무원 한국사 → 한능검 3급 이상 대체 | ✓（round1 已验国史编纂委员会/人事革新处；本轮复核正文表述一致） |
| 首尔冬季庆典 2026-12-11–2027-01-31、52 天、主题 “Fantasia Seoul”、光化门/清溪川/首尔广场/DDP/普信阁/纛岛、综合开幕式 12-12 18:00、首尔之光光化门 12-11–01-10 主题 “윤슬, 시간의 수면”、光化门集市 12-11–01-10、灯笼节 12-11–01-31（清溪广场–三一桥约 1.2km、18:00–23:00）、首尔广场冰场 12-18–02-09、SeoulCon 12-29–01-01、敲钟仪式 12-31–01-01 | ✓（festival.seoul.go.kr、seoullightgwanghwamun.com、english.seoul.go.kr） |
| KMA 3개월 전망 11-23：엘니뇨 2026 年 5 月起、12 月达峰；12 月 기온 10/40/50、1 月 20/40/40；12 月降水 많음/비슷함各 40% | ✓（KMA 11-23 展望，korea.kr 通稿；ajupress/dongascience 复述一致） |
| FC 서울 4-1 大田（11-28，37 轮，首尔世界杯竞技场，27,477 人，손정범 2 球、生涯首次多球）、通算第 7 冠、2016 年以来 10 年、33 轮 10-24 对江原 1-1 提前夺冠 | ✓（sportalkorea/mt.co.kr/trendinsight.kr 一致） |
| K 联赛 1 决赛：파이널B 12-05、파이널A 12-06，两日各 3 场、均 14:00 同时开球； 승강 PO 1차전 12-09 19:00（K2 球队主场）、2차전 12-13 14:00 光州世界杯竞技场 | ✓（round1 已验联盟 확정 일정；本轮复核正文表述一致） |
| AAA 2026 12-05–06 高雄国家体育场、约 10 万席售罄、Disney+ 独家直播、主持 12-05 쯔위+성한빈、12-06 장원영+지창욱、장원영连续第 6 年、人气奖 11-05 确定：男团 Stray Kids、女团 NMIXX、男 solo 임영웅、女 solo 쯔위、男演员 변우석、女演员 김혜윤 | ✓（asiaartistawards.com 官方、starnewskorea；投票 11-04 截止、11-05 公布） |
| Unfold X 2026 11-26–12-09、14 天、文化站首尔 284、主题「리얼리티 체크」、8개국 28팀 29점、免费、11:00–19:00 | ✓（onseoul.net、mt.co.kr、每日일보、artkoreatv 一致） |
| 电影《청어》12-09 上映、11-30 롯데시네마 월드타워 언론시사회；12-02《내일의 민재》《러브 와이파이 궁》、12-03 짱구 극장판、12-05《아기상어 크리스마스 스페셜》；12-16（周三）《듄: 파트 3》与《어벤져스: 둠스데이》同日开映（韩国 12-16、北美 12-18） | ✓（osen 2026-11-30；businesspost、sportsseoul、mt.co.kr、GQ Korea 一致；“제작보고회”为媒体活动通俗表述，日期地点无误，沿用 round1 裁定） |
| 回归：EXO-KASE 12-01 首张迷你《Waking Up The City》7 曲 18:00、Apink 4 人+휘인+HUI 圣诞企划《Christmas Recipe》12-01 18:00、AKMU《The Guest》12-01 18:00、IVE《Renegade》+ ONF《White》12-02、Code Kunst 6 辑《Prankstar》12-03 18:00、Mark 正规 2 辑《WINDMILL》12 曲 12-04、김종현《행복지수》12-04 18:00、NMIXX 日本出道 12-09 精选《N=MIXX》12 曲（日语版 6+原版 6）、东京 showcase 11-07–08 国立代代木第一体育馆、名古屋 showcase 12-12–13 | ✓（gpkorea、beautipin、aafnopan、joynews24、osen、newsen、natalie.mu 等一致） |
| SBS 歌谣大战 12-24–25 高阳 KINTEX、30 周年、首次两日、44 组、房厅申请 12-02 23:59 截止、12-24 主持 안유진/연준/성찬、12-25 지수/운학/신유 | ✓（round1 已验 bntnews、SBS play；本轮复核正文表述一致） |
| 滑雪场：奥克谷 12-11 예정/2027-02-20 闭场、昆池岩 12 月第二周目标、已开业凤凰/龙平 11-22、High1 11-24、茂朱德裕山 11-27、Alpensia 11-28 | ✓（ivisitkorea、hantabi、koreasnowwatch）；웰리힐리/엘리시안见 §1 |
| 乐天城圣诞集市 11-19–01-03、3 次预约 12-07（周一）14:00；新世界百货媒体幕墙每日 17:00–24:00（11-06–01-31） | ✓（round1 已验乐天/新世界官方发布；本轮复核正文表述一致） |
| 12-01 实际天气：首尔 5–13°C、釜山 13–20°C；忠清/全北细尘「나쁨」 | ✓（round1 已验 KMA 预报表；本轮复核正文两处表述一致：P2 给日高 13/20°C，P6 给日较差 5–13/13–20°C，无矛盾） |
| 金场适期（Weatheri 2026 预报）：江陵 12-12、光州 12-13、大邱 12-06、釜山 2027-01-02、首尔 11-30；标准日均 ≤4°C 且晨低 ≤0°C | ✓（round1 已验；本轮复核正文表述一致） |
| 大雪安全短信 11-23 起扩至全国 227 个 시·군·구、时间당 5cm 以上发交通危险短信 | ✓（korea.kr 气象厅 11-26 通稿、JIBS；原 101 处试点） |
| 冬季放假：小学/高中以 12-28 周最多、中学以 1-04 周最多；“756개교 집계” | 沿用 round1 裁定：具体抽样未在网上定位，但周级结论与全量数据（falette.org，全国 11,003 校）相符，不作问题 |
| 정시 申请 2027-01-04–07（大学별 3 日以上） | ✓（round1 已验大教协；本轮复核正文表述一致） |

## 6. 8 张卡片逐张目检（cards/，fix4b 16:24 渲染，与交付 PDF 同源）

- **P1**：刊头 VOL.7、刊期 2026년 12월 7일(월)–12월 13일(일)、头条、Friday numbers 框、Practice now、照片+图注、News in brief、Lightning quiz Q7–10——干净。首字下沉“1”为 12월 11일 的首字，正常。
- **P2**：fix4b 两处均在版上（正文“알펜시아와 엘리시안강촌은 11월 28일에, 웰리힐리는 12월 4일에”；日历框“11월 28일 — 엘리시안강촌 개장”）；Ski resort calendar / Best kimjang days 框题入框、Match words to notes（a/b/c/d 与登记表一致）、城市卡、练习 Q11–28 连续编号——干净。
- **P3**：Culture calendar 框、照片、练习 Q29–46、配对右列顺序与登记表一致——干净。
- **P4**：最终轮赛程表（4 框，12월 13일框边框较深为有意高亮，沿用 round1 判定）、K League calendar 框、照片、“최종전 결과”3×“인쇄 시점에 채워요”诚实占位、练习 Q47–64——干净。
- **P5**：Youth numbers 框、AAA/回归、练习 Q65–82 连续编号（卡片为 16:24 渲染，连续编号，与 PDF 一致）——干净。
- **P6**：**重点核查项**：Note 行 3 行完整入框（“Note — 전망 = outlook · 정점 = peak · 확률 = probability · 방심하다 = to drop your guard”），与下方“수능 뒤의 시간표”标题无压线；“시험이 끝났다고…”段末行完整短语“이상으로 대체돼요.”；Dates after the CSAT 框、气温表（合计均为 100%）、练习 Q83–100——干净。
- **P7**：Q102 三选项各占完整行；诊所 4 条带英文；每周短语 8/8 带英文与页码；读者园地示例信+英文说明；下期预告——干净。
- **P8**：A–H 组 + 答案键 1–150 按版分组、范文 156 字、滑雪照片 + 图注；末行远在页脚之上——干净。P8 印刷中 Q44/Q81/Q92/Q97/Q109/Q133–136/Q140 的英文注确为折行（续行完整印出），见 §7。

## 7. 英语讲解层审计与两处“数字异常”的独立复核

### 7.1 keycheck 11 mismatches（题号 44、81、92、97、109、133、134、135、136、140、150）——裁定成立

本轮独立复核方法：不再只看 keycheck 的比对输出，而是直接在 P8 SVG 文本层检索每条登记注的全文。结果：**10 条注的全文均完整存在于 P8 SVG 中**（“The album comes out Dec 1”、“HanNeungGeom Level 3+”、“December is not warm every day; probability is not a daily forecast”、“Gonjiam opening in the 2nd week of December is a target”、“Word order: subject + time + object + verb”、“Subject + time + place + verb”、“Subject + time + object + verb”、“Use「에」for the time of an action”、“See question 135 in section D on page 8”、“Dec 11 to Jan 31 next year, Cheonggyecheon d…”），且在 P8 卡片上肉眼可见折行续行。keycheck 按 (栏, y) 拼行时把折到下一行的注尾当成独立未解析行（unparsed 行：`Cheonggyecheon d`、`Dec 1`、`HanNeungGeom Level 3+`、`daily forecast`、`target`），故比对不上。**键（答案字母/数值）11 题全对**，只差注尾的检查器拼行局限，非印刷截断、非答案错。
- 150 题：登记键为开放题占位串 `(open task — model text below)`，P8 印 `✓`（写作题范文在 H 区、156 字 model text）；既有登记-印刷表示差异，非本次引入。
- 结论：registry 150 题、P8 150 键、编号 1–150 连续、缺号 0；fix4b 裁定成立，接受。

### 7.2 check_gloss 11 fails——裁定成立

本轮通读 `check_gloss.py` 源码后逐项复核：该工具检查的是“gloss 词头是否在当页正文出现”，而非“英文释义是否存在”。11 处分属三类检查器局限，均经 SVG/卡片实测确认：

| 类别 | 条目 | 复核 |
|---|---|---|
| 指令行（`glossline()` 章节指示语，本身即是指示，非词条） | P2/P3/P4/P5/P6 `빈칸에 알맞은 말을 넣으세요`（×5）、P4 `문장을 과거형으로 바꾸세요`、P5 `말을 바른 순서로 놓아 문장을 만드세요`、P6 `문장이 맞으면 맞다`（共 8 条） | 指示语原文完整印在各版练习区；对应题型英文标签（Fill in / Rewrite / Build a sentence / true-false 题面）已在题侧标出；工具把整句指示语当词头去正文里找，必 miss |
| 词典形–屈折形 | P5 `사회를 보다`（正文为 `사회를 봤어요`，보다→봤 不规则过去形，工具只去尾 `다` 得 `사회를 보`，匹配不到） | gloss 行 `사회를 보다 = to host` 在 P5 卡片上完整可见 |
| 换行切分 | P3 `다음 주`（gloss 行 `함께 = together · 다음 주 = next week`，SVG 文本元按词切分后以换行连接，工具的去空格比对跨不过换行）、P5 `방청 신청`（同理；gloss 行 `방청 신청 = audience application` 在 P5 卡片上完整可见） | gloss 行完整存在，工具的字符串比对被 SVG 分片打断 |

结论：11 处均为假阳性，fix4b/KIT 裁定成立，接受，不改源码。

### 7.3 其余讲解层核查

- freeze diff（核心 vs 本版）：CJK 新增共 6 字——P7 월/일 ×1（英文诊所注引用定稿例句「12월 11일」）、P8 청/어 ×2（注引《청어》），均为讲解层内引用韩语原文；Latin +433 为整层英语讲解，按构造预期。移除串已由 round1 分类核查（双语家具重排），本轮复核 diff 计数一致，无新增内容丢失。
- 本版 SVG 中汉字 0 处（唯一 3 个汉字在 P1 `<title>Lucerna 三色蛾</title>`——SVG 元数据标题，非渲染文本，不可见；与 round1“无中文残留”结论无冲突）。
- P8 简析 150 条注全部为英文，0 汉字；与登记表 0 出入（空格归一化后 keycheck 键全对，见 §7.1）。
- 重复词头一致性：`확률 = probability` ×2（P2/P6）、전망 outlook ×2、정점 peak ×2、포근하다 warm, mild ×2、기준 standard ×2、마감 deadline ×2、결과 result ×2、목표 target ×2、예정 scheduled ×2；`개장` P1 “opening” vs P2 “opening (for business)” 为无害限定词差异（沿用 round1 裁定）。

## 8. 机械门禁独立重跑（只读；日志见 scratch 目录）

| # | 门禁 | 结果 |
|---|---|---|
| 1 | freeze baseline（源码重建 8 SVG vs shipped SVG） | **PASS 8/8**（最终状态，18:58 重跑；p1 `c08505ab…`、p2 `4e91aa68…`、p3 `8e0fcfef…`、p4 `1bc4b7d3…`、p5 `42be0ff8…`、p6 `e4cd756b…`、p7 `f4aa4c02…`、p8 `f7e9c80f…`；与同步期哈希逐一一致；shipped SVG 未被重建写穿）——中途曾 6/8，见 §2，已恢复并重验 |
| 2 | freeze diff（核心 → 本版） | **PASS**：CJK 新增 6（见 §7.3）；Latin +433 为英语讲解层 |
| 3 | p8 extract | **PASS 150/150** |
| 4 | p8 compare（核心 P8 → 本版 P8） | **PASS CLEAN**：missing []、extra 0、keydiff [137, 138, 139]（韩→英翻译题，W49 ko-en 先例豁免） |
| 5 | p8 self-compare | **PASS CLEAN** |
| 6 | keycheck（三方：registry ↔ P8 印刷行） | **150 题键全对，编号连续**；11 处 note 差异见 §7.1 裁定 |
| 7 | occlusion audit（selftest 先过） | **PASS 0 flags**（selftest 6 类全触发，干净对照静默；最终 SVG 重跑一次） |
| 8 | boxtitle | **PASS 0 DEFECT**（95 titles、1062 body lines、0 OBSERVE、0 marginal） |
| 9 | spill sweep | **PASS 0 SPILL**（53 boxes、397 candidates、397 OBSERVE 已自动裁定） |
| 10 | check_core / check_gloss | **rc=0 / 11 fails**：core gloss 0 失败、P7 短语 8/8 原文、orphan 0；gloss 11 fails 见 §7.2 裁定 |
| 11 | f5 rendered option-line | **PASS**：1246 visual lines、190 MC options、split 0 |
| 12 | f8 .text.md token | **PASS**：51 call-site strings、0 missing、0 答案区泄漏 |
| 13 | P8 最小字号 | **PASS min 9.975pt**（门槛 9.75pt；P8 全 775 spans；答案区 329 spans 最小/中位 9.975pt） |
| 14 | overflow sweep（右缘/底缘） | **PASS 0 flags** |
| 15 | pdftotext 三模式 print==web | **PASS**：default / -layout / -raw 三模式 `cmp` 全部 RC=0（50,439 / 102,784 / 49,415） |

## 9. 协调员注意事项（非本版问题，仅作交代）

1. **18:48 SVG 改写来源待查**（见 §2）：并行进程在同步门禁通过后改写了本版与核心的 P5/P6 SVG 题号，本轮已证实成品未受影响且最终状态已恢复。入仓前请确认不再有并行任务会触碰本版 `svg/`。
2. **KIT §3 的“源核心指纹”已过期**：core-ko 于 12-02 10:25–10:26 重渲染（fix4 落地），现行核心印版 SHA 为 `f201ae45…`（68917765 B）、网版 `bef21ea6…`、text.md `35ac6104…`，与 KIT 所引 `fe3024fb…`/`4222d610…`/`48609dc1…` 不符；核心 text.md 第 193 行已含 fix4措辞。本版交付物不受影响，但 KIT 的核心指纹宜更新。
3. **核心侧 P5/P6 SVG 仍为重起编号**（1–18/19–36，core-ko/svg 现行状态）：为 KIT §5 旧 HOLD 的延续，与本版无关，本版不改源码；提请协调员按既有 HOLD 定夺。
4. **TO-FILL 占位未变**：K 联赛决赛比分/排名、K2 附加赛胜者、AAA 本赏、한능검 异议结果变化、12-11 当日新闻、12-07–13 实际天气、读者来信/最佳作文仍为诚实占位（`.text.md` 中 “인쇄 시점에 채워요” 4 处：P4 占位框 3×、P5 本赏框 1×），未编造。

## 附：本轮核查方法与日志

- 只读核验，未改版源码，未渲染（除 freeze 工具自带的源码重建进 scratch 外）、未 commit/push、未跑 `lint --write`、未直接 import content*.py（keycheck 用 runpy + `svglib.Page.save` 置空守卫）。
- 150 题对照正文独立重推；全部日期 `date -d`（Asia/Seoul）核实；事实逐项 2026-12-02 新鲜检索（来源见 §5 表；round1 已核实项抽查复核）；8 张卡片逐张目检（cards/，fix4b 16:24 渲染）；机械门禁以 `tools/venv/bin/python` 共享工具独立重跑，SVG 波动后对 SVG 依赖门禁全部针对最终文件重跑。
- 本轮工作日志与全部核查日志：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ko-en-round2/`（`gates-r2.log`、`gates-r2b.log`、`freeze-baseline-r2b.log`、`freeze-diff-r2.json`、`freeze-diff-r2b.json`、`p8-extract-r2.json`、`p8-extract-r2b.json`、`p8-compare-r2.json`、`p8-compare-r2b.json`、`p8-compare-self-r2.json`、`occlusion-r2.json`、`occlusion-r2b.json`、`boxtitle-r2/`、`spill-r2/`、`boxtitle-r2b/`、`spill-r2b/`、`print-r2-default.txt`、`web-r2-default.txt`、`print-r2-layout.txt`、`web-r2-layout.txt`、`print-r2-raw.txt`、`web-r2-raw.txt`、`freeze-out-r2/`、`freeze-out-r2b/`）。
