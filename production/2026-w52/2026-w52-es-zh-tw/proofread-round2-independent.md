# proofread-round2-independent — 2026-w52-es-zh-tw（VOL.9）

**Verdict: NOT FINAL**（1 组 4 处 CJK kinsoku 标点行首，见下；其余全轮零问题）

## 问题（逐条，卡面目检 + SVG 行首 x 坐标复核）
1. P3 ¿Y TÚ? 繁中第二行以「？」起行：「你和誰合買一張 décimo（十分之一份額）／？25日去聖誕市集…」。
2. P5 PARA SEGUIR 繁中第二行以「、」起行：「…列禮物清單（新的／、二手的、分享的各一）…」。
3. P7 A2 EL FUTURO SIMPLE 繁中注第二行以「；」起行：「未來式：動詞原形＋…／；tener→tendré，haber→habrá。」。
4. P7 CARTAS DE LOS LECTORES 繁中第二行以「，」起行：「截稿時未收到真實來信，本期刊登範例信／，承諾順延至 VOL.10…」。
修法：调断行使标点随前行（或改写缩短），重渲后整轮复校；西语冻结正文不动。

## 四 SHA 复算（与派单/KIT 一致）
- text `a4662aff…e749` 54,225 B；print `a59a8588…45f5` 2,527,382 B
- web q80 `bda1d0b3…b09c` 859,581 B；ABSTRACT `83901814…440` 358 B（繁中单行、无 ASCII 双引号、含刊名/VOL.9/A2–B2/150 题/刊期）

## 已核无误（整轮复验，非只查前轮 4 组）
- 前轮修复到位：décimo 全版限定（P1 奖项/P3 合買/P7 金句两条/P8 答案 3/4/86–88/96/126/127/131/145/146 均「每張/一張 décimo（十分之一份額）」类表述，裸「每張彩票」0 处）；And-you P2–P5 均「用西班牙語寫兩句」，P2 含第7頁「讀者來信」刊登承诺；P3 PARA SEGUIR 含「三個詞寫下來，寄給編輯部」；presidir P6 程序框「第一輪當選主席需要176票」与 P7 金句一致。
- 核心冻结：El Gordo 2026-12-22、新 Cortes 2026-12-23 构成、29-N 宣告未完成且未印官方席位（P6 明示）；TO-FILL 10 处与 core-es 逐字同（含 P4 裸 [TO-FILL]）；日期星期 date -d 全核（12-21 周一至 12-27 周日、12-28/31、1-5/6、2027-3-22）。
- 繁中讲解层台湾用语原生、person 全版「你」（无「您」）、简体专用字扫描 0 命中；译注词均真出正文；150 题编号连续（A2 48/B1 74/B2 28）、答案逐题复核（含 328,000/108,000/176=350 多数/70-30）、范文 89 词在 80–100 内；来信披露完整（Marta 编辑示例+截稿无真实来信+承诺顺延 VOL.10+下期预告 VOL.10 不断行）。
- text.md 首行含刊名/VOL.9/主题，8 版标题与框题齐全，header 导出 stub 均为繁中（含填空/造句/改寫/翻譯/判斷/寫作标签）。
- 机械门自跑：occlusion 0 flags（阳性对照 OK）；boxtitle 47/492 0 DEFECT；spill 38 框 0 SPILL；style 徽章 138（A2 42/B1 71/B2 25）错配 0、P8 最小字 10.12pt；pdf_edge_scan 8 页 0 TOUCH/NEAR；p8 compare CLEAN、missing=[]、extra=0、keydiff=[137,138]；freeze diff 新增 CJK 1,357、新增 Latin 36 串为讲解层引词/答案前缀，正文冻结（与 KIT 计数一致）。
- 两 PDF 均 8 页；pdftotext print/web 各 54,542 B 逐字节一致；pdffonts 双层 TC（Noto Serif/Sans CJK TC + Newsreader + UnifrakturMaguntia，web 为 Lucerna*TC 子集），无 SC 面；web q80 压图 diff KIT 记 worst 0.000150 ≤0.0005（fat 版不在版目录，未能独立复算）。
- 8 卡逐张目检：徽章/页脚配对「正文西班牙語　講解繁體中文」+「第{n}頁／共8頁」逐页齐，无溢出/重叠/压图压页脚，图片与出处齐（线描均标注非照片），VOL.9/VOL.10 无断行，右缘无触边、CJK↔Latin 交界无墨迹重叠；唯上列 4 处标点行首。

修复 1–4 后整期重渲染，再做一轮全量独立校对。未 insert/commit/push。
