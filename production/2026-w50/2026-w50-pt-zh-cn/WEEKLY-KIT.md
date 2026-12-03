# WEEKLY-KIT — A Lucerna 葡萄牙语周报 VOL.7（2026-W50，pt-zh-cn）

**刊期：** 2026-W50 — 2026年12月7–13日 · **VOL.7**
**目标语：** 葡萄牙语（巴西） · **读者语言：** 简体中文（大陆读者） · **级别：** A2–B2
**练习：** 150 道（编号 1–150，答案全部在第 8 版）
**结构：** 8 版标准（P1 封面 · P2 生活 · P3 文化 · P4 体育 · P5 年轻人 · P6 深度 · P7 语言 · P8 测评 + 答案）
**目录：** `production/2026-w50/2026-w50-pt-zh-cn/` · **扩散版**——由 core-pt（`production/2026-w50/core-pt/`，proofread-round2 零问题定稿版）转换。不 commit、不 push、不跑 insert.py（入仓由协调员统一做）。

## 1. 规格（SOP §1/§1.1）

- 版面 1950×2700 px；新闻纸 `#fbfaf6`；书绿 `#37402f`；橄榄绿 `#46581f`。
- 刊名：**A Lucerna**（UnifrakturMaguntia）。
- 页脚：`A Lucerna　葡萄牙语周报 VOL.7　正文葡萄牙语　讲解简体中文` + `第{n}版／共8版`。
- 译注前缀：`译注｜`。
- P8：答案分隔符 `— 第 {n} 页 —`；答案字号 13.5 SVG 单位 = **实测 10.125 pt**（PyMuPDF，web PDF 第 8 页；最小 10.125，最大 34.5）。SOP §1.1 让步顺序：目标 11.25 pt → 让步下限 9.75 pt；10.125 pt 在让步范围内（与核心版相同，W47/W48/W49 同一基准）。未用 `p8_keys_small`。
- ex.150 范文：**85 词**（80–100 区间；严格计数，不含孤立破折号）。
- 字体：简体中文 **Noto Serif/Sans CJK SC**（SOP §1.1，按字形选；svglib 保持 SC 不变）。拉丁正文 Newsreader。
- 无双层外框；无国际政治；无交互元素。

## 2. 各版内容（核心冻结，讲解层译为简体中文）

核心层（葡萄牙语正文、标题、练习题面、题号、答案键）与 core-pt 完全相同。讲解层以简体中文原生撰写：定义、语法讲解、练习说明、全部答案简析、图注、页眉页脚。P7 语法正文三段（a/b/c para）是核心教学文本，保留葡萄牙语（W49 先例）。

### P1 — 封面（ex. 1–10）
- 头条（去空格 34 字，≤56）：`Grêmio × Palmeiras: a final em jogo único`。
- 副题：`葡萄牙语周报　VOL.7　A FINAL DA COPA　A LIBERTADORES　A RODADA 38`（34pt）。
- 徽章：`葡萄牙语正文　简体中文讲解 — 为简体中文读者编写的版本`。
- 顶带：`TODA SEMANA EM PORTUGUÊS　每周一期　葡萄牙语正文与简体中文讲解`。
- 内容：巴西杯决赛（12 月 6 日周日 16 时，马内·加林查，史上首次单场决赛；TO-FILL A）· 解放者杯回顾（帕尔梅拉斯 1×0 大学生队，索萨下半场 52 分钟——CONMEBOL/Opta：全场 52 分钟，下半场 7 分钟；第四冠 1999/2020/2021/2026）· 第 38 轮（12 月 2 日周三 21 时 30 分；弗拉门戈夺冠 81 分，第 10 冠；TO-FILL B）· Fuvest 第二阶段 + Unesp + 伊比拉普埃拉圣诞树。
- 栏目：`A SEMANA EM NÚMEROS`（1–0 / 81 / 57 / 1.741）· `A SEMANA, DIA A DIA`（12 月 7–13 日）· `NESTA EDIÇÃO　本期目录` · `A PALAVRA DA SEMANA «a taça»` · `A SEMANA EM DOIS TEMPOS` · `EM POUCAS PALAVRAS　快讯` · `QUIZ RELÂMPAGO　闪电问答`（7–10）。
- 图片：马内·加林查体育场（Luis Dantas，PD）+ 简体中文图注与来源。

### P2 — 生活（ex. 11–28）
- 标题：`A segunda parcela do 13º: o dinheiro de dezembro`。
- 栏目副题：`NÍVEL A2 · A segunda parcela do 13º　12 月发第二笔 13 薪`。
- `E VOCÊ?　说说你自己` 框：葡萄牙语提问保留 + 简体中文提问行（`第二笔 13 薪你打算怎么花？写两句寄来。`）。
- 译注框：`译注｜parcela — 付款的一部分 · desconto — 从工资里扣掉的钱 · feriado — 不用上班的日子 · recesso — 学校放假 · verão — 一年中最热的季节。`

### P3 — 文化（ex. 29–46）
- 标题：`A árvore do Ibirapuera acendeu`。
- 栏目副题：`A2 → B1 · A árvore do Ibirapuera acendeu　伊比拉普埃拉圣诞树亮了`。
- 图片：格拉德·范·洪特霍斯特《朝拜圣婴》（1619–1620 年）+ 简体中文图注与来源。
- `E VOCÊ?` 框 + 简体中文提问行（`十二月里你的光是什么？写两句寄来。`）。
- 译注：`译注｜árvore — 装饰过的圣诞树 · vela — 将临期的光 · acender — 把灯点亮 · estreia — 一部电影的首次上映 · inventa — 创造出新东西。`

### P4 — 体育（ex. 47–64）
- 标题：`Quarta, 2: dez jogos, uma taça e duas vagas no Z-4`。
- 栏目副题：`NÍVEL B1 · A rodada 38 e a Fórmula 1　第 38 轮和 F1`。
- `A SEMANA DO FUTEBOL　足球这一周` 赛程表（TO-FILL B/C，4 行待填）。
- `E VOCÊ?` 框 + 简体中文提问行（`谁会降级？写两句寄来。`）。
- 译注：`译注｜cair — 掉到乙级 · rebaixamento — 降到乙级 · rodada — 联赛一周的比赛 · piloto — 开 F1 赛车的人 · taça — 冠军奖杯。`

### P5 — 年轻人（ex. 65–82）
- 标题：`Fuvest: a segunda fase é no domingo e na segunda`。
- 栏目副题：`NÍVEL B1 · A Fuvest e a CCXP　Fuvest 与 CCXP`。
- 图片：图书馆里的学生（Gary Todd，CC0）+ 简体中文图注与来源。
- `E VOCÊ?` 框 + 简体中文提问行（`周日你去考 Fuvest，还是去 CCXP？写两句寄来。`）。
- 译注：`译注｜vestibular — 大学入学考试 · redação — 议论文 · convocado — 被叫去参加下一阶段的考生 · vaga — 大学名额 · chamada — 录取名单。`

### P6 — 深度（ex. 83–100）
- 标题：`O mínimo de 2027: de R$ 1.621 a R$ 1.741`。
- 栏目副题：`NÍVEL B2 · O mínimo de 2027, em números　2027 年最低工资，数字说话`。
- 图表：2026 年 R$ 1.621 / 2027 年 R$ 1.741 柱状图（标签遮挡 0%）。
- 译注：`译注｜mínimo — 法律允许的最低工资 · previsão — 预期的数字，还不是官方数字 · decreto — 政府的正式命令 · reajuste — 工资上调 · inflação — 物价普遍上涨。`

### P7 — 语言（ex. 101–112）
- 标题：`Três níveis, três ferramentas　三个级别，三件工具`。
- 三栏语法：A2 `O 13º E AS DATAS` · B1 `O PRETÉRITO PERFEITO` · B2 `O FUTURO DO SUBJUNTIVO`——正文葡萄牙语保留，过渡句与练习说明译为简体中文。
- `ERROS COMUNS　常见错误`、`A PALAVRA　本周生词`、`FRASES DA SEMANA　本周金句（逐字摘自本期文章）`——引文 8 条，各附简体中文讲解 + `(Página n)` 标注。
- `CARTAS DOS LEITORES`：葡萄牙语范文 + 葡萄牙语编辑部说明原文保留；示例标签与读者说明译为简体中文（`编辑部示例，非真实来信。真实来信请寄编辑部，下期见！` / `编辑部说明：上期（VOL.6）承诺的真实来信与最佳作文截稿时未收到，本期仍刊示例，顺延至下期（VOL.8）。`）。

### P8 — 测评 + 答案（ex. 113–150）
- 栏目副题：`A grande prova da semana + todas as respostas　本周大考与全部答案`。
- 练习 113–150（A–H 组）+ `RESPOSTAS　参考答案 — 按版面分段排列，找到题号即可`——答案分隔符 `— 第 {n} 页 —`，每题一句简析（✓ 标记的是开放题）。
- ex.150 写作 + 范文 85 词（`Texto modelo: ` 前缀与正文葡萄牙语保留）。
- 图片：圣保罗三月二十五日街，安东尼奥·费里尼奥绘（1894 年）+ 简体中文图注与来源。

## 3. 实测（2026-11-30）

- `run.py`：TOTAL **150**（A2 48 / B1 71 / B2 31；各版 10/18/18/18/18/18/12/38）。FLOW OVERFLOW 0，HEAD TOO WIDE 0。P8 练习结束 y=859.4（三栏），P8 图片结束 ~1219.0，P8 答案结束 y=2413（底边 2560）。范文 85 词。
- print PDF `A-Lucerna-VOL7.pdf`：**15,370,112 B**，2026-11-30 21:20 UTC，SHA-256 `82101c28fbeaddc16dab87a2ac11d1adac573dafa49480e381f05cf2f578962f`。web PDF `2026-w50-pt-zh-cn.web.pdf`：**1,415,084 B**，2026-11-30 21:22 UTC，SHA-256 `fa7775f09856cdd2dc32ae994bb41303ac31144d46d168d6c6233716a5587dc9`。各 8 页。（fix1 重渲染；初版 16:43 尺寸 15,370,738 / 1,415,589 B 已作废。）
- 8 张 cards PNG（1950×2700）：2026-11-30 21:19–21:20 UTC。
- `.text.md`：35,063 B，865 行（从源码导出，非 PDF 反提）；fix1 补 `## Answers` 附录，150 题答案键与 P8 SVG 逐键核对 150/150 一致（1–149 零差异，150 为写作题注）。**fix2（2026-12-01 02:53 UTC，见 `FIX2-LOG.md`）：修共享导出工具后重生成，36,097 B，897 行（+32 行、−0 行，纯新增）：M6 全部恢复——5 条图注 + 出处、配对词 `a taça`（P4 B）/`a taça` + `a vela`（P8 F）、金句页码 `(Página 1)`/`(Página 3)` 各 1 处、`O TETRA` 小标题；SHA-256 `08e1adfb938ac777f19f8ec79a03e4bde4eb01d2ae06cbbb3122c84988cd6372`。印刷成品未动。**
- print/web 词数（各版）：856/837/751/872/905/826/692/1745——两侧相同，全文 multiset 相同。
- TO-FILL 标记：print·web PDF 文本中各 **12 处**（与源码 12 处一致）。
- P8 最小字号：**10.125 pt**（PyMuPDF，第 8 页；4731 字。与核心版相同）。

## 4. 门禁（2026-11-30 执行）

- `gates.py`（核心 gates 按简体中文家具适配：页脚 `A Lucerna　葡萄牙语周报 VOL.7…` + `第{n}版／共8版`，顶带标记 `葡萄牙语`，P7 引文标记 ZH-CN，读者角增加 PT 范文·PT 说明原文 + 读者标签·读者说明检查）：**17/17 PASS**（P1 顶带间隙 PIL 278.1px；同基线墨水碰撞 0；页面框侵入 0；P6 图表标签遮挡 0%；术语 25 条全部在渲染中存活；P7 引文 8 条各出现 2 次 + 页码标签 + 简体中文讲解；读者角 5/5；图片+来源 5/5）。
- `p8.py compare`（与核心版比对）：**CLEAN**，150/150 noted，missing=[] extra=0 uncertain=[]；keydiff=[]——fix1 M1 后 ex.46 答案键已为葡语句子 `O Natal é na sexta, 25 de dezembro.`，与核心一致（初版 keydiff=[46] 已作废）。
- `occlusion_audit.py`：**0 flags**。
- `freeze.py baseline`（核心完整性）：**8/8**（重建 SHA-256 一致，核心 SVG 无改动）。
- `freeze.py diff`（与核心版比对，adjudicate_freeze.py 裁定）：各版新增字符串 +161/+155/+188/+158/+188/+123/+304/+1563；新增 CJK 字符 2929 个全部在表/家具/核心范围内；删除与新增的渲染字符串全部可用源码讲解清单解释。**PASS**。fix1 后重跑（2026-11-30 23:19 UTC）：新增 CJK 2937，exit 0。
- `check_edition.py`（源码 AST 字面量差分）：删除 456 个、新增 475 个字面量全部在讲解清单内；全部 CJK 字符在表/家具/核心范围内；简体版未发现繁体专用字。**PASS**。
- `check_final50.py`：各 8 页，各版词数相同，multiset 相同，TO-FILL 12/12，P8 最小 10.125 pt。**PASS**。fix1 后重跑（2026-11-30 23:19 UTC）：词数 856/837/751/872/905/826/692/1745。
- 危险的 3 条 SEG 键验证（渲染文本 joined 检查）：`O Natal é na sexta…`——P3 正文保留；P8 答案键现为葡语句子（fix1 M1，与核心一致）；`Beatriz mora em Belo Horizonte.`——P8 故事段落保留，仅答案键翻译；`As aulas voltam em 11 de fevereiro de 2027.`——P2 正文（小写 `as aulas…`）保留，仅 P8 答案键翻译。
- 简繁独立核实：简体版源码字面量中无繁体专用字（配对表检查 0 个）；繁体版另行核实（见其 KIT）。两版讲解层各自原生撰写，绝非转码：片名《复仇者联盟：毁灭日》/《復仇者聯盟：末日浩劫》、球队名 帕尔梅拉斯/帕梅拉斯、弗拉门戈/佛朗明哥、十二月/十二月、周日/週日、盃/杯等用语各自按本地习惯。
- **fix2 门禁只读重跑（2026-12-01，见 `FIX2-LOG.md` §3，日志在 `scratch-pt-zh-fix2/`）：** gates 17/17、p8 CLEAN（150/150，keydiff=[]）、occlusion 0、freeze baseline 8/8、freeze diff exit 0（新增 CJK 2937）、print/web 文本逐字相同（各 102,679 B，8 页，TO-FILL 12/12）、P8 最小 10.125 pt、溢出扫查 0 flags。印刷成品未动（print/web SHA 与 §3 一致）。

## 5. 来源

- 核心版 `production/2026-w50/core-pt/`（proofread-round2 零问题；事实、数字、日期见核心 KIT §5）。
- 讲解层：面向大陆读者的简体中文原生撰写（翻译表 `scratch-pt-fanout-C/tables_zh_cn.py`：SEG 193 键、TYP/INSTR、EVOUS_EXTRA、DISC_READER；家具 `furniture.py`）。W49 pt-zh-cn 版为结构先例，但 W50 核心讲解层是葡萄牙语，W49 的中文→中文转换未复用，全部从葡萄牙语直接新写。**繁体版是独立原生撰写，不是本版转码。**
- 图片 5 张：与核心版相同（PD/CC0；来源为 Wikimedia Commons Artist 字段）。

## 6. 复现

```bash
# 转换（在 core-pt 副本上应用；脚本位于 scratch-pt-fanout-C/）
tools/venv/bin/python transform50.py production/2026-w50/2026-w50-pt-zh-cn zh-cn
tools/venv/bin/python make_gates50.py production/2026-w50/2026-w50-pt-zh-cn zh-cn
tools/venv/bin/python check_edition.py production/2026-w50/2026-w50-pt-zh-cn zh-cn
# 构建（在版面目录内）
tools/venv/bin/python run.py            # TOTAL 150
tools/venv/bin/python gates.py          # 17/17
# p8 / occlusion / freeze（在 repo 根目录）
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w50/core-pt/svg/p8-avaliacao.svg --edition-p8 production/2026-w50/2026-w50-pt-zh-cn/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w50/2026-w50-pt-zh-cn/svg
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-pt/svg --edition-svg production/2026-w50/2026-w50-pt-zh-cn/svg
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w50/core-pt --core-svg production/2026-w50/core-pt/svg --out <scratch>
# 渲染（共享锁 hidden_files/w50/render.lock.d；先确认内存 ≥500 MB）
#   render_one.sh 2026-w50-pt-zh-cn  — noclobber 取锁，render.py + webpdf.py，核验后释放
tools/venv/bin/python check_final50.py production/2026-w50/2026-w50-pt-zh-cn 2026-w50-pt-zh-cn
# .text.md（core-ko textmd.py，从源码导出）
tools/venv/bin/python production/2026-w50/core-ko/textmd.py production/2026-w50/2026-w50-pt-zh-cn 2026-w50-pt-zh-cn production/2026-w50/2026-w50-pt-zh-cn/2026-w50-pt-zh-cn.text.md "A Lucerna 葡萄牙语周报 VOL.7（2026-W50，2026年12月7–13日）"
```

## 7. 校对记录（制作方自查，SOP §8.1）

- 转换脚本 `transform50.py`，193 个 SEG 键全部命中（未命中 0 个）。TYP/INSTR 按位置应用（`Complete` 同时是 typ 与 instr，禁止全局替换）。
- 源码 AST 字面量差分、CJK 字符、简繁互查、危险 3 句验证（见 §4）。
- 8 张 cards 目检（简体版 P1/P7/P8 直接看过；P2–P6 与韩语版同版式，韩语版 8 张全看过，且本版 gates·occlusion 全过）：无溢出、重叠、孤标题；简体中文讲解、图注、页脚正常渲染；P7 读者角（PT 范文 + PT 说明 + 简体中文标签·说明）正常；P8 答案分隔符、简体中文简析、范文正常。
- **译注分隔符修正（2026-11-30）：** 简繁两版初版 gates 中 `gloss headwords survive in render` 一项 FAIL（25 条全缺）。原因：译注值用无空格 `——` 连接葡语词头与中文释义（`parcela——付款的一部分`），gate 取 `split()[0]` 得到整串，在渲染文本（D5 分 run 后带空格）中查不到。修正：5 条 gloss 值改用核心版同款带空格形式 ` — `（`parcela — 付款的一部分 · …`）。其余 `——`（说明句、图注等非 gloss 字符串）未动。重建后 gates 17/17。
- **校对员判断请求事项（供下一轮独立校对）：**(1) 图注 5 条译为简体中文——brief 明确把图注列入讲解层故译，但 W49 先例是图注保留葡萄牙语。(2) P7 语法正文三段保留葡萄牙语（W49 先例）。
- **渲染锁超时（2026-11-30）：** 简体版首次渲染等待 20 分钟超时（锁主 zh-tw-fix2，16:17:40Z 获得）。超时路径未删锁（新版释放逻辑：未持有则不删，已验证）。重试后成功（16:43 UTC）。
- **fix1（2026-11-30，见 `scratch-pt-zh-fix1/FIX1-LOG.md`）：** 独立校对 round1 的 M1–M5 + m1–m6 全部修复并重渲染（print 21:20 UTC、web 21:22 UTC）：M1 ex.46 答案键补葡语句子；M2 亨德里克→格拉德；M3 8 处 P8 简析补译；M5 `.text.md` 补 `## Answers` 附录（150 条，与 P8 SVG 逐键一致）；m1 孤儿句号 0 行；m2 `1,741`；m3 crase→缩合符；m4/m5 措辞。**P5 数字框按协调员 18:33 裁定恢复三行葡语原句**（与 core-pt `content56.py:34–36` 逐字节一致；round1 M4 要求的“补译第 1 行”是错的，未执行；fix1a 中间渲染的错译版已作废）。fix1 后门禁重跑：gates 17/17、p8 CLEAN（keydiff=[]）、occlusion 0、freeze baseline 8/8、print/web 文本逐字相同、TO-FILL 12/12、P8 最小 10.125 pt。
- **fix2（2026-12-01，见 `FIX2-LOG.md`）：** 独立校对 round2 的 M6（`.text.md` 导出丢内容）修复并由修复方重生成 `.text.md`（02:53 UTC，36,097 B，897 行，+32 行/−0 行）：5 条图注 + 出处、配对词 `a taça`（P4 B）/`a taça` + `a vela`（P8 F）、金句页码 `(Página 1)`/`(Página 3)` 各 1 处、`O TETRA` 小标题全部恢复；本收尾独立重跑 verify_fix2.py（ALL PASS）与全部标准门禁（gates 17/17、p8 CLEAN、occlusion 0、freeze 8/8、print/web 一致、P8 最小 10.125 pt、溢出 0）。印刷成品未动，未重渲染。
- **独立校对（SOP §8.4）尚未进行**——由协调员安排，本制作方不自行宣布完成。

## 8. TO-FILL — 待填项（7 项，与核心版相同）

| # | 项目 | 填入来源 | 位置 |
|---|---|---|---|
| A | 巴西杯决赛结果（比分 + 进球者） | ge.globo.com / CBF，12 月 6 日周日 | P1 §2；P1 quiz 8（答案）；P4 表；P8 120 |
| B | 第 38 轮结果 + 冠军颁奖 + 最后两支降级队 | ge.globo.com，12 月 2 日周三 21 时 30 分 | P1 §4；P4 正文 + 表；P8 47 |
| C | 阿布扎比大奖赛冠军 + Bortoleto/Câmara 名次 + 车队第 7 名 Haas×Audi | F1 官方，12 月 6 日周日 10 时 | P4 正文 + 表 |
| D | Fuvest 第二阶段作文题 | Fuvest，12 月 6 日周日 18 时公布 | P5 正文 |
| E | Unesp 第一阶段结果 + 第二阶段考场 | Unesp，12 月 7 日周一 | P1 日历；P5 正文 |
| F | Spotify Wrapped 2026 日期，**仅当 Spotify 宣布时** | Spotify 官方（媒体猜 12 月 2 日周三——只是猜测） | P5 正文；P8 69/125 |
| G | CCXP26 闭幕亮点 | CCXP26 官方，12 月 6 日周日 | P5 正文 |

**不预写比分。** 填数轮按来源填写后重跑 `run.py` + 门禁。
