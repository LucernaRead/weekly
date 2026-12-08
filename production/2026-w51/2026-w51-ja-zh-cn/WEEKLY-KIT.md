# WEEKLY-KIT.md — W51 Japanese (ja) fan-out, Simplified Chinese reader edition (ja-zh-cn)

## 1. 来源与定稿状态

- 目标语：日语（ja），VOL.8，2026年12月14日（月）〜12月20日（日）。
- 来源核心：`production/2026-w51/core-ja/`（round 3 独立校对 FINAL 0 issues；后经 caption fix 14 + watermark fix 15，round 4–7 全量重验，round 7 独立 FINAL — 0 issues，2026-12-07）。**本版即核心本身**：核心的讲解层已是简体中文（与 W50 相同做法），本版为核心树的直接复制，未改一字讲解层；核心后续两处修正（见 §4）已同步。
- 核心成品（fix 15 后重渲染 r5，2026-12-07 21:49–21:57 UTC）：
  - print `Lucerna-VOL8.pdf`: `1c5d6e60350f0652275f269232ced38d27e68f2ab8e9252f9fb3c641b76c1b2c`（930,374 字节）
  - web `Lucerna-VOL8-ja-web.pdf`: `989f5da1ba4330770be22adf1bda16bec5cf2b3ec9f6bb585fd98ff5c38bab99`（2,626,490 字节）
- 本版：`production/2026-w51/2026-w51-ja-zh-cn/`。简体中文为独立版本，绝不与繁体版互译、互转；未参考 zh-tw 版。
- 本版成品 SHA-256（2026-12-07 23:06–23:07 UTC 重渲染 + 压图）：
  - print `Lucerna-VOL8-ja-zh-cn.pdf`: `472de928eb304fef66d8bbd0d758c6365109b22e7afb838352b1c0e17b39b09b`（930,374 字节，<1 MB）
  - web `Lucerna-VOL8-ja-zh-cn-web.pdf`: `efdd28ce3832e2d8632b54d6ede4b29ebb927c8884910f09b9a9830d5117b20f`（2,626,489 字节）
  - text.md `2026-w51-ja-zh-cn.text.md`: `17e95fec8fd6d94e947c106706dd0897fa7144b49238fce87c51eef257a109ad`（52,425 字节、4375 行）
  - ABSTRACT.txt: `23f2b6b7afe8e21e7d34847eb61b86398d81c541b355b36c9e807e22275155e8`（323 字节；2026-12-07 23:18 UTC round-2 后重写，见 §4）
  - print 与核心同为 930,374 字节、web 与核心差 1 字节：字体子集压缩流的非确定性差异（W50 同类：web 差 7–9 字节）；文字层逐字节相同（pdftotext print = web = 49,792 B，plain + layout 两模式 md5 一致）。

## 2. 机制

- 直接复制 core-ja 整棵（排除 svg/、cards/、__pycache__、WEEKLY-KIT.md、ABSTRACT.txt、PDF、text.md、proofread-*.md、FIX-LOG.md；SVG 由构建重跑生成）。ABSTRACT.txt 为本版新写简体中文单行（见 §1）。
- 唯一改动（exec Python 替换）：各 content 文件的 `OUT` 行由核心 svg 路径改为本版相对路径（`os.path.join(os.path.dirname(os.path.abspath(__file__)), "svg")`）；`render.py` 的 `BASE` 改为本版目录、print PDF 名改为 `Lucerna-VOL8-ja-zh-cn.pdf`。bslib4.py、svglib.py、run.py 与核心逐字节相同（diff 核实：仅 OUT/BASE 行不同）。
- 同步核心修正（§4）：`content12.py:122` 客席→外観；`assets/kiyomizu-red-house.jpg` 换为核心裁剪版（960×720 → 960×668，SHA 与核心一致）；`assets/CREDITS.md` 同步一行。
- 家具：与核心一致（页脚 `Lucerna　日语周报 VOL.8　LUCERNA JAPANESE WEEKLY`；页码行 `第 {n} 版／共 8 版`；gloss 前缀 `译注｜`；P8 分隔符 `— 第 {n} 面 —`；PDF 名 `Lucerna-VOL8-ja-zh-cn.pdf` / `Lucerna-VOL8-ja-zh-cn-web.pdf`）。
- .text.md：`scratch-fanout-ja-zh-cn-dec07/export_textmd.py`（与 core 同法：逐页 SVG `<text>` 逐行导出，P8 印刷 Answers 附录随 P8 SVG 自动带入；重导出后仅 328 行 caption 一处变化）。
- 渲染锁：`render.lock.d` 协议取锁（5 秒轮询；见 §5 锁队记录）。print PDF 压图：`tools/jpeg_passthrough.py`（A4 × 150 PPI q80）+ `tools/font_dedup.py`，按 `tools/run_build.py` 的接线（print 15,070,745 → 9,761,680 → 932,074；重渲染后 14,936,770 → 9,760,167 → 930,374）；压图前后 pdftotext plain + layout md5 不变。

## 3. 门禁（重渲染后全量重跑，17/17 PASS）

| 指标 | 结果 |
|---|---|
| run.py TOTAL 150（A2 48 / B1 75 / B2 27；页 10/18/18/18/18/18/12/38；范文 166 字） | TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE / OPTION TOO WIDE / MATCH RIGHT WRAPS |
| 题型分布 | 完成句子 50、单选 51、词汇配对 12、造句 8、判断对错 11、完形单选 13、翻译 4、写作 1 |
| freeze repro（clean dir 重跑 run.py，8 SVG sha256） | 8/8 |
| freeze diff vs core（CJK added / removed） | added 0 / removed 0；CJK 总量 core 13653 = edition 13653；Latin added 0（8 张 SVG 与核心逐字节一致） |
| p8.py extract 150/150 | 150/150 |
| p8.py compare vs core | CLEAN，keydiff [] |
| 单选键分布（51 三选 + 13 二选） | 64 个单字母键 A24/B23/C17 |
| occlusion_audit.py（--core 比对） | 0 flags；core 0 flags；NEW vs core 0 |
| boxtitle_check.py | 32 titles、438 body lines，0 DEFECT、0 OBSERVE、0 marginal |
| spill_sweep.py | 0 SPILL |
| ja-core-checks.py（8 golden phrases + KINSOKU + P6 chart rects） | PASS（PHRASE 1 ×8；KINSOKU visual-line-start hits []） |
| ja-core-bandscan.py（P1 top strip + chart labels） | PASS（collisions ok ok；『VIVANT』 ink end 221.08 < bar 338；『鬼滅の刃』無限城編 ink end 308 < bar 338） |
| §1.1 SVG 审计 | off-palette {}、无金色、stroked_rects 0、VOL.8 = 10（= core）、paper fills 8、footer_dot 0 |
| P8 level-chip 计数 vs core | A2 9 / B1 24 / B2 2，两边一致 |
| print/web 文字层（pdftotext） | print = web = 49,792 B，plain + layout 两模式 md5 一致；PyMuPDF 位置比对 8/8 页 posdiff=0 msdiff=0 |
| P8 答案区最小字号 | 9.98 pt（767 spans） |
| P8 rule：最后一条答案基线 y（渲染卡片实测，非 flow cursor） | **2518.7**（guide 2560 内） |
| D2 跨脚本接缝 | 2343 接缝；0 COLLAPSED-risk；spaced 最小墨隙 **2.4 px**（P5 y=1771.5，`___` → `時に始まります。`）；0 零宽接缝；42 处 mid<0 均为无空格正确连接（VIVANT』、___」、页脚），与核心一致；P8 答案行 150/150 重建，0 真实错配 |

门禁日志：`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-ja-zh-cn-dec07/gates/gates-ja-zh-cn.json`（重跑 run2）。

## 4. 修复记录

- 本版新建，无自有修复。首轮门禁（SVG 门禁渲染前已跑）即全绿；渲染后 freeze diff 曾报 1 处差异——原因为核心在 21:22–21:50 UTC 做了两处修正（本版 20:30 复制时尚未发生），非本版缺陷。处理：同步核心修正后全量重建、重渲染、门禁重跑，全绿。
- 同步的核心修正（见核心 FIX-LOG §11 fix 14/15）：
  - **fix 14 — P1 影院照片 caption 误述**：`cinema-opera.jpg` 是 Reims Opéra 影院外立面，caption 却写观众席。`content12.py:122` 「映画館の客席。」 → 「映画館の外観。」；`assets/CREDITS.md` "Cinema auditorium" → "Cinema facade (exterior)"。重渲染后 print 文本核实：外観 1×、客席 0×；卡片目视确认为外立面照片。
  - **fix 15 — 清水寺照片带手机水印**：`kiyomizu-red-house.jpg` 底部角落烧有 "REDMI NOTE 13 PRO" + "2026.06.18 06:49" 水印。换为核心裁剪版（960×720 → 960×668）；P3 卡片目视：角落干净、无水印残留。
- **fix 16 — ABSTRACT.txt 日文重写为简体中文（round-2 issue 1，2026-12-07 23:18 UTC）**：旧摘要为日文（近乎逐字照抄 core-ja 摘要，仅加 "Lucerna日本語版VOL.8：" 前缀），且为新闻罗列框架，违反 SOP §9（摘要须用读者母语、练习框架）。重写为简体中文单行、练习框架，仿 ja-zh-tw 摘要结构："Lucerna日语周报VOL.8：以150道A2–B2练习读日语——电影《VIVANT》上映3天票房58亿日元创日本纪录、双子座流星雨14日夜极大、今年的汉字14日在清水寺发表、日本银行12月17–18日或加息、M-1决赛与高中接力赛20日、红白歌会、年末奖金与年末巨奖。" SHA `b23c37b34a0d564534321e027b3204c2b6c10b248d34ac1d7284e5db1d76be9a`（428 字节）→ `23f2b6b7afe8e21e7d34847eb61b86398d81c541b355b36c9e807e22275155e8`（323 字节）。仅动 ABSTRACT.txt；print/web PDF 与 .text.md SHA 未变（未重渲染）。§2 "ABSTRACT.txt 为本版新写简体中文单行" 一句自此 fix 起方为真。旧版已备份至 `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-ja-zh-cn-abstract-dec07/ABSTRACT.txt.old`。
- 渲染器 waiter 说明：首版 waiter（free ≥ 500MB 门）在 22:00–22:55 间 624 polls 未取到锁——free 列长期 150–400MB（页缓存占满），而 available 保持 800–2100MB；锁空闲窗口与 free ≥ 500MB 从未重合。改用 available ≥ 800MB（fix-en-fr 驱动同晚用 available ≥ 500 已验；render.py 峰值逐页、远低于此门），重启 waiter 后 28 polls 取锁。脚本 `wait-and-render.sh`（v2）已注明。另：22:00 前后运行时重启杀死了首版 waiter（900 polls 时仍在等锁，未渲染）；重起后继续。fix-en-fr-p7 的锁曾由死 PID 102149 持有（重启殉职），另一 agent 移除后锁队恢复流动；本 waiter 未动他人锁。

## 5. 校对记录

- 自校 round 1（2026-12-07，`proofread-round1.md`）：最终渲染的 8 页逐页目视（cards/*.png），无溢出、重叠、截字；P1 caption 修正、P3 水印清除已目视确认；P5 D2 最差接缝、P6 柱状图、P7 诊所/句式/读者来信框、P8 答案 1–150 均已目视；150 键全数重导（p8 CLEAN）；头条事实对 2026-12-07 新源重验（含新增三项现查：奈良鹿寄せ 12/1–14 除 13 日、年賀状 12/20 受付・12/27 締切・85 円、ローソン福袋 12/1 7:00・2160 円）；日期 `date -d` 全验；TO-FILL 5 处皆留空。**Verdict: FINAL — 0 issues.**
- 渲染锁：首次渲染取锁 22:57:29Z（28 polls，avail 1539MB）、释放 22:59:35Z；重渲染（核心修正同步后）取锁 23:05:48Z（1 poll，avail 1089MB）、释放 23:06:35Z。两次均 rc=0，trap 释放。
- TO-FILL 5 处（P3 今年の漢字、P3 紅白曲目、P4 高校駅伝優勝校、P5 M-1 優勝者、P6 日銀決定結果），渲染后 print 文本 + .text.md 各 5 处。

## 6. 复现构建

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-ja-zh-cn
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/run_build.py --build . --out <scratch>/run-build-N --steps run   # -> svg/ (TOTAL 150)，仅将变化的 SVG 拷回本版 svg/
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # -> cards/*.png + Lucerna-VOL8-ja-zh-cn.pdf（须取渲染锁）
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL8-ja-zh-cn-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/jpeg_passthrough.py Lucerna-VOL8-ja-zh-cn.pdf . Lucerna-VOL8-ja-zh-cn.pdf.slim-tmp.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py Lucerna-VOL8-ja-zh-cn.pdf.slim-tmp.pdf Lucerna-VOL8-ja-zh-cn.pdf.dedup-tmp.pdf  # -> 替换为 print PDF
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_textmd.py   # -> 2026-w51-ja-zh-cn.text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/gates_w51.py       # -> gates/gates-ja-zh-cn.json
```
