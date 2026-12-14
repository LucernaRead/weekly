FINAL — 2026-w52-pt-en 独立校对 round 2（fresh 怀疑视角），整轮零问题。

校对员：独立校对（未参与构建）。对象：/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-pt-en/（VOL.9，2026-12-21–27，pt 目标 × en 读者），核心 /home/hatch/workspace/weekly-git/production/2026-w52/core-pt/（round3 FINAL）。先读 SOP 全文、brief-proofreader.md、本版 WEEKLY-KIT/SYNC-LOG/proofread-round1、trend-pt.md、w51-promises.md 葡语条目。只校对，未改任何版文件（机械门与 registry 在 scratch 副本跑：/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-proof-pt-en-r2/），未 insert/commit/push。

## 四 SHA 复算（开工亲算，全符派单与 KIT）

本版：text c71b4de9087780f99c3f0f44a792a5e4209b23f1d9cb321cd2cbfe44dde89a7c 51,149B；print 31c7cc4c2ec04684d9b2bfd3d8e328145ddd83bf6b6548e0d9b23209e0f1b01e 961,901B；web 1371d20cd7ce2c48b955234927be3dcc1b2773747b93db544bca8145d2418494 401,810B；ABSTRACT 35cb35e152014c373af787d80b44ca979ff65ee2be47c6d8272e2c802c98843f 409B。
核心：text 9becced3ab6fad5d721184995cbdb2eb24cf06545864113dd6c4624e951138d0 51,695B；print ee624410e9011675b0d3207d9fcb9e3c23f7cc6589af3fb8f125ff01394d6f06 960,965B；web 19e2a5495686fea6424cc32dfd27bb1aec6be214659307aff836eae4d2f4c1a0 400,870B；ABSTRACT 76ad746eb882d9a8f3d1ba0b51ab599c25804ebe9404e5a8315cf6b9a148725d 407B。

## 逐项核验

1. **葡语核心冻结**：`freeze.py diff`（核心 vs 本版 SVG）p1 +28/−27、p2 +32/−32、p3 +36/−35、p4 +29/−31、p5 +34/−35、p6 +23/−24、p7 +37/−37、p8 +192/−191（计数含重数）；逐条审 removed strings，全部为葡语讲解/家具/图注/答案注原文，无文章、标题、题干、选项、事实框、范文被删改；added CJK 仅 1×U+3000（P1 家具全角空格，与 KIT 所述一致）。text.md 全文通读（1,377 行）+ 与核心 diff 对照，葡语正文一致。
   - 两处曾误译亲核恢复：Q134 key 印 `134. O Natal é na sexta, 25. — subject + verb + time`（key 葡语、注英文；content8.py 同），Q146 注为英文 `Christmas is on Friday, 25.`，无串位；P5 事实框（OS JOVENS EM NÚMEROS）印葡语 `Em Portugal, as aulas voltam na segunda, 4 de janeiro.`（卡面目检 + content56.py 同），Q68 注为英文 `In Portugal, classes return on Monday, 4 January.`。
2. **讲解层全英文原生**：报头家具、页脚/Page n of 8、Note 词表（P2–P6）+ P1 词汇桥、题型/指令桥、P7 三桥、词义、E VOCÊ? 题体（P2–P5）、图注、读者来信披露、P8 答案头与 150 条答案注、ABSTRACT 均为英文，无葡语讲解残留；保留葡语者均为核心层（栏头、题干选项、配对定义右项、易错诊所、金句、预告、范文），与核心/W51 pt-en 口径一致。英文逐句读过，无拼写/语法/数字日期误译（英文注用小数点 44.6%/0.4%，key/题干保留葡语逗号 44,6/0,4，未动 key）。注释词（ceia/panetone/varejo/desfile/luzes/mercado/gratuito/troféu/janela/jornada/dérbi/kit/estreia/animação/ano letivo/virada/aproveitar/probabilidade/acima da média/projeção/acumular 等）均真实出现在正文。
3. **150 答案逐题**：scratch 副本 dump registry 与核心逐题比对——编号 1–150 连续、页/级别全同、**keydiff 为空（150/150 key 逐字节同核心）**；逐题对题面/原文/图表复核答案与英文注，含计算：79+19=98、差 60 点、总概率 100%、Mega 分配 90+5+5=100、panetone 44,6/40,5/10,7、CNC 103,7 与 CNDL/SPC 82,9 不相加、1 em 50.063.860、范文亲数 86 词（80–100 内，Q150 印 `✓ Model text below (86 words)`）。目录页码/级别、跨版引用（Página 2/3、page 7/8）与实际一致。
4. **P8 机械门**：`p8.py extract` noted set 150/150；`p8.py compare` **CLEAN，missing=[] extra=0 uncertain=[] keydiff=[]**（note-set 与核心相等）。
5. **几何/版式门**：`occlusion_audit.py` 自检 OK、**0 flags**（核心 0、NEW vs core 0）；`boxtitle_check.py` 20 titles/219 body lines、0 DEFECT/0 OBSERVE/0 marginal；`spill_sweep.py` 31 boxes、0 SPILL、62 OBSERVE（与核心同数）。
6. **8 卡逐张目检**（p1-capa…p8-avaliacao）：无溢出、重叠、压页脚、图注截断；图片与图注相符（Copacabana CC0、panetone CC0、Gramado Igreja Matriz、Washoe Theater、Nast 1881、Copacabana 1927–1933，出处行保留）；P4 两处 TO-FILL 卡面可见原样；P5 事实框葡语、P8 Q134 葡语 key 卡面确认；P8 答案区末行在页脚线之上、留白充足。
7. **TO-FILL 2 处原样**：print pdftotext grep = 2，与核心/KIT 一致——P4 `[TO-FILL: resultado da final da Copa Intercontinental, 16 de dezembro]`、`[TO-FILL: resultados da Liga Portugal, 21, 22 e 27 de dezembro]`；无练习依赖其结果。属登记待填（截稿后结果），不构成本轮缺陷。
8. **日期星期**：`date -d`（America/Sao_Paulo）亲核——2026-12-21 Monday（夏至/夏季开始）、12-25 Friday（圣诞）、12-26 Saturday、12-31 Thursday、2027-01-01 Friday、2027-01-04 Monday、12-16 Wednesday、12-22 Tuesday、12-27 Sunday，均与印刷一致；文中其余星期（9/16/17/18/29 等）与日历推算一致。事实面与核心 FINAL 一致（核心 round3 已新查来源：17h50 巴西利亚、Mega 11h 1/1、Multishow 五奖、El Niño 100/79/19、Liga 对阵、电影 16/17 日相差一天等），本版英文注未引入新事实或改数。
9. **ABSTRACT**：英文单行、409B、无 ASCII 双引号；含刊名、目标语、真实主题（chinelo 圣诞、夏至周一 21、圣诞周五 25、ceia/panetone、Gramado/Lisboa、Encontro de Natal Copacabana、巴西足球休假/葡萄牙照踢、El Niño、Mega da Virada 超 R$ 1 bilhão）与 150 题 A2–B2、答案第 8 页，事实与正文一致。
10. **PDF 文字层**：print/web 均 8 页、1462.5×2025pt；`pdftotext` 两版各 52,182B **逐字节相同**，`-layout` 各 109,374B 亦逐字节相同；web pdffonts 字体全嵌入（Newsreader/UnifrakturMaguntia/Noto CJK SC）。
11. **承诺兑现**：葡语 VOL.9 承诺在本版兑现（夏季 21 日 17h50、圣诞周五 25、Encontro 26 日 Palco Rio、Réveillon/Mega 作 VOL.10 预告、读者来信为编辑示例+英文披露未编造、Multishow 获奖者 P3 已发）；VOL.8/VOL.10 字样仅披露与预告处，无陈旧期号/泄漏（TODO/FIXME 无）。

## 发现

零问题。无 ambiguity 需协调员裁决。

**裁决：FINAL。** 整轮全量独立校对零问题，可进入发布流程（TO-FILL 2 处按登记在结果产生后填数更正）。
