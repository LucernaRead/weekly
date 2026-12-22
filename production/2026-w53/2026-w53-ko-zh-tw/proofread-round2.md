# FINAL — W53 ko-zh-tw（韓語×繁體 VOL.10）独立校对 round 2

问题数：0。怀疑视角全量核渲染成品：通读 .text.md 全文 1,143 行、
8 卡逐版看图、150 答案对题面/正文/图表复核；未改任何源文件、
未发布、未在版目录跑 run.py。

## 四 SHA 复算（与 KIT/派单一致）

- text 40,192 B `da28aaa916ef7763a923a87e432ba9f9e87d5f7fbc3e2c4f1dc39e76216688cc`
- print 866,595 B `f2a9c15acb7ffc9670b06a9abc3733e2afa8bfa5855f9096f89a7e42965bdbad`
- web 758,542 B `9a540296d4f490e05e99eb80ca5e43b75dfc38f6db5f4e4366c624ce82bd8b50`
- ABSTRACT 342 B `b7ed22cc7381c104c5483e10cef16eeddd144e64b4419165cb58b68f52be404e`

## 逐项核验

- **韩语冻结**：逐页 Hangul 多重集与 core-ko 对比 P1–P7 差集全空；
  P8 仅 −안/내（Q111 答案注 안내→「官方說明用『-회』」，讲解层）。
  freeze.py diff rc 0，added Latin 0，added CJK 853（繁體讲解层）。
- **讲解层繁體台灣用法**：OpenCC s2t 逐字探针（core 对照组正常
  触发 100+ 简体字）本版仅 台（舞台/電視台）、占（占比）、
  吃（吃年糕湯）、庄（正官庄专名）——皆繁體正字/专名，无简体残留；
  ABSTRACT 探针 {}。逐字字体普查：Han 2,266 字全 TC 面
  （Sans TC 2,255 + Serif TC 11，含 Q140 题干），非 TC = 0；
  Hangul 9,733 全 KR 面，非 KR = 0。pdffonts print/web 仅
  KR + TC 面（+Newsreader/UnifrakturMaguntia），SC/JP = 0。
  台湾用法目检：手帳、倒數、煙火、螢幕、計畫、報導、最低工資、
  年終結算、觀賽派對、安全帽等，无大陆词残留、无他语讲解。
- **来源限定半句**（P8 印刷注实测）：Q90/91/95/127「疑似患者
  每1,000名門診患者…人」分母齐；Q72「直播觀影票價59,000韓元，
  據公告」、Q78「票價132,000韓元起，據公告」；Q69「阿爾法羊
  是作者們的展望」；P6 图题「跨年預計人潮（행정안전부 공식
  예상）」部会归属在图题内。奖项结果未预写（TO-FILL 携带）。
- **P8**：p8.py compare CLEAN，note-set 150/150，missing=[]、
  extra=0、uncertain=[]，keydiff 仅 [137,138,139]（翻译题
  繁體键，逐条对题面正确；Q140 韩语键正确）。数字复算：
  图表 21−11.5=9.5、21+11.5+10.5=43；工资 10,700−10,320=380；
  流感 48.6/20.1/1,580 与正文一致。编号 1–150 连续，徽章与
  目录跨版引用（答案见第8页、TOC 2–8면级别）一致。
- **.text.md**：内部语义 grep 全 0（serif/sans/色值/字体名/
  saved/exercises so far/TOTAL/MODEL/flow[/wrap/SOP/proofread/
  lint/scratch/TODO/placeholder/registry/freeze/occlusion/
  cover/簡體/简体；仅标准 Slug 导出行含 w53，与已发版式同）；
  题干齐（150 题题面全在）、本期目錄齐、本週金句 8 条逐字
  摘自本期文章且带页源（check_core phrases 8/8 verbatim，
  orphan 0；check_gloss gloss fails 0）。假名 0、西里尔 0。
- **kinsoku**：8 卡目检繁體行首禁字 = 0；韩文选项行首「·」
  （P4 Q51、P5 Q67 等）与 core 逐字同位，属冻结韩语，不计。
- **ABSTRACT**：繁體单行、无 ASCII 双引号；刊名 Lucerna 韓語
  週報 VOL.10、韓語、A2至B2分級、共150題、學韓語齐，事实
  （33下、艮絕岬7點31分、三天連休、六檔含37組、籃球場迎
  新年、10,700韓元、國民年金10%）与正文一致。框架为
  「A2至B2分級共150題，學韓語就讀真實的韓國」——与 core-ko
  已 FINAL 的摘要框架同型，非「以本週話題為素材的150道練習」
  字面句式；要素齐全、无禁用表述，裁定不构成缺陷（供协调员
  知悉此字面差异）。
- **几何**：occlusion_audit 0 flags（selftest 六类全触发，
  NEW vs core 0）；boxtitle_check 77 titles / 1,144 body
  lines，0 DEFECT / 0 OBSERVE / 0 marginal。8 卡无溢出/重叠/
  压页脚/豆腐块，图注与图相符（P1 东海日出 CC0、P2 DDP CC0、
  P3 演出观众 CC0、P4 Siena 球场 Public domain、P7 1893
  Montreal 冰场 Public domain、P8 龙平滑雪 CC0），页脚
  「正文韓語 講解繁體中文」配对每页可见。
- **TO-FILL**：14 原样携带，text/print/web 各 14（12-31×7、
  12-29×2、12-24/25/26/30 与 2027-01-01 各 1），与 KIT 清单
  一一对应；读者园地承诺顺延 VOL.11 已披露。
- **日期星期**：`TZ='Asia/Seoul' date -d` 复核 16 个日期
  （12-24 Thu 至 2027-02-07 Sun），与印刷全对。
- **PDF**：各 8 页 1462.5×2025 pt；pdftotext print = web
  逐字节相同（50,429 B）。

结论：FINAL，整轮零问题。
