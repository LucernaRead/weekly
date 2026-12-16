NOT FINAL — 独立校对 round 2（2026-12-14）：问题 9 项（见下），不得定稿、不得 fan-out。

对象：core-zh-cn（VOL.9，2026-12-21–27，讲解层英语）。方法：SOP 全文、trend-zh-cn、w51-promises zh-cn 节、KIT、round1 自校；8 版 cards 逐版目检 + text.md 全文精读 + 150 题逐题复核 + 事实新查 + 机械门自跑。未改任何构建文件（本报告除外）、未发布、未在版目录跑 run.py。

## 问题清单

1. **交付物版本不一致（构建中断残留）**：cards（12:34）/print（12:35）/web（12:36）早于 assets/ski.jpg（12:37:56）、assets/brush.jpg（12:38:07）与全部 svg（12:38:14–53）。实证：print 内嵌图 P4 为 600×360、P7 为 420×513，而当前 assets/SVG 内嵌为 ski 600×192、brush 350×1037（SVG base64 解码字节与当前 assets 逐一相同）。即四 SHA 对应的是旧渲染，不是当前 SVG。应为：以当前源整期重渲 cards/print/web 并重算 SHA 后再校。
2. **P4/P7 图片裁切与图注不符**：现行 cards/print 中 P4 滑雪图只剩头顶与横幅、P7 毛笔图只有灰色纹理不见毛笔；我以当前 SVG 在 scratch 重渲 P4/P7 目检，P4 仍为半脸+躯干、P7 仍只有灰纹理（竖图塞进横框居中裁切）。图注「滑雪运动员」「毛笔（资料图）」与图面不符。应为：改图框比例/裁切位置或换图，重渲后目检。
3. **贺岁档影片数写反**：P1/P3「超70部影片定档」、Q36 题面与答案 70。源头央视财经 2026-12-10 原文为「近70部新片定档」（票房破5亿、观影人次超千万、放映超630万场均与正文一致）。应为「近70部」，Q36 改题或删。
4. **TO-FILL 字面标记与 KIT 不一致**：正文只有 3 个补填框（P3 星光大赏+贺岁档票房、P4 CBA+PMGC/PGC、P5 考研+vivo 售价），覆盖 KIT 11 项中的 4/5/6/7/8/9。KIT 第 1–3 项（开园日、客流、《冰雪奇缘》区状态）、第 10 项（跨年嘉宾）、第 11 项（读者来信）在正文无 TO-FILL 字面标记；KIT「正文已设补填框」「TO-FILL 全部标记」与实物不符，填数 sweep 按字面标记会漏。开园日本身未编造（P1「开园确切日期等官方公布」、P1 日历栏 "Opening date TBC"、P7 易错诊所、Q116 答案 B 均正确），缺的是标记一致性。
5. **P6 图注 CJK↔Latin 吃空格（D2）**：练习预算图注「合计三千二百八十四元Practice data only…」中英粘连（cards 目检确认）。应加空格/分行。
6. **Q112 答案词未在中文正文出现**：「流行语是这一年的一张___」答案「快照」全报仅在答案处出现一次；P7 B2 栏只有英文 "The words are a snapshot."，且 P5 有「流行语是镜子」可填「镜子」。应为：在正文教「快照」或改题。
7. **KIT 未完成**：Measurements 节只有 "MEASUREMENTS-TBD"；KIT 无四 SHA（brief 要求四 SHA 与 KIT 一致，无从一致）；图片表 ski「37,101B」、brush「36,276B」与当前 assets 实测 18,524B / 64,423B 均不符。round1「PDF 文字层与字体核验见 KIT Measurements」指向空节。
8. **CBA 场馆 ambiguity（两边证据）**：12-23 周三天津先行者主场对深圳马可波罗——对阵/日期/主客多源一致（直播吧票务、新浪、多个赛程数据站）。场馆：票务源（直播吧/新浪转载，C 级）作「东丽体育馆」，多个赛程数据站（Sportradar 等）作 University of Finance and Economics Gymnasium；未查到 CBA 官方赛程页。Q49/Q57/Q60/Q118/Q127 均押此对阵，Q60 押场馆。填数/定稿前须以 CBA 官方复核场馆，或正文删场馆。
9. **text.md 节标题为内部文件名**：8 节标题是 `## p1-touiban.svg` 等 SVG 文件名（对照 core-es 为 `## Portada`、core-zh-tw 为 `## Page 1 — Front`）。text.md 是读者页正文，内部结构标签不应外露。应改为版名标题。

## 特别核结论（非缺陷项）

- **红线**：通过。无中国国内政治、无国际政治（政治/政府/战争/外交/选举/台湾/香港/澳门词频均为 0）；流行语榜只列名录、未展开「新大众××」背景；简繁独立，无繁体字形混入（抽查常见繁体字 0 命中）。
- **冰雪大世界**：开园日未编造（见问题 4）；125万㎡、约40万m³、1000余座、328元、哈冰秀联票358元、12-06 09:00 预售仅售 12-24 及以后、《冰雪奇缘》区约2万㎡与迪士尼中国合作，新查多源一致，开园确切日截至 12-14 仍未公布。
- **讲解层英语**：按 brief 为 zh 核心规定，非缺陷；ABSTRACT 英文单行 307B、无 ASCII 双引号，含刊名/目标语/A2–B2/150 题/真实主题，正确。
- **text.md 文件名 zh-cn-zh-cn**：非缺陷。本周核心命名惯例本身混合（es-es/fr-fr/it-it/nl-nl/pt-pt 为 target-target 占位，与各自讲解语无关；ja-zh-cn/ko-zh-cn/zh-tw-en 为 target-reader），W51 zh-cn 亦为 zh-cn-zh-cn。文件名与英语讲解不一致不构成缺陷（节标题问题见问题 9）。
- **浙江卫视跨年**：保留可。12-31 19:30 衢州市体育中心体育场新查多源一致（含官方海报转载），正文已用「据定档信息」、嘉宾等官宣、未用网传名单。
- **其余事实新查通过**：冬至 12-22 周二 04:50 交节/农历十一月十四、上海祭扫高峰日、平安夜/圣诞非假期、元旦 2027-01-01–03 放假3天无调休、星光大赏 12-20 海口、PMGC/PGC 上周伊斯坦布尔结束（冠军已出，TO-FILL 待填属实）、滑雪（可可托海10-20/崇礼10-31九大219条/吉林11-28/松花湖2.8公里与240万㎡）、十大流行语十词与 12-01 发布、王者荣耀世界 S2 12-03 姑射山李白、vivo S70 12-14 19时闪光人像、冰雪产业 10053亿元报告口径、1-05 冰雪节开幕（传统固定日）。日期星期全部 date -d（Asia/Shanghai）复核无误。注：P4 赛程表「12-21 崇礼219条雪道开放」把雪季总量写成当日开放数，口径偏满，建议改「崇礼九大雪场219条雪道（雪季总量）」——列观察，不计入问题数。
- **W51 承诺 3 条**：冬至已兑现（P1/P2/P7）；跨年夜《沙丘3》按 VOL.10 周预告兑现（P1/P3/P7），未冒充本期；读者来信无真实来信，P7 编辑示例（小梅）+披露+顺延 VOL.10，合规。
- **答案**：Q1–150 逐题复核，除 Q36（问题 3）、Q60（问题 8）、Q112（问题 6）外全部与正文/图表一致；算术 328×3=984、358×3=1074、差30/90、125÷2=62.5、240−125=115、预算合计3284、数九81、贺岁档35天均对；编号连续、目录/跨版引用/页码/级别徽章无误；范文实测142字（120–180内）；P7 金句8条逐字出自本期；注释词均真实出现在正文。
- **CJK 字体**：pdffonts print/web 均为 Noto Serif/Sans CJK **SC** 面（print: NotoSerifCJKsc/NotoSansCJKsc；web: LucernaNotoSerifCJKSC/LucernaNotoSansCJKSC）+ Newsreader 英语讲解 + UnifrakturMaguntia 刊头，无 TC/JP/KR 面混入；cards 目检无错字形、无豆腐块。
- **图片授权**：7 图图说+出处齐全；抽核 NeONBRAND 手机图 CC0、Garosio33 冰雕 CC0 属实；其余按 KIT 登记为 PD/CC0，未发现 CC BY/BY-SA 混入（裁切问题见问题 2）。

## 四 SHA 复算（亲自 sha256sum，与协调员实测一致）

- text 2026-w52-zh-cn-zh-cn.text.md：0b4a519b0fb4c8162a25cbc6b108609932c6825238f9f9abb60bd4810827c3c2（44,379B）✓
- print Lucerna-VOL9.pdf：236d860a0b5ca8fe0290cb32748c0166ed1179dac5c3949075d1caba88e90162（7,181,524B）✓
- web Lucerna-VOL9-web.pdf：f94333c487e303873f8a251ddf02734f6e21fd84fb9f1fcba53c60172c69fa46（1,318,046B）✓
- ABSTRACT.txt：a911424af79983f7823a471d2efd5f31f0b54bc874b00eeea0d7aca454dabd1a（307B）✓
- 另有 Lucerna-VOL9-web-raw.pdf 2,586,491B（中间件，KIT 构建命令有登记）。

## 机械门（自跑，当前 SVG）

- occlusion_audit.py：selftest 通过，0 flags。
- boxtitle_check.py（版目录）：56 titles、589 body lines，0 DEFECT / 0 OBSERVE / 0 marginal。
- p8.py extract：noted set = 150 of 150。
- pdftotext print/web：各 44,021B，diff 逐字节一致，文字层合格。
- pdfinfo：print/web 均 8 页，1462.5×2025pt。
- P8 答案字号：SVG 13.3px = 9.975pt（≥9.75pt 下限）。

## 大小成因与 fan-out 影响

- print 7.18MB：7 图以原始像素 Flate 内嵌合计约3.7MB（pdfimages：1412K+460K+459K+407K+254K+269K+438K，JPEG 未直通）+ 55 个字体子集逐页重复嵌入。未超 SOP 的 Discord <10MB，但超约5MB 的单 commit 推送门；print 本不入仓，影响限于分发。
- web 1.32MB：图片已 JPEG 化仅约176KB，主体是 55 个字体子集逐页重复（Noto Serif/Sans CJK SC 各 7–8 份、Newsreader 23 份）约1.1MB。未超 SOP 附则四 <7MB，但远超约0.5MB 的网页版实际目标；fan-out 10 版若同体量，bundle 约13MB 必撞推送门，须字体去重（font_dedup）压小或逐版 commit。重渲（问题 1）时应一并处理并把实测写进 KIT Measurements。

## 交付物齐全性

8 SVG + 8 PNG cards + print/web PDF + text.md + KIT + ABSTRACT 均在；缺的是 KIT Measurements 实测与四 SHA 登记（问题 7），且 cards/PDF 与当前 SVG 不同版（问题 1）。未替构建者补做。
