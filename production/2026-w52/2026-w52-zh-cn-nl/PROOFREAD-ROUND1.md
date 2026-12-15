# PROOFREAD-ROUND1（独立校对）— 2026-w52-zh-cn-nl VOL.9

Verdict: **FINAL**（整轮零问题）

独立校对（新派、怀疑视角、只读；未改任何构建文件）。先读 SOP 全文、
brief-proofreader.md、仓规 AGENTS.md、版 WEEKLY-KIT.md / SYNC-LOG.md /
builder 自校 proofread-round1.md，并对照核心
/home/hatch/workspace/weekly-git/production/2026-w52/core-zh-cn/。

## 四 SHA 复算（与构建方/KIT 一致）

- text 2026-w52-zh-cn-nl.text.md：116f6691da3ed3a5057727c049d1fdd2c648d208079f29645c96ca16b836b20a（45,894 B）
- print Lucerna-VOL9-zh-cn-nl.pdf：7453de5c3b4c6b44f79864bb805fe90a94706b98cf692ee3ed066dad24c615cc（886,659 B）
- web Lucerna-VOL9-zh-cn-nl-web.pdf：289e5657e389808d8fef951d75e0bcd67464b55ff827bb82f9a87527f0e34436（736,452 B）
- ABSTRACT.txt：31b7dd41c16e8e8a9437d7c248f1591bd4493503d2a6423a4f5b5aa000d47312（655 B，荷语单行、无 ASCII 双引号、含刊名/VOL.9/日期/A2–B2/150 题及 298 元 12-16–23、328 元 12-24 起、vivo S70 3.399 元起 12-18 开售等真实主题）

## 逐项核对

1. **8 张卡逐张目检**（cards/p1–p8）：徽章「简体中文正文　荷兰语讲解 —
   TEKST IN HET VEREENVOUDIGD CHINEES　UITLEG IN HET NEDERLANDS」与
   7 图图面/图注/Foto 署名（CC0，滑雪图 Publiek domein）相符；页脚
   「Lucerna 简体中文周报 VOL.9　简体中文正文　荷兰语讲解 / Pagina N van 8」
   8 页齐、无压脚；框边无贴边溢出；VOL.9（刊头/页脚）与 VOL.10
   （P7 预告条 Volgende week (VOL.10)、读者角 Uitgesteld tot VOL.10）
   均未断行；CJK↔Latin 接缝（Notities 词注、栏头、P7 教学段、P8 简析、
   P6 图注）无墨重叠/粘连/豆腐块（另裁图放大核 P1 徽章、P6 接缝、
   P7 读者角与预告，均干净；徽章下线与核心同式）。
2. **讲解层/冻结/字形**：荷语讲解全量精读（栏头、Notities、指令、
   En jij?、金句注、P7 教学/诊所/句式/读者角、P8 150 条简析、图注、
   ABSTRACT），原生荷语、无英文残留（专名除外）；人称 je/jij/jouw
   一致，指令/box 标题/ABSTRACT/金句/And-you 均无 u/uw（text.md 中
   3 处孤立 u 为拼音片段 yùshòu/yāzhóu）。freeze diff --strict-cjk
   复测：新增 CJK 98，逐页 P1 +14、其余各 +12，仅家具配对串
   「　简体中文正文　荷兰语讲解」，无新目标语正文，简中核心冻结；
   简繁独立、未互译。pdffonts：print NotoSerif/SansCJKsc + Newsreader
   + UnifrakturMaguntia，web LucernaNotoSerif/SansCJKSC +
   LucernaNewsreader + LucernaUnifrakturMaguntia；无 TC/JP/KR 面。
3. **限定/同类缺陷**：缩短串逐条对核心核——328 元限定完整
   （Q4 Vanaf 24 december、Q9/Q122 328 vanaf 24 december（298 tot en
   met 23 december）、P6 图注 vanaf 24 december、P7 诊所 328 yuan
   vanaf 24 december、ABSTRACT 同）；Q84/85/90 简析与核心同式
   （358−328=30、328×3=984、1074−984=90，题干带 12月24日起）；
   范围/分母/模态/总数/截止锚/月份保留（Q30/Q125 tot en met
   10 december ruim 500 miljoen、Q36 Bijna 70、Q40 Ruim 6,3 miljoen、
   Q48 als eerste in deze lijst、Q83/Q129 2025 + volgens/cijfer uit
   het rapport、Q29 27 november tot en met 31 december、Q10/Q140
   1 tot en met 3 januari geen inhaaldag）；金句 8 条、And-you 5 处、
   预告短串与核心口径一致、无丢限定；星期 date -d（Asia/Shanghai）
   复核 12-16 周三、12-18 周五、12-21 周一、12-22 周二、12-23 周三、
   12-24 周四、12-25 周五、12-27 周日、12-31 周四、2027-01-01 周五、
   01-03 周日，与版面一致。红线：无中国国内政治、无国际政治。
4. **结构/键/TO-FILL**：TO-FILL-1…9 在 text.md 与 SVG 中各恰 1 次、
   到期日与 KIT 表一致、未编数；150 题答案 1–150 连续，级别
   A2 59/B1 65/B2 26、页分布 P1 10/P2–P6 各 18/P7 12/P8 38 与 KIT 一致；
   键 Q2=16、Q4=328、Q7=C、Q9=B、Q113=A、Q116=A、Q121=A、Q122=B
   逐个对题面/原文复核无误；p8 compare 复跑 CLEAN，150/150 noted，
   missing=[] extra_count=0 uncertain=[] keydiff=[]，P8 note-set 与
   核心相等；页数 print/web 均 8 页 1462.5×2025pt；text.md 首行
   刊名/VOL.9/主题齐，box 标题（Voorpagina/Leven/Cultuur/Sport/
   Jeugd/Verdieping/Taalfocus/Toets en antwoorden、Notities、
   Foutenkliniek、Lezershoek、Zinnen van de week、Volgende week
   (VOL.10)）齐；读者角披露完整（编辑部示例信非真实来信、截至
   12月14日未收到、顺延 VOL.10 非取消、TO-FILL-9，荷语 Redactienoot
   同步）。
5. **机械门自跑**：occlusion_audit selftest 通过、0 flags；
   boxtitle_check 56 titles/630 body lines，0 DEFECT/0 OBSERVE/
   0 marginal；spill_sweep 36 boxes，0 SPILL（100 OBSERVE 为邻框文本，
   与 KIT 一致）；pdftotext print=web 逐字节一致，各 45,260 B；
   渲染差自测（pdftoppm 72dpi 灰度均值 0.000398、P1 0.001785 大图
   降尺寸）与 KIT 0.000426/P1 0.001861 同量级、≤0.0005 门（P1 已裁定）；
   KIT 实测数（题量/级别/页分布/字体/TO-FILL/键/门结果/四 SHA）全对。

结论：本轮全量独立校对零问题，**FINAL**。
