# WEEKLY-KIT — 2026-W50 简体中文周报 · 俄语读者版（2026-w50-zh-cn-ru）

- 刊期：2026年12月7日（星期一）– 2026年12月13日（星期日），VOL.7
- 目标语：简体中文（核心 core-zh-cn）；讲解语言：俄语
- 刊头：Lucerna；刊别：简体中文版 VOL.7；版数 8（1950×2700）；题量 150（A2 54 / B1 72 / B2 24；按页 10/18/18/18/18/18/12/38）
- 状态：**已定稿。** 本 KIT 由渲染员新建（此前本版无 KIT）；校对记录见 §8。**未决缺陷 0 项。** 核心 fix4、fix5 已同步（见版内 SYNC-LOG.md，三产物 SHA 已更新）。版专属 round2（2026-12-05 11:16 UTC）定稿；round3（2026-12-05 19:09 UTC）针对 fix5 同步后新三产物全量重校，0 问题，定稿（`proofread-round3.md` §7）。【补记 2026-12-05 19:13 UTC，KIT 扫第 2 轮核验：页眉原写“渲染-only，未定稿”“本版须另派版专属 round1 全量校对后才算定稿”，与 round2/round3 定稿结论矛盾，已按 `proofread-round2.md`（2026-12-05 11:16 UTC）与 `proofread-round3.md`（文件 mtime 2026-12-05 19:09 UTC）订正；三产物 SHA 见 §3/§9，与本次 `sha256sum` 实测一致。】

## §1 规格（SOP §1.1）

- 纸色 #fbfaf6、墨 #302c28、书衣绿 #37402f、橄榄绿 #46581f、鹅黄 #f6e08e；刊头 UnifrakturMaguntia；中文正文 Noto Serif CJK SC；俄语讲解 Noto Sans。
- P8 答案区最小字号实测 **9.98pt**（912 段；SOP §1.1 底线 9.75pt，目标 11.25pt 未达，属允许让步）。
- 8 版坡道：P1 头版 / P2 生活 / P3 文化 / P4 体育 / P5 青年 / P6 深读 / P7 词语精讲 / P8 测验与答案。

## §2 逐版内容（核心层与核心一致；讲解层为俄语）

- P1 头条：大雪到了（12月7日大雪；第7届采冰节松花江启幕）+ 热搜榜 + 目录 + 快讯。
- P2 生活：冬天怎么过（流感、接种、冬天词语卡）。
- P3 文化：真假美猴王（12月5日上映）+ 诺贝尔奖（12月10日斯德哥尔摩颁奖）。
- P4 体育：CBA（12月7–12日赛程；辽宁 89–73 广东为今年3月15日赛果引用）。
- P5 青年：四六级（12月12日；口试 11月21–22日）+ 考研（12月19–20日）。
- P6 深读：天气距平 + 读图表（中央气象台 11月30日 10 点预报及 11–14 天展望）。
- P7 精讲：三级语言点 + 易错诊所 + 本周金句（8 条，均摘自本期文章）+ 读者园地 + 下期预告（VOL.8）。
- P8 测验 A–F + 全部答案与简析（150 题）。
- 诚实占位 TO-FILL：P1 截稿时间行、P3 首周末票房框、P4 赛程表 12月4–6日赛果行（PDF 文本 "TO-FILL" 5 处，print/web 一致；`.text.md` 中亦 5 处）。

## §3 实测量化

| 量 | 值 |
|---|---|
| 题数 / 级别 | 150；A2 54 / B1 72 / B2 24 |
| print PDF | 20,588,384 B，SHA-256 `f05dbccebd70df38a150a21e175464230c6fbd79ea46a06e372e9656b551c2e4`（fix5 同步，2026-12-05 18:27 UTC；fix4 旧值 20,588,388 B / `f1547400b2e61cb58c7f6efbae8b84402824741f35c045a8aa6a5e6132360516`） |
| web PDF | 2,731,795 B，SHA-256 `3a8e1dbbae11b70409c618337f34de30d344fda428dcba4f4cd03504ca4e742c`；`pdftotext -layout` 107,027 B，与 print 版逐字节一致（fix5 同步；fix4 旧值 2,731,805 B / `67fc78fd764b17a24836c9578ea1bfc7c7c14ae14e2da190a9f6308d3beb9209` / `-layout` 未记；gates.py plain `pdftotext` 仍为 56,973 B，与 fix4 一致） |
| `.text.md`（SVG 格式新导出，fix5 同步 2026-12-05 18:28） | 62,047 B / 6,932 行，SHA-256 `9e97945bf0f9844f76e4088da1f1a04080445a0325dc58ad22d3b670322791a6`；与 fix4 版差 1 行，仅 P5 修正句（最后两周→最后一周）；含 P8 全部答案（“全部答案”节）；与 Dec-2 版 diff 156 行（Dec-2 版已是 SVG 格式导出，非 stub），旧文件已备份至 `scratch-zh-cn-render-6c/ru.text.md.pre-6c5`（61,993 B）；fix4 版备份于 `scratch-zh-cn-sync-A/ru.text.md.pre-sync`；fix5 同步前版备份于 `scratch-zh-cn-sync-c/ru.text.md.pre-sync` |
| P8 答案区最小字号 | 9.98pt（≥9.75pt） |
| P8 级别徽章 | A2 13 / B1 23 / B2 2，与核心一致 |
| VOL 计数 | VOL.7 ×11（与核心一致）；VOL.5 ×0 |

## §4 趋势 / 事实来源

- 与核心一致（趋势池 `hidden_files/w50/trends/zh-cn.md`）。核心 round4（2026-12-01 20:27 UTC，零问题定稿）已外部复核：辽宁 89–73 广东（RealGM / sportytrader / basketballpredicts）、诺贝尔奖名单（nobelprize.org）、日期星期（`date -d` Asia/Shanghai）。
- 本版源码已同步核心 fix + fix2 + fix3（2026-12-05 01:17，`sync_frozen.py`）：P3 诺贝尔译名 菅井贤藏→相井健三、P4 赛程（北京–福建→北控–福建、12月11日轮次、山东–浙江→山东–广厦）、CBA 赛季结束日 到2027年4月7日；另 P1 词框俄文缩短、P7 第三栏 3 处无损缩短（预告框避页脚线）。同步后源码 SHA 自 6c6 渲染起未变。
- 本版源码已同步核心 fix4（2026-12-05 10:41–10:44 UTC，见版内 SYNC-LOG.md）：P3 诺贝尔译名 相井健三→硖合宪三、亨利·卡甘→亨利·卡根（`content34.py:26` 两处）；其余一字未动。
- 本版源码已同步核心 fix5（2026-12-05 16:31 UTC 改源码、18:25–18:31 UTC 重渲染，见版内 SYNC-LOG.md）：P5 匹配题 Q81 选项「最后两周，全力以赴」→「最后一周，全力以赴」（`content56.py:106` 一处）；键行 :110、正文 :22 未动；其余一字未动。

## §5 图片授权

- 与核心一致，7 张图：P1 雪教堂（Rincewind42，CC BY 2.0）、P2 CDC 接种（CDC / Douglas Jordan，PD）、P3 1592 年《西游记》木刻（PD）、P4 雪山雪道（Eric Miller，CC0）、P5 备考书桌（Gnarlycraig，PD）、P7 毛笔（Mx. Granger，CC0）、P8 写字（Tookapic，CC0）。图说均为简体中文。

## §6 对标说明

- 对标《英语周报》人教版七年级 2024–25 学年第 21 期（154 题）；本期 150 题，结构同 §5（P1–P7 即学即练约 108 题，P8 正式评估 + 写作）。

## §7 复现构建

- 源码：`production/2026-w50/2026-w50-zh-cn-ru/`（content12/34/56/7/8.py、bslib4.py、svglib.py、render.py、run.py）。`render_pdf.py` 的 BASE 指向 core-zh-cn（复制残留），勿用；本版 print PDF 由 `scratch-zh-cn-render-6c/build_print_pdf_ru.py` 重建。
- 复现（持渲染锁，逐版串行）：`tools/venv/bin/python run.py` → `tools/venv/bin/python render.py` → `tools/venv/bin/python <scratch>/build_print_pdf_ru.py <版目录>` → `tools/venv/bin/python tools/webpdf.py svg Lucerna-VOL7-zh-cn-ru-web.pdf` → `tools/venv/bin/python <scratch>/export_textmd.py <版目录> 2026-w50-zh-cn-ru`
- 渲染日志：`hidden_files/w50/scratch-zh-cn-render-6c/chain6c6.log`、`render-6c6-ru.log`、`gates-6c6-ru.log`、`gates-ru.json`、`freeze-diff-ru.json`、`spill-sweep-6c5-ru.log`、`boxtitle-ru/2026-w50-zh-cn-ru.json`；Dec-2 门禁产物已备份为 `*.dec2`。8 卡目检缩略图 `qc6c6/ru-p1.jpg` … `ru-p8.jpg`。
- 渲染锁：单锁协议（仅 goals 侧 `hidden_files/w50/render.lock.d`）；6c6 ru 步持锁 token `zh-cn-render6c6-ru-2026-12-05T07:25:03Z-pid51994`，等锁 213 次（约 3.5 分钟，07:28:38Z 取到），07:32:00Z 验 token 后释放。渲染前内存门 971–1,215 MB。
- fix4 同步（2026-12-05 10:37–10:46 UTC，见版内 SYNC-LOG.md）：脚本与日志在 `hidden_files/w50/scratch-zh-cn-sync-A/`（`wait-and-render-sync-A.sh`、`ru/render-sync.log`、`ru/gates-sync.log`、`ru/spill-sweep-sync.log`、`ru.text.md.pre-sync`；三版共用一次持锁串行，token `zh-cn-sync-A-20261205-1016-pid38871`，10:37:05 取到，10:46:54 验 token 后释放）。渲染前内存门 1,125–1,706 MB。

## §8 校对记录与门禁（2026-12-05 07:32 UTC，render6c6）

- **版专属校对报告已有两份（本行原记“无版专属校对报告”已过期）。** 版专属 round2
  （2026-12-05 11:16 UTC，`proofread-round2.md`，覆盖了与核心同名报告逐字节相同的旧
  副本）定稿；版专属 round3（2026-12-05 19:09 UTC，`proofread-round3.md`）针对 fix5
  同步后新三产物全量重校，0 问题，定稿。版目录内原有的 `proofread-round1.md` 与核心
  同名报告逐字节相同（md5 一致），为核心校对、非本版专属（核心已于 2026-12-01 以
  round4 重新定稿）。
  【补记 2026-12-05 19:13 UTC，KIT 扫第 2 轮核验：本条原写“本版无版专属校对报告…
  本版需另派版专属全量重校”，已按 `proofread-round2.md` / `proofread-round3.md` 订正。】
- 机械门禁（gates.py，2026-12-05 07:31）：**36 项通过 / 0 项失败**。
  - 通过：occlusion 0 flag（自检 6/6）；p8 150/150、compare CLEAN（keydiff=[]）；freeze baseline 8/8 SVG 字节一致；freeze diff 新增 CJK 0；print/web 文字 8/8 一致（pdftotext 56,973 B 逐字节一致，posdiff=0）；P8 最小字号 9.98pt；P8 徽章与核心一致；§1.1 调色板/VOL；boxtitle 83 titles / 852 body lines / 0 DEFECT；残留英文 0；`.text.md` 逐页行数与核心一致（2118 行）；registry 150 键与核心一致；附录 distinct-150（missing=[]、extra=[]）；核心 SVG 重导出逐字节一致（50,274 B）。
- spill_sweep（tools/spill_sweep.py RC=0）：33 boxes，156 candidates，**0 SPILL**，156 OBSERVE；sweep_one.py 0 flags。
- 8 卡目检（2026-12-05 07:46 UTC，6c6 成品 `cards/*.png` 缩略图）：P1–P8 全部干净，无溢出/遮挡/压线。P3 “相井健三”在位（`.text.md` 1 处）；P4 “到2027年4月7日结束”“北控–福建”“山东–广厦”在位（`.text.md` 各 1 处）；P7 “冬至快到了”在位（`.text.md` 1 处）；P8 答案 113–150 齐全。
- **fix4 同步后门禁与目检（2026-12-05 10:41–10:55 UTC，详见版内 SYNC-LOG.md）：机械门禁 36 项通过 / 0 项失败**（gates.py 首轮即全过）；freeze baseline 8/8；SVG 仅 p3 变化；print/web 文字 8/8 一致（pdftotext 56,973 B）；spill 0（33 boxes，156 candidates）；P8 最小字号 9.98pt；boxtitle 83 titles / 852 body lines / 0 DEFECT；p8 compare CLEAN；`.text.md` 与 6c6 版差 1 行，仅 P3 修正句。8 卡目检（同步后成品）：P1–P8 全部干净，P3 修正句「化学奖给了亨利·卡根和硖合宪三」在位清晰。**同步完 ≠ 定稿，须另派版专属全量重校。**
- ABSTRACT.txt 在位：单行俄文摘要，581 B，无 ASCII 双引号；**无结尾换行**（与 en/fr 的带换行版不同，仅格式差异，门禁已过）。

## §9 FIX5 同步（2026-12-05，核心 FIX5 P5 匹配题同步）

- 改动：`content56.py:106`「最后两周，全力以赴」→「最后一周，全力以赴」（P5 匹配题 Q81 选项 a）；
  其余源码未动；键行 :110、正文 :22 未动。详见版内 `SYNC-LOG.md`（FIX5 同步节）。
- 同步后三产物：print PDF 20,588,384 B，SHA-256 `f05dbccebd70df38a150a21e175464230c6fbd79ea46a06e372e9656b551c2e4`；
  web PDF 2,731,795 B，SHA-256 `3a8e1dbbae11b70409c618337f34de30d344fda428dcba4f4cd03504ca4e742c`；
  `.text.md` 62,047 B / 6,932 行，SHA-256 `9e97945bf0f9844f76e4088da1f1a04080445a0325dc58ad22d3b670322791a6`。
- 门禁（2026-12-05 18:31–18:51 UTC）：freeze baseline 8/8；freeze diff 旧版 vs 新版仅 p5 +1/−1 串
  （新增 CJK 1 字 {一}，即 fix5 本身，预期 rc=1）；freeze diff vs 已修核心新增 CJK 0；
  p8 extract 150/150、compare CLEAN（keydiff=[]）；occlusion 0 flags；
  boxtitle 0 DEFECT（83 titles / 852 body lines）；spill 0 SPILL（33 boxes，156 candidates）；
  print/web 文字层逐字节一致（`pdftotext -layout` 各 107,027 B；plain `pdftotext` 各 56,973 B）；
  P8 最小字号 9.98pt；P8 徽章与核心一致；head check 0 defects；
  残留英文 0；`.text.md` 逐页行数与核心一致（2,118 行）；registry 150 键与核心一致；
  核心 SVG 重导出逐字节一致（50,274 B）；**gates.py 36 项通过 / 0 项失败**。
  首轮 gates.py 因工具路径缺 `export_ed.py` 中断（20 PASS / 2 FAIL，见 SYNC-LOG 说明），
  拷入文件后完整重跑 36/36 全过。8 卡目检本次未做，留待全量重校。

## §10 同步后状态

- 已定稿：版专属 round3（2026-12-05 19:09 UTC）针对 fix5 同步后新三产物全量重校，
  0 问题，定稿（`proofread-round3.md` §7）。
  【补记 2026-12-05 19:13 UTC，KIT 扫第 2 轮核验：原句“同步完 ≠ 定稿：须另派版专属
  全量重校才算定稿”已过期。】
- 未 commit、未 push、未跑 lint --write、未发 Discord。
  版内遗留观察项（round2 观察 1–3，非问题；只同步 fix5，不顺手修）：P1 刊头 print/web 一字宽差 1px、
  P1 目录意译短标题、P2/P3/P5/P7 个别栏位下半部留白较多——留待重校裁定。
- 未 commit、未 push、未跑 lint --write、未发 Discord。
