# Lucerna 简体中文周报 × 韩语 — VOL.7 / 2026-W50 WEEKLY-KIT

刊期：2026年12月7日（星期一）– 2026年12月13日（星期日）。VOL.7。
目标语：简体中文。讲解层：韩语（fan-out 版；核心为 core-zh-cn）。
构建：2026-w50-zh-cn-ko（`production/2026-w50/2026-w50-zh-cn-ko/`）。

## ✅ 出厂结论：已定稿（proofread-round5.md，2026-12-05，结论：定稿——本轮为 sync-B fix5 后的一整轮完整独立全量校对，零问题）

本 KIT 由 fix1 修复员新建（本版此前无 KIT，同族 it/fr 等版有）。fix1 针对
proofread-round3.md（2026-12-05 11:42 UTC，未定稿，11 项）修复 10 项
（R3-01～R3-10，另含门禁发现的 fix2 同步项 P5 框题；R3-11 待核心定后处理），
整期重渲染两次、从头重跑全部机械门禁（日志见 §7，修复记录见 FIX1-LOG.md）。
**全部硬门禁通过**（freeze baseline 8/8、p8 compare keydiff []、occlusion
0 flags、boxtitle 0 DEFECT、spill 0 SPILL、print/web 文字层逐字节一致、
P8 最小字号 9.98 pt）。
（2026-12-05 补记：上句所指的那一轮新的全量校对已由 proofread-round5.md 完成，零问题，本版已定稿；原句：**修完不等于定稿**：仍须另派一轮新的全量校对（SOP §8，一整轮零问题才算定稿），
方可交付、入仓。）

## 1. 规格

- 8 页，1950×2700 px/页，4 栏；视觉规范按 SOP §1.1（新闻纸 `#fbfaf6`、书衣绿 `#37402f`、橄榄绿 `#46581f`）。
- 刊头：简体中文无冠词，只用 Lucerna 本名（SOP §1：Le 只是法语的；中/日/韩/俄等无冠词语言不加冠词）。
- 家具字符串取自 `tools/tables.json`；VOL 号 7（`production/volumes.json` 已含 `"2026-W50": 7`，未手改台账）。
- 构建代码：`run.py`（入口）、`content12.py`、`content34.py`、`content56.py`、`content7.py`、`content8.py`、`bslib4.py`、`svglib.py`、`render.py`（与核心同构，只译讲解层，核心层不动；**注意**：本版 `render_pdf.py` 的 BASE 硬编码指向 core-zh-cn，禁跑——print PDF 由 `render.py` 生成，见 FIX1-LOG.md §5）。
- Python 一律 `/home/hatch/workspace/weekly-git/tools/venv/bin/python`，永不去 /tmp。

## 2. 逐版内容

内容与核心 `core-zh-cn` 相同（目标语层与核心 fix4 现行文本一致：p8 compare
keydiff []；其余中文层逐项与核心核对一致，见 FIX1-LOG.md §3），讲解层译成韩语。
核心各版主题见核心 KIT §2：

- P1 头版 — 「大雪到了，采冰开始了」（A2，Q1–10）：大雪交节、哈尔滨采冰节、冰雪大世界、CBA 焦点战预告。
- P2 生活 — 「流感换了主角，冬天怎么过？」（A2→B1，Q11–28）：流感第 47 周监测（H1N1 65.0%）、疫苗。
- P3 文化 — 「大圣上映了」+「12月10日，诺贝尔奖颁奖了」（A2→B1，Q29–46）。
- P4 体育 — 「CBA一周三赛：辽宁连打两个客场」（B1，Q47–64）。
- P5 青年 — 「12月12日：一天三件事」（B1，Q65–82）：四六级、电影《偷偷藏不住》、双十二。
- P6 时事深读 — 「先暖后冷，怎么同时成立？」（B2，Q83–100）：未来十天预报、气温距平图。
- P7 语言专栏 — 词语聚焦 + 读者园地 + 下期预告（A2→B2，Q101–112）。
- P8 综合评估 + 全部答案（Q113–150）：A 判断对错 Q113–120；B 大测验 Q121–130；C 完成句子 Q131–140；D 读一读答一答 Q141–146；E 情景说话 Q147–149；F 写一写 Q150（范文 144 字）。

题数 TOTAL **150**（p8 extract 150/150；.text.md 题号行 1–150 齐全，见 §3）。

## 3. 实测量化（每数必有来源命令，见 §6；以下为 fix1 第二次渲染，2026-12-05 13:38–13:39 UTC，fix5 重渲染 2026-12-05 20:50–20:52 UTC 后更新，旧值括号内注明已取代；门禁全记录见 `scratch-zh-cn-sync-b/SYNC-LOG.md`）

- print PDF `Lucerna-VOL7-zh-cn-ko.pdf`：**22,335,332 字节**，8 页，2026-12-05 20:50 UTC（fix5 重渲染）；
  SHA-256 `e07e7fa483a84da4205baf20ee0b67446f848af681e0dc951c9a78a1e18f07cc`
  （`sha256sum` + `stat`，`scratch-zh-cn-sync-b/ko/products-sha.txt`；旧值 22,335,335 B / `4c0af557…` 已取代——fix5 前版本）。
- web PDF `Lucerna-VOL7-zh-cn-ko-web.pdf`：**2,880,387 字节**（< 7 MB，与 fix5 前同字节数），8 页，2026-12-05 20:52 UTC（fix5 重渲染）；
  SHA-256 `ada1025e3796830b2b7827ad1e1e741254757f56997f39ecb7def8908bfbc776`
  （旧 SHA `02c3cd51…` 已取代）。
- 文字层：`pdftotext -layout` print/web 输出均为 **89,062 字节、逐字节相同**，
  SHA-256 `718e89e094497ef5c2b2c8357d4cbadb3b9bef014a4dfbe0b71252bf002e90f1`（旧值 `33b206fc…` 已取代）；
  `cmp` IDENTICAL。print/web 文字层逐字节一致 ✓。
- `.text.md` `2026-w50-zh-cn-ko.text.md`：**54,913 字节**，6,856 行；
  SHA-256 `05d7257a97f76898f87c514afae02a44d7f2f7f78ee33c9baff692d6db6e22c2`（旧值 `d651175d…` 已取代）；
  8 个版面节齐全（`===== p1-touiban.svg =====` … `===== p8-ceyan.svg =====`），
  TO-FILL 5 处（与 SVG、PDF 文本一致）；VOL.7 ×11（print 文本计数）。
- SVG SHA-256（完整）：p1 `ed26b7db253e88c9e6281f8cd19acf7810517e85fb9e2bab1c430cfcecf6b310`、
  p2 `4359bf2dd17a440443a774ce2dabbc84407e127b6ed299efa51523f098529493`、
  p3 `166b7e4da60351b8c9d7ffb3c671e3255f2edac97048311198619a6487d728ff`、
  p4 `fba08a8102d2fbccf5c9ba40a1efcc8585daa4ce73a2d6546ffd9dcbcfc6ca7b`、
  p5 `dd3ce774a281a13c3623c677b0cc73655213c57141b7714ac4ae94d454df5e83`、
  p6 `c67c5140c6357825689cad79654798b92e173211530fe67bbc0c8ab63d971a15`、
  p7 `9830569ed2795a121593921ee2b7fea10430ee02b6f612a11a49ea63101a1189`、
  p8 `d160545fb13468781dc497591396dedbb6c964cd04610ea94a80ec0c1a11d11f`。
  vs 12-02 旧版：仅 p1、p3、p4、p5、p7、p8 变化，p2、p6 字节一致。
  fix5 后仅 p5 变化（旧 `7bc54e76…` 已取代），其余 7 张与 fix1 第二次渲染一致，见 `scratch-zh-cn-sync-b/ko/new-svg-real-sha.txt`。
- `ABSTRACT.txt`：韩语单行摘要，无 ASCII 双引号；内容与本期主题、150 题、
  A2–B2 分级一致（round3 §9 已核）。
- 卡片：8 张 PNG，均为 1950×2700（`cards-check.txt`）。

## 4. 趋势 / 事实来源

与核心 `core-zh-cn` 相同（本版未改任何事实，只同步核心已核实的修正）。
事实核实见核心 FIX-LOG.md（§1，诺贝尔五奖、流感第 47 周、CBA 赛制与赛程、
考研/四六级日期、冰雪大世界官方稿）、FIX3-LOG.md（§1，CBA 对阵与轮次）、
FIX4-LOG.md（§1，化学奖人名）与本版 proofread-round3.md §5（2026-12-05
新鲜来源复核，全数属实，仅 R3-01～R3-10 十项为同步缺口）。

## 5. 图片授权

与核心相同：`assets/` 8 个文件与核心逐字节一致（`diff -rq` 0 差异）——
brush.jpg、flu.jpg、ice.jpg、ski.jpg、study.jpg、writing.jpg、xiyou.jpg、
lucerna-moth.svg。授权与出处见核心 KIT §5（公版/CC0，Wikimedia Commons）。

## 6. 复现构建与复现门禁

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-zh-cn-ko
# 取渲染锁（hidden_files/w50/render.lock.d，5 秒轮询；见 FIX1-LOG.md §5）后：
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # 生成 svg/（TOTAL 150）
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards/ + print PDF
# 回仓根：
/home/hatch/workspace/weekly-git/tools/venv/bin/python tools/webpdf.py \
  production/2026-w50/2026-w50-zh-cn-ko/svg \
  production/2026-w50/2026-w50-zh-cn-ko/Lucerna-VOL7-zh-cn-ko-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
  /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-zh-cn-ko-fix1/export-textmd-ko.py \
  /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-zh-cn-ko
# 门禁（PY=tools/venv/bin/python；CORE=production/2026-w50/core-zh-cn；ED=本版目录）：
$PY tools/freeze.py baseline --build $ED --core-svg $ED/svg --out <scratch>/freeze
$PY tools/freeze.py diff --core-svg $CORE/svg --edition-svg $ED/svg --json <scratch>/freeze-diff.json
$PY tools/p8.py extract --p8 $ED/svg/p8-ceyan.svg --total 150
$PY tools/p8.py compare --core-p8 $CORE/svg/p8-ceyan.svg --edition-p8 $ED/svg/p8-ceyan.svg --total 150
$PY tools/occlusion_audit.py $ED/svg --json <scratch>/occlusion.json
$PY tools/boxtitle_check.py $ED --json-dir <scratch>/boxtitle
$PY tools/spill_sweep.py $ED --json-dir <scratch>/sweep
# P8 字号：PyMuPDF 取 print PDF 第 8 页 y>990pt 文字段（见 FIX1-LOG.md §4 脚本）
# 注意：不要跑本版 render_pdf.py（BASE 错指 core-zh-cn，会覆盖核心 print PDF）。
```

## 7. 门禁记录（fix1 第二次渲染后重跑，2026-12-05 13:39 UTC；日志在 `hidden_files/w50/scratch-zh-cn-ko-fix1/gates/`）

- freeze baseline：通过，8/8；core integrity 通过。
- freeze diff core→edition（无 strict）：rc=0；新增 CJK 3,921 字（全部为韩语
  讲解层；--strict-cjk 按字面不适用于韩语读者版，见 sha-confirm 2026-12-05
  结论与 FIX1-LOG.md §4）。
- p8 extract 150/150；compare CLEAN（keydiff []，修前 [54, 112]）。
- occlusion：通过，0 flags（自检 6 类全触发）。
- boxtitle：通过，0 DEFECT（53 titles、867 body lines；第一次渲染为 1 DEFECT，
  P5 框题右溢 +10.7px，见 FIX1-LOG.md §2，已按核心 FIX2 修法修掉并目检）。
- spill sweep：通过，0 SPILL（33 boxes、144 candidates、144 OBSERVE）。
- print/web 文字层逐字节一致（各 89,062 B）；P8 最小字号 9.98 pt。
- TO-FILL 5 处（与核心一致）。
- 目检：P5 框题新裁图标题完整落框内；P4 赛程表裁图 6 行全对，12月9日加长行
  仍为单行（裁图见 `scratch-zh-cn-ko-fix1/qc-p5-title-fix1.png`、
  `qc-p4-sched-fix1.png`）。

### 第一次渲染门禁（2026-12-05 12:59 UTC，fail=1，仅 boxtitle 一项）

除 boxtitle 1 DEFECT（P5 框题右溢 +10.7px）外其余全绿；三产物 SHA 见
FIX1-LOG.md §2（print `efc8cb3f…` / web `f4b7021a…` / text `b5d2f7da…`，
已被第二次渲染取代）。

## 8. TO-FILL 清单（2 项，5 处；与核心相同，填数前）

- P1 截稿时间行 1 处；P3 截稿前补填框 2 处（中文 + 韩语译注）；P4 赛程表
  1 处 + 韩语译注 1 处。内容：12月4–6日 CBA 赛果与 12月5日电影首周末反响，
  截稿 12月7日，比赛打完后补填，不得预写。

## 9. 待办（fix1 已修完，待 round4 全量校对）

- 另派独立校对从头再做一轮全量校对（SOP §8），一整轮零问题才算定稿。
- R3-11（Q81「最后两周」vs 正文「冲刺最后一周」）：待核心定后处理，本版
  暂不动（FIX1-LOG.md §1）。
- 本版 `render_pdf.py` 的 BASE 错指核心：建议统一修掉或明令禁跑（FIX1-LOG.md §5）。

## 10. 红线合规

- 无中国国内政治、无国际政治；诺贝尔和平奖未写；繁体专属字 0 命中
  （round3 §9 已核）。
- 12月13日国家公祭日处理合规：P1 日历第 7 条只写「这一周的最后一天」；
  P8 D 段 12月13日只写「小林在家休息，准备下一周」；当天无娱乐性内容。
- 讲解层全韩语；每版报头可见配对徽章、每页页脚标注配对。

## 11. fix1（2026-12-05，核心 fix/fix2/fix3/fix4 同步）

- 根因：本版中文层源码停留在核心 11 月 30 日状态（content7.py、
  content12.py mtime 仍为 11-30 16:44），缺核心 12 月 1 日 fix/fix2/fix3
  的全部改动；只有 content34.py 的人名一行在 12 月 5 日被单独同步过源码、
  未重渲染。
- 改动（12 处，详见本版 `FIX1-LOG.md` §1）：P4 正文 + Q54 常规赛结束日
  6月6日→4月7日、键 6→7；Q112 键「数据」→「数字」；Q149 选项 A「预报」→
  「数字」（键仍 A，韩语注重写）；P4 赛程 12月8日「山东–浙江」→「山东–广厦」
  （P1 日历同改）、12月9日「北京–福建」→「北控–福建」、补「浙江–宁波」、
  12月11日「第11轮」→「第12轮」、Notes「轮次」→「赛程」；P7 下期预告
  「冬至到了」→「冬至快到了」；P3 人名重渲染带出「亨利·卡根和硖合宪三」；
  P5 框题韩语半句缩为「하루」（核心 FIX2 同步，门禁发现）。
- 同步后三产物与门禁见 §3、§7。未 commit、未 push、未跑 lint --write。
- 同步完 ≠ 定稿：须另派 round4 全量校对零问题才算定稿。
