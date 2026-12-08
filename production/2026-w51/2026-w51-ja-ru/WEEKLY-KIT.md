# WEEKLY-KIT.md — W51 Japanese (ja) fan-out, Russian reader edition (ja-ru)

## 1. 来源与定稿状态

- 目标语：日语（ja），VOL.8，2026年12月14日（月）〜12月20日（日）。
- 来源核心：`production/2026-w51/core-ja/`（日语核心，round-3 FINAL）。
  目标语日文正文、标题、题干、答案、答案键全部冻结；只换讲解层
  （中文 → 俄语原生重写）。
- **核心中途改动（本版已同步）：** 2026-12-07 21:22 UTC 核心
  `content12.py` 改 P1 图注 `映画館の客席。` → `映画館の外観。`，
  核心 P1 SVG 21:24 重建。照片 `cinema-opera.jpg` 是建筑外观
  （无座位），外観正确、客席错误。本版 content12.py:122 已同步。
- 本版：`production/2026-w51/2026-w51-ja-ru/`。

## 2. 机制

- 整棵复制 core-ja（排除 svg/、cards/、__pycache__、WEEKLY-KIT.md、
  ABSTRACT.txt、PDF、text.md；SVG 由构建重跑生成）。冻结角色
  level/key/body/lefts/rights/keys/title/byline/caption/box-item 永不碰；
  只换讲解层（俄语原生重写）。
- 家具（以 W50 ja-ru 出版版为准，VOL.7→VOL.8）：页脚
  `Lucerna　ЯПОНСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.8　Текст на японском　Объяснения на русском`；
  页码行 `Страница {n} из 8`；gloss 前缀 `Пояснение — `；
  PDF 名 `Lucerna-VOL8-ja-ru.pdf` / `Lucerna-VOL8-ja-ru.web.pdf`。
- ABSTRACT.txt：俄语原生一段，单行、无 ASCII 双引号。
- .text.md：逐页 SVG `<text>` 逐行导出（与 core 同法；P8 印刷 Answers
  附录随 P8 SVG 自动带入）。导出格式为 tspan 碎片（每词一行），
  因此多词短语需跨行核对。

## 3. 门禁（全部重跑，全部达标）

| 指标 | 结果 |
|---|---|
| run.py TOTAL 150（页 10/18/18/18/18/18/12/38） | TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE |
| freeze repro（run_build.py scratch 重跑，8 SVG sha256） | 8/8 匹配（verify1 21:19 UTC；verify2/3/4 仅改动页不同） |
| freeze baseline vs core | 8/8 byte-identical（freeze-baseline3，对当前核心，p1 core SHA `99110936545f91a8`） |
| freeze diff vs core（CJK added / removed） | added CJK 19，全部可解释，见 §5；added Latin 45（皆为俄语讲解层，预期） |
| p8.py extract 150/150 | 150/150 |
| p8.py compare vs core | CLEAN，keydiff [137, 138, 139, 140]（E 节翻译题，预期；与 W50 一致） |
| 单选键分布（51 三选 + 13 二选） | 单选 64：A 24 / B 23 / C 17（与 W50 完全一致） |
| P8 level-chip 计数 vs core | A2 9 / B1 24 / B2 2，与 core 一致 |
| §1.1 SVG 审计 | off-palette 0，gold False，stroked_rects 0，VOL.8 ×10（core 10），paper `#fbfaf6` 8，footer_dot 0 |
| occlusion_audit.py（--core 比对） | 0 flags；core 0 flags；NEW vs core 0 |
| spill_sweep.py | 0 SPILL（35 boxes，170 candidates，170 OBSERVE） |
| boxtitle_check.py | 0 DEFECT（52 titles，657 body lines） |
| ja-core-checks.py | PASS（8 核心短语 PHRASE 1，BARE ≥2，KINSOKU 行首 0，P6 chart rects 正确） |
| ja-core-bandscan.py | ok ok（P1 strip 无碰撞；chart 标签 VIVANT 墨迹终点 221 < bar 338，鬼滅の刃 308 < 338） |
| D2 跨语种接缝（日↔西里尔） | 105 junctions，0 zero/negative gaps；spaced 最小 18.00px，direct 最小 2.80px（P8 key 16/17，空格为独立 ` ` 元素，已核实非吞空格） |
| web PDF 文字层（pdftotext 三模式 print = web） | plain 58,748 B / layout 106,870 B / raw 57,773 B，三模式逐字节一致 |
| print/web 文字逐位比对（PyMuPDF 位置排序） | 8/8 页 multiset equal（每页字符数 print=web，总 2,644；posdiff 0，msdiff 0） |
| P8 答案区最小字号 | 9.98 pt（869 spans，≥ 9.75 pt） |
| P8 最后答案基线（SVG `<text y>` + PDF span origin 双重确认） | y=2516.55（key 37，左栏最末行），< 2560，余 43.45px；key 150 在 y=2456.85；页脚 y=2624（按设计豁免） |
| print PDF | SHA-256 `31346f07b749c6807c8f3ef6523a84b1d73575f17cb1c555a7eba6330ebc18d0` / 892,024 B（< 1 MB，JPEG 直通 + A4×150 q80；水印修复后重建，见 FIX-LOG Fix 6） |
| web PDF | SHA-256 `bcffbd316270a89b93239009d13a2d4e234a998a35e240f8321511da679909b9` / 2,454,743 B（水印修复后重建；P3 图 303×211，aspect 1.436 = 裁剪后资产） |
| text.md | SHA-256 `eff3d40c3bd3bb3f2639afb454aa21138cfa070f22f576c82b98b0f59385a509` / 63,273 B |
| ABSTRACT.txt | SHA-256 `dae0e53d81eeaeb910fad393f0cb871439928d877a5b68bc84b96183894e3192` / 458 B |

## 4. 修复记录（见 FIX-LOG.md）

1. **P1 gloss 折行压 rule（LINEX，occlusion 检出）：**
   `興行収入 = кассовые сборы, продажа билетов.` → `興行収入 = сборы с продажи билетов.`
   （content12.py:114，一行化；rule y=1884 不再切 `б`）。
2. **P2 季节词条 gloss 出框（SPILL，+8.76px）：**
   `Лотерея: угадал числа — выиграл деньги` → `Угадал числа — выиграл деньги`
   （content12.py:229，一行化，入框）。
3. **P1 图注与当前核心同步：** `映画館の客席。` → `映画館の外観。`
   （content12.py:122；核心 21:22 改动，本版同步）。
4. **P8 答案注 19 误译 前後賞（round-1 自校）：**
   `Главный приз с призами за серии — 1 млрд иен` →
   `1-й приз и призы за соседние номера — 1 млрд иен`（content12.py:266）。
5. **P8 答案注 31 形容词无名词（round-1 自校）：**
   `42 участника, включая специальный` →
   `42 участника, включая специальный номер`（content34.py:73）。
6. **P3 清水寺照片带手机水印（Fix 6，见 FIX-LOG.md）：**
   `assets/kiyomizu-red-house.jpg` 为修复前 960×720（SHA `651cb3de…`），
   底角带 `REDMI NOTE 13 PRO` + `2026.06.18 06:49` 水印；已换为核心
   裁剪版 960×668（SHA `4c0b0ace…`），仅重建 P3，全部门禁重跑全绿，
   水印目检已除。round-2 FINAL 未覆盖此缺陷，须另做独立 round-3 校对。

每次修复后均重跑 run.py + 全部机械门禁（freeze / p8 / occlusion /
spill / boxtitle 全绿），仅改动页 SVG 变化；其余页逐字节一致。

## 5. 校对记录

- 自校 round 1（2026-12-07，见 proofread-round1.md）：事实对新来源
  复核（VIVANT、紅白、ちいかわ、M-1、Mashle、卓球混合团体、植田
  演讲/日银会议，全部确认）；日期全部 `date -d` 核实（Asia/Tokyo）；
  P7 引句页码 (с. 7) 核实；无国际政治；无内部标签；TO-FILL 5 处，
  全部留空未填。发现并修复 P8 答案注 #19、#31（§4 之 4、5）。
- 8 卡目检（渲染后卡片，P1–P8 全看）：P1 gloss 一行、rule 清晰、
  图注与外观照相符；P2 季节词条四 gloss 全在框内；P7 预告框与页脚
  净空充足；P8 答案 1–150 行距均匀、注 19/31 修正后文本在位；
  页脚 `Страница n из 8` 各页在位；图片与图注对应（P1 歌剧院外观、
  P3 清水寺、P5 麦克风、P8 东京塔夜景）。零缺陷。
- freeze diff 裁定：新增 CJK 19 字皆可解释——U+3000 ×7（每页除 p4
  各一，家具全角空格残留）；興/収 ×1（p1，版面 gloss 写日文汉字
  興行収入，核心写简体 兴行收入）；週 ×1（p7，版面 `今週のフレーム/フレーズ`
  不带核心附加的中文标签）；p8 ×10（ス/の/ク/れ/リ/給/減/価/振 + U+3000，
  P8 注中引用的日文词 給付金/減税、「物価の上振れリスク」，核心在
  旁附中文 gloss）。无新增中文讲解残留。客/席曾短暂出现在改动中，
  只因核心 P1 在 21:24 改过；图注同步后已消失。
- 渲染锁：`render.lock.d` 协议取锁（atomic mkdir + owner.txt，5 秒
  轮询，内存 ≥500MB 门）。原 waiter（pid 50672，20:59 启动）在
  21:58:38 后无声死亡（约 22:00 运行时重启，同期多版 waiter 被杀）；
  恢复 agent 22:05:28 重起（pid 6342，`setsid nohup … >> render-wait.log`，
  非 /dev/null）。取锁 22:43:24Z（447 polls，free=550MB），渲染
  22:43:24–22:45:07（run_build render rc=0），webpdf 22:46:26（rc=0），
  锁由 trap 释放。渲染期间唯一一次 EDQUOT 写失败（21:33 左右，
  content12.py 写图注时）为瞬时配额峰值，文件未损，重试即成。
- **TO-FILL 仅剩 5 处**（今年の漢字 12月14日后、紅白曲目、駅伝優勝校
  12月20日后、M-1 優勝者 12月20日后、日银决定 12月18日后），
  全部 boxed、未填。
- **水印修复后（2026-12-08，FIX-LOG Fix 6）：** round-2 FINAL（0 issues）
  未覆盖 Kiyomizu 水印缺陷（其 §2 P3 注未提水印）；修复后全部机械门禁
  重跑全绿（见 §3），但须另做一次全新独立 round-3 校对，方可出版。

## 6. 复现构建

```sh
cd production/2026-w51/2026-w51-ja-ru
# SVG 重跑（scratch 拷贝，绝不在版内直接跑 run.py；见 SOP）：
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/run_build.py --build . --out <scratch> --steps run
# 渲染（须取渲染锁 + 内存 ≥500MB）：
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/run_build.py --build . --out <scratch> --steps render
# web PDF（版内）：
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL8-ja-ru.web.pdf
# 门禁（版后）：
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-ja-ru-dec07/gates_post_w51_ja_ru.py
```
