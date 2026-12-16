# W52 core-zh-cn 修复日志（独立校对 round 2 的 9 项）

2026-12-14。只修报告 9 项，未改其他内容；未发布、未 commit/push、未动
index.json。scratch：hidden_files/w52/scratch-core-zh-cn/（fix-*.log、
print/web raw 与 jpeg 中间件、fix-backup 原源与原 assets）。

1. **版本一致**：以当前源整期重跑 run.py → render.py（cards/print）→
   webpdf + flate_to_jpeg + font_dedup（web）→ dump_reg --textmd。
   SVG（13:39 UTC）→ cards（13:40）→ print（13:41）→ web/text.md（13:42）
   同版；四 SHA 全部实测写入 KIT Measurements，无 TBD。旧
   Lucerna-VOL9-web-raw.pdf（12:36 中间件）已移 scratch。
2. **P4/P7 图片裁切**：P4 滑雪图改竖框 180×240、图注移图侧，资产预裁
   上半身 360×479（原图 orig-ski 裁 (140,110,910,1135)），运动员头脸躯干
   完整；P7 毛笔资产裁条旋转横置 700×209、图框 422.5×126，毛笔全长
   （笔尖到笔尾红绳）可见。授权不变（PD / CC0），KIT 图片表已更新。
   其余 5 图按图框比例预裁中心带（与原 slice 目视一致）以压 print 体积。
3. **贺岁档影片数**：「超70部」→「近70部」P1 头条、P3 正文、P3 文化小
   日历、Q36 题面（「贺岁档近___部影片定档」键 70，简析 Nearly 70）。
   全文 grep「超70」= 0。
4. **TO-FILL 字面标记**：11 项逐项编号标记带到期日，正文与 KIT 一一对应
   （text.md 中 TO-FILL-1…11 各出现 1 次）：1 开园日 P1 到期 2026-12-24；
   2 客流 P1 2026-12-28；3 《冰雪奇缘》区 P1 2026-12-27；4 星光大赏
   P3 框 2026-12-21；5 贺岁档票房 P3 框 2026-12-28；6 CBA P4 框
   2026-12-28；7 PMGC/PGC P4 框 2026-12-21；8 考研 P5 框 2026-12-21；
   9 vivo 售价 P5 框 2026-12-21；10 跨年嘉宾 P3 2026-12-31；
   11 读者来信 P7 2026-12-28。补填框标题去无编号 TO-FILL 字面。
5. **P6 图注 D2 吃空格**：中英拆两行（中文行 + Practice data only… 行），
   目检无粘连。全刊扫句界「。+Latin」同类 6 处（P7 量词/越…越…×2/
   More practice/Say it/夯爆了/读者园地）均补空格并目检确认；CBA/AI 等
   中文内嵌缩略语为正常排字，未动。
6. **Q112「快照」**：P7 B2 正文改为「流行语是这一年的一张快照
   (a snapshot of the year)」，Q112 题面改为「第7版说：流行语是这一年的
   一张___」，答案「快照」出自正文原句、「镜子」不可填。
7. **KIT 补完**：Measurements 实测（门结果、print/web 瘦身链字节、
   pdftotext、pdffonts、四 SHA + 字节）；图片表 7 图尺寸/字节与 assets
   实测对齐；TO-FILL 节、事实来源、Build 命令、校对记录同步改实。
8. **CBA 场馆**：无 CBA 官方赛程源可查（报告两源冲突），正文删场馆名
   （P4 正文、赛程表只留对阵/日期/主客），Q60 改为「12月23日，天津
   先行者___对深圳马可波罗」键「主场」。全文 grep「东丽」= 0。
9. **text.md 节标题**：dump_reg.py 导出映射为版面标题（头版 Front page /
   生活 Life / 文化 Culture / 体育 Sport / 青年 Youth / 深读 Deep read /
   词语 Language focus / 测验与答案 Test & keys），无内部文件名。

大小：print raw 5,751,514 B → JPEG 直通（flate_to_jpeg q80）3,626,406 B
→ font_dedup 890,964 B（<1MB）；web raw 1,855,598 B → JPEG 1,232,175 B
→ font_dedup 740,751 B。pdftotext print = web = 各自 raw 逐字节一致
（各 44,279 B）；print P4 / web P7 抽页渲染目检无空白字形、无劣化。

全门复跑（fix-gates-final.log）：run.py TOTAL 150、零 overflow；
occlusion 0 flags；boxtitle 56 titles 0 DEFECT/0 OBSERVE/0 marginal；
spill 0 SPILL；p8 150/150；pdftotext print=web；pdffonts SC 面；
8 张 cards 逐张目检通过。渲染锁原子认领 + owner.txt，available
1337MB / 2157MB ≥500MB，只释放自有锁。

四 SHA：text 270dd9b7f3267ff402d31dca7b92f791d408fc070219345f1e78450064512623
（44,727 B）；print fa9602c59aac76a412094ee0fbf0e7f1f26b1e7b874cdeee74ce776c26f2706d
（890,964 B）；web 9d82934702f7aad95093d0af21cc5385424c5a62ed902ed13f12ca39d1f6822c
（740,751 B）；ABSTRACT a911424af79983f7823a471d2efd5f31f0b54bc874b00eeea0d7aca454dabd1a
（307 B）。

---

# round 3 修复（独立校对 round 3 的 2 项，takeover 续完）

2026-12-14。前任 fixer 已把重写落到 content12/34/56/7/8 并重渲一轮
（text 44,869 B），但 content8 在渲染后又改（14:21 UTC）、KIT/FIX-LOG
未更新即被 restart drain 杀掉。takeover 逐项核对前任改动可信后保留，
整期重跑 run.py → render → flate_to_jpeg q80 + font_dedup（print/web）
→ dump_reg --textmd 对齐版本，并补 KIT/FIX-LOG。未发布、未 commit/push。

源头复核：中新网哈尔滨 2026-12-14 电（记者王琳）「第二十八届哈尔滨
冰雪大世界将于12月16日10时开园」；「2026年12月16日至12月23日，标准
成人票酬宾特价298元/张；12月24日(含)起，恢复原价，即标准成人票328元/张」
（https://vo78.cc/sites/14/articles/49708 ，Published 2026-12-14T12:04:41Z）。
vivo S70：2026-12-14 19 时发布会官方零售价 3399 元起、12-18 正式开售，
中关村在线 2026-12-14 20:09:58（https://mobile.zol.com.cn/1284/12843097.html）
与 IT之家现场（https://www.ithome.com/1/041/765.htm）一致。

1. **开园框架重写**：P1 导读条「12月16日10时开园，圣诞周迎客。」、头条
   标题「冰雪大世界第28届，12月16日开园」、导语首段 12-16 10:00 开园 +
   12-16–23 特价 298 元 + 12-24 起恢复 328 元；数字看本周改 298 元特价票
   与 Dec 24 票价恢复 328 元；P1 日历 12-24 改「票价恢复328元」、
   「Press time: Dec 14. Opens Dec 16, 10:00.」；P4 赛程 12-24 同改；
   P7 易错诊所改「冰雪大世界12月24日开园。→12月16日10时开园，24日起
   票价328元。」；P6 票价段与 Q84/85/90 均加「12月24日起」限定。
   全文 grep「未公布/TBC/预售入园/等官方公布」旧口径 0 处（诊所错句除外）。
2. **题目重设键且唯一**：Q2=16、Q4=328（12-24 起）、Q7=C（12月16日）、
   Q9=B（328，298 至 12-23）、Q113=A（对）、Q116=A（对，已公布，
   简析 Announced Dec 14）、Q121=A（12月16日）、Q122=B（328）。
   选项中 298/358/12月6日/22日均为正文已述的干扰项，唯一可键。
3. **TO-FILL**：原 TO-FILL-1（开园日）填实删除；原 TO-FILL-2 改为开园
   首日及 12-21–27 客流；原 TO-FILL-9（vivo 售价）官方核实后填实删除
   （P5 正文 + 青年小日历 3399 元起、12-18 开售）。其余重新编号为
   TO-FILL-1…9（映射见 KIT），正文各出现 1 次、到期日与 KIT 一一对应。
4. **标点**：三段段末补「。」（P1 客流段、P1 主题区段、P3 嘉宾段）；
   同类扫描（全部 para/gloss 段末）仅头条标题无句号与两处省略号提示，
   均正确。
5. **KIT 同步**：头条/excerpt 候选、冰雪与 vivo 事实节（含 URL+时间）、
   TO-FILL 表与映射、Measurements、四 SHA、校对记录、渲染锁记录。

大小：print raw 5,750,108 B → JPEG q80 3,625,000 B → font_dedup
889,824 B（<1MB）；web raw 1,855,361 B → JPEG q80 1,231,938 B →
font_dedup 739,621 B。pdftotext print = web 逐字节一致（各 44,372 B）。
渲染差 web vs print（72dpi 逐页均值）0.000426 ≤0.0005，q80 保留。

全门复跑（r3-gates.log）：run.py TOTAL 150、零 overflow；occlusion
selftest 通过 0 flags；boxtitle 56 titles/624 body lines 0 DEFECT/
0 OBSERVE/0 marginal；spill 0 SPILL（100 OBSERVE）；p8 150/150；
pdffonts 仅 SC 面；8 页 1462.5×2025pt；P1/P8 cards 目检通过。
渲染锁原子认领 + owner.txt，前台紧轮询约 70 分钟抢到，available
1309MB ≥500MB，只释放自有锁。

四 SHA：text 61f6a388d6ebc04b072796e3debc39538646e8abb6cc327f7bcdaa8227f74bf7
（44,888 B）；print b2a6fdb311df028abe65560546b6dc33addb3f9d3057f5f730d41cf71bbe902a
（889,824 B）；web df7ebce1f328cc133e9ebff5cdd64cb79406c1bba047a0770865eeb100fd319d
（739,621 B）；ABSTRACT a911424af79983f7823a471d2efd5f31f0b54bc874b00eeea0d7aca454dabd1a
（307 B，未改）。
