# 独立校对报告（修复后第二轮）— W49 es-ko（西语目标 × 韩语读者）

结论：**PASS**（零缺陷）。按 SOP §8.4 修复后从头全量再校一轮，不抽样：
**8 版 cards 全部逐版目视、150 题全部逐题核键与简析**。只读校对，
未改版目录任何文件、未 insert、未推送。
对象：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-ko/`
核心冻结版：`/home/hatch/workspace/weekly-direct/production/2026-w49/2026-w49-es-zh-cn/`
首轮报告：`proof-es-ko.md`（F-01、F-02 两项真缺陷；观察项不拦）。

## 哈希实测（与任务给定的修复后哈希逐项一致，非 BLOCKED）

- print `La-Lucerna-VOL6-es-ko.pdf`：3,834,704 B，
  SHA-256 `95cde1297599e95d780a6c87b46717d14d60eaa59a378337fd998e261142b401`
- web `La-Lucerna-VOL6-es-ko-web.pdf`：701,320 B，
  SHA-256 `ce4955b36ff6ec0a73f6dba3e55722ba22cd90b37170c3b2a2d5359c7c92644c`
- text.md：47,425 B / 1,464 行，
  SHA-256 `fd569424cd7e0daca7cf07293c2eebcef426ec51378c2ca6dd0db0e19da8ba02`
- ABSTRACT.txt：462 B，一行韩语，
  SHA-256 `94fb7a60e169ae0b5bd19bf5f68cdd60b5f6efe870170f684df2e1c637eb2e4d`

## 首轮两项缺陷复核（均已修复）

- **F-01 已修**：P8 答案 135 现为
  `135. El viernes empieza la jornada 15. — 시간 표현 + 동사 + 주어`
  （时间表达 + 动词 + 主语），text.md、print、web 三处一致；与核心冻结版
  现行简析「时间在前，动词第二」语义对应，成分分析正确（El viernes 时间状语、
  empieza 不及物动词、la jornada 15 主语，无宾语）。
- **F-02 已修**：P1 目录 Pág. 7 行标题字号已由 17pt 缩至 15.5pt
  （SVG：标题 x=1527.5、徽章 A2 x=1770.9、同基线 y=1596）；
  Newsreader 实测标题墨迹右缘 x≈1746.0，与徽章墨迹起点间隙约 24.9 单位，
  裁图目视确认标题与 `A2→B2` 墨迹明确分离。其余 6 行标题与徽章间隙正常。

## 全量核查记录

### 逐版目视（8/8）
cards/p1–p8 逐版看过：无溢出、重叠、压页脚、徽章贴碰；KR 字形正确、
无豆腐块。P7 框题（A2/B1/B2 三栏题、ERRORES TÍPICOS、LA PALABRA、
CARTAS DE LOS LECTORES）完整在框内；P8 答案区四栏完整、图注在答案线
之上、答案 1–150 编号连续。刊头徽章
`본문은 스페인어　해설은 한국어 — 한국어 독자를 위한 판` 可见配对；
页脚 8 版齐（`제 N 면 / 총 8 면` 各 1 处）。

### 西语正文 freeze（逐句比对核心冻结版）
- `freeze.py diff`（核心 es-zh-cn SVG → 本版 SVG）：新增拉丁串 69 个，
  逐个核过，全部为韩语接合处 run 切分碎片（括号/标点/尾空格差异，
  如 `en el 29-N (`、`· la Inmaculada`、`. (Página 1)`）；
  被删拉丁串除每版刊头西语副题与 `LUCERNA SPANISH WEEKLY` 家具
  （已换韩语家具）外，无正文删改。允许项 U+3000 在位。
- text.md 拉丁 token 多重集差分复核：差异仅家具、韩语数字格式
  （3,873만 / 7억 4,860만 等拆分）、答案 93/94 百分比西语小数逗号
  （31,9% 等，数字与核心一致，本地化写法）与 F-02 修复后
  `herramientas` 与 `A2` 分离（核心 text 仍为 `herramientasA2` 粘连，
  本版已分开）。西语正文、题干、选项、数字与核心逐句一致，零差异缺陷。
- 金句 8/8：每句在 text.md 恰出现 2 次（正文 1 + P7 FRASES 1），
  韩语译注与页码标注（Página 1/1/2/2/3/4/5/6）正确。
- P7 示例信标注 ejemplo/编辑部撰写，西语与韩语双语披露在位
  （两项承诺均覆盖、未编造获奖者，下期预告 VOL.7 含两项）。

### 韩语讲解层全量通读
text.md 全 1,464 行逐行读完。韩语家具、译注、练习说明、¿Y TÚ? 译文、
日历注、数字框注语法与拼写正确，与西语对应无误；数字换算无误
（748,6M=7억 4,860만、172,4M=1억 7,240만、38M=3,800만、
38.728.356≈3,873만、35.958.711≈3,596만、2.769.645≈277만）。
译注词全部真实出现在正文。abstract 为韩语一行，内容与本期一致。

### 150 题逐题复核（150/150）
1–150 题干、选项、键、韩语简析逐题重推，全部正确：
1–10 封面填空/快答、11–28 日期/将来时/理解/配对、29–46 判断/词表/
理解/造句、47–64 理解/配对/比较级/现在完成时、65–82 理解/词表/
副动词/判断、83–100 图表/理解/民调/词表、101–112 现在完成时/
两种过去时/虚拟式、113–132 编年填空/通识/阅读、133–136 造句
（135 见 F-01 复核）、137–140 翻译（137/138 韩语键译文正确，
139/140 题干韩语、键西语冻结无误）、141–144 配对、145–149 对话、
150 写作范文实测 99 词。答案区编号 1–150 连续无缺。
成分简析 43/44/45/133/134/135 均正确；73/74 复数、93–95 民调数字无误。

### 数字/事实与残留检查
- TO-FILL：text.md / print / web 均为 0。
- 汉字残留：text.md / print / web 可见层均为 0（Hangul 3,111 字）；
  SVG 仅 P1 内嵌蛾标 `<title>Lucerna 三色蛾</title>` 3 个汉字为不可见
  元数据（首轮 O-03，非阻断，未变）。
- `pdffonts` print/web：CJK 字体全为 Noto Sans/Serif CJK **KR**，
  SC 字体 0；其余 Newsreader / UnifrakturMaguntia。两版均 8 页、
  1462.5×2025 pt，web 带文字层。

### 机械门禁复核（独立重跑，工具 weekly-direct/tools/，venv weekly-git/tools/venv）
- `occlusion_audit.py svg --core <核心 svg>`：阳性对照自检 OK
  （6 类 planted 全触发），本版 **0 flags**，核心 0 flags，NEW vs core 0。
- `p8.py extract --total 150`：noted set = 150 of 150。
- `p8.py compare`（对核心 P8）：**CLEAN**，missing=[]、extra_count=0、
  uncertain=[]、keydiff=[137, 138]（翻译题韩语键，合法）。
- `freeze.py diff`：见上，新增 CJK 全为 Hangul 讲解层，
  新增拉丁 69 串全为接合碎片。
- print/web 文字层：`pdftotext -layout` 两版各 107,681 字节，
  逐字节相同（cmp IDENTICAL），词多重集 diff 为 0（各 7,910 词）。

## 观察项（首轮已记、非阻断，本轮未变，不构成缺陷）
- O-01 P3 框题 `EL TEATRO REAL, EN TRES DATOS` 尾部伸出米色框右缘
  约一词宽；核心同一版式，文字完整可读、未出页边，occlusion 0。
- O-02 P4 练习 B 组选项 c 右缘与 C 栏 Q59 第二行 `del otoño.` 相贴；
  occlusion 0，韩语说明已避开。
- O-03 P1 SVG 蛾标 title 含 3 个汉字（不可见元数据），见上。
- O-04 答案 93/94 百分比用西语小数逗号，数字与核心一致。
- O-05 P4 译注 `la eliminatoria 토너먼트` 译法简化，练习 54 西语定义准确。

## 结论
**PASS**：首轮 F-01、F-02 均已修复并实测确认；本轮全量再校
（8 版全看、150 题全核、西语 freeze 逐句比对、韩语层全量通读、
门禁独立重跑）零缺陷。可定稿。
