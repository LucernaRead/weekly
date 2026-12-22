NOT FINAL

# proofread-round2-independent — 2026-w53-zh-cn-ko（独立校对，整轮全量）

对象：目标语简体中文、读者母语韩语，VOL.10，2026-12-28–2027-01-03，8版150题。
方法：8张渲染卡逐版看图（P1徽章、P5 gloss、P8答案放大裁图在
scratch-proof-zh-cn-ko/qc/，非f前缀名）；韩语讲解层逐页精读（해요체、
gloss词头、限定词/数字口径）；机械门自跑（occlusion/boxtitle/spill/
style/edge/p8/freeze，日志在scratch-proof-zh-cn-ko/）；四SHA复算；
日期`date -d` Asia/Shanghai核。未改版文件、未发布。

## 问题清单（5项）

### 1. 【P1/P3/P6/P7/P8 + .text.md标题 + ABSTRACT】跨年夜误译为 섣달그믐 밤（农历除夕）
- 原文（共8处）：P1 gloss「kuàniányè 跨年夜 — 섣달그믐 밤」；
  P3 여러분은요「섣달그믐 밤에 공연, 콘서트, 영화 중 무엇을 보나요?」；
  P6 여러분은요「섣달그믐 밤에 어디로 가나요?」；
  P7「여러분 차례예요: 섣달그믐 밤에 대해 한 문장을 만들어 보세요.」；
  P8 Q1简析「섣달그믐 밤은 12월 31일 목요일이에요.」；
  P8 Q32简析「섣달그믐 밤, 12월 31일이에요.」；
  .text.md标题「섣달그믐 밤 길 위의 전국…」；
  ABSTRACT「섣달그믐 밤 북쪽 얼음과 남쪽 따뜻함으로 떠나는 여행」。
- 应改：새해 전날 밤（或12월 31일 밤/연말 밤），8处全改。
- 证据：跨年夜是公历12月31日晚（正文P1「12月31日星期四是跨年夜」，
  P3并与大年初一/春节档区分）。韩语 섣달그믐 按国立国语院
  『표준국어대사전』为「음력으로 한 해의 마지막 날」，即农历除夕、
  春节前一天，不是12月31日；同周de-ko/it-ko ABSTRACT均用
  「새해 전날 밤」。现译把跨年夜与除夕混为一谈，且Q1/Q32简析
  自相矛盾（섣달그믐 밤=12월31일）。

### 2. 【P7 本周金句】韩译缺宾语、主语错位
- 原文：「假期不长，拼假的人把假期拼长了」—「연휴는 짧고, 휴가가 길게 만들어요. (p. 1)」
- 应改：연휴는 짧지만, 연차를 붙인 사람들이 길게 만들어요.
  （或연휴는 짧고, 연차를 붙이면 길어져요.）
- 证据：휴가가（主格）+ 길게 만들어요缺宾语，且丢了「拼假的人」。

### 3. 【P8 Q14/Q115简析】限定范围扩大：元旦假期→새해
- 原文：两处均为「새해에는 고속도로 무료 통행이 없어요.」
  （Q14题面「元旦假期高速公路免费吗？」、Q115「元旦假期高速公路免费。(对/错)」）
- 应改：원단 연휴에는 고속도로 무료 통행이 없어요.
- 证据：正文P2只说元旦假期不实行免费通行，7座及以下小客车在
  春节/清明/劳动/国庆免费；「새해에는」可读作整个新年，与正文口径不符。

### 4. 【P8 Q90/Q91简析】百分点单位丢失/误写，Q91句法不通
- 原文：Q90「21 — 337 - 316 = 21이에요.」；
  Q91「100 — 100포인트 미만이에요: 325에서 225 넘음을 빼요.」
- 应改：Q90「337 - 316 = 21%포인트예요.」；
  Q91「100%포인트 미만이에요: 325에서 225를 넘는 값을 빼면 100 미만이 돼요.」
- 证据：题面问的是「个百分点」；Q84/Q130简析均写12%포인트，
  Q90丢单位、Q91只写포인트且「225 넘음을 빼요」不合韩语搭配。

### 5. 【WEEKLY-KIT Gates节】freeze实测数与复算不符（记录过期）
- 原文：KIT称「added CJK 3,566 chars = 3,532 Hangul + 34 Han…；
  added Latin 166」。
- 复算：`freeze.py diff --strict-cjk`（rc=1，韩语版预期）实测
  added CJK 3,592 = Hangul 3,558 + Han/书名号34，added Latin 168。
- 应改：KIT按终版复算数更正（34个汉字部分与KIT一致，差在Hangul +26、Latin +2，
  疑为round1修复前旧数）。

## 已核无误（整轮其余部分）

- 四SHA复算逐字一致：text 55,077B
  9069f362d196177b49b7a1ca370b2e561f6e889ada9c5931dca920d02fe163d6；
  print 964,271B 9f4c8f2170be40844d53035c132b8cc9e9a776086ebf5c7b4d73bcc82347579c；
  web 801,932B c76fad21acac0d8b88d2eac79c4d8e19c4799c51848231afaa46376a19f2325a；
  ABSTRACT 576B 8528d47475ca0d03e7b23315eecfc94ec294a35822a777f49a0b1837f0bf0fa3。
  两PDF均8页1462.5×2025pt；pdftotext print=web逐字节一致53,846B，
  TO-FILL各8处。
- P5拼音：shàitú（晒图）text.md/pdftotext各1次、shàitu 0次，裁图目检可见。
- CJK双层字体：SVG逐run核——Hangul全走Noto Serif/Sans CJK KR面、
  汉字全走SC面，错面0；svglib按名选面SC/KR（TTC索引2/1）；
  pdffonts print/web仅SC+KR（+Newsreader/UnifrakturMaguntia），
  无TC/JP，emb/sub/uni全yes。简体字形未串入韩语层，韩语层无繁體/日式字形。
- 韩语层其余：해요체贯穿（gloss名词短语词典体除外）；gloss词头
  （跨年夜/售罄/拼假/零点/候补/返程/返岗/晚会/官宣/锁房/收官/登高/
  主会场/对阵/峰值/词元/盘点/爱你老己/晒图/口径/月环比/同比/百分点）
  均在正文出现；数字口径保留——超过225%/337%/325%/316%（同程月环比）、
  约10%/75%/677%（美团同比）、约13倍（去哪儿，正文）、截至12-17超10亿
  （Q26带CCTV）、已办31届/2027年第32届、430+487=917、
  337−325=12、2+4+3=9、Q91上界100；预订热度≠实际客流未写成结果。
  英文残留仅专名（Lucerna/CBA/AI/Token/BGM/QQ/TV/CCTV/Wikimedia Commons图注）。
- freeze汉字裁定：逐页汉字多重集deficit仅家具（第/版/共+ P1徽章
  简体中文正文英语讲解），excess仅P8简析引用34字
  （《活久久》《沙丘3》《如约》《原神》智/词元）；简体冻结正文零漂移。
- 接缝双向扫（自写seam_scan.py，SVG run坐标+PIL真advance）：
  跨类接缝4,636处（含Hangul↔Latin/digit 198、Han→Hangul 4、
  Hangul↔标点2,148双向）；最小advance-gap −0.12单位（舍入级，
  核心继承）；Hangul↔字母数字最小gap 1.55单位（0.12em pad在位）；
  P1徽章/P5 gloss/P8答案放大裁图目检无粘连/豆腐块。
- 机械门自跑：occlusion_audit 0 flags（selftest OK）；
  boxtitle 107 titles/914 body lines 0 DEFECT/0 OBSERVE/0 marginal；
  spill 39 boxes/199 candidates 0 SPILL；style rc=0（P8最小字9.98pt≥9.75，
  badges 135无mismatch）；pdf_edge_scan 0 TOUCH/0 NEAR。
- P8 note-set equality：p8.py compare CLEAN，150/150，
  missing=[] extra_count=0 uncertain=[] keydiff=[]。
  答案三方：AST抽登记表core vs edition level/type/key 150/150一致
  （A2 59/B1 65/B2 26；完成句子69/单选49/词汇配对20/完形单选11/写作1，
  范文126字在120–180内），与P8印刷键一致；编号1–150连续，
  页分布P1 10/P2–P6各18/P7 12/P8 38，目录/跨版引用/级别徽章无误。
- TO-FILL：7项8处（TO-FILL-1×2，其余各1），与核心同序
  （1,2,3,4,5,6,1,7）、到期日齐全、结果未预写，中文与核心等值
  （汉字deficit仅家具已证）。
- .text.md内部语义全类grep 0：独立serif/sans行、色码、字体名、
  流程词（SOP/proofread/lint/scratch/freeze/occlusion等）、构建路径均为0
  （TO-FILL 8处为规定标记）。
- excerpt：KIT seed与donor zh-cn-de已发布md frontmatter excerpt逐字一致
  （「12月31日星期四是跨年夜…部分车次上午就售罄了。」），
  donor exercises=150；excerpt在核心/本版正文逐字存在。
- 家具对照W52同slug：徽章「중국어 간체 텍스트　한국어 해설 — 한국어
  독자를 위한 판」P1可见、页脚「간체 중국어 주간지」+「제{n}면／전체 8면」
  每页、참고｜前缀6处、답은 8면에 있어요、여러분은요?——与W52槽位一致，
  VOL.9→10；韩语列先例（de-ko）해요체/여러분은요?框架已照。
- 日期星期`TZ='Asia/Shanghai' date -d`核：12-17 Thu、12-21 Mon、
  12-26 Sat、12-28 Mon、12-31 Thu、2027-01-01 Fri、01-02 Sat、
  01-03 Sun、01-04 Mon、01-05 Tue、02-06 Sat——与印刷一致。
- 8版看图：无溢出/重叠/压页脚；图注与图相符（烟花/上海/爆米花/登山/
  手机/P6条形图225%轮廓+延伸段/毛笔/写作），CC0出处在页；
  P4赛程含1月2日4场CBA；P8末答不侵页脚。

## Verdict
NOT FINAL——问题1为系统性误译（8处），须改后整期重渲染并从头再做
一整轮全量独立校对；问题2–4为韩语层局部修正，问题5为KIT记录更正。
