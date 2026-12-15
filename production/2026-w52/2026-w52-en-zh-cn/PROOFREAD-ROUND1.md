# PROOFREAD ROUND1 (independent takeover) — 2026-w52-en-zh-cn

FINAL — 整轮零问题。

## 四 SHA 复算（与构建方/KIT 一致）
- text 55,200 B c3e8e93413f8b86defa240613be550ee7b96787d2527c973cbabe56ef029976e
- print 939,566 B a104685054fbcca5cfddb3b96d0e43b708bbd1287ecf2af6667cdcc0d8148ae6
- web q80 667,992 B f347f7454f7dee3a7ba1a9ab45a0905ea0d529d0b0e0db3cb7afb9531af155d4
- ABSTRACT 411 B b99582c031edc4f21dd47e1fd7459923138b8909fb06b916312db0de98f498d4

## 核查记录
- 8 卡逐张目检：P1 英语正文/简体中文讲解徽章可见、每版页脚配对
  （正文英语 讲解简体中文）+ 第N版/共8版正确；框题/框边在页内，
  无溢出/重叠/压页脚；VOL.9/VOL.10 无断行拆分；CJK 接缝无吃空格/
  负间隙；SC 字形（pdffonts: Noto Sans/Serif CJK SC + Newsreader，
  web 为 Lucerna* 改名子集，emb/sub/uni 全 yes），无豆腐块。
  图与图注相符（悉尼/巨石阵/Rialto 蒙特利尔/1923 温布利/
  Alexandra Palace/约翰逊），出处行齐。
- 文本差分 core→本版：1,375 行中 1,138 行逐字相同（英文冻结），
  237 行讲解层逐行精读：简中原生、无繁体专有字（探针仅里/附/雪/面
  等简繁共用字）、人称全「你」无「您」、限定保留（约 2,490 万、
  练习数据、不是真实的搜索次数）、金句/AND YOU/预告/读者角
  承诺+披露（编辑示例信非读者来信、姓名城市仅提供时刊登）齐。
  加长答案注新增事实（墨尔本/埃德蒙顿/英国无火车/第75届）均
  出自核心正文，无核心外事实、无丢限定。
- 金句 8 条各恰 2 次（正文+P7），出处第1/2/3/3/4/5/6/1版正确；
  星期 date -d 复核：12-21 Mon、22 Tue、25 Fri、26 Sat、27 Sun、
  28 Mon、31 Thu、1-3 Sun、1-5 Tue，与印面一致。
- TO-FILL 7 处与核心逐字同序（T2/T1/T1/T2/T3-T4/T5/T6），
  text 与 pdftotext print 均 7；无答案依赖。
- 150 题编号 1–150 连续无缺重，A2 60/B1 68/B2 22，题型分布与
  KIT 一致；答案与核心 keydiff=[]（p8 compare 复跑）。
- 机械门自跑：occlusion_audit 0 flags（selftest OK）；
  boxtitle 22 titles/242 lines 0 DEFECT/0 OBSERVE/0 marginal；
  spill 36 boxes/151 candidates 0 SPILL；p8 compare CLEAN
  noted 75/150=核心，missing=[] extra=0 uncertain=[] keydiff=[]；
  freeze diff 新增 CJK 1,979（简中讲解层）。
- PDF：print/web 均 8 页 1462.5x2025 pts；pdftotext 两版逐字节
  一致（45,047 B，sha256 527a6c96…）。
- text.md 首行刊名+VOL.9+简中主题；box 标题与核心一致
  （仅 ENGLISH WEEKLY→英语周报）；ABSTRACT 简中单行、无 ASCII
  双引号，含 VOL.9/A2–B2/150 题/真实主题。
- KIT 实测抽核：P8 最小字号 11.25pt（P1–5/P7 11.62、P6 12.75），
  范文 90 词（不计独立破折号），题量/级别/题型数与登记表一致。

## 问题
- 无。未改任何文件（仅本报告），未 insert/commit/push。
