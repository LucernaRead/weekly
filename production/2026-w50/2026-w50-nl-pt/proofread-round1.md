# Proofread round1 — 2026-w50-nl-pt

- 版：2026-w50-nl-pt（目标语荷兰语 × 读者母语葡萄牙语）
- 刊期：2026-12-07–2026-12-13，VOL.7
- 校对：round1 全量独立重核（SOP §8），2026-12-02
- 产物建成：2026-12-02 10:04–10:22，基于 core-nl build 12（fix1 已修）
- 本地 HEAD：b9423b75（git fetch 失败，未 fetch/reset/commit；本报告只写版目录，不改 index.json）
- **结论：定稿。零 blocking 缺陷。**

## 1. 交付物齐全与身份核对（KIT §9 全合）

| 交付物 | 大小 | SHA-256 |
|---|---|---|
| print PDF `De-Lucerna-VOL7-nl-pt.pdf` | 11,385,738 B | `fc8d1914fa3b584682b603b083cfbcca19f81532c3f918aa3f954bb17b40bf93` |
| web PDF | 1,638,097 B | `c004bf5d66974372fba56e930379fa7e8ee42303f85d2689c13b66cb45903b46` |
| `.text.md` | 49,882 B | `579bb5d370db806fc00494c31ffff73e63623e95b92a1c6fd6d8a03ecd583be6` |

- print/web 各 8 页；两 PDF 文本层逐字节相同（各 48,513 B）。
- ABSTRACT.txt、WEEKLY-KIT.md、8 个 SVG、8 张卡片 PNG、assets 全部在位。
- fix1 错误串（PSV 场地反转句、旧 Top 40 排名）在 print 文本层 0 命中。
- 注册表：仓库根 `index.json`（769 条）目前尚无任何 W50 条目——本周仍在生产中、周 index 尚未刷新，属预期状态，非本版缺陷。

## 2. 核心 fix1 五层复核（源码 / SVG / print / web / .text.md）

nl-es 于 2026-12-02 01:52 UTC 因两处核心级事实错误撤销交付；本版从修后 core（build 12）生成，五层逐项复核全部在位：

1. **PSV–Go Ahead Eagles 场地**：正文 "won met 4–0 van Go Ahead Eagles"（P4 正文、Q57、P7 金句 #5、Q138 葡语 key "venceu 4–0 em casa"），共 4 处一致，主场 Philips Stadion。
2. **Top 40 第 48 周官方榜重写**：Babydoll #1、Flower In A Hurricane 升 10 位至 #7、Last Christmas / Mariah Carey 本周不在 Top 40 内。
3. **3voor12 现在时**："spelen live"（现在时，无过去时残留）。

## 3. 150 题逐题独立重推——全部正确

- 编号 1–150 连续（142 条编号行 + 分组匹配题 25–28、141–144）。
- 难度：A2 48 / B1 71 / B2 31；按页 P1 10、P2–P6 各 18、P7 12、P8 38；题型计数与 KIT 一致。
- 算术重算：Q45（7−1=6）、Q46（71−34=37）、Q85（34+28=62）、Q87（34+28+22+16=100）。
- Q150 模范文正好 100 词。
- P7 8 条金句逐字核对 P1–P6 正文，无出入。
- P2 匹配 key（25=d、26=a、27=b、28=c）与 P8 匹配 key（141=c、142=a、143=b、144=d）均对卡片上印的选项字母核实无误。

## 4. 日期 / 星期——`date -d`（Europe/Amsterdam）全核，0 出入

2026-12-07 周一、2026-12-06 周日、2026-12-13 周日（将临期第三主日）、2026-12-11 周五（Gouda）、2026-12-12 周六、2026-12-14 周一、2026-12-25 周五、2026-12-08 周二、2026-12-09 周三、2026-12-10 周四、2026-12-15 周二、2026-11-12 周四、2026-11-17 周二、2026-11-28 周六、2026-12-04 周五、2026-12-05 周六、2026-12-19 周六、2026-11-01 周日、2026-12-01 周二、2026-11-09 周一、2027-02-28 周日、2027-01-01 周五、2027-01-17 周日、2027-01-31 周日、2026-12-30 周三。

## 5. 事实新鲜核实（2026-12-02 公开来源逐项）

- **Klassieker Feyenoord–Ajax 1–1（11 月 29 日）**：Brandt 4' 0–1、Valente 8' 1–1、Paes 67' 扑出 Ferri 点球；Feyenoord 跌至第 6（ajax.nl、1908.nl、sportradar）。
- **PSV–Go Ahead Eagles 4–0，Philips Stadion，11 月 28 日**；积分 PSV 32、Twente 30、Ajax 29。
- **Eredivisie 第 14 轮 9 场全核**（fr12.nl）：Groningen–Willem II 1–1、Excelsior–Telstar 1–0、PSV–GAE 4–0、Cambuur–Sparta 2–2、ADO–Utrecht 3–4、Fortuna–Heerenveen 1–2、Feyenoord–Ajax 1–1、PEC–AZ 1–1、NEC–Twente 0–1；积分榜 PSV 32 / Twente 30 / Ajax 29 / AZ 27 / Heerenveen 27 / Feyenoord 26。
- **欧战**：Real Madrid–PSV 5–1（11 月 24 日，MD5；Perišić 点球，PSV 半场 0–1 领先，皇马下半场连入 5 球）；Feyenoord–Porto 0–1（Targhalline 乌龙 2'）；Sparta Prague–AZ 2–4（0–2 落后逆转，11 月 26 日）；NEC–Rennes 3–1；5 轮后 NEC 10 分、AZ 9 分。
- **Top 40 第 48 周官方榜**（top40.nl）：Babydoll #1（第 4 周）、Flower In A Hurricane 升 10 位至 #7（最快攀升）；Last Christmas / Mariah Carey 本周不在榜内。拼写注：报纸作 "Babydoll"（与 Spotify 一致），top40.nl 新闻作 "Baby Doll"——拼写变体，非缺陷。
- **Spotify 11 月 28 日日榜**：Babydoll #1（11 月 29 日榜 #1 且连续 32 天榜首；11 月 30 日仍 #1）、Mariah Carey #5（Kworb Spotify Daily 周快照：荷兰 #5，124,918 次播放）、Last Christmas #4（与相邻日榜一致：11 月 29 日 #2、11 月 30 日 #6，流量走势吻合）。
- **F1**：Antonelli 2026 总冠军 427 分；Verstappen 第 2，316 分；阿布扎比收官战 2026 年 12 月 6 日周日。
- **Gouda bij Kaarslicht**：2026 年 12 月 11 日周五，第 71 届，14:00–22:00；仪式 19:00 开始、约 19:50 倒数点亮圣诞树；因 stadhuis 装修至 2027 年中，仪式移至 Waag 前；圣诞树来自 Kongsberg，20–30 米；传统始于 1956；约 20,000 访客；荷兰最古老灯光节；Omroep West / Gouwestad TV / Cinema Gouda 直播。
- **Dickens Festijn Deventer**：第 34 届，12 月 12–13 日，10:00–17:00（官网口径；两家次级来源称 18:00 关门，报纸从官网），Bergkwartier，€7.50 线上 / €9 门口，7 岁及以下免费，950+ 角色。
- **Belastingplan**：VVD 一院党团 9 人（2023 年赢得 10 席、1 人分裂出走，Fractie-Van de Sanden）；11 月 17 日周二宣布支持（Metro、accountancyvanmorgen）；二院 76–74 通过；一院全会辩论 12 月 7–8 日、投票 12 月 15 日周二；34 + 9 = 43 席多数。
- **3voor12 Award 2026**：Elmer 凭 MAN, OH MAN! 获奖，11 月 26 日晚 3FM 公布；第 23 届得主；Song van het Jaar 节 12 月 4 日周五 TivoliVredenburg，IJSLAND、De Staat、J.Bernardt、IDA、Milolaathetlukken；投票自 11 月 9 日起。
- **Expeditie Robinson 2026**：11 月 1 日周日 RTL 4 开播，19 名选手；第 7 集 12 月 13 日周日 20:00；4 集后出局 3 人（Maxime Meiland、Eliyha Altena、Omar Souidi）；决赛第 18 集 2027 年 2 月 28 日周日。
- **年度词**：Cambridge "human"（11 月 18 日）、Collins "mogging"（11 月 3 日）；牛津 12 月 1 日公布得主（报纸只写公布日期，未点名）。
- **第 16 轮赛程 12 月 12–13 日**（KPN 赛程核实）：周六 Utrecht–Fortuna 16:30、Heerenveen–GAE 18:45、PEC–Excelsior 21:00；周日 PSV–Telstar 12:15、Groningen–Feyenoord 14:30、Willem II–ADO 14:30、AZ–NEC 16:45、Ajax–Cambuur 20:00；Twente–Sparta 推迟至 2027 年 2 月初（sportradar：2027 年 2 月 6 日周六；KPN 写作 "6/7 februari"）。
- **欧战 12 月 8–10 日赛程**：Viking–Feyenoord 12 月 8 日周二 18:45，Stavanger Lyse Arena；PSV–Atlético 12 月 9 日周三 21:00，Philips Stadion（UCL MD6）；AZ–Sturm Graz 与 Ararat-Armenia–NEC 12 月 10 日周四 18:45（UEL）。
- **Jenning de Boo**：锁骨骨折（与 Kjeld Nuis 自行车训练相撞，11 月初），手术，缺席 Thialf 世界杯 12 月 4–6 日。
- **Top 2000**：第 28 届；投票 11 月 30 日 08:45 至 12 月 7 日周一 16:00，最少 5 / 最多 35 首；Top 10 于 12 月 7 日 17:00–18:00 公布；完整榜单 12 月 14 日周一；12 月 25 日 00:00 起 NPO 3 全程电视直播（首次全程上电视）；开幕秀 12 月 24 日 23:00 NPO 1；投票巴士巡回荷兰（上周六 Groningen、周日 Diepenheim，每日 12:00–16:00）；Café 门票 12 月 12 日周六 10:00 开售（songteksten.net 2026 年消息）。
- **圣诞市场抽查**：Haarlem 12 月 11–13 日、近 350 摊、12 个地点、免费；Dordrecht Decembermarkt 12 月 10–13 日；Leiden 12 月 11–13 日及 17–20 日；Groningen 瑞典圣诞市场 12 月 12–13 日、€10、Oude Suikerfabriek；Utrecht Molen de Ster 冬市 12 月 12–13 日、免费、45–50+ 摊；Zeist Kerststad 12 月 13 日（另 12 月 20 日）、Marktplein + Emmaplein、275+ 摊/餐车（">250" 成立）、免费；Valkenburg 洞穴市场（Gemeentegrot）11 月 13 日–12 月 30 日、€9（周一–周四）/ €11（周五–周日）线上价（"tot 30 december, 9 tot 11 euro" 正确；1 月 3 日是 Kerststad 全城活动的截止日，非洞穴市场）；Amsterdam Light Festival 11 月 26 日–2027 年 1 月 17 日、第 15 届；Winter Efteling 11 月 16 日–2027 年 1 月 31 日。
- **Sinterklaas 告别（12 月 6 日周日）**：Muiden Muiderslot——场地 17:00 开放，17:15 Slotplein 告别，随后约 15 分钟灯笼游行至码头，船约 17:45 离开（muiderslot.nl 官网）；Coevorden——市政许可显示活动 17:30–19:30（Kasteel 至 Binnenhaven），"约 18:30 告别时刻"落在许可时段内，精确时刻未见独立来源（见 §7 残留说明）。

## 6. 机械门禁独立重跑（日志见 scratch 目录）

- `p8.py extract`：150/150。`p8.py compare` vs core：**CLEAN**，missing=[]、extra=0、keydiff=[137, 138]（葡语重定向翻译 key，预期内）。
- `occlusion_audit.py`：自测 OK（6 类植入全触发），**0 flags**。
- `boxtitle_check.py`：25 标题、251 正文行，**0 DEFECT**、0 OBSERVE。
- `spill_sweep.py`：27 框、52 候选，**0 SPILL**、52 OBSERVE。
- `freeze.py diff`（core vs 本版 SVG）：rc=0；新增 456 个拉丁串（葡语讲解层，预期内）、新增 8 个 CJK 字符——全为 U+3000 全角空格；被删串程序化扫描：无荷兰语正文被删（仅中文层串、gloss 碎片与答案行，答案行均以葡语 gloss 形式重新加回）；fix1 错误串在 diff 中 0 命中。
- `freeze.py baseline`（本版）：**未能重跑**——rc=120，复制 build 目录时磁盘配额爆满。这是环境故障，非版缺陷；builder 自有 baseline（8/8 OK）记于 KIT §7。
- **P8 最小字号独立重核**：PyMuPDF（tools venv，fitz 2.1）实测 print PDF：P1–P5、P7 最小 11.625pt，P6 最小 12.750pt，**P8 最小 10.125pt**（392 spans），与 KIT 声称一致。

## 7. 目检 8 卡（P1–P8 PNG）

全部干净：无溢出、无重叠、无页脚侵入、无缺图；页脚 "Página N de 8"；P7 金句、PAS OP、HET WOORD、读者来信、VOLGENDE WEEK 框均合框；P8 答案表完整至 150。

## 8. 问题清单

### Blocking：无。

### 非 blocking 观察（冻结 core 的既有 quirks，nl-es round1 已记，不作缺陷）

1. **P1 数字框 "28 — e editie"**：`e` 前多一空格。位置 P1。建议：core 层修（本版不改）。
2. **P2 LICHT 框 gloss 冗余**："Luz de velas: a luz das velas"。位置 P2。建议：core 层精简（本版不改）。
3. **"Babydoll" vs "Baby Doll"**：报纸拼写与 Spotify 一致；top40.nl 新闻作 "Baby Doll"。拼写变体，非缺陷，无需改。

### 残留说明（已尽力核实，不构成 blocking）

- **Coevorden 告别精确时刻**：报纸 "rond 18:30 uur"；市政许可只证实活动在 12 月 6 日 17:30–19:30 举行，18:30 落在其内；"rond" 已作模糊处理。无反证。
- **Spotify Last Christmas 11 月 28 日 #4**：11 月 28 日当日榜无直接快照；Babydoll #1 与 Mariah #5 有直接佐证，Last Christmas #4 与相邻两日榜单（11 月 29 日 #2、11 月 30 日 #6）及流量走势一致。无反证。
- **freeze baseline 未重跑**：磁盘配额所致（见 §6）；builder baseline 8/8 OK 在 KIT §7 有记录。
- **磁盘配额**：校对中途 `/home/hatch` 配额（约 105G）爆满，写盘失败、两次 browser.search  spool 写失败（Top 2000 与 Belastingplan 的首次查询未重复执行）；后配额缓解，上述两项已通过相邻独立查询在本轮内新鲜核实完毕；本报告最终成功写入版目录。配额属环境问题，与版质量无关。

## 9. Scratch 与日志

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-pt-round1/`：`print.txt`、`web.txt`（文本层，各 48,513 B）、`p8-extract.log`、`p8-compare.log`、`occlusion.log`、`boxtitle.log`、`spill.log`、`freeze-diff.json`、`freeze-diff.log`、`freeze-baseline.log`。
