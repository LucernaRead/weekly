# WEEKLY-KIT — 2026-W50 简体中文周报 · 法语读者版（2026-w50-zh-cn-fr）

- 刊期：2026年12月7日（星期一）– 2026年12月13日（星期日），VOL.7
- 目标语：简体中文（核心 core-zh-cn）；讲解语言：法语
- 刊头：Lucerna；刊别：简体中文版 VOL.7；版数 8（1950×2700）；题量 150（A2 54 / B1 72 / B2 24；按页 10/18/18/18/18/18/12/38）
- 状态：**已定稿（proofread-round4.md，2026-12-05，结论：FINAL——零 blocking 缺陷，零 minor 缺陷，零新问题；round3 唯一缺陷 M-01 已确认修复）。**（原句：渲染-only，未定稿。）本 KIT 由渲染员新建（此前本版无 KIT）；校对记录见 §8。**P1 SPILL 已于 FIX1 修复（见 §8 与版内 FIX1-LOG.md），门禁 36/36、spill 0、8 卡目检干净；核心 fix4 已同步（见版内 SYNC-LOG.md，三产物 SHA 已更新）。核心 fix5 已同步，round4 已重校通过（见 §9）。round3（2026-12-05 18:10）结论未定稿、1 项轻微缺陷 M-01；M-01 已于本次 fix1-m01 修复（见 §10），三产物 SHA 已更新；round4 已完成该轮全量校对，零问题，本版已定稿。**

## §1 规格（SOP §1.1）

- 纸色 #fbfaf6、墨 #302c28、书衣绿 #37402f、橄榄绿 #46581f、鹅黄 #f6e08e；刊头 UnifrakturMaguntia；中文正文 Noto Serif CJK SC；法语讲解 Noto Sans。
- P8 答案区最小字号实测 **9.98pt**（318 段；SOP §1.1 底线 9.75pt，目标 11.25pt 未达，属允许让步）。
- 8 版坡道：P1 头版 / P2 生活 / P3 文化 / P4 体育 / P5 青年 / P6 深读 / P7 词语精讲 / P8 测验与答案。

## §2 逐版内容（核心层与核心一致；讲解层为法语）

- P1 头条：大雪到了（12月7日大雪；第7届采冰节松花江启幕）+ 热搜榜 + 目录 + 快讯。
- P2 生活：冬天怎么过（流感、接种、冬天词语卡）。
- P3 文化：真假美猴王（12月5日上映）+ 诺贝尔奖（12月10日斯德哥尔摩颁奖）。
- P4 体育：CBA（12月7–12日赛程；辽宁 89–73 广东为今年3月15日赛果引用）。
- P5 青年：四六级（12月12日；口试 11月21–22日）+ 考研（12月19–20日）。
- P6 深读：天气距平 + 读图表（中央气象台 11月30日 10 点预报及 11–14 天展望）。
- P7 精讲：三级语言点 + 易错诊所 + 本周金句（8 条，均摘自本期文章）+ 读者园地 + 下期预告（VOL.8）。
- P8 测验 A–F + 全部答案与简析（150 题）。
- 诚实占位 TO-FILL：P1 截稿时间行、P3 首周末票房框、P4 赛程表 12月4–6日赛果行（PDF 文本 "TO-FILL" 5 处，print/web 一致）。

## §3 实测量化

| 量 | 值 |
|---|---|
| 题数 / 级别 | 150；A2 54 / B1 72 / B2 24 |
| print PDF | 20,461,686 B，SHA-256 `61ce85643b46a4d8afd0832a68e07d206a791f13b50ca0f9717a472a9f31a512`（fix1-m01，2026-12-05 18:33 UTC；fix5 同步值 20,461,689 B / `0a71a74e6a88fae064f9cfa310350779eac8f5f0189d0b7f60c3c547a2fc4b3f`；fix4 同步值 20,461,693 B / `d71ee0ce0c32aa4d378bce348b86bdb2f7ecdb3f1228a31b4f83654876c16cf7`；FIX1 旧值 20,461,739 B / `ce69a43a567fec923e9c64646a2533e075a856065666020b4508173737f48b70`） |
| web PDF | 2,604,500 B，SHA-256 `a57cb2c7ddc73fe07380f07ce32c3e0a6180ae2086e18a33f119b91801694dfc`；pdftotext 50,631 B，与 print 版逐字节一致（fix1-m01；fix5 同步值 2,604,506 B / `2749398622f7cec0b582d975b1e8a89beb86d4ef427689a48453e99e1eec1119` / 50,623 B；fix4 同步值 2,604,502 B / `57ea18ef4eea671293d843c1f60dff6760c2f8e25669473180def1f10769f724` / 50,623 B；FIX1 旧值 2,605,635 B / `c9a4efec4bd48796c6afa4d971f01caeb583107b159dfababaa130d75640712e`） |
| `.text.md`（SVG 格式新导出，fix1-m01 2026-12-05 18:34） | 52,655 B / 3,977 行，SHA-256 `3cf2874d898d54dd2e8fb8a3e3f10b9c8b335f661ffa02d1b1f1f74d4e9da30a`；与 fix5 版差 1 行，仅 P2 涮卡例句（Hot pot→Fondue chinoise）；含 P8 全部答案（“全部答案”节）；旧 stub 格式文件备份见 §3 6c5 记录（`scratch-zh-cn-render-6c/fr.text.md.pre-6c5`，57,804 B），6c5 版 `.text.md` 备份于 `scratch-zh-cn-fr-fix1/fr.text.md.pre-fix1`，FIX1 版备份于 `scratch-zh-cn-sync-A/fr.text.md.pre-sync`，fix4 版备份于 `scratch-zh-cn-sync-a/fr.text.md.pre-sync`，fix5 版备份于 `scratch-zh-cn-fr-fix1/fr.text.md.pre-fix1-m01` |
| P8 答案区最小字号 | 9.98pt（≥9.75pt） |
| P8 级别徽章 | A2 13 / B1 23 / B2 2，与核心一致 |
| VOL 计数 | VOL.7 ×11（与核心一致）；VOL.5 ×0 |

## §4 趋势 / 事实来源

- 与核心一致（趋势池 `hidden_files/w50/trends/zh-cn.md`）。核心 round4（2026-12-01 20:27 UTC，零问题定稿）已外部复核：辽宁 89–73 广东（RealGM / sportytrader / basketballpredicts）、诺贝尔奖名单（nobelprize.org）、日期星期（`date -d` Asia/Shanghai）。
- 本版源码已同步核心 fix + fix2 + fix3（2026-12-05 01:17，`sync_frozen.py`）：P3 诺贝尔译名 菅井贤藏→相井健三、P4 赛程（北京–福建→北控–福建、12月11日轮次、山东–浙江→山东–广厦）、CBA 赛季结束日 到2027年4月7日；另 P1 词框法文缩短（去 'de la rivière'）、P7 第三栏 3 处无损缩短（−113.5px，预告框避页脚线）。同步后源码 SHA 自 6c5 渲染起未变（2026-12-05 07:0x 盘点核验）。
- 本版源码已同步核心 fix4（2026-12-05 10:37–10:40 UTC，见版内 SYNC-LOG.md）：P3 诺贝尔译名 相井健三→硖合宪三、亨利·卡甘→亨利·卡根（`content34.py:26` 两处）；其余一字未动。

## §5 图片授权

- 与核心一致，7 张图：P1 雪教堂（Rincewind42，CC BY 2.0）、P2 CDC 接种（CDC / Douglas Jordan，PD）、P3 1592 年《西游记》木刻（PD）、P4 雪山雪道（Eric Miller，CC0）、P5 备考书桌（Gnarlycraig，PD）、P7 毛笔（Mx. Granger，CC0）、P8 写字（Tookapic，CC0）。图说均为简体中文。

## §6 对标说明

- 对标《英语周报》人教版七年级 2024–25 学年第 21 期（154 题）；本期 150 题，结构同 §5（P1–P7 即学即练约 108 题，P8 正式评估 + 写作）。

## §7 复现构建

- 源码：`production/2026-w50/2026-w50-zh-cn-fr/`（content12/34/56/7/8.py、bslib4.py、svglib.py、render.py、run.py）。`render_pdf.py` 的 BASE 指向 core-zh-cn（复制残留），勿用；本版 print PDF 由 `scratch-zh-cn-render-6c/build_print_pdf_fr.py` 重建。
- 复现（持渲染锁，逐版串行）：`tools/venv/bin/python run.py` → `tools/venv/bin/python render.py` → `tools/venv/bin/python <scratch>/build_print_pdf_fr.py <版目录>` → `tools/venv/bin/python tools/webpdf.py svg Lucerna-VOL7-zh-cn-fr-web.pdf` → `tools/venv/bin/python <scratch>/export_textmd.py <版目录> 2026-w50-zh-cn-fr`
- 渲染日志：`hidden_files/w50/scratch-zh-cn-render-6c/chain6c5.log`、`render-6c5-fr.log`、`gates-6c5-fr.log`、`gates-fr.json`、`freeze-diff-fr.json`、`spill-sweep-6c5-fr.log`、`boxtitle-fr/2026-w50-zh-cn-fr.json`；SPILL 裁图 `qc/fr-p1-spill-6c5.png`、`qc/fr-p1-spill-zoom.png`。
- FIX1（2026-12-05 07:26–07:46 UTC，P1 SPILL 修复，见版内 FIX1-LOG.md）：脚本与日志在 `hidden_files/w50/scratch-zh-cn-fr-fix1/`（`wait-lock.sh`、`render-fix1.sh`、`gates-rerun.sh`、`render-fix1-fr.log`、`gates-fix1-fr.log`、`gates-fix1b-fr.log`、`gates-fr.json`、`spill-sweep-fix1-fr.log`、`spill-fix1-fr.log`、`src-sha-fr-fix1.txt`；6c5 成品备份 `backup-6c5/`；P1 日历框放大核验裁图 `qc/fr-p1-calbox-fix1.png`）。
- 渲染锁：单锁协议（仅 goals 侧 `hidden_files/w50/render.lock.d`）；6c5 fr 步持锁 token `zh-cn-render6c5-fr-2026-12-05T04:36:02Z-pid48674`，04:56:13 验 token 后释放。FIX1 持锁两次：渲染 token `zh-cn-fr-fix1-2026-12-05T07:26:21Z-pid54029`（等锁 525 次约 8m51s，07:35:12 取到，渲染后验 token 释放）；gates 重跑 token `zh-cn-fr-fix1-2026-12-05T07:37:32Z-pid70151`（等锁 482 次约 8m07s，07:45:39 取到，跑后验 token 释放）。渲染前内存门 949–1,041 MB。
- fix4 同步（2026-12-05 10:37–10:49 UTC，见版内 SYNC-LOG.md）：脚本与日志在 `hidden_files/w50/scratch-zh-cn-sync-A/`（`wait-and-render-sync-A.sh`、`rerun-gates-fr.sh`、`fr/render-sync.log`、`fr/gates-sync.log`、`fr/gates-rerun.log`、`fr/spill-sweep-sync.log`、`fr.text.md.pre-sync`；三版共用一次持锁串行）。持锁 token `zh-cn-sync-A-20261205-1016-pid38871`（第一次等锁 20 分钟超时后重起，10:37:05 取到，10:46:54 验 token 后释放）；fr gates 重跑 token `zh-cn-sync-A-fr-gates-20261205-1048-pid51074`（10:48:43 取到，10:49:07 释放）。渲染前内存门 1,082–1,408 MB。

## §8 校对记录与门禁（2026-12-05 07:46 UTC，FIX1 重渲染后）

- **本版无版专属校对报告。** 版目录内的 `proofread-round1/round2.md` 与核心同名报告逐字节相同，均为核心校对（核心已于 2026-12-01 以 round4 重新定稿）。本版需另派版专属全量重校（待 SPILL 修后——SPILL 现已修，见下）。
- 机械门禁（gates.py，2026-12-05 07:45–07:46，FIX1 重跑）：**36 项通过 / 0 项失败**（另 1 条为残留 token 列表，非门）。
  - 通过：occlusion 0 flag（自检 6/6）；p8 150/150、compare CLEAN（keydiff=[]）；freeze baseline 8/8 SVG 字节一致；freeze diff 新增 CJK 0；print/web 文字 8/8 一致（pdftotext 50,623 B 逐字节一致，posdiff=0；P1 spans 372→363，系 P1 注记少一行所致）；P8 最小字号 9.98pt；P8 徽章与核心一致；§1.1 调色板/VOL；boxtitle 53 titles / 521 body lines / 0 DEFECT；残留英文 0；`.text.md` 逐页行数与核心一致（2118 行）；registry 150 键与核心一致；附录 distinct-150（missing=[]、extra=[]）；核心 SVG 重导出逐字节一致（50,274 B）。
- **已修复缺陷 1 项：P1 SPILL（FIX1，2026-12-05 07:36，详见版内 FIX1-LOG.md）。**
  - 原缺陷（6c5）：P1 日历框（`#f0eee5`，x=1439.5 y=588.0 w=422.5 h=770.0，底边 1358.0）末行法文 `Toutes les heures sont à l'heure de Pékin.` 基线 y=1364.3，**框底之下 +6.30px**；同串在 Dec-2 渲染即已报同一 SPILL（同框、同距，未曾裁定）。目检裁定（2026-12-05 07:0x UTC，6c5 成品卡）：**真缺陷**。像素探查：x=1500 列奶油色至 y=1352，字形墨迹跨 y≈1351–1369，框底 1358 横切字形中部——上半在奶油框内、下半（含 Pékin 的 p 降部）在白纸上；放大裁图可见字形被框底切过。法文译文比中文原文长一行所致；核心同框 0 SPILL。
  - 修法（缩短法文，未选加高框体——加高会连锁下移目录框并撞「本周词」标题）：只改 `content12.py` 第 90 行一处。原文 204 字符 5 行 → 改后 163 字符 4 行：`Bouclage : 30 novembre. Résultats CBA (4–6 déc.) et réactions au film (5 déc.) : TO-FILL, à ajouter avant le 7 décembre. Toutes les heures sont à l'heure de Pékin.`；末句逐字未动。`content12.py` SHA d0066eb6…178f0 → 1b1de522…a9e5a，其余源码 SHA 不变。
  - 修复验证：重渲染后该段 4 行，末行基线 y=1339.325，距框底 18.67px；`tools/spill_sweep.py` RC=0，**0 SPILL**（33 boxes，94 candidates）；`sweep_one.py` 0 flags；日历框放大核验裁图 `scratch-zh-cn-fr-fix1/qc/fr-p1-calbox-fix1.png`：4 行全在奶油框内，框底干净，像素探查 x=1500 列奶油色至 y=1355、纸色间隙 y=1360–1365、目录框奶油色自 y=1370 起。本 KIT 所记三产物 SHA 为 FIX1 后成品。
- 8 卡目检（2026-12-05 07:46 UTC，FIX1 成品 `cards/*.png`）：P1 日历框已修、其余干净；P2–P8 干净（P3 “相井健三”在位；P4 “到2027年4月7日结束”在位；P7 “冬至快到了”在位；P8 答案 113–150 齐全）。
- **fix4 同步后门禁与目检（2026-12-05 10:37–10:55 UTC，详见版内 SYNC-LOG.md）：机械门禁 36 项通过 / 0 项失败**（gates.py 重跑；首轮在 gate 11 崩溃系 GATES_SCR 下缺 `export_ed.py`，补拷后重跑全过，无内容改动）；freeze baseline 8/8；SVG 仅 p3 变化；print/web 文字 8/8 一致（pdftotext 50,623 B）；spill 0（33 boxes，94 candidates）；P8 最小字号 9.98pt；boxtitle 53 titles / 521 body lines / 0 DEFECT；p8 compare CLEAN；`.text.md` 与 FIX1 版差 1 行，仅 P3 修正句。8 卡目检（同步后成品）：P1–P8 全部干净，P3 修正句「化学奖给了亨利·卡根和硖合宪三」在位清晰。**同步完 ≠ 定稿：本版 round1 报告未写、结论无效（漏检「相井健三」），须另派 round2 全量重校。**
- ABSTRACT.txt 在位：单行法文摘要，306 B，无 ASCII 双引号。
- 6c5 门禁旧记录（供对照）：2026-12-05 04:56 UTC，36 项通过 / 0 项失败，唯 spill_sweep 1 SPILL（即本条已修复缺陷）；三产物旧 SHA 见 §3 括号内。

## §9 FIX5 同步（2026-12-05，核心 build 5 一处改动）

- 改动：`content56.py:106`「最后两周，全力以赴」→「最后一周，全力以赴」（P5 D 词语配对 81. 冲刺，选项 a）；其余源码未动。详见本版 `SYNC-LOG.md`（fix5 一节）与中央日志 `hidden_files/w50/scratch-zh-cn-sync-a/SYNC-LOG.md`。
- 同步后三产物：print PDF 20,461,689 B，SHA-256 `0a71a74e6a88fae064f9cfa310350779eac8f5f0189d0b7f60c3c547a2fc4b3f`；
  web PDF 2,604,506 B，SHA-256 `2749398622f7cec0b582d975b1e8a89beb86d4ef427689a48453e99e1eec1119`；
  `.text.md` 52,647 B / 3,977 行，SHA-256 `1e0c62af2fdb1431006d223fdde02ea1e70d6f8463d54b0d9d60ae5b71ed0018`。
- 门禁（2026-12-05 17:34–17:40 UTC）：freeze baseline 8/8；freeze diff 旧版 vs 新版仅 p5 +1/−1 串（预期 strict-cjk rc=1，新增 CJK `{'一': 1}`，其余页 0）；
  p8 extract 150/150、compare CLEAN（keydiff 空）；occlusion 0 flags；gates.py 36/36；
  spill 0 SPILL（33 框，94 候选）；print/web 文字层逐字节一致（各 109,509 B）；
  P8 最小字号 9.98pt（318 段）；SVG 仅 p5 变化。卡片目检 P5/P8 通过，
  P5 a 选项「最后一周，全力以赴」在位；P8 答案 81 仍为 a 键。
- 同步完 ≠ 定稿：须另派 round2 全量重校，零问题才算定稿。未 commit、未 push、未跑 lint --write。

## §10 round3 M-01 修复 fix1-m01（2026-12-05，P2 涮卡例句英文残留）

- 缺陷：round3 M-01，P2 词语卡「涮」例句 `Hot pot après la Grande Neige` 含英文短语「Hot pot」，不是全法语（详见版内 `proofread-round3.md` §1；es 版同款 M-01 先例已修）。
- 改动：只改 `content12.py:224` 一串，`Hot pot après la Grande Neige` → `Fondue chinoise après la Grande Neige`；其余源码未动。选 `Fondue chinoise` 的理由：法语中对中式火锅的标准说法，保留「火锅」所指且为自然全法语句子，与同卡 Notes 栏「cuire dans l'eau bouillante」语义一致；未选 `Bouillon chaud`（只表热汤，丢菜名所指）。详见 `scratch-zh-cn-fr-fix1/FIX1-LOG.md`（注意：版内旧 `FIX1-LOG.md` 是 P1 SPILL 修复，本次日志只写在 scratch 目录，不覆盖旧文件）。
- 同步后三产物：print PDF 20,461,686 B，SHA-256 `61ce85643b46a4d8afd0832a68e07d206a791f13b50ca0f9717a472a9f31a512`；
  web PDF 2,604,500 B，SHA-256 `a57cb2c7ddc73fe07380f07ce32c3e0a6180ae2086e18a33f119b91801694dfc`；
  `.text.md` 52,655 B / 3,977 行，SHA-256 `3cf2874d898d54dd2e8fb8a3e3f10b9c8b335f661ffa02d1b1f1f74d4e9da30a`。
- 门禁（2026-12-05 18:31–18:34 UTC，持锁 token `zh-cn-fr-fix1m01-2026-12-05T18:14:51Z-pid17429`，等锁约 16m20s，渲染前内存 2,243 MB）：freeze baseline 8/8；SVG 仅 p2 变化；freeze diff vs 核心 RC=0、新增 CJK 0；
  p8 extract 150/150、compare CLEAN（keydiff 空）；occlusion 0 flags；gates.py 36/36；
  spill 0 SPILL（33 框，94 候选）；print/web 文字层逐字节一致（`pdftotext` 各 50,631 B，`-layout` 各 109,517 B）；
  P8 最小字号 9.98pt（318 段）。旧串 `Hot pot` 全版 0 命中，新串 `Fondue chinoise` 两 PDF 文字层各 1 次、`.text.md` 706 行 1 次。
  卡片目检：P2 词语卡带放大裁图 `scratch-zh-cn-fr-fix1/qc/fr-p2-wordstrip-fix1-m01.png`，涮卡新串单行在框内、无溢出；其余 7 页 SVG 逐字节一致。
- 修完 ≠ 定稿：须另派 round4 版专属全量校对，零问题才算定稿。未 commit、未 push、未跑 lint --write。
