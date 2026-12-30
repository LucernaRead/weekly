FINAL — 2027-w01-ja-zh-cn（VOL.11）独立校对 round 2，整轮零问题（TO-FILL 7 为已裁定设计内桥，不阻塞）。

## 四 SHA 自算复核（与派单/KIT 一致）
- text 38,971B `1848326c40886be3561bbbfce7aaac926a919a437b09ba22e19cbae69d8cc804`（=核心 ja，cmp 逐字节同）
- print 925,848B `085ba2375b2199042f53325413b9ce8b9171e9e65ccb0e8e87390b95f2225298`
- web 1,777,114B `9b3c97cbf652ee39bd361fe59dbae3c488b7f632514e78bcab77fea98d0ec591`
- ABSTRACT 313B `ee445ebe64802e72a503d0bca20caea51dfe8af8aa488d13414975f9e1e13384`（=核心，简体单行、无 ASCII 双引号、VOL.11/A2至B2/150题齐）

## 全文与答案
- text.md 全文逐版精读（P1–P8）：日语拼写/助词/标点无误，无重复词、截断句；讲解层全简体中文，
  词条均带中文释义（译注框+词卡），注释词均真实见于正文；无繁体混入、无他语讲解残留。
- 源文件与核心逐字节同（content12/34/56/7/8.py、assets、8 SVG 全 cmp identical），本版未引入新文本。
- 150 题编号连续 1–150、级别徽章齐；答案键逐题对题面复核全对：含配对 25–28/43–46/141–144、
  判断 61–64/75–78/98–100、P6 图表 88–93（7+2+1=10、8+2=10、成人式 0）、造句 39–42/133–136、
  翻译 137–140 答案键简体中文、对话 145–149、写作 150 范文在 H 区。无答案依赖 TO-FILL。
- 目录/跨版引用（2–8面）、页码 第N版／共8版、P7 金句 8 条逐字摘自本期文章（PHRASE=1×8）均对。
- 日期星期 TZ=Asia/Tokyo date -d 复核：1/4月、5火、6水、7木、8金、9土、10日、11月（成人の日=1月第2月曜）、
  共通テスト 1/16土・17日、追試 1/23土・24日，全对；共通テスト日程/科目/情報17–18時经外部来源复核一致。
- 事实抽核：成年年齢 2022-04-01 降至18歳、对象 2006-04-02–2007-04-01、七草七种、十日戎 宵/本/残り福、
  鏡開き1/11、春高104チーム（52+52）等与正文/图表内部一致，无编造引语。
- TO-FILL 恰 7 处（text.md/print/web grep 均为 7），与 KIT 清单一致，按已裁定保留。

## 机械门（自跑）
- occlusion_audit：selftest OK，0 flags。boxtitle_check：35 titles / 544 body lines / 0 DEFECT。
- p8.py compare --total 150：CLEAN，150/150 noted，missing=[] extra=0 keydiff=[]。
- freeze.py diff --strict-cjk：8 页 +0/−0 字符串，added CJK 0、added Latin 0。
- ja-core-checks：kinsoku 行首标点 []（零）、TO-FILL=7、VOL.11=10、VOL.10=0。
- 双 PDF 均 8 页 1462.5×2025pt；pdftotext print=web 逐字节一致（92,042B，>0，文字层在）。
- pdffonts print+web：Noto Serif/Sans CJK JP + SC 双层嵌入，无 TC/KR 面；web 1.78MB 为 CJK 子集成本（已记 KIT）。

## 8 卡目检
- P1–P8 逐张看：无溢出、重叠、压页脚、豆腐块；图注与图相符（东京塔/御节煮物/清水寺/麦克风，CC0 出处在）。
- 配对徽章可见：P1 顶行「毎週、日本語で　每周一期　日本人が読んでいる日本語を読む」+「日本語版 VOL.11」，
  每页页脚「Lucerna　日语周报 VOL.11　LUCERNA JAPANESE WEEKLY」+ 第N版／共8版；各版栏目条带简体副题。
- P6 条形图 7/2/1 比例与数字一致且标注 10 自治体范围；P8 答案区未侵页脚、中文简析齐。

## 结论
问题数 0。FINAL（TO-FILL 7 按已裁定不阻塞，填数后另走一轮）。未改任何文件、未发布、未 git。
