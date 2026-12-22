FINAL

# proofread-round3-independent — 2026-w53-zh-cn-ko（独立重校，整轮全量）

对象：目标语简体中文、读者母语韩语，VOL.10，2026-12-28–2027-01-03，8版150题。
方法：怀疑视角，在渲染成品上核——8张卡逐版看图 + P1徽章/gloss、P5 gloss、
P7金句、P8答案放大裁图（scratch-reproof-zh-cn-ko/qc/，非f前缀名）；韩语讲解层
逐页精读（SVG按基线重组行 + 150条简析逐条读，해요체、gloss词头、限定词/数字
口径）；机械门全部自跑（日志在 scratch-reproof-zh-cn-ko/）；四SHA复算；日期
`date -d` Asia/Shanghai核。未改版文件、未发布。整轮零问题。

## 上轮5项逐条复核（全部关闭）

1. 跨年夜误译 섣달그믐 밤 → 새해 전날 밤：成品全量 grep（svg/、*.py、
   ABSTRACT.txt、.text.md、pdftotext）섣달그믐 = 0（仅KIT/FIX-LOG/round2报告
   的历史记录提及）；새해 전날 밤 逻辑8处齐——.text.md归一化计数7（P1 gloss、
   P3/P6 여러분은요、P7造句提示、P8 Q1/Q32简析、.text.md标题）+ ABSTRACT 1，
   P1 gloss裁图目检可见「kuàniányè 跨年夜 — 새해 전날 밤」。
2. P7金句：「연휴는 짧지만, 연차를 붙인 사람들이 길게 만들어요. (p. 1)」——
   主语（拼假的人）与宾语齐，裁图目检通过。
3. Q14/Q115简析：两处均为「원단 연휴에는 고속도로 무료 통행이 없어요.」，
   限定回元旦假期，与P2正文口径一致。
4. Q90/Q91简析：Q90「337 - 316 = 21퍼센트포인트예요.」；Q91「100%포인트
   미만이에요: 325에서 225를 넘는 값을 빼면 100 미만이 돼요.」——百分点单位
   与句法均正，P8裁图目检通过（337−316=21、325−>225 得 <100，验算无误）。
5. KIT freeze实测：自跑 `freeze.py diff --strict-cjk`（rc=1，韩语版预期）
   TOTAL added CJK 3,615、added Latin 168；自算多重集分解 3,615 =
   3,581 Hangul + 34 Han/书名号（《活久久》《沙丘3》《如约》《原神》智/词元），
   与KIT Gates节逐字一致。

## 四SHA复算（与派单/KIT逐字一致）

- text 55,166 B `98dad2ca64c4e26f65cc8a551893b12e12a064a752165bd28b8039615ad260f1`
- print 964,284 B `46869727fd0cfcaf83bf60b8a80ebd820f0ed4d0e2d5379a1bcf2227de26ba32`
- web 801,944 B `7ebcd0b264d8bb294bbc4063915dac9987c92011d5904aef715cd8a23ea076fe`
- ABSTRACT 577 B `60706fb5a9a9cd4c642954254aad62183479d3e39bc7d0552336bf3be74676d6`
  （韩语单行、无ASCII双引号、练习框架句 이번 주 화제를 소재로 한 연습 150문제）

## 整轮全量核查（零问题）

- P5拼音：shàitú（晒图）.text.md/pdftotext各1次、shàitu 0次，裁图目检可见
  「shàitú 晒图 — 사진을 온라인에 공유하기.」
- CJK双层字体：SVG逐run核——Hangul全走Noto Serif/Sans CJK KR面、汉字全走
  SC面，错面0（families: Serif SC 1675 / Sans SC 245 / Serif KR 643 /
  Sans KR 733 / Newsreader / UnifrakturMaguntia）；svglib `_D5_READER="cjk"`、
  Hangul→KR面（TTC index 1）、Han→SC面（index 2）；pdffonts print/web仅
  SC+KR（+Newsreader/UnifrakturMaguntia），无TC/JP，emb/sub/uni全yes。
- 韩语层逐页精读：해요체贯穿（gloss名词短语词典体除外）；gloss词头23个
  （跨年夜/售罄/拼假/零点/候补/返程/返岗/晚会/官宣/锁房/收官/登高/主会场/
  对阵/峰值/词元/盘点/爱你老己/晒图/口径/月环比/同比/百分点）均在核心正文
  出现；限定词/数字口径保留——超过225%/337%/325%/316%（퉁청 전월 대비）、
  约+10%/75%/677%（메이퉀 전년 대비）、约13倍（去哪儿，正文）、截至12-17
  超10亿（Q30带CCTV）、已办31届/2027年第32届、430+487=917、337−325=12、
  337−316=21、2+4+3=9、Q91上界100；预订热度≠实际客流未写成结果；
  P1「마감: 12월 21일이에요.」对应核心 Press time: Dec 21，无误。
  英文残留仅专名（Lucerna/CBA/AI/Token/BGM/QQ/TV/CCTV/Wikimedia Commons图注）。
- freeze简体零漂移：baseline rc=0，8/8核心SVG逐字节一致、核心未动；
  diff汉字多重集 deficit 仅家具42字（第×8 版×16 共×8 + 徽章简体中文正文
  英语讲解10字），excess仅简析引用34字；冻结简体正文零漂移。
- 接缝双向扫（自写seam_round3.py，SVG run坐标+PIL真advance）：跨类接缝
  4,242处（含Hangul↔Latin/digit 198、Han→Hangul 4、Hangul↔标点双向）；
  最小advance-gap −0.10单位（舍入级，核心继承）；Hangul↔字母数字最小gap
  1.50单位（0.12em pad在位）；P1徽章/P5 gloss/P7金句/P8答案裁图目检
  无粘连/豆腐块。
- 机械门自跑：occlusion_audit 0 flags（selftest OK）；boxtitle 107 titles/
  917 body lines 0 DEFECT/0 OBSERVE/0 marginal；spill 39 boxes/199
  candidates 0 SPILL；style rc=0（P8最小字9.98pt≥9.75，badges 135
  无mismatch）；pdf_edge_scan 0 TOUCH/0 NEAR。
- P8 note-set equality：p8.py compare CLEAN，150/150，missing=[]
  extra_count=0 uncertain=[] keydiff=[]。答案三方：AST抽登记表（ex+match_set
  展开）core vs edition level/type/key/stem 150/150一致（A2 59/B1 65/B2 26；
  完成句子69/单选49/词汇配对20/完形单选11/写作1，范文实测126字在
  120–180内），与P8印刷键一致；编号1–150连续，页分布P1 10/P2–P6各18/
  P7 12/P8 38，目录/跨版引用/级别徽章无误。
- TO-FILL：7项8处（TO-FILL-1×2，其余各1），与核心等值同序
  （1,2,3,4,5,6,1,7）、到期日齐全、结果未预写；pdftotext print/web各8处。
- .text.md内部语义全类grep 0：独立serif/sans行、色码、字体名、流程词
  （SOP/proofread/lint/scratch/freeze/occlusion等）、构建路径、saved,、
  saved、wrap、TODO/placeholder、英文指令词均为0；连续重复行仅1处
  「글쓰기」（P8 F节标题与桥句首词，核心Writing同构，非wrap重复行缺陷）。
- excerpt：KIT seed与donor zh-cn-de已发布md frontmatter excerpt逐字一致
  （「12月31日星期四是跨年夜…部分车次上午就售罄了。」），donor
  exercises=150；excerpt在核心/本版SVG与.text.md（归一化）逐字存在。
- PDF：两版均8页1462.5×2025pt；pdftotext print=web逐字节一致53,901 B。
- 家具对照韩语列先例（de-ko）/W52同slug：徽章「중국어 간체 텍스트　한국어
  해설 — 한국어 독자를 위한 판」P1可见、页脚「간체 중국어 주간지」+
  「제{n}면／전체 8면」每页、참고｜前缀、답은 8면에 있어요、여러분은요?、
  해요체——一致，VOL.10。
- 日期星期`TZ='Asia/Shanghai' date -d`核：12-16 Wed、12-17 Thu、12-21 Mon、
  12-24 Thu、12-26 Sat、12-28 Mon、12-31 Thu、2027-01-01 Fri、01-02 Sat、
  01-03 Sun、01-04 Mon、01-05 Tue、02-06 Sat——与印刷一致。
- 承诺兑现：W52预告《沙丘3》跨年夜（P1/P3）、读者来信顺延VOL.11（P7
  TO-FILL-7）、冰雪节1月5日预告（P4/P7下期预告）均在。
- 8版看图：无溢出/重叠/压页脚；图注与图相符（烟花/上海/爆米花/登山/手机/
  P6条形图225%轮廓+延伸段/毛笔/写作），CC0出处在页；P4赛程含1月2日
  4场CBA；P8末答不侵页脚。

## Verdict
FINAL——整轮全量独立重校零问题，上轮5项全部关闭。
