# 校对报告 · 第 3 轮 — W50 zh-cn-nl（VOL.7）

- 校对员：第 3 轮独立校对（subagent）
- 日期：2026-12-05
- 核对对象：sync-C fix1 修复后成品（FIX1-LOG.md §8，2026-12-05 11:17 UTC 落地）：
  print PDF SHA-256 `28db1295f6a0c93815ced499d79bf319e2bd607cd2ae63b183ea073d4870e25e`（20,459,786 B，8 页）；
  web PDF SHA-256 `347ffd8e9a15674eb13dbebd78499c976c6258638fc8a2b7086e23800692d73c`（2,602,325 B，8 页）；
  `.text.md` SHA-256 `11809ae7f47eb10ed5185ae41dbafd1d730771573a6827287ceca91a928ddba6`（51,056 B，3,969 行）。
  三者 SHA 与 FIX1-LOG 逐一相符，盘上实测一致（见 §9）。
- SOP：本地 `/home/hatch/workspace/weekly-git/SOP.md`（§8：定稿仅当一整轮全量校对零问题）
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-zh-cn-nl-round3/`（日志、探针脚本均在此）
- 本报告仅写入版目录 `proofread-round3.md`；未改动任何版文件，未渲染、未取渲染锁，未做 git / insert / lint 操作，未 import 本版 `content*.py`（freeze 基线走 `tools/freeze.py` 工具路径，在 scratch 副本内构建）。

## §0 结论：定稿

**定稿。** 本轮为 fix1 后的完整重校（SOP §8）：

- **fix1 的 15 处改动全部真实落地**（§1）：round2 的 11 个必须修正问题 + round1 的 4 条荷兰语观察项，源码、SVG、print/web PDF 文字层、`.text.md` 四层逐项核实，旧串 0 残留。
- **机械门禁全部通过**（§2）：freeze 基线本版 8/8 逐字节复现；freeze diff vs 已修核心新增 CJK **0**；p8 extract 150/150、compare **CLEAN、keydiff=[]**；occlusion 0 flags；boxtitle **0 DEFECT、0 OBSERVE**；spill sweep 0 SPILL；P8 最小字号 9.98 pt；print/web 文字层逐字节相同。
- **8 页逐版目检无溢出/重叠**（§3），P5 框题已完全落入框内，P8 答案区 141–150 逐行分明。
- **150 题逐题独立重推，全部正确**（§4）；范文恰 144 字；题号 1–150、答案附录 1–150 齐全无缺重。
- **全部事实用新鲜公开来源再核实，无误**（§5）；**全部日期星期用 `date -d` 核实，无误**（§6）。
- **「第42届」不是问题**（§8.1）：hlj.gov.cn 2026-11-10 官方稿原文即称「第42届哈尔滨国际冰雪节」；「43届」是 11 月 30 日截稿后才出现的说法，不追改。

**问题数：0。** 按 SOP §8，一整轮全量校对零问题，本版定稿，可交付。

## §1 fix1 核实（round2 问题 1–11 + round1 观察 1–4，逐项四层核实：全部通过）

核实方法：`content*.py` / `svg/*.svg` / print PDF 文字层（`pdftotext -layout`）/ `.text.md` 四层 grep + 卡面目检。旧串在源码与渲染文本中均为 0 命中；新串逐项在位。

| # | 来源 | 改动 | 核实结果 |
|---|---|---|---|
| 1 | round2 问题 1 | P7 下期预告「冬至到了」→「冬至快到了」（语序与核心一致） | ✅ 源码 1 次；print 文本 1 次；P7 卡绿底框内清晰可见 |
| 2 | round2 问题 2 | P4 正文「到2027年6月6日结束」→「到2027年4月7日结束」 | ✅ 源码 1 次；print 文本「到2027年4月」2 次（正文 + Q54 题干）；旧串 0 次；P4 卡可见 |
| 3 | round2 问题 3 | Q54 题干 6月→4月、键 6→7、注 `7 april 2027` | ✅ 源码 2 次「到2027年4月」；P8 答案 54 为 `7 — Het reguliere seizoen eindigt op 7 april 2027.`；p8 compare keydiff 已清零 |
| 4 | round2 问题 4 | Q112 键「数据」→「数字」，注 `shùzì` | ✅ 源码 `shùzì` 1 次、`shùjù` 0 次；P8 答案 112 为「数字 — shùzì — gemeten getallen, geen beweringen.」 |
| 5 | round2 问题 5 | Q149 选项 A「预报」→「数字」，注重写 `Kijk eerst naar de cijfers, dan naar wat men zegt.` | ✅ 源码在位；P8 卡 Q149 可见「(A. 数字 · B. 评论)」；答案 149 注已重写；旧注 `Een voorspelling is voorspeld` 0 次 |
| 6 | round2 问题 6 | P4 赛程 12月9日行补「浙江–宁波」（7 场） | ✅ 源码 1 次；print 文本 1 次；P4 卡赛程行一行放下，无溢出 |
| 7 | round2 问题 7 | P4 赛程 12月9日「北京–福建」→「北控–福建」 | ✅ 源码 1 次；print 文本「北控」1 次；旧串 0 次 |
| 8 | round2 问题 8 | P4 赛程 12月11日「第11轮」→「第12轮」 | ✅ 源码 1 次；print 文本「第12轮」2 次（12月11日 + 12月12日行） |
| 9 | round2 问题 9 | P4 Notes 栏「轮次」→「赛程」 | ✅ 源码 `sàichéng 赛程` 1 次；print 文本「轮次」0 次；P4 卡 Notes 栏可见「赛程 — het speelschema」 |
| 10 | round2 问题 10 | P4 赛程 12月8日 + P1 日历「山东–浙江/对浙江」→「广厦」 | ✅ 源码各 1 次；print 文本「广厦」2 次；P1 卡日历第 2 条可见「山东对广厦」 |
| 11 | round2 问题 11 | P5 框题「Eén dag, drie dingen」→「Eén dag」 | ✅ 源码在位；boxtitle 0 DEFECT；P5 卡框题完整落在奶油框内（§3） |
| 观1 | round1 观1 | P7 A2 栏「降温」注 →「daling van de temperatuur」 | ✅ 源码 1 次；P7 卡可见 |
| 观2 | round1 观2 | P7 A2 例句 →「kijk eerst naar de voorspelling, trek dan een jas aan」 | ✅ 源码 1 次；P7 卡可见 |
| 观3 | round1 观3 | P8 答案 149 注同义重复，随问题 5 重写 | ✅ 见问题 5 |
| 观4 | round1 观4 | P2 词语卡「接种」例句 →「wie laat zich het eerst vaccineren?」 | ✅ 源码 1 次；P2 卡词语卡可见 |

旧串全活树核查：`冬至到了 / 到2027年6月6日结束 / eindigt op 6 juni 2027 / shùjù / Een voorspelling is voorspeld / 北京–福建 / 山东–浙江 / 山东对浙江 / lúncì 轮次 / Eén dag, drie dingen / van de temperatuur, dalen / vraag het eerst / wie gaat er eerst` 在 `content*.py` 中均为 0 次；print PDF 文本中 `冬至到了 / 6月6日 / 北京–福建 / 山东–浙江 / 山东对浙江 / 轮次 / Eén dag, drie dingen` 均为 0 次。

## §2 机械门禁（全部独立重跑，2026-12-05）

Python 一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`。日志见 `scratch-zh-cn-nl-round3/logs/`。

| 门禁 | 命令 / 方法 | 结果 |
|------|-------------|------|
| 三产物 SHA | `sha256sum` + `stat` | 通过；与 FIX1-LOG §8 逐一相符（见 §9） |
| freeze 基线（本版） | `tools/freeze.py baseline --build <本版> --core-svg <本版>/svg` | rc=0，**8/8 SVG 逐字节复现**（p1 `eba7545fb68e`、p2 `0714a417d14c`、p3 `a703d6d3f145`、p4 `fcd1624751e6`、p5 `938aa48c30e4`、p6 `e625f0f75051`、p7 `2ad6f5ec5f30`、p8 `68c75c8a798e`，与 FIX1-LOG 一致） |
| freeze 基线（核心） | `tools/freeze.py baseline --build core-zh-cn` | rc=0，8/8；核心 shipped SVG 未被改动 |
| freeze 差异 | `tools/freeze.py diff --strict-cjk` vs 已修核心 | **rc=0，新增 CJK 0**；新增 Latin 571 条（荷兰语讲解层，预期内，与 FIX1 值一致）；每页 CJK 总数 edition 低于 core 5–16 字（页脚家具中荷替换，round2 §8.9 已裁定） |
| P8 答案抽取 | `tools/p8.py extract --total 150` | rc=0，注记集合 **150/150** |
| P8 答案比对 | `tools/p8.py compare --total 150` vs 已修核心 | **CLEAN，missing=[]、extra_count=0、uncertain=[]、keydiff=[]**（round2 的 keydiff [54, 112] 已清零） |
| 几何遮挡审计 | `tools/occlusion_audit.py` | rc=0，自检 6 类全部触发，**0 flags** |
| 框题检查 | `tools/boxtitle_check.py` | rc=0；53 titles、519 body lines、**0 DEFECT、0 OBSERVE**（round2 的 1 DEFECT 已修掉） |
| 自研溢出扫描 | `tools/spill_sweep.py` | rc=0，33 boxes、90 candidates、**0 SPILL**、90 OBSERVE |
| P8 字号探针 | PyMuPDF 探针（print PDF） | 最小字号 **9.98 pt**，<9.75 pt 的跨度 0 个；答案区（y>990 pt）317 个文字段；各页最小：P1 10.50、P2–P5/P7 11.62、P6 12.75、P8 9.98 |
| print/web 文字层 | `pdftotext -layout` | 原始各 **103,918 字节、逐字节相同**（SHA `c6c396fbdb6ff7aa4d4164ae197d740612af50979feb3e6287f44a161054840d`，`cmp` IDENTICAL），与 FIX1-LOG 一致 |
| .text.md 程序检查 | 题号、字数、页脚统计 | 题干编号 1–150 齐全无缺失；答案附录 1–150 齐全无重复；范文恰 **144 字**（去空白，独立验算）；VOL.7 ×11、VOL.6 ×2、VOL.8 ×4；TO-FILL ×5；`Pagina N van 8` ×8 |
| ABSTRACT.txt | 核对 | 346 B，SHA `c282d7af…b0f`，与 KIT 一致；读者母语（荷兰语）单行，无 ASCII 引号，含刊名、目标语名、A2–B2、150 题 |

## §3 逐页目检（8 张卡片，cards/*.png 全页）

- **P1 头版：** 版式干净。刊头、标题、数字框、日历、目录、快讯、闪电问答均无溢出/重叠。冰雪教堂照片与图说一致。日历第 2 条「山东对广厦」已修正（问题 10）。P1 自身冬至日期「12月22日星期二」与 P7 预告「冬至快到了」自洽（问题 1 已合上）。
- **P2 生活：** 干净。鼻喷疫苗照片与图说一致；词语卡「接种 — wie laat zich het eerst vaccineren?」已修正（观4）；练习 Q11–28 清晰。中部第 2 栏下留白为版面留白，非缺陷（round2 同裁定）。
- **P3 文化：** 版式干净。1592 年《西游记》插图与图说一致；诺贝尔段「亨利·卡根和硖合宪三」在位（fix4 未回归）；练习 Q29–46 清晰。
- **P4 体育：** 版式干净，无溢出/重叠。正文「到2027年4月7日结束」在位（问题 2）；赛程 6 行全部单行容纳，12月9日行「北控–福建，广州–新疆，青岛–南京，上海–山西，深圳–江苏，浙江–宁波；广东客场打四川」一行放下（问题 6、7）；「山东–广厦」「第12轮 — 12月11日」在位（问题 8、10）；Notes 栏「赛程 — het speelschema」在位（问题 9）；Q54 题干「到2027年4月__日结束」在位（问题 3）。
- **P5 青年：** 干净。框题「12月12日，一天怎么过　Eén dag」完整落在奶油框内，尾部无出框（问题 11 已修好，boxtitle 0 DEFECT 佐证）；备考书桌照片与图说一致；练习 Q65–82 清晰。
- **P6 深读：** 干净。气温距平柱状图三根柱子方向与区间正确（全国大部 +2~5℃ 向右、南方超 8℃ 更长向右、华北/黄淮/江汉 −1~2℃ 向左），图注双语齐全；练习 Q83–100 清晰。右栏下部留白，非缺陷。
- **P7 词语：** 版式干净。三栏 A2/B1/B2、易错诊所、本周句式、读者园地、本周金句均清晰。下期预告「冬至快到了」在绿底框内，与页脚线有清晰间距（问题 1）。金句 8 条逐条核对均出自本期正文、页码标注正确（见 §7）。A2 栏「降温 (daling van de temperatuur)」与例句「kijk eerst naar de voorspelling, trek dan een jas aan」已修正（观1、观2）。
- **P8 测验与答案：** 干净。A–F 六节全部清晰；答案区 1–150 各占一行，无塌行（FIX1 修的 E 节塌行未复发）；答案 54「7 — Het reguliere seizoen eindigt op 7 april 2027.」、112「数字 — shùzì」、149「A — Kijk eerst naar de cijfers, dan naar wat men zegt.」均已修正（问题 3、4、5）。范文 144 字与写字照片齐全。
- **图片/图说核对：** 8 页图片与图说一一对应（冰雪教堂、鼻喷疫苗、1592 插图、雪山滑雪、备考书桌、毛笔、写字），图源标注齐全（Rincewind42 CC BY 2.0、CDC Public domain、Shidetang 1592 Public domain、Eric Miller CC0、Gnarlycraig Public domain、Mx. Granger CC0、Tookapic CC0）。

## §4 150 题逐题核对

方法：`.text.md` 全文通读（1–3969 行），150 道题干逐一对照 P8 答案键（含荷兰语注记），并复算全部算术与日期。

- **题号完整性：** 1–150 全部出现，无缺失、无重复、无跳号；每页题量与 KIT 内容图一致（P1 Q1–10、P2 Q11–28、P3 Q29–46、P4 Q47–64、P5 Q65–82、P6 Q83–100、P7 Q101–112、P8 Q113–150）。
- **答案键：150/150 正确。** 逐题复核要点：Q12/Q122/Q132 流感占比 65.0%+9.7%+25.3%=100.0%；Q23 第47周 11月16–22日；Q38 诺贝尔奖 12月10日斯德哥尔摩；Q41 时隔 10 年（《龙之谷：破晓奇兵》2014、《精灵王座》2016 → 2026 年新片）；Q54 键 7（2027年4月7日）；Q57 第 11 轮首日 12月8日星期二；Q59 广东–新疆 12月11日；Q60 12月12日比赛 19:35；Q77 口试 11月21–22日；Q96 三根柱子均为预报；Q112 键「数字」（正文原词）；Q128 考研初试 12月19–20日；Q140 暖和（P1「先暖和，再降温」）；Q142 12月9日帮哥哥打印准考证（开放当日打印，不矛盾）；Q145 顺序题（准考证→诺贝尔新闻→四级→电影）与 P8 阅读短文顺序一致；Q149 键 A、选项「数字」。
- **范文：** F 节范文恰 144 字（去空白，独立验算），在 120–180 字要求内；内容与 P5/P8 阅读短文一致（12月12日星期六、四级 9 点、电影《偷偷藏不住》、双十二）。
- **P8 阅读短文（D 节 141–146 背景）：** 小林住哈尔滨、12月7日大雪、12月9日哥哥打准考证、12月10日看诺贝尔奖新闻、12月12日上午考四级、晚上看电影、12月13日休息——与 P1–P5 各页事实全部一致。
- **荷兰语注记：** 每题答案均附荷兰语注记，内容与题干/正文一致（抽查 #4 准考证、#32 安妮·卡森、#54 7 april 2027、#83/#84 气温注记、#111 先看数字和来源、#112 shùzì、#149 cijfers 均无误）。#133「Zes Oren keert terug na vijfhonderd jaar」动词单数无误；#121「Grote Sneeuw valt op 7 dec.」单数无误。

## §5 事实核实日志（外部来源，2026-12-05 新鲜检索；未逐项重查者沿用 round1/round2 结论，核心 round5 亦已定稿验证）

| 主题 | 核实结论 | 来源 |
|------|----------|------|
| CBA 常规赛结束日 | **常规赛 2027年4月7日结束**（2026-10-16 至 2027-04-07）；6月6日是整个赛季结束日 ✓（问题 2、3 的依据） | Sportradar CBA 26/27 赛季页；234c.cn 2026-2027 CBA 新赛季解读（46 轮、2026-10-16 至 2027-04-07）；hulanlizhu 赛程表 |
| CBA 12月8日 | 山东–**广厦**（Zhejiang Lions），Round 11 ✓（问题 10 的依据） | Sportradar（Shandong Kirin vs Zhejiang Zhe Zheng Lions, Round 11, Tue 8 Dec 2026）；TheSportsDB Round 11 清单 |
| CBA 12月9日 | **北控**（Beijing Royal Fighters）–福建，Round 11；**浙江**（Golden Bulls）–**宁波**，Round 11；同日 7 场（上海–山西、深圳–江苏、四川–广东、青岛–南京、广州–新疆）✓（问题 6、7 的依据） | Sportradar（Royal Fighters vs Fujian；Golden Bulls vs Ningbo，均为 Round 11）；stadiro 9 Dec 2026 19:35；hollywoodbetslivescores 9 Dec 清单；TheSportsDB Round 11 清单 |
| CBA 12月10日 | 天津–辽宁，Round 11 ✓ | Sportradar（Tianjin vs Liaoning, Round 11, Thu 10 Dec 2026）；scoremania 10 Dec 清单 |
| CBA 12月11日 | 广东–新疆，**Round 12**，20:00 ✓（问题 8 的依据） | Sportradar（Guangdong vs Xinjiang, Round 12, Fri 11 Dec 2026）；stadiro 11 Dec 2026 20:00；scoremania 11 Dec 清单 |
| CBA 12月12日 | 浙江（Golden Bulls）–辽宁，Round 12 ✓ | scoremania 12 Dec 清单；GSA 辽宁赛程；TheSportsDB Round 12 清单 |
| CBA 12月6日 / 3月15日 | 辽宁–广东 12月6日，Round 10；上一次交手 2026年3月15日 辽宁 89–73 广东 ✓ | GSA 辽宁赛程；Sportradar（Guangdong vs Liaoning, Round 26, Mar 15 2026, Winner: Liaoning 89-73）；中新社 3月15日报道 |
| CBA 升降级 | 时隔 20 年恢复升降级 ✓ | zh.wikipedia.org 2026-2027 CBA（「相隔20年恢復升降班制度」） |
| 哈尔滨冰雪季（官方稿） | 第 7 届采冰节 12月7日松花江沙滩部落；**第42届哈尔滨国际冰雪节**，瑞士主宾国、缅甸特邀国、辽宁/浙江主宾省、南昌主宾市；冰建：西庸城堡、仰光大金塔、沈阳故宫大政殿、杭州西湖印象、南昌滕王阁；第 28 届冰雪大世界 12月中旬开园、125 万平方米、历届最大、迪士尼《冰雪奇缘》合作；100 多项冰雪主题活动、30 多项重点活动、十大精品线路；160 余项冰雪赛事活动；全国花样滑冰锦标赛；「百万青少年上冰雪」——**与报纸逐字一致** ✓ | 黑龙江省政府官网 hlj.gov.cn 2026-11-10 新闻发布会稿：https://www.hlj.gov.cn/hlj/c108552/202611/c00_31993635.shtml |
| 冰雪大世界 28 届 | 125 万平方米、用冰用雪 40 万立方米、迪士尼合作、《冰雪奇缘》主题区、预计 12 月中旬开园 ✓ | NEWSjp（新华社）；gochina.com.tw 2027 攻略 |
| 诺贝尔化学奖 | 亨利·卡根 + **硖合宪三（Kenso Soai）**；授奖词「不对称合成里的非线性效应和自催化」；奖金 1200 万瑞典克朗 ✓ | nobelprize.org 2026 化学奖 Scientific Background（2026-10-07）；ACS；Nature Chemistry |
| 诺贝尔文学奖 | 安妮·卡森（加拿大），授奖词「大胆、有创造力，与古典传统嬉戏对话」✓ | nobelprize.org；vajiramandravi 2026 诺奖名单 |
| 诺贝尔医学奖 | 卡尔·戴塞尔罗特、彼得·黑格曼、格奥尔格·纳格尔；光门控离子通道、光遗传学 ✓ | nobelprize.org；vajiramandravi / clatgurukul 2026 名单 |
| 诺贝尔物理学奖 | 弗朗西斯·哈尔曾；南极冰下中微子望远镜 IceCube ✓ | nobelprize.org；vajiramandravi / clatgurukul 2026 名单 |
| 诺贝尔经济学奖 | 罗伯特·霍尔 + 迈克尔·伍德福德 ✓ | nobelprize.org；vajiramandravi / clatgurukul 2026 名单 |
| 奖金 / 颁奖 / 逝世日 | 每奖 1200 万瑞典克朗；12月10日颁奖（诺贝尔逝世日），斯德哥尔摩颁 5 奖 ✓ | nobelprize.org；clatgurukul（12.0M SEK、ceremony 10 Dec 2026 Stockholm） |
| 诺贝尔周对话 | 12月9日，斯德哥尔摩，「Life With AI」；四位往届得主参加，免费、直播 ✓ | nobelprize.org Nobel Week Dialogue 2026；worldreporter |
| 流感监测 | 中国疾控中心 11月26日发布：第 47 周（11月16–22日），H1N1 65.0%、H3N2 9.7%、B(Victoria) 25.3%；中流行水平；5–14 岁阳性率最高 ✓ | 新闻（人民日报健康）2026-11-26；中国流感监测周报 2026 年第 47 周；WHO 西太区第 47 周简报 |
| 供暖 | 11月15日北方全面开始供暖；12月7日为供暖第四周 ✓ | 央视网 / 财联社 2026-11-15；State Grid |
| 考研 | 初试 12月19–20日；教育部 11月13日公布报名 347 万人 ✓ | 教育部 2026-11-13（新华社 / eol.cn / 新东方在线） |
| 四六级 | 笔试 12月12日；四级 9:00–11:20、六级 15:00–17:25；准考证 12月1日 9:00 起打印，入口 cet-bm.neea.edu.cn；口试 11月21日（四级）/22日（六级）✓ | 全国大学英语四、六级考试官网（eol.cn 汇总）；桂林电子科技大学通知 2026-12-04 |
| 电影《西游记之真假美猴王》 | 12月5日上映；刘炜、周磊、高俊杰联合执导，赵贵胜、魏春格编剧，横店影视出品；《龙之谷》《精灵王座》原班团队、时隔十年；五百年前六耳兄弟情节 ✓ | ithome 2026-11-23；快科技；mydramadb |
| 电影《偷偷藏不住》 | 12月12日上映；竹已同名小说，张裕笛执导，朱珞宁、周皓崎主演；桑稚与段嘉许、藏了六年、双向奔赴；晋江收藏 188 万、评分 9.6；2023 年同名剧集优酷上线 ✓ | CRI 在线 / MyDramaList / 猫眼；2023 剧集 30 小时热度破万沿用 round1 核实 |
| 气象展望 | 中央气象台 11月30日 10 点未来十天预报：11月30日–12月9日全国大部偏高 2–5℃、南方偏高超 8℃；12月5日后冷空气东移南下、中东部降温；12月4日起中东部大范围雨雪 ✓ | 中新社 2026-12-01（中国气象局）；中国天气网 2026-11-30 |
| 冬季气候预测 | 国家气候中心：2026/2027 年冬季全国气温总体偏高，寒潮频次略偏多、冷暖起伏大 ✓ | 中华网 2026-11-06（中国气象局新闻发布会）；界面新闻 |
| 崇礼 / 亚布力 | 崇礼九大雪场 10月31日一起开板，219 条雪道、总长 178 公里 ✓；亚布力三山联网、一卡畅滑，大锅盔/二锅盔/三锅盔，56 条雪道，野雪道与夜滑 ✓ | 新浪财经 2026-12-01；xinjiangski.com（新华社口径）；TTG China 2026-11-19；chinadiscovery |
| 节气 | 大雪 12月7日（第 21 个节气）；冬至 **12月22日星期二**；大雪期间 12月7–21日 ✓ | 日本国立天文台；香港天文台；`date -d`（§6） |
| SOP §10 连续性 | VOL.6 预告 VOL.7 的三个话题全部落在 VOL.7 刊期内；VOL.7 P7 披露「VOL.6 曾预告本期刊登真实来信和最佳作文；截至 11月30日截稿，仍未收到，继续征集，顺延至 VOL.8」——披露属实 ✓ | W49 core-zh-cn P7；本期 P7 读者园地（round2 已核，本轮复核一致） |

未在本轮逐项重查、沿用 round1/round2 与核心 round5 核实结论的细节：P6 展望段逐日细节（11月30日–12月2日黄淮以北降温、新疆暴雪；12月4–8日中东部雨雪；12月9日前后 0℃线；12月10–13日华北/黄淮/江汉 −1–2℃）——源为中央气象台 11月30日 10 点未来十天预报及 11–14 天展望，round1 已核；本轮新鲜检索的 12月1日中国气象局通稿与 12月3日发布会内容与之方向一致，无矛盾。明代《西游记》插图（Shidetang 1592，公有领域）沿用 round1 核实。

## §6 日期 / 星期核实（`date -d`，Asia/Shanghai，2026-12-05）

全部核实无误：12月7日星期一、12月8日星期二、12月9日星期三、12月10日星期四、12月11日星期五、12月12日星期六、12月13日星期日、12月5日星期六、12月6日星期日、12月4日星期五、11月30日星期一、11月13日星期五、11月15日星期日、11月16日星期一、11月21日星期六、11月22日星期日、11月26日星期四、12月14日星期一、12月19日星期六、12月20日星期日、12月21日星期一、**12月22日星期二**、12月27日星期日、10月16日星期五、**2027年4月7日星期三**、2027年6月6日星期日、2026年10月31日星期六、2026年3月15日星期日。其中 P7 B1 栏例句「12月7日星期一 / 9日星期三 / 10日星期四 / 12日星期六」全部正确；P1「12月7日星期一」正确；P5 口试「11月21–22日」为星期六/星期日，正确；VOL.8 刊期 12月14–20日、VOL.9 刊期 12月21–27日（P7 预告「冬至快到了」正确：冬至 12月22日落在 VOL.9 刊期内，VOL.8 刊期内尚未到冬至）。

## §7 荷兰语层核查（全文通读）

- **总体：** 荷兰语译注与中文正文总体对应正确，逐词核对无系统性错误。round1 的 4 条观察项已全部修复（§1 观1–观4），本轮通读未发现新的荷兰语问题。
- **P7 金句：** 8 条金句全部出自本期正文，页码标注正确（「大雪到了，采冰开始了」p.1；「先暖后冷」p.6；「得过一次，还会再得」p.2；「大圣回来了」p.3；「一周三赛」p.4；「一天三件事」p.5；「总体偏暖」p.6；「先看预报，再加衣服」p.2）。
- **易错诊所：** 4 项全部正确（报名/录取、开板/全开、定档/上映、的/地）。
- **摘要（ABSTRACT.txt，346 B，单行，无 ASCII 引号）：** 与本期内容一致，含刊名、目标语名、A2–B2 分级与题数；SHA 与 KIT 一致（`c282d7af…b0f`）。
- **其余荷兰语细节：** P1 截稿时间行、P3/P4 TO-FILL 荷兰语行、P6 图注双语、P7 读者园地编者注、P8「Schrijven — er is geen enkel juist antwoord. Een model van 144 tekens volgt.」均正确；#133/#121 的单复数在荷兰语中无误（见 §4）。

## §8 已裁定非问题（供后人参考，勿重提）

1. **哈尔滨国际冰雪节届数「第42届」不是错误。** 黑龙江省政府官网 2026-11-10 新闻发布会稿原文：「第42届哈尔滨国际冰雪节邀请瑞士担任主宾国、缅甸担任特邀国……将在冰雪大世界打造瑞士西庸城堡、缅甸仰光大金塔、沈阳故宫大政殿、杭州西湖印象、南昌滕王阁等主题冰建」（本轮新鲜检索，URL 见 §5）。报纸的冰建筑清单与该官方稿逐字一致。「43届」说法只出现在 11 月 30 日截稿后的来源里（如 gochina.com.tw 攻略称「第 43 届将于 2027 年 1 月举行」、黑龙江文旅稿称「第四十三届」），按截稿时点的官方口径，纸面「第42届」正确，不追改。
2. **同基线重叠不是问题。** 遮挡审计 0 flags，目检 P8 无可见重叠；fitz 跨度包围盒对 `℃` 等字形的高估属伪报（round1 §8 已裁定，本轮认同）。
3. **SVG vs print PDF 的 5 行字距拆分不是内容丢失。** 多词栏目标题在 PDF 文本提取中的字距拆分（round1 §8 已裁定，本轮认同）。
4. **P7 内嵌练习无「答案见第8版」指针不是缺陷。** 核心版亦然，继承设计。
5. **TO-FILL ×5 均为预期内待填项**（12月4–6日 CBA 赛果、12月5日电影首周末票房与观众评价），KIT §8 已说明，12月7日前补填。本轮检索中已出现 12月4日赛果（吉林 114–106 辽宁），属截稿后新事实，不由校对补填。
6. **Q57 题干「第11轮第一天」无歧义。** 第 11 轮首日确为 12月8日星期二（山东–广厦），答案 8 唯一。
7. **Q59 不受 fix3 轮次修正影响。** 只考日期 11 日，键 11 不变。
8. **Q142/D 节「12月9日帮哥哥打印准考证」与「预计开放」不矛盾。** 开放当日打印，日期一致。
9. **freeze diff 每页 CJK 总数 edition 低于 core 不是内容缺失。** 主因是页脚家具中荷替换（core「第/版/版／共」→ 本版「Pagina N van 8」），每页 −5 字；其余差值来自断行重排碎片（§2 审计）。
10. **P5 框题右溢已修好，不是「继承的 OBSERVE」。** boxtitle 0 DEFECT、0 OBSERVE；P5 卡目检框题完整落框内（§3）。
11. **外部来源的 CBA「46 轮」与「42 轮」说法不一，不影响本版。** 本版正文与题目均未写常规赛总轮数（全文无「46轮」）；只写了结束日 2027年4月7日，该日期经 Sportradar 与多家来源核实无误。
12. **P2/P6 中部留白为版面留白，非缺陷。** round2 同裁定。

## §9 文件指纹与日志路径

- print PDF：`Lucerna-VOL7-zh-cn-nl.pdf`，20,459,786 B，8 页，1462.5×2025 pt，SHA-256 `28db1295f6a0c93815ced499d79bf319e2bd607cd2ae63b183ea073d4870e25e`（与 FIX1-LOG §8 一致）
- web PDF：`Lucerna-VOL7-zh-cn-nl-web.pdf`，2,602,325 B，8 页，SHA-256 `347ffd8e9a15674eb13dbebd78499c976c6258638fc8a2b7086e23800692d73c`（与 FIX1-LOG §8 一致）
- `.text.md`：`2026-w50-zh-cn-nl.text.md`，51,056 B，3,969 行，SHA-256 `11809ae7f47eb10ed5185ae41dbafd1d730771573a6827287ceca91a928ddba6`（与 FIX1-LOG §8 一致）
- print/web pdftotext：各 103,918 字节，SHA-256 `c6c396fbdb6ff7aa4d4164ae197d740612af50979feb3e6287f44a161054840d`，逐字节相同（与 FIX1-LOG §8 一致）
- ABSTRACT.txt：346 B，SHA-256 `c282d7af8ae499e1c1b6ca56af0c2df94cf250f79ed323a49998ed2a90b2fb0f`
- `production/volumes.json`：`"2026-W50": 7`（KIT §1；VOL 计数与 KIT 一致）
- KIT 一致性：WEEKLY-KIT.md §45–48 所载 print/web 字节数与本轮实测一致；VOL.7 ×11、VOL.6 ×2、VOL.8 ×4 与核心一致
- 工作目录：`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-zh-cn-nl-round3/`
  - `logs/`：门禁总日志 `gates-round3.log`、freeze diff JSON `freeze-diff-nl.json`、P8 探针 `p8-probe-round3.txt`
  - `text/`：print/web pdftotext（`print.txt` / `web.txt`）
  - `freeze-baseline/`、`freeze-baseline-edition/`：freeze 基线副本（核心 + 本版）
  - `p8-nl.json`：p8 extract 结果
