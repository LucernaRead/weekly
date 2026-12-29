FINAL — 2027-w01-nl-ja round 3 独立校对（修复后全轮重校）：整轮零问题
重点复核（round2 唯一缺陷类，cards PNG CJK↔Latin/数字交界 D2）：
- P8 点名 8 处原生像素裁图逐处目检，全部已有清晰间隙、无字形重叠：
  49 フェイエノールト対 PSV、50 日曜日に Gemert、51 各部門 3 枠、
  61 全国選手権も Thialf、64 決勝は 1月3日、89 月最大 140 ユーロ、
  128 自己負担額は 400 ユーロ、133 動詞は 2 番目。
- 全册同类扫查：SVG 相邻 run 交界 498 处（CJK→Latin/数字 209 处，
  按 card pitch=round(size) 算 advance 间隙最小约 2.0px、墨迹间隙更大；
  run 内 CJK+Latin 混排 0 处）；8 张 cards（1950×2700）逐版全图目检 +
  P1 数字框/P4 gloss/P6 gloss/P7 PAS OP 密集交界原生裁图，均无重叠、
  无吃空格、无溢出/压页脚/截断；kinsoku 无行首闭标点。
- 修复副产物：P4 gloss de winterstop 冬休み（原 冬の中断）3 行入框，
  语义正确；荷语核心层未动（核心 text SHA 见下）。
四 SHA 自算与派单/KIT/FIX-LOG 一致：
- text 84d776c27ab93c5a86f6eed6c0b36a538d2ea9dc27e67758ba4b3014cabb3838 / 53,513 B
- print 629c099edaa62d76113a0e5d5093548184c5d1f66e32b4fae2b2704308bad056 / 1,068,346 B
- web 5e998dba610fbd897059184e41a000a8f740c7ee3e85b3da208ce288b931b110 / 907,823 B
- ABSTRACT a30ef1ebdd2284c981eb6e70e26f67dbae3bff0b55e1582d3005a2fdfbac1a10 / 654 B
- 核心 nl text 6de5e3af08aeb7beab07b16c9bf789f1cb7360fce7db798bd8f640a2ee41b7ee 一致。
其余全量核查零问题：
- TO-FILL 9 处（text/print/web 各 9），设计内不阻塞，无答案依赖之。
- 全文 P1–P8 精读：荷语拼写/配合/标点无误；解説全日語、无他语残留，
  注词（wekker/voornemen/ster/kroon/boon/gracht/Mol/saboteren/
  minimumloon/winterstop 等）均真实见于正文；徽章配对
  （オランダ語テキスト・日本語解説）与页脚每页可见，VOL.11、
  目录页码/级别/跨版引用一致；图注与图相符、出处 CC0/公版行齐。
- 答案 1–150 逐题复核：编号连续；计算 45=11、46=6,5、
  19 歳 10h=114,70（旧 8,99×10=89,90）、15,29×75%=11,47、
  ×87,5%=13,38、×62,5%=9,56，范文 81 語（80–100 内）均对；
  137/138 日译、139/140 荷译、141–144 配对均对。
- 事实新查（不信 KIT）：Serious Request 18.647.121（NPO 3FM 官方页）；
  最低賃金 15,29/13,38/11,47・75%・旧 14,99、自己負担 385→400、
  手当 140、169 为 raming——搜索源均吻合。星期 date -d
  Europe/Amsterdam：2027-01-04 Mon、06 Wed、08 Fri、09 Sat、
  10 Sun、17/31 Sun，2026-12-24 Thu、27 Sun，均与正文一致。
- 机械门自跑：occlusion_audit 0 flags（selftest OK）；boxtitle
  25 题/341 行 0 DEFECT/0 OBSERVE；spill_sweep 26 框 0 SPILL
  （77 OBSERVE）；p8 compare CLEAN 150/150 missing=[] extra=0
  keydiff=[137,138]（日译题，预期）；freeze added CJK 2,978
  （日語解説层）、added Latin 59 串（CJK 交界重排碎片）；
  pdftotext print=web 54,472 B 逐字节同；双 PDF 8 页
  1462.5×2025 pt；pdffonts 仅 CJK JP 面（无 SC/TC/KR）emb/sub/uni 全 yes。
- ABSTRACT 日語单行、无 ASCII 双引号，主题/150 問/A2–B2/VOL.11 齐。
结论：FINAL。未改任何文件（除本报告），未发布，未 git。
