# WEEKLY-KIT — La Lucerna VOL.7 · IT 扩散 C 组 · 读者韩语 · 2026-W50

Edition：`2026-w50-it-ko`（目标语 it，读者母语 ko）。
刊期：2026-12-07–2026-12-13。VOL.7。
核心：`production/2026-w50/core-it/`（fix9+fix10 build 16，2026-12-05 10:00:48–10:02:05 UTC 渲染落地，见 FIX10-LOG.md §3–§4；6ª 已恢复，Gubbio 18.20 在位；本版 freeze baseline 8/8 已复核，见 proofread-round3.md §3 G1）。
**出厂结论：round3 独立全量校对已定稿（2026-12-05 19:17 UTC，0 项实质问题；见 proofread-round3.md）。定稿针对现盘 10:55 产物（本 KIT“交付物”一节实测 SHA）。**
【补记 2026-12-05 19:26 UTC：出厂结论改前为“未定稿，须另派 round2 全量校对”；核心改前为 fix8 build 14（01:53–01:54 UTC）；依据 proofread-round3.md 结论与 §1 + FIX10-LOG.md §4 + 本轮核心现盘 sha256sum 复核一致。】
核心指纹（build 16，proofread-round3.md §1 实测，与 FIX10-LOG.md §4 一致；本轮核心现盘复核一致）：
print `La-Lucerna-VOL7.pdf` 12,066,379 B，sha256
`0b566ad7d79ce468e81597f625bd155950bc10dddaafdf5cd9406666d8e4cfd1`
（旧 build 14：12,066,158 B，`b9bfeab416e5bb2e6b0efef4dbbadda07249eb1143675ce7c52c9d72a27a0004`）；
web `La-Lucerna-VOL7-web.pdf` 1,067,157 B，sha256
`719354c1ad005ba953ad40637ebacd26b686498f67f8beb1fb918b44d547a41c`
（旧 build 14：1,066,915 B，`ec381be1c72b654491afe3e117e87a9f382556683f3027c65acc545d4a906579`）；
text `2026-w50-it.text.md`（核心目录内同名文件）44,032 B，sha256
`90914e8432e379ddd32433da255cea74787aeeebf5c0c1f700464c9706f6b622`
（旧 build 14：43,671 B，`28116515eb36ac196ab388497e31cc9073b194d74ca595867d5ff367903062d9`）。
（旧版 KIT 所引 build 14 指纹已过期，见 round3 §1 O6；本次已更新。fix9 为 build 15，fix10 为 build 16。）
【补记 2026-12-05 19:26 UTC：核心指纹 build 14 → build 16（fix9 五句正文新句 + fix10 Q18 题干）；依据 proofread-round3.md §1 + FIX10-LOG.md §4 + 本轮核心现盘 sha256sum 复核一致。】
意大利语正文、数字、事实与答案键全部冻结自核心——只把讲解层按韩语原生重写
（简繁中文版各自原生，绝不互译；本版与 zh-cn/zh-tw 版无任何互译关系）。

制作：`hidden_files/w50/scratch-it-fanout-C/`（transform_it_c.py +
tables_ko.py + furniture_it_c.py + export_it_c.py + adjudicate_it_c.py，
W50 IT 扩散机具）。上一任 attempt 在 2026-12-01 14:26 完成 run.py、
14:29 被取消中断；本轮接续完成渲染、全部门禁、目检与 KIT。
注意：it-zh-cn / it-zh-tw 目录内的 render.py 是核心 render.py 的逐字节
副本（BASE 指向 core-it），绝不能运行；各版渲染前一律用
render_it_template.py 重新生成 print-only render.py。

## 交付物

- Print PDF：`La-Lucerna-VOL7-it-ko.pdf`，13,289,250 B，8 页，sha256
  `acf80b64f4082e77bb8e7c7f47cc84ddfef33753a258ccf1a37e7b6d9451b89a`
  （旧 fix1 值：13,289,030 B，`5d6cdc496362c9e104f382fbc84a1a3dfb6e5190cd273ec9239f1102a50824b6`）。
- Web PDF：`La-Lucerna-VOL7-it-ko-web.pdf`，1,272,700 B，8 页，sha256
  `a03227d7104ef07b6bb9f9ccd8957a5f2c6027faf1cd531c8202ff747660a26c`
  （旧 fix1 值：1,272,492 B，`8b55c97642fa742f44f037a87b41e88f0ce47d62ca60a278baa8228a8588358d`）。
- Text：`2026-w50-it-ko.text.md`，46,827 B，1329 行，sha256
  `184e5c926d6433cea1f209416fab18a68cb897ee03466b6961762390a6d88e42`
  （旧 fix1 值：46,466 B，`6409f6ec44d67e76cdc78ec92bb33dac08f57088491be4d1c4d0719f316659af`；1329 行未变）
  （含 Answers 附录 1–150 与 7 幅图片说明 + 出处；登记表页分布
  {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}，与核心一致）。
- Cards：`cards/` P1–P8 PNG 1950×2700，共 7,289,581 B（旧 fix1 值：7,235,024 B）。
【补记 2026-12-05 19:26 UTC：三产物 SHA/大小与卡合计改前值见各行括号；依据 proofread-round3.md §1 实测 + 本轮现盘 sha256sum / du 复核逐项一致；改因为 it-sync-C 2026-12-05 10:55 重渲染（同步核心 fix9+fix10）。】
- 修复：FIX1（2026-12-05 04:07–04:09 UTC 重渲染，见 `FIX1-LOG.md`）——round1 D1–D5 已修（D1 P6 6ª 只重渲染；D2 나흘 ×3；D3 젊은 ×2；D4 masthead «매주 이탈리아어로»；D5 答案 117–119 补韩语讲解），D6 freeze baseline 已回 8/8。其后 it-sync-C 于 2026-12-05 10:55 重渲染，同步核心 fix9（五句正文新句）+ fix10（Q18 题干），三产物 SHA 全部改变；round2（04:20，针对 fix1 产物）定稿结论随之过期。**round3 于 2026-12-05 19:17 对现盘产物全量重校，定稿，0 项实质问题（见 proofread-round3.md）。**
【补记 2026-12-05 19:26 UTC：改前“修完未定稿，须另派 round2 全量校对”；依据 proofread-round3.md 前情与结论（round2 定稿过期、round3 19:17 定稿）。】
- ABSTRACT.txt：韩语单行，无 ASCII 双引号。
- 练习 150 题：A2 47 / B1 70 / B2 33；model words 91。
- TO-FILL 7 处原样保留（见下文“TO-FILL 7 处”一节）。

## 制作经过（几何缺陷 → 修复 → 转换 bug → 修复）

- 首轮渲染后定位 3 处几何缺陷（同一成因：韩语讲解过长）：
  (1) P4 occlusion EDGE，classifica 盒标题 ‘순위표’ 墨迹 x=1948.4–1999.4
  越过页边 1950；(2) P1 boxtitle，IN QUESTO NUMERO 盒标题 ‘목차’
  +15.7px；(3) P4 boxtitle，classifica 盒正文 ‘13’ +9.8px。
  修复在 `tables_ko.py` SEG（源码层）：`IN QUESTO NUMERO` →
  `IN QUESTO NUMERO　목차`；窄盒 P4 标题 `LA CLASSIFICA　DOPO 13
  GIORNATE`（U+3000）去韩语译文、只留意大利语（W49 it-ko 先例）；
  P6 全宽 26pt 标题 `LA CLASSIFICA DOPO 13 GIORNATE`（空格）保留译文。
- 转换 bug（本轮发现，属实）：transform 的 SEG 裸子串 fallback 在
  content12.py 把 P1 栏头 `LA PAROLA DELLA SETTIMANA` 误改成
  `LA PAROLA　이번 주 단어 DELLA SETTIMANA`——该文件无独立引用
  `"LA PAROLA"`，fallback 在更长标题内命中。修复：transform_it_c.py
  删除裸子串 fallback，SEG 只做引用字面替换（全 59 键至少一处引用
  命中；两处裸子串情形——content12 LA PAROLA 与 content56
  “Completa con le parole del testo.” 嵌在其两个更长同类键内——均由
  最长优先的引用替换解决）。P1 栏头 `LA PAROLA DELLA SETTIMANA`
  按 W49 it-ko 先例留意大利语（22pt 盒内加译文会溢出）；P7 栏头
  `LA PAROLA　이번 주 단어` 正常加注。修复后重转换、重跑、重渲染。
  同 bug 会命中 it-ja / it-zh-cn / it-zh-tw（其 SEG 亦含 LA PAROLA），
  修复已入 transform，各版转换时自动受益。
- 裁决脚本 bug（本轮发现，非内容问题）：TYP 与 INSTR 共用意大利键
  （Completa、Vero o falso 等）但值不同，adjudicate_it_c.py 用单一
  keyed dict 合并导致被覆盖的值从池中丢失，误报 ‘문장을 완성하세요’
  与 ‘참 거짓 판단’ 未解释。修复：TR_KEYS / TR_VALS 改为各表并集；
  OUT 重定向残片（裸路径参数与 `svg` 连接参数）补进解释集。
- 渲染取锁串行（wait_lock.sh：noclobber 取锁、读回验 token、每 5 秒
  轮询、释放前验 owner；首轮等 196 次约 16 分钟，重渲染等 37 次约
  3 分钟；渲染前查内存 ≥500MB，实测可用 714MB）。

## 门禁结果（FIX1 轮，2026-12-05 04:09–04:11 UTC 全部独立重跑；输出在 `hidden_files/w50/scratch-it-ko-fix1/`；详见 `FIX1-LOG.md` §3）

- `freeze.py baseline`（核心自复现）：**8/8 SVG byte-identical**（fix8 build 14 落地后核心源码未动；D6 已回 8/8）。
- `freeze.py diff` 核心 vs 本版（freeze-diff-ko.json）：
  新增 CJK 2981 字（韩语讲解层合法引用；较首轮 +32，恰为 D5 三条韩语讲解）、新增 Latin 串 240，
  全部为讲解层。
- 冻结裁决 `adjudicate_it_c.py`（不在本次门禁清单内，额外重跑；详见 FIX1-LOG.md §3 附）：
  用新鲜 freeze-diff JSON 重跑 → Layer B 渲染串 0 未解释 / 0 未解释，干净；
  Layer A flagged 12 条，**全部恰为 D2–D5 的修正字面本身**（池仍存旧的错误字面，未随修正更新），
  verdict FAIL 为池过期所致，非内容缺陷；**未改池**（共享 fan-out 工具改动，留待协调员定夺）。
- `p8.py compare` vs 核心：**CLEAN**，150/150 noted，missing=[]，
  extra=0，keydiff=[150]（Q150 注解改向，信息性）。
- `occlusion_audit.py`：自检 OK（6 类 planted 全触发，干净对照静默）；
  **0 flags**，核心 0 flags，NEW vs core 0（occlusion-ko.json）。
- `boxtitle_check.py`：**0 DEFECT**，32 titles，310 body lines
  （boxtitle-ko/）。
- `spill_sweep.py`：**0 SPILL**，29 boxes，131 candidates，131 OBSERVE
  （spill-ko/）。
- Print/Web 文字层：各 8 页，各 **47,284 B，逐字节相同**（pdftotext；首轮为 47,295 B，-11 B 为 D4 译文缩短 + D5 韩语讲解替换所致）。
- P8 最小字号：print 与 web 均为 **9.75pt**（PyMuPDF 实测，恰为下限，
  与核心同）。
- `.text.md` 答案：distinct 150，missing=[]，extra=[]。
- 8 卡目检：P1–P8 逐张看过——6 处修复点（P1 masthead、P2 나흘、P5 젊은이/젊은、P6 6ª、P7 나흘 ×2、P8 附录 117–119 韩语讲解）均在位、无溢出/重叠；其余版面与首轮一致。

（首轮 freeze baseline 为 7/8（D6，核心侧过期成品）；其余首轮门禁均通过，数值见 FIX1-LOG.md §3 对照。）
【补记 2026-12-05 19:26 UTC：上节为 FIX1 轮（04:09–04:11）门禁历史记录，非现态；round3 已对现盘 10:55 产物独立重跑门禁 G1–G9，全部通过（见 proofread-round3.md §3）：print/web 文字层现为各 47,662 B（较 FIX1 轮 47,284 B +378 B，恰为 fix9 五句 + fix10 题干所致）；其余数值与 FIX1 轮一致（freeze diff CJK 2981 / Latin 240；p8 CLEAN；occlusion 0；boxtitle 0 DEFECT；spill 0 SPILL；P8 最小字号 9.75pt；答案 distinct 150）。】

## TO-FILL 7 处（核心 KIT §7，填数前原样保留）

源码级计数与核心完全相同（披露句为冻结意大利语正文，一字未动），
共 5 项、7 处印刷标记：

1. Euro 2028 抽签分组（P1 `IL GIRONE (TO-FILL)` 栏头 + 段落）——
   抽签 12 月 6 日周日 18:00，贝尔法斯特。
2. Serie A 第 13 轮周一 30 日场次（P4 段落 + classifica 盒注）——
   Lecce–Atalanta 18:30、Cagliari–Milan 20:45。
3. Coppa Italia 16 强结果（P4 段落）——Inter–Genoa（12 月 1 日）、
   Como–Cremonese（12 月 2 日）、Juventus–Sassuolo（12 月 3 日）。
4. Torino Film Festival 获奖者（P3 段落）——闭幕 12 月 2 日，三项竞赛。
5. Sarà Sanremo 优胜者 + 23 Big（P5 段落）——12 月 11 日周五晚 Rai 1。
（注：P7 读者来信栏为编辑部示例，已按核心披露句译出韩语说明；
核心 KIT §5 第 5 项：无真实来信到达，绝不虚构。）

## 图片授权（assets/CREDITS.md，核心同文件）

7 幅入版图片全部明确公版，图说出处印在图下：

- stadio.jpg（P1）：罗马 Stadio Rondinella 老球场，PUBLIC DOMAIN。
- mercatino.jpg（P2）：Carl Wenzel Zajicek《Am Hof 圣诞市场》1908，
  PUBLIC DOMAIN。
- verdi.jpg（P3，VOL.7 新图）：Ferdinand Mulnier 绘 Giuseppe Verdi，
  约 1870，PUBLIC DOMAIN。
- nazionale1938.jpg（P4）：1938 年世界杯意大利国家队老照片，
  PUBLIC DOMAIN。
- mina1960.jpg（P5）：Mina 在 1960 年 Sanremo 音乐节，PUBLIC DOMAIN。
- manzoni.jpg（P7）：Francesco Hayez 绘 Alessandro Manzoni 肖像，
  PUBLIC DOMAIN。
- lettera.jpg（P8）：Johannes Vermeer《写信的女人与女仆》，
  PUBLIC DOMAIN。
- P6 图表为程序绘制（第 13 轮后官方积分，10 场已赛 8 场；数据来源
  印在页上）。未入版：ariosto/bruegel/castagne/chaplin/dante/
  lettrice/salute/tartufo/tennis/torrazzo.jpg 仅存于 `assets/`。

## 附注

- 本版**已定稿**：round3 独立全量校对于 2026-12-05 19:17 UTC 定稿，0 项实质问题（见 proofread-round3.md；定稿针对现盘 10:55 产物实测 SHA）。本轮未跑 insert.py，未 commit，未 push，未发 Discord。
【补记 2026-12-05 19:26 UTC：改前“本版未定稿，定稿须另派独立全量校对”；依据 proofread-round3.md 结论（19:17 定稿，0 项实质问题）。】
