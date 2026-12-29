FINAL — es-it VOL.11 (2027-w01) 独立校对 round 2，零问题（TO-FILL 11 处按派单不阻 FINAL）

## 范围
读 brief-proofreader.md、SOP 全文、WEEKLY-KIT.md、proofread-round1.md、trend-es.md、w53-promises.md（es 条）。text.md 全文 1,963 行逐版精读（西语核心 + 意语讲解层），150 题答案逐题对题面/原文/图表复核，8 卡逐版目检，机械门自跑（未在版目录跑 run.py，未改任何文件、未发布、未 git）。

## 核查结果
- 四 SHA 复算与派单/KIT 一致：text c93d0d6c1232875bd8c0d08c09e9a386bbbe8a373813e2e2ca7e3358c40ef350 (51,486B)、print 5763680bfeb0d87a9139c1d2c6bf6c990a87c67b437dfdf791022490ba84f549、web d5d4ef743c108ed4b8368f060b19211f06c5dfdaeb9c2eaff75463c01ebac411、ABSTRACT de425714b867a8359d3431a6b48442566fa3c364d365b0b6f79c75ccdca4155b。核心 text be1c71f8238f647d14d6280e35878346d98a4b89a6fa9029b3920a7cbfe05976 复算一致。
- 意语讲解层：拼写/重音/性数/变位/标点全量精读零问题；译注词均真实出现在对应版正文；无汉字残留（text 汉字 0，仅 Marta 示例信冻结的全角括号）、无他语讲解残留；核心西语框（¿SABÍAS QUE…?、HABLAR DE LA SEMANA、PARA SEGUIR 等）为核心层原样。ABSTRACT 意语单行、无 ASCII 双引号，含 cabalgata/roscón/El Niño/saldi/Alcoy/Copa、150 题、A2–B2。
- 150 答案逐题复核零问题：编号 1–150 连续（P8 答案区逐号核对，含 150 ✓ 模型），目录 Pág.2–8 与跨版引用（Página 4/6/8）正确，级别徽章与 KIT 登记（A2 43/B1 79/B2 28）一致。算术复算：200.000−40.000=160.000、20%=32.000、净 168.000；第二奖 75.000−7.000=68.000；37.922/serie、70% 奖池、abrigo precio anterior=64 均对。翻译题 137/138 意语参考答案、139/140 意语题面译西语方向正确；范文 83 词（要求 80–100）复数一致。
- 日期星期 date -d (Europe/Madrid)：2027-01-04 周一至 01-10 周日、01-11 周一、01-14 周四，与正文/目录/日程表一致。事实与 trend-es.md 对照：cabalgata 1-5 18:00 路线、roscón 价格为 12 月快照、El Niño 20€/200.000/37.922/70%/40.000 免税、rebajas 为惯例非公告（per consuetudine/costumbre）、Alcoy 1866/1885、Copa octavos 1-5–1-7 与 Liga J19 1-8–1-11 赛程均符；结果/号码未预写。承诺兑现：cabalgata/Reyes/El Niño/rebajas 正面报道，读者来信为编辑示例+披露顺延 VOL.12，未编造。
- TO-FILL：text 11 处、SVG 11 处，与核心同槽位逐字相同（grep 差分零差异），与 KIT §5 清单一致。
- 机械门自跑：freeze diff 新增 CJK 7 全为 U+3000、新增 Latin 串 446 全为意语讲解/家具（removed 为核心中文讲解与重排分片）；p8 compare CLEAN，core/edition 各 150 noted，missing=[] extra=0 uncertain=[]，keydiff=[137,138] 预期；occlusion_audit 阳性对照 OK、0 flags；boxtitle_check 47 titles/295 body lines、0 DEFECT/0 OBSERVE/0 marginal。pdftotext print/web 各 52,501B 逐字节一致；两 PDF 均 8 页；web pdffonts 全部 emb/sub/uni。
- 8 卡目检：无溢出、重叠、压页脚；图与出处（Velázquez 1619 PD、Alcoy Zarateman CC0、P5 编辑部线描、P7/P8 PD）与图注相符；页脚 Pagina N di 8、徽章 TESTI IN SPAGNOLO / SPIEGAZIONI IN ITALIANO 8 版齐。

## 观察项（非问题，保留）
- P7 Marta 示例信西语正文冻结（含 Pekín 与全角括号），意语披露注在下；P1 目录 Pág.8 级别标 todos；P8 配对题答案注尾字母（如 roscón=dolce dei Re d）为核心排法；¿Y TÚ? 意语为意译问句（时态口语化），不构成错误。
