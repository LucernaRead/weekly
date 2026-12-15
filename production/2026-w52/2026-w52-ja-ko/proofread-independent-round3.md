# proofread-independent-round3 — 2026-w52-ja-ko 独立校对（整轮重校）

Verdict: FINAL（整轮零问题）

上一轮 2 项已修并复核：(1) text.md 首行
`# Lucerna 일본어 주간지 VOL.9 — M-1グランプリ新王者・今年の漢字「嵐」・全日本フィギュア`
（刊名/VOL.9/三主题齐）；(2) 人称统一单数 당신（P2 `당신은요? 당신의 나라에서는…`、
P5 `당신은요? 당신의 「推し」는…`），여러분 全版（源/SVG/text/PDF）0 处。

## 四 SHA 复算（与派单/KIT 一致）

- text `4767f6b6f695cea3f1348044a249c692b7a132a8c51d0ac7902269c120c17eaa` 38,651 B
- print `01c49fae0406d5a79fbf25ffdeaa948d44c3786297c9e887ed8a8c1d575c9f22` 779,910 B
- web q80 `8d48ede1a7bb5546732eb101add8234a1242ea65bc3e4be5d5039d0ac414dd87` 1,576,802 B
- ABSTRACT `718b6101e6dcbb919dc17fe94c1ce132ef61e4510247a1b0df1553b9f3cc54fd` 433 B

## 核查结果

- **8 卡目检**：P1–P8 逐版看图，无溢出/重叠/压页脚；图注与图相符（麦克风/おせち/
  清水寺/东京塔），出处 CC0 齐；盒标题/栏头右缘未出界，CJK↔Latin 交界无粘连。
- **韩语逐句对日语**：content12/34/56/7/8 与 core-ja 全 diff 逐行读完（讲解层/
  家具替换，无日语正文改动）。无误译、添事实、缩短丢限定：優勝=우승（챔피언 仅
  王者，Q4）、風物詩=계절의 풍물、冬至=동지、男女各58校=남녀 각 58개 학교、
  品目=품목（167개 품목，P7 定义 물건 종류의 수）、〜までに 含当日
  （그날을 포함해 …까지 …해 주세요）、Q31 A=42（홍팀 21＋백팀 21, 특별 기획
  2개 별도）、P7 读者信完整（披露+VOL.10 承接+新主题）。本版无連休/周年对应词，
  연휴/30주년 未误用；冬休み 仅日语正文句、无韩语注，겨울방학 无对应处、未误译。
  金句 8 条韩语短串逐条对日语原句无误（선수권대회 与核心中文「锦标赛」同式，
  P4 正文即全日本選手権，非新事实）。
- **日语冻结**：TO-FILL 5 处日语桥逐字未改（text/SVG/ja-core-checks 均 5）；
  assets 6 文件与 core-ja 逐字节相同（sha256 全对）；freeze diff 新增 CJK 3,289
  （韩语层+引用词）、Latin 8（M-1/km 分段），无新目标语内容。
- **150 题**：静态登记实数 150，A2 48/B1 75/B2 27，类型 빈칸 채우기 50/
  객관식 51/연결하기 12/문장 만들기 8/참·거짓 11/빈칸 객관식 13/번역 4/
  작문 1，与 KIT 一致；逐版 10/18/18/18/18/18/12/38。键序列与核心逐一相同，
  仅 Q137–140 翻译键与 Q150 开放标记为韩语；P8 答案韩语简析逐题读完，
  Q31=42。p8.py compare CLEAN，150/150 note-set 相等，keydiff=[137,138,139,140]。
- **ABSTRACT**：韩语单行、无 ASCII 双引号，含刊名/VOL.9/真实主题/A2–B2/150문제。
- **KIT 实测抽验**：题量/级别/类型/TO-FILL/freeze/p8 数字均与实测一致。
- **机械门自跑**：occlusion_audit selftest OK、0 flags、NEW vs core 0；
  boxtitle_check 0 DEFECT（48 titles/568 body）；spill_sweep 0 SPILL
  （201 OBSERVE）；ja-core-checks PHRASE=1×8、kinsoku []、TO-FILL=5、
  VOL.9=10、VOL.8=0；pdftotext print=web 逐字节一致 55,046 B、8 页；
  pdffonts print/web 均 JP+KR 双面、无 SC/TC。日期星期 `date -d` Asia/Tokyo
  全对（12-20 Sun…12-27 Sun、12-31 Thu、1-2 Sat/3 Sun/4 Mon）。

只读校对，未改版、未发布。
