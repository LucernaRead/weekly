# Lucerna 简体中文周报 × 日语 — VOL.7 / 2026-W50 WEEKLY-KIT

刊期：2026年12月7日（星期一）– 2026年12月13日（星期日）。VOL.7。
目标语：简体中文。讲解层：日语（fan-out 版；核心为 core-zh-cn）。
构建：2026-w50-zh-cn-ja（`production/2026-w50/2026-w50-zh-cn-ja/`）。

## ✅ 出厂结论：已定稿（proofread-round5.md，2026-12-05，结论：定稿，本轮零问题；定稿范围为 TO-FILL 填数前版本）

本 KIT 由 B 组渲染员独立渲染并重跑全部标准门禁后写就（2026-12-02；日志见 RENDER-LOG.md）。
**29 项硬门禁通过，6 项失败**——失败同根因：版源码（2026-11-30 16:44）未同步核心
round3/round4 的 fix（P3 诺贝尔奖人名/段落、P4 CBA 赛程、Q54/Q112 答案键；见 §7）。
版自身版式无缺陷（occlusion 0 flags、boxtitle 0 DEFECT、spill 0 flags）。
**2026-12-05 FIX1 已修完上述 6 项失败的全部根因**（P3 人名、P4 赛程/日期/Q54 键、Q112 键、
P8 答案 69/30/124、P7 下期预告；见 FIX1-LOG.md 与 §11）：重渲染后机械门禁全绿
（freeze baseline 8/8、p8 compare CLEAN keydiff=[]、occlusion 0、boxtitle 0 DEFECT、
spill 0、print/web 文字层逐字节一致、P8 最小 9.98 pt），§3 数字为修复后实测值。
（2026-12-05 补记：上句所指的那一整轮版专属全量校对已由 proofread-round5.md 完成，零问题，本版已定稿；原句：**修复未修不等于定稿**：仍须再做一整轮版专属全量校对（SOP §8，一整轮零问题才算定稿），方可交付、入仓。）
版目录内的 proofread-round1/2.md 是核心报告复印件（见 RENDER-LOG §1），不能验证本版。

## 1. 规格

- 8 页，1950×2700 px/页，4 栏；视觉规范按 SOP §1.1（新闻纸 `#fbfaf6`、书衣绿 `#37402f`、橄榄绿 `#46581f`）。
- 刊头：简体中文无冠词，只用 Lucerna 本名（SOP §1：Le 只是法语的；中/日/韩/俄等无冠词语言不加冠词）。
- 家具字符串取自 `tools/tables.json`；VOL 号 7（`production/volumes.json` 已含 `"2026-W50": 7`，未手改台账）。
- 构建代码：`run.py`（入口）、`content12.py`、`content34.py`、`content56.py`、`content7.py`、`content8.py`、`bslib4.py`、`svglib.py`、`render.py`、`render_pdf.py`（与核心同构，只译讲解层，核心层不动；`render_pdf.py` 的 BASE 仍指向 core-zh-cn，本次未运行它）。
- Python 一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`，永不去 /tmp。本次渲染取了渲染锁（见 RENDER-LOG §0）。

## 2. 逐版内容

内容与核心 `core-zh-cn` 相同（目标语层逐字一致为目标，见 freeze diff §3：ja 读者新增 CJK 4,714 字为日语讲解层所致，预期内），
讲解层译成日语。核心各版主题见核心 KIT §2：

- P1 头版 — 「大雪到了，采冰开始了」（A2，Q1–10）：大雪交节、哈尔滨采冰节、冰雪大世界、CBA 焦点战预告。
- P2 生活 — 「流感换了主角，冬天怎么过？」（A2→B1，Q11–28）：流感第 47 周监测（H1N1 65.0%）、疫苗。
- P3 文化 — 「大圣上映了」+「12月10日，诺贝尔奖颁奖了」（A2→B1，Q29–46）。
- P4 体育 — 「CBA一周三赛：辽宁连打两个客场」（B1，Q47–64）。
- P5 青年 — 「12月12日：一天三件事」（B1，Q65–82）：四六级、电影《偷偷藏不住》、双十二。
- P6 时事深读 — 「先暖后冷，怎么同时成立？」（B2，Q83–100）：未来十天预报、气温距平图。
- P7 语言专栏 — 词语聚焦 + 读者园地 + 下期预告（A2→B2，Q101–112）。
- P8 综合评估 + 全部答案（Q113–150）：A 判断对错 Q113–120；B 大测验 Q121–130；C 完成句子 Q131–140；D 读一读答一答 Q141–146；E 情景说话 Q147–149；F 写一写 Q150（范文 144 字）。

题数 TOTAL **150**（A2 54 / B1 72 / B2 24；按页 10/18/18/18/18/18/12/38；run.py 实测）。

## 3. 实测量化（每数必有来源命令，见 §6；fix5 重渲染 2026-12-05 20:43–20:45 UTC 后更新，旧值括号内注明已取代；门禁全记录见 `scratch-zh-cn-sync-b/SYNC-LOG.md`）

- print PDF `Lucerna-VOL7-zh-cn-ja.pdf`：**22,479,804 字节**，8 页，2026-12-05 20:43 UTC（fix5 重渲染）；
  SHA-256 `533fc62423e67974c62c3b941a1b26bac95bb5de1948be1f37980bd484cd26ed`
  （`sha256sum` + `stat`，`scratch-zh-cn-sync-b/ja/products-sha.txt`；旧值 22,479,808 B / `4c06c325…` 已取代——fix5 前版本）。
- web PDF `Lucerna-VOL7-zh-cn-ja-web.pdf`：**3,000,345 字节**（< 7 MB），8 页，2026-12-05 20:45 UTC（fix5 重渲染）；
  SHA-256 `ae598c41a34221c41fdca161f897ffa213210701517dfcca19e8bd47f136e511`
  （旧值 3,000,350 B / `c55353ba…` 已取代）。
  webpdf.py 用 JP 字体裁切（LucernaNotoSansCJKJP / LucernaNotoSerifCJKJP）。
- 文字层：`pdftotext -layout` print/web 输出均为 **89,568 字节、逐字节相同**，
  SHA-256 `a6d0a09968d5e6880e8db8fcdb82975d49a0d928f1b2ea8607240810aaec25a8`（旧值 `0d5c3a8c…` 已取代）；
  plain `pdftotext` 各 50,758 字节，亦逐字节相同。
  逐页 token 比对 posdiff 0 / msdiff 0（P1–P8 全绿）。print/web 文字层逐字节一致 ✓。
- P8 答案区最小字号：print PDF 第 8 页答案区 843 个文字段，**最小 9.98 pt**（中位数 9.98 pt），
  **0 处低于 9.75 pt 底线**（SOP §1.1：目标 ≥11.25 pt，底线 9.75 pt）✓。
- `.text.md` `2026-w50-zh-cn-ja.text.md`：**53,536 字节**，4,664 行；
  SHA-256 `3dc9b7c3ab6089ffff7a1f096ff49876e7edb4e568664957eb7516a28c4f5954`（旧值 `cfccfe0f…` 已取代）；
  8 个版面节齐全（`===== p1-touiban.svg =====` … `===== p8-ceyan.svg =====`，SVG 格式，与 W50 核心同格式）；
  stub 导出逐页行数与核心一致（113/116/103/110/103/108/97/300，总 2,118 行），题号 1–150 齐全；
  `答えは 8 ページ` 指引 ×5；TO-FILL 5 处（与 SVG、PDF 文本一致）。本版此前无 `.text.md`，本次新导出已落盘。
- `ABSTRACT.txt`：**346 字节**，单行，无 ASCII 双引号；
  SHA-256 `3b634a160d544806cf99c8b6e5bea1d0d1d116620dacc2dfa4abd375ad8a0e0c`。
  全文（日语）：“『Lucerna』簡体字中国語週刊 VOL.7、2026年12月7日～13日、日本語解説版：大雪と氷採り、インフルエンザH1N1、ノーベル賞授賞式、CBA週間3試合、12月12日の三事と「先暖後冷」の予報 — 150問の練習と全解答、レベルA2～B2。本物の中国語ニュースで中国語を学ぶ。”
- SVG 哈希（渲染后实测，12 位前缀；全值见 FIX1-LOG.md §4）：
  p1 `5d23b28feae293f6`、p2 `c26cb12c6302ea6e`（未变）、p3 `c5dee4516b2c2cd2`、p4 `933ea3afb6d23e1d`、
  p5 `c940ee0a5d9dc0dd`（fix5 唯一变化；旧 `59f0f5b0b62358c2` 已取代）、p6 `4cd57b56357ced3c`（未变）、p7 `5b0924c6103d57ef`、p8 `187497e6b32f9970`。
  （freeze repro 复验：重跑 run.py 后 8/8 SVG 字节一致；仅 p1/p3/p4/p7/p8 变化——此为 FIX1 时；fix5 后仅 p5 变化，其余 7 张与 FIX1 后一致，见 `scratch-zh-cn-sync-b/ja/new-svg-real-sha.txt`。）
- VOL 计数（SVG 源码，与核心逐页一致）：VOL.7 ×11、VOL.6 ×2（仅 P7 读者园地披露行）、VOL.8 ×4（仅 P7 顺延行 + 下期预告）、VOL.5 ×0。
- TO-FILL：SVG 5 处、PDF 文本 5 次、.text.md 5 处，按页 P1 ×1、P3 ×2、P4 ×2——与核心一致，见 §8。

## 4. 趋势 / 事实来源

本版未引入新事实：核心层与核心逐字一致为目标（freeze diff 仅日语讲解层新增 CJK），讲解层只译不增。
全部事实来源见核心 KIT §4（流感第 47 周中国疾控中心周报、中央气象台 11月30日预报、
诺贝尔奖 nobelprize.org、四六级中国教育考试网、考研教育部 11月13日、CBA 赛程、采冰节等）。
TO-FILL 两项未填（见 §8），调研日后事实不得预写。
**注意**：本版 P3 诺贝尔奖人名（“菅井贤藏”）与 P4 赛程为核心 round3/round4 之前的旧版，
待同步修复（见 §7、§9），修前不得以本版为准引用这两处事实。

## 5. 图片授权

与核心共用同一套图片（本次实测 MD5 与核心逐一相同）：

| 文件 | 页 | 内容 | 授权 | MD5 |
|---|---|---|---|---|
| ice.jpg | P1 | 哈尔滨冰雪节的雪教堂 | CC BY 2.0 | 5bf4e00af63281cc485ec631329c4f52 |
| flu.jpg | P2 | CDC 流感鼻喷疫苗接种照片 | Public domain | 6cab7502d7a1137d02cc8ec0070593a5 |
| xiyou.jpg | P3 | 明代《西游记》插图（1592 年世德堂本） | Public domain | 4a90236ec59c4c81e10636587cf2df63 |
| ski.jpg | P4 | 雪山和雪道 | CC0 | 3586e6471d842060cdcc7785e08a11e4 |
| study.jpg | P5 | 备考的书桌 | Public domain | 3870f9de40bac9a79920700464f7d026 |
| brush.jpg | P7 | 毛笔 | CC0 | 96a839c357538f777bcd37b8b127417c |
| writing.jpg | P8 | 写一写的手 | CC0 | 4e1bddb37c4cd2e8d0864814e79980b9 |

`assets/lucerna-moth.svg` MD5 `c22d616d8391af2caab71187097a8094`，与核心相同。图说用简体中文（核心层），出处见核心 KIT §5。

## 6. 复现构建与复现门禁

本次渲染命令（取渲染锁、过 500 MB 内存门；驱动脚本在 `hidden_files/w50/scratch-zh-cn-render-6b/render6b_a.sh`，日志 `render-ja.log`）：

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-zh-cn-ja
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # 生成 svg/（8 页）
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py      # 串行渲染 cards/（8 张 PNG）+ print PDF
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL7-zh-cn-ja-web.pdf  # web PDF
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_textmd.py <scratch>/ja/export 2026-w50-zh-cn-ja  # .text.md（SVG 格式）
```

门禁命令（驱动脚本 `render6b_b.sh`，日志 `gates-ja.log`；`V` = `tools/venv/bin/python`，`S` = `hidden_files/w50/scratch-zh-cn-render-6b`，`R` = `hidden_files/w50/scratch-zh-cn-fanout-c`）：

```sh
GATES_SCR=$S GATES_READ_SCR=$R $V $S/gates.py ja   # 全部 35 项机械门禁（occlusion / p8 / freeze / print-web / 字体 / 芯片 / §1.1 / boxtitle / 残留 / text.md / registry / 重导出）
$V $S/sweep_one.py 2026-w50-zh-cn-ja              # 栏外溢出扫查
sha256sum production/2026-w50/2026-w50-zh-cn-ja/Lucerna-VOL7-zh-cn-ja*.pdf production/2026-w50/2026-w50-zh-cn-ja/*.text.md production/2026-w50/2026-w50-zh-cn-ja/ABSTRACT.txt
```

## 7. 门禁记录（本次渲染后重跑，2026-12-02；日志在 `hidden_files/w50/scratch-zh-cn-render-6b/`）

gates.py RC=1：**29 项通过 / 6 项失败**。失败同根因（版源码未同步核心 round3/round4 fix），见表后。

| 门禁 | 结果 | 证据 |
|---|---|---|
| occlusion audit | ✅ 通过（rc=0） | `gates-ja.log`：自检 6 类全触发；**0 flags** |
| p8 extract 150/150 | ✅ 通过（rc=0） | `p8-ja.json`：noted=150 keys=150 |
| p8 compare vs core | ⚠️ 状态 CLEAN 但 keydiff 非空 | status CLEAN；keydiff=**[54, 112]**（见失败表） |
| freeze repro 8/8 | ✅ 通过（rc=0） | 重跑 run.py 后 8/8 SVG 字节一致 |
| freeze diff vs core-zh-cn | ✅ 通过（rc=0，ja 读者） | 新增 CJK **4,711** 字为日语讲解层，预期内（W48 前例） |
| print/web 文字层逐字节一致 | ✅ 通过 | pdftotext 各 50,703 字节、逐字节相同；逐页 token posdiff 0 / msdiff 0 |
| P8 最小字号实测 | ✅ 通过 | 最小 **9.98 pt**，0 处 < 9.75 pt；P8 答案区 843 个文字段 |
| P8 级别徽章 | ✅ 通过 | A2 13 / B1 23 / B2 2，与核心一致 |
| §1.1 SVG 审计 | ✅ 通过 | 纸色 `#fbfaf6` ×8；无离调 fill；无描边页框；VOL.7=11、VOL.5=0，与核心同 |
| boxtitle 栏头扫查 | ✅ 通过（rc=0） | 31 titles、629 body lines、**0 DEFECT、0 OBSERVE** |
| 残留语言扫描 | ✅ 通过 | 映射英文旧值残留 0；坏 token 0 |
| stub .text.md 逐页行数 | ✅ 通过 | 与核心一致（113/116/103/110/103/108/97/300，总 2,118 行） |
| shipped .text.md 页眉 | ✅ 通过 | 8 页眉顺序正确；53,481 B |
| 核心 SVG 重导出 | ✅ 通过 | 与盘上核心 `.text.md` 逐字节一致（50,274 B） |
| registry 无空 note | ✅ 通过 | 150 条 note 齐全 |
| 栏外溢出扫查 sweep | ✅ 通过 | `spill-ja.log`：**0 flags**（right>1890 or y>2690） |
| ABSTRACT.txt 在位 | ✅ 通过 | 346 字节，单行，无 ASCII 双引号 |

### 失败项（6 项，均为真实信号，非工具误报）

| 门禁 | 详情 |
|---|---|
| p8 keydiff empty | keydiff=**[54, 112]**（P8 印刷键与核心 P8 有两处不同） |
| freeze pure-CJK lines present | 956/963，缺 7 行：`：山东对广厦`、`卡甘和相井健三：他们发现了不对称`、`广厦`、`日星期三：北控`、`江苏，浙江` 等 |
| shipped text.md CJK removed ⊆ badge+pageline | removed 多出 广/厦/快/宁/赛/控/相/健/波（核心新词版缺失） |
| text.md CJK removed == badge only | 同上（stub 版） |
| text.md pure-CJK lines present | 254/258，缺 4 行：诺贝尔奖整段（含“相井健三”）、第 11 轮两行、第 12 轮一行 |
| registry 150 == core | 2 处不符：**Q54 键 版“6” vs 核心“7”；Q112 键 版“数据” vs 核心“数字”** |

失败根因（单一）：**版源码（2026-11-30 16:44）未同步核心 round3/round4 的 fix**——P3 诺贝尔奖“菅井贤藏”→核心现为“相井健三”及整段改写；P4 CBA 赛程第 11/12 轮改动（山东–广厦、北控、浙江–宁波、广东–新疆）；Q54/Q112 答案键改动。与 de 轮根因完全相同。版自身版式无缺陷。

### 未做的工作

- 本次渲染**未做全量人工校对**（目标语拼写、讲解层逐项对照、答案逐题复核均未做）——只做了机械门禁。
  即使上述失败修复后，仍须按 SOP §8 做一整轮版专属全量校对零问题才算定稿。
- 未 commit、未 push、未跑 insert.py、未跑 lint、未手改 index.json、未发 Discord。未改动任何源码。

## 8. TO-FILL 清单（2 项，5 处；与核心相同，填数前）

1. **CBA 12月4–6日赛果（含 12月6日辽宁–广东）**——调研日（11月30日）未发生，不得预写比分。
   - 出现处：P1 截稿时间行 ×1；P4 赛程表 TO-FILL 行 ×2。
2. **《西游记之真假美猴王》首周末票房与观众评价**——调研日未上映（12月5日上映），不得预写。
   - 出现处：P1 截稿时间行（同上）；P3 截稿前补填框 ×2。

## 9. 待办（FIX1 已做 1–2 项的修复部分；只剩版专属重校 + TO-FILL 补填）

1. ~~同步核心 round3/round4 fix 到本版源码~~——**FIX1 已完成**（2026-12-05，见 FIX1-LOG.md）：
   P3 诺贝尔奖人名“亨利·卡根和硖合宪三”已入产物；P4 赛程（山东–广厦、北控–福建、浙江–宁波、
   第12轮）、常规赛结束日 2027年4月7日、P1 日历、Notes“赛程”；Q54 答案键 6→7；Q112 答案键“数据”→“数字”；
   另修本版自有项：P8 答案 69“竹已”、30/124“兄弟”、P7 下期预告“冬至快到了”。
   遗留一笔：P5 匹配题 81“最后两周”待核心先定（核心仍为“最后两周”），本版暂未动。
2. ~~修后整期重渲染（取渲染锁）→ 从头重跑 §6 全部门禁（须全绿）~~——**FIX1 已完成**：
   2026-12-05 13:16 取锁重渲染，三产物 SHA 见 §3；机械门禁全绿（见 §11）。
   **仍须再做一整轮版专属全量人工校对（SOP §8）→ 方可定稿**。
3. 修复后 `.text.md` 与两 PDF 须重导/重渲染，SHA 以修复后实测为准——**已完成**，§3 数值为修复后实测值。

## 10. 红线合规

继承核心：无中国国内政治、无国际政治；12月13日国家公祭日不作选题（P1 日历只写「这一周的最后一天」）；
诺贝尔和平奖不写；神舟二十一号未采用。本版讲解层未引入新事实（freeze diff 仅日语讲解层新增 CJK）。

## 11. FIX1（2026-12-05，round3 9 项修复；详见 FIX1-LOG.md）

- 改 12 处源码：P4 常规赛结束日 2027年6月6日→4月7日、Q54 键 6→7；P4 赛程山东–广厦 /
  北控–福建（含补浙江–宁波一场）/ 12月11日第12轮、P1 日历山东对广厦、Notes 轮次→赛程；
  Q112 键数据→数字；P8 答案 69 竹已、30/124 兄弟；P7 下期预告“冬至快到了”（与核心逐字一致）；
  P3 诺贝尔人名“亨利·卡根和硖合宪三”已在源码，重渲染带出。P5 匹配 81“最后两周”未动（核心未定）。
- 重渲染 2026-12-05 13:16–13:18 UTC（三产物 SHA 见 §3）；机械门禁全绿：
  freeze baseline 8/8、freeze diff vs 核心 rc=0（新增 CJK 4,714）、p8 extract 150/150、
  p8 compare CLEAN keydiff=[]、occlusion 0 flags、boxtitle 0 DEFECT、spill 0 SPILL、
  print/web 文字层逐字节一致、P8 最小 9.98 pt、TO-FILL 5 处未动；旧串 13 项五层 0 命中。
  渲染锁等候：两轮 45 分钟 5 秒紧轮询超时（11:45–13:15，锁在约 10 个代理间流转），
  第三轮 13:16:22 取到，未动他人锁。
- 仍未定稿：须独立全量校对 round4（版专属，SOP §8）零问题方可定稿；TO-FILL 两项 12月7日截稿前补填后另走一轮确认。
