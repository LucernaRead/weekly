# WEEKLY-KIT — Die Lucerna VOL.7 · DE 扩散 C 组 · 读者韩语 · 2026-W50

Edition：`2026-w50-de-ko`（目标语 de，读者母语 ko）。
刊期：2026-12-07–2026-12-13。VOL.7。
核心：`production/2026-w50/core-de/`（已定稿，填数前 round7 零问题）。
核心指纹（de-sync-C 同步时实测，未动）：
print `Die-Lucerna-VOL7-de.pdf` 14,186,574 B，sha256
`ca9f8cdc29655ba35d3dc1571e1812244e99d736dd19c15c4e4af4f2f2467248`；
web `Die-Lucerna-VOL7-de-web.pdf` 1,672,388 B，sha256
`896e6717ac40999c29769bf0a08b3c4a354f78d1bc4a14f86daea54f604c243c`；
text `2026-w50-de-zh-cn.text.md`（核心目录内同名文件）45,813 B，sha256
`370a0feb64f4c245dc499cf951d6c7c48eef5fa6c646809b90a3db3df72fd568`。
德语正文、数字、事实与答案键全部冻结自核心——只把讲解层按韩语原生重写
（简繁中文版各自原生，绝不互译；本版与 zh-cn/zh-tw 版无任何互译关系）。

制作：`hidden_files/w50/scratch-de-fanout-C/`（transform_de.py +
tables_ko.py + furniture.py + export_de_c.py + adjudicate_de_c.py，
W50 DE 扩散机具）。上一任 attempt4 已定位并修复全部几何缺陷，
本轮（接续）独立重跑全部机械门禁并重新渲染，不重做已核实的翻译。

## 交付物

- Print PDF：`Die-Lucerna-VOL7-de-ko.pdf`，16,542,727 B，8 页，sha256
  `ca19ca4fb9344a0d203b1839d858f11bc112309bf3f5571be36ec698e9a1c812`（fix3 重渲染，2026-12-05 04:26）。
- Web PDF：`Die-Lucerna-VOL7-de-ko-web.pdf`，1,957,992 B，8 页，sha256
  `603d28749e14386e3d1b635e5f4059cb750bdbfd8048286f3a74fe04cd3c9b94`（fix3 重渲染，2026-12-05 04:27）。
- Text：`2026-w50-de-ko.text.md`，47,888 B，1195 行，sha256
  `afeb43ae0b8c549279cdb41ac3d990fe8d1fb1073a32a2aeceb51a4ad1c8234a`
  （含 Answers 附录 1–150 与 6 幅图片说明 + 出处；fix3 重导出，含 P5 译文句）。
- Cards：`cards/` P1–P8 PNG 1950×2700，共 8,875,406 B（fix3 重渲染）。
- ABSTRACT.txt：韩语单行，无 ASCII 双引号，432 B，sha256
  `7c3c7568f40d88357f6cef070138b6b50a68a1dfbfbf6685c3df5942e1906df6`。
- TO-FILL 9 项原样保留（见下文“TO-FILL 9 项”一节）。

## 制作经过（attempt4 遗留缺陷 → 本轮验证）

- 前任 attempt4（2026-11-30 23:00–23:57）核查：3 版 8 SVG 已渲染，
  0 张 PDF；定位 3 处几何缺陷并修复（fix_boxes.py）：
  (1) P2 练习 25–28 溢出页外（Und-Sie 盒译文 +90/+119px 推后练习区，
  末行 y=2927）：三版 content12.py 删除 Und-Sie 译文段；
  (2) ko P5 末题溢出 88px（同源 +61px）：ko content56.py 删除该译文段，
  zh 版 P5 实测 2465 fit，保留；
  (3) content34.py §5 replace_nth bug：P3 eh 含两条译文 term、P4 eh 无 term
  （P4 末行译文溢出盒底 26px）：#2 term 从 P3 eh 移到 P4 eh，
  译文段本身不动。
- 本轮接续（2026-12-01 02:0x UTC）独立重跑 `run.py`：rc=0，
  TOTAL 150，0 FLOW OVERFLOW / TOO WIDE；8 张 SVG 与 attempt4 修复后
  渲染逐字节相同（SHA 汇总 `5365311b20bea078` 不变）。
  逐版重渲染取渲染锁串行（render_de_c.sh：noclobber 取锁、读回验 token、
  每 10 秒轮询、释放前验 token；ko 等待 fr-fanout-B2 释放后取锁，
  每次渲染前查内存 ≥500MB，实测 903–1138MB）。
- de-sync-C（2026-12-02 01:45–04:22 UTC）：`verify_sync_C.py` 独立核验
  内容与 core-de fix4 成品一致（78 项全过，三版共用；接续员 04:08
  重跑复核）；本版 `run.py` 重跑 rc=0、TOTAL 150、零 OVERFLOW，
  `export_de_c.py` 重导 `.text.md`；`render.py` 01:57:38 取锁、
  01:58:46 rc=0（print 01:58:45），随后 `webpdf.py` 进行中被取消，
  web PDF 仍为 12-01 02:19 旧版；接续员 04:15:44 起
  `ko-webpdf-driver.sh` 等锁（锁主 ko-fanout-A-en → en-es-fix1 轮转），
  04:20:12 取锁成功（token `de-sync-C-2026-12-02T04:15:44Z`，取锁时
  可用内存 868MB），仅跑 `webpdf.py`（print 已是同步后成品，不重渲），
  04:22:36 rc=0，锁按 token 校验释放。接续员重跑全部标准门禁
  （`gates-C-rerun.log`、`pdf-gates-C-rerun.log`）。

## 门禁结果（全部独立重跑）

- `freeze.py baseline`（本版自复现）：**8/8 SVG byte-identical**，
  （freeze-baseline-ko.log，de-sync-C 重跑）。
- `freeze.py diff` 核心 vs 本版（freeze-c-ko.json）：
  新增 CJK 2511 字（fix3：round4 的 2478 +33 字 = 本次 P5 译文；韩语讲解层
  合法引用，含韩字注释）、新增 Latin 串 224，
  全部为讲解层；旧德语串（Mittwoch / Entwurf-ist-falsch /
  stand nicht fest / spielte / Darts-Wurf / stehen noch aus）0 残留。
- 冻结裁决 `adjudicate_de_c.py`（fanout-C，同步前）：**PASS**
  （adjudicate-c2-ko.log）。Layer A 源字面差分 0 未解释；Layer B
  渲染串 0 未解释。attempt4 的 FAIL 只是裁决脚本缺口，非内容问题，
  本轮修好脚本：栏目带标题（LEBEN/KULTUR/SPORT/JUGEND/VERTIEFUNG/SPRACHE）
  补进 CORE_FURN_SRC；P8 答案分隔符模板（`— 제 {pg} 면 —` 等）补进模板池；
  页脚合行按 \u3000/空格归一化比对；`sans`/`serif` 按字体参数解释
  （C 版相对核心多 6 处，均为翻译后家具/标签调用的字体参数）。
- 冻结裁决 `adjudicate_de_c.py`（de-sync-C，同步后）：工具 **FAIL**，
  人工裁决 **PASS**（adjudicate-ko.log）。Layer B 渲染串 0 未解释；Layer A 仅
  3 删 + 4 增未解释，全部是本次同步有意的新译文（TR 表未收）：
  删 `560,92 ist nicht der Beschluss.` → 增 `560,92는 결정이 아니에요.`；
  删 `Der Termin steht fest`（核心 Q91 注）→ 增 `날짜 확정`；
  删 `der Wurfpfeil`（核心 Q75 注一次）→ 增 `다트`；
  增 `die Kerze = 양초`（与 zh-cn round1 问题 2 同类缺陷）。
  旧译文（`초안은 결정이 아니에요。`/`다트 던지기`/`날짜 미정`/
  `밀랍으로 만든 빛`）均为 TR 表值，删方已解释。CODE-DIFF 8 项
  （PDF 文件名两处、Sans/Serif 字体名四处、`KR`/`SC` 各一处，
  均为 fanout-C 既有项，非本次引入）。
- `p8.py compare` vs 核心：**CLEAN**，150/150 noted，missing=[]，
  extra=0，keydiff=[]（p8-compare-ko.json，de-sync-C 重跑；Q91 键
  现为 A，与核心一致）。
- `occlusion_audit.py`：自检 OK（6 类 planted 全触发，干净对照静默）；
  **0 flags**，核心 0 flags，NEW vs core 0（occlusion-ko.json）。
- 栏头出框扫查 `sweep_text_overflow_de.py`：**0 flags**
  （right>1890 或 y>2690）。
- `boxtitle_check.py`：**0 DEFECT**，0 OBSERVE（43 titles, 467 body
  lines；fix4 已修 P5 `WRAPPED & DSCHUNGELCAMP` 24→23pt；fix3 的 448→467
  为 P5 译文折行）。
- `spill_sweep.py`：**0 SPILL**，116 OBSERVE（均为已裁定非 spill 类别）。
- Print/Web 文字层：各 8 页，各 **105,686 B，逐字节相同**（pdftotext
  -layout；fix3 重渲染后实测，多重集字符差 0）。
  注：PyMuPDF 位置排序比对报 P8 差 4 字符，实测为同一折行处空白符重排，
  去空白后逐字相同（非空白字符 7579 = 7579），按 SOP 附则四口径通过。
- P8 最小字号：print 与 web 均为 **9.75pt**（PyMuPDF 实测，恰为下限，
  与核心同）。
- `.text.md` 重导出：SHA `afeb43ae…`，登记表页分布
  {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}，与核心 verify.py 一致。

## 冻结裁决（逐项）

- P6 数字框（`DIE ZAHLEN` 5 行：555,94 / 316 : 260 / 0,1 / 4,98 / 66,80）
  与图表 bars（49/58/63/66.80）与核心**逐字相同**，三行 recap 数字
  一律留德语原文，绝不翻译（源码级 diff 验证）。
- P8 简析逐条核对（audit_notes.py）：149 条 notes，flagged 6 条，
  全部合法——德语词本身作答案（`Deutschland + Ticket`）或可分动词
  词干引用（`zündet … an`、`denkt … nach`、`an-`）；**无漏译**。
- Q75 核对：题干 `Bei Darts wirft man einen ___.`、键 `Pfeil`、
  答案注 `Pfeil (다트)` 三方一致；核心注为 `der Wurfpfeil`
  （de-sync-C 已按核心 fix2 E4 改，旧注 `다트 던지기` 指投掷动作，
  不准确）。
  不定式一致性另查 Q93–96：题干括号原形 (werden)/(suchen)/(beginnen)
  与键 wurde/sucht/beginnt 及注 `suchen → sucht`、`beginnen → beginnt`
  逐题一致。
- 6 幅图片说明全部进 `.text.md`（P1 纽伦堡圣诞市场、P3 银烛台、
  P4 头球、P5 1903 年降临节日历、P7 国会图书馆阅览室、P8 1905 年足球），
  图说为韩语， credit 行保留原文。

## TO-FILL 9 项（核心 KIT §8，填数前原样保留）

源码级计数与核心完全相同（披露句为冻结德语正文，一字未动）：

1. Bundesliga MD12 结果（P4 `stehen noch aus — sie erscheinen in VOL.8`，
   表格注 `nach dem 11. Spieltag`）——核心 2 处，本版 2 处。
2. DFB-Pokal 16 强结果（P4 `alle acht Ergebnisse erscheinen in VOL.8`）——1/1。
3. 手球欧锦赛结果（P4 `die Ergebnisse erscheinen in VOL.8`）——1/1
   （de-sync-C 已按核心 fix3 改措辞；结果本身仍未出）。
4. Spotify Wrapped：全期只写预测（`voraussichtlich` 8 处，与核心同数）。
5. 飞镖世锦赛抽签：正文完全未提（`Auslosung` 0 处），静默结转 VOL.8。
6. 冬季两项 Hochfilzen 结果（`stehen noch aus`，全期 3 处）——3/3
   （de-sync-C 后手球句不再含该短语，核心同数）。
7. 联邦参议院日期：**已填**——核心 fix2 定为 2026 年 12 月 18 日
   （周五）全会，`ein Termin stand nicht fest` 已 0 处；Q91 键现为 A
   （`Der Termin steht fest` / `날짜 확정`）。
8. 真实读者来信：P7 披露句已按韩语译出（`편집부 알림: …`，在 P7 SVG 在位）。
9. MD12 后积分榜（P4 表格明确标注 `nach dem 11. Spieltag`）——2/2。
（注：pdftotext 栏间穿插会把跨行披露句拆开，文字层核对以源码计数
为准；freeze Layer B 已证无冻结串丢失。）

## 图片授权（assets/CREDITS.md，三版相同）

6 幅入版图片全部明确公版/CC0，图说出处印在图下：

- christmarkt.jpg（P1，W50 新图）：19 世纪纽伦堡圣诞市场石版画，
  未知作者，PUBLIC DOMAIN（Wikimedia Commons API 2026-11-30 核验）。
- chanukkia.jpg（P3，W49 复用）：Pietro Borrani 银烛台，都灵约 1830，
  CC0（大都会博物馆藏品照）。
- kopfball.jpg（P4，W45/W48 复用）：美军足球锦标赛头球，DVIDS，
  PUBLIC DOMAIN（图说不声称是德甲/欧战画面）。
- christkind.jpg（P5，W47/W48 复用）：Richard Ernst Kepler《基督之子
  的国度》1903 年降临节日历，PUBLIC DOMAIN。
- lesesaal.jpg（P7，W47/W48 复用）：Carol M. Highsmith 国会图书馆
  主阅览室，PUBLIC DOMAIN。
- fussball1905.jpg（P8，W47/W48 复用）：1905 年瑞士首场国际赛，
  未知摄影师，PUBLIC DOMAIN。
- 未入版：nikolaus.jpg、weihnachtsmarkt1930.jpg、fussball.jpg 仅存
  于 `assets/`，本期未用。

## 同步（de-sync-C，2026-12-02 UTC）

- 基线：core-de round7 定稿（print `ca9f8cdc…`、web `896e6717…`、
  `.text.md` `370a0feb…`）。同步员 de-sync-C，工作日志
  `hidden_files/w50/scratch-de-sync-C/SYNC-LOG.md`。
- 改动（`apply_sync_C.py`，每处 old 恰出现 1 次，断言通过）：
  fix1 Mittwoch→Donnerstag ×3；fix2 E1 560,92 新定性句 + P7 引句
  `Wer 560,92 zitiert, zitiert einen alten Stand.`；fix2 E2
  `wird … gespielt`；fix2 E3 Bundesrat 18. Dezember + Q91 键 B→A；
  fix2 E4 `der Wurfpfeil`；fix3 手球 `spielt`（整句按核心，
  含 `die Ergebnisse erscheinen in VOL.8`）；fix4 P5 框题 24→23pt；
  与 zh-cn round1 问题 2 同类：P7 工具箱 `die Kerze = 양초`。
  读者语注按 B 组先例译出（不用德语原文）：Q75 注 `다트`、
  Q91 注 `날짜 확정`、P7 gloss `560,92는 결정이 아니에요.`。
  本版 content 与核心一致性由 `verify_sync_C.py` 独立核验
  （78 项全过，三版共用；接续员 04:08 重跑复核）。
- 重渲染：`run.py` rc=0、TOTAL 150、零 OVERFLOW，`.text.md` 重导；
  `render.py` 01:57:38 取锁、01:58:46 rc=0（print 01:58:45），随后
  `webpdf.py` 进行中被取消；接续员 04:15:44 起等锁、04:20:12 取锁
  （token `de-sync-C-2026-12-02T04:15:44Z`，取锁时可用内存 868MB），
  仅跑 `webpdf.py`，04:22:36 rc=0，锁按 token 校验释放；锁协议
  见 SYNC-LOG。
- 同步完不等于定稿：重校由协调员另派（SOP §8.4）。

## fix2（etvous 翻译补齐，2026-12-02–12-05；详见 FIX2-LOG.md）

- 问题：与 zh-cn/zh-tw 同款 fanout 遗漏——P2 UND SIE 写作提示无韩语翻译（`content12.py:204–210`）。round3 结论 0 问题未报此项；修复前 print/web 文字层 `도이칠란트티켓` 均为 0 次，证实遗漏存在。
- 修法：加翻译段落 `도이칠란트티켓이 있어요? 해지할까요, 계속 이용할까요? 어떤 선물을 찾고 있어요? 독일어로 두 문장을 써서 보내 주세요.`（20pt sans GREY）+ 框高按两段计（`-60` 修正多预留）。
- 落地经过：上一任 2026-12-02 完成源码 + SVG 重建 + `.text.md` 重导出，但渲染脚本 22:10:56 起等锁至 22:29:19 冻结时仍未取到锁，print/web 未及重渲；本核验员 2026-12-05 01:12:30 取锁重渲，print 01:13:51、web 01:14:56（各 attempt 1 成功），锁验 tag 释放。
- 三产物（重渲染后）：print 16,541,488 B `12b58c35…`；web 1,956,649 B `2f23dc35…`；`.text.md` 47,762 B `95d2584d…`。
- 门禁全绿（本核验员独立重跑）：freeze 8/8、occlusion 0、p8 150/150 CLEAN（noted 149，第 150 题 join 边界抖动，missing/keydiff 均为 []）、boxtitle 0 DEFECT（43 titles / 448 body）、spill 0 SPILL（113 OBSERVE）、print/web 文字层各 105,405 B 差 0、P8 最小字号 9.75pt；五层核查通过；P2/P8 卡目检通过。
- 修完 ≠ 定稿：round4 由协调员另派。

## fix3（P5 UND SIE 翻译补齐，2026-12-05；详见 FIX3-LOG.md）

- 问题：round4 唯一问题 R4-1——P5 UND SIE 写作提示框缺韩语翻译
  （`content56.py:56–62`）。成因：attempt4 为修 P5 末题溢出 88px 删了该
  译文段，fix2 只补了 P2，round1–3 均漏查。
- 修法：加翻译段落 `2026년에 가장 많이 들은 가수는 누구예요? Top 5에는
  뭐가 있어요? 두 문장을 써서 보내 주세요.`（20pt sans GREY）+ 框高按两段计
  （fix2 同款 `-60` 修正）；译文三行基线 1358.6/1387.0/1415.4 均在框内，
  末行距框底 33.2px；P5 练习区末行 y=2459、余量 101px，attempt4 的 88px
  溢出没有回来。
- 落地经过：源码改动由上一任 fix3 尝试 01:36 写入并完成 SVG 重建与
  `.text.md` 重导出，但其渲染脚本等 w50 锁至 03:45 超时退出，未渲染；
  本修复员核验源码与几何无误后复用该改动，04:19/04:25 先后取双锁
  （tools 锁 + w50 锁，5 秒轮询、20 分钟 cap、取锁时可用内存 1466MB），
  04:26 `run.py` 全量重建（TOTAL 150，零 OVERFLOW；8 SVG 与上一任重建
  逐字节相同）+ `render_serial.py` 逐页渲染 + pdf 合并 04:26:57 +
  `webpdf.py` 04:27:26（各 attempt 1 成功），04:27:26 验 token 释放双锁；
  `.text.md` 04:28 重导出，与上一任导出逐字节相同。
- 三产物（重渲染后）：print 16,542,727 B `ca19ca4f…`；web 1,957,992 B
  `603d2874…`；`.text.md` 47,888 B `afeb43ae…`。
- 门禁全绿（本修复员独立重跑）：freeze 8/8、occlusion 0、p8 150/150 CLEAN
  （noted 149，第 150 题 join 边界抖动，missing/keydiff 均为 []）、boxtitle
  0 DEFECT（43 titles / 467 body）、spill 0 SPILL（116 OBSERVE）、sweep
  0 flags、print/web 文字层各 105,686 B 差 0、P8 最小字号 9.75pt；冻结裁决
  工具 FAIL、人工 PASS（Layer B 未解释串 0；Layer A 仅 3 删 + 6 增，全部是
  有意新译文，新增的一项恰为本次 P5 译文句）；五层核查通过；8 卡目检通过
  （重点 P5 框内德语提示 + 韩语三行齐全）。
- 修完 ≠ 定稿：round5 由协调员另派。
- 其他 de 家族版同款排查（只回告、不跨版改）：zh-cn / zh-tw 的 P5 框译文
  在位（round4 已核验），无同款缺失；其余 de 家族 fanout 版的 P5 框状态
  本次未排查，须另派。

## 附注

- 摘要数字：本版 ABSTRACT 写 2027 年联邦预算为 5,559억 4천만 유로
  （€555.94bn 的正确换算，与日语版摘要 5559.4億ユーロ一致）；
  核心 ABSTRACT.txt 写的是 `555.94 亿欧元`（少 10 倍），那是核心文件
  的旧写法，本版未照抄——核心文件绝不动，留待核心方处理。
- 本版**未定稿**：fix3 已清 round4 唯一问题 R4-1（P5 译文补齐，详见
  FIX3-LOG.md）；定稿须另派独立全量校对（round5）一整轮零问题。
  本轮未跑 insert.py，未 commit，未 push，未发 Discord。
