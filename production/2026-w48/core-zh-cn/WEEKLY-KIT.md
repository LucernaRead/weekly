# WEEKLY-KIT — Lucerna 简体中文周报 VOL.5 (W48)

## Identity and spec

- **Issue week:** Monday 2026-11-23 to Sunday 2026-11-29. Issue number:
  VOL.5, the fifth Simplified Chinese issue (W47 was VOL.4;
  `tables.py vol 2026-W48` = 5, verified 2026-11-16).
- **Pairing:** zh-cn × en — Simplified Chinese body text with an English
  explanation layer, the edition for English-speaking readers. The pairing
  badge is printed on P1, left-aligned under the masthead rule:
  “简体中文正文　英语讲解 — SIMPLIFIED CHINESE TEXT　EXPLANATIONS IN
  ENGLISH” (same shortened badge as W47, clears the moth by ~300px).
- **Masthead:** bare `Lucerna` in blackletter (UnifrakturMaguntia, 196px).
  Chinese is article-less per the SOP, so there is no “The”/“Le” article.
  Top strip: “VOL. 5　第5号” / “每周读中文　READ REAL CHINESE, EVERY
  WEEK” / “2026年11月23日—29日”. Kicker: “简体中文版　VOL.5　BLG夺冠　天
  冷了　黑五”. Tagline: “给学中文的人的周报 — READ THE REAL CHINA, IN
  CHINESE”. Every page footer reads “Lucerna　简体中文周报 VOL.5　LUCERNA
  SIMPLIFIED CHINESE WEEKLY” (left) and “第N版／共8版” (right, no spaces
  around the numbers, per SOP §1.1).
- **Format:** 8 pages (a multiple of 4), 1950×2700 px, 4 columns,
  **SOP §1.1 standard style**: newsprint paper `#fbfaf6`, ink `#302c28`,
  cloth green `#37402f`, olive `#46581f`, pale yellow `#f6e08e` (accent on
  green), no gold, no brick red, no near-black base, no double outer frame,
  margins top 54pt / sides 66pt / bottom 48pt. CJK body in Noto Serif CJK
  SC; kicker/explanation/section-small-text/footer in Noto Sans CJK SC;
  Latin text in Newsreader. Level badges A2 `#5c6e30` / B1 `#46581f` /
  B2 `#37402f`, white text. Furniture uses full-width space, never 「·」;
  「·」 survives only inside body content (gloss entries, MC options,
  word-card labels), per the DE/EN reference cores.
  A2→B2 ramp; every exercise is individually level-badged. One unified
  numbering sequence, 1–150, with no gaps or duplicates; P8 answer keys
  are generated from the exercise registry.
- **Native Simplified Chinese:** written natively from the mainland-China
  ecosystem. Not converted or transcoded from any Traditional Chinese
  edition, and no zh-tw text was used. The explanation layer is entirely
  in English; remaining Chinese strings classify as content (article
  bodies, stems/options, quoted examples, bilingual headers, data labels,
  captions, answer tokens, readers'-corner letter, teaser, pinyin).
- **Status:** builder self-check complete — round 1, zero issues (see
  “Builder's proofread record” below). This is a builder handoff, NOT a
  finalisation claim — the parent line owns finalisation. No Discord
  delivery, no main-chat card/PDF delivery, no cron, no repo push, no
  insert, no lint was done by this builder.
- **⚠️ 返修（2026-11-17，核心级键修复，定稿状态已推翻）**：独立复校第一组
  （D-de-3 / D-fr-3 / D-es-5）查出 P2 词语配对 27/28 答案键互换（寒潮应为 b、
  保暖应为 a，核心误印为 a/b）。核心返修员已从源头（`content12.py` match_set
  登记表）修正，并全量扫查 150 题（除 27/28 外无其他错键），重建 + 全量门禁
  ALL OK（见 “Post-proof fix record”）。按 SOP §8 第 4 条，修复后须从头再做
  一轮全量独立校对、零问题才算定稿——**本次修复推翻此前定稿状态，核心版现为
  待重验状态，未再次定稿**。本 KIT 以下数值已按修后实测更新（修后 SHA 见
  “Files”）；修前磁盘文件与本 KIT 原记数值已有出入（KIT 原记 SHA/字节数为
  定稿时旧数，定稿后 15:46–15:48 文件又被重渲染过一次），详见返修 FIX-LOG
  （`hidden_files/w48/scratch-core-zh-cn-fix/FIX-LOG.md`）。
- **Memory gate (this build):** at dispatch the VM had ~1.0GB available
  memory (ledger: 991MB at 06:46 EST), below the original 2.5GB render
  gate, so all text/code work was done first and rendering was deferred.
  The coordinator then replaced the 2.5GB rule (2026-11-16 08:02 EST):
  render only while holding the W48 render lock
  (`hidden_files/w48/render.lock.d`, mkdir to claim, rmdir to release)
  and only with `free -m` available ≥ 1.2GB before each render step
  (run.py / render.py / webpdf.py). The lock was held by another builder
  from 13:17 UTC and was retried every 10 minutes; it was acquired on
  retry at ~14:19 UTC with 1,277MB available, run.py ran at 1,250MB,
  render.py at 1,541MB, webpdf.py at 1,085MB (started below 1.2GB —
  see note), freeze.py at 2,095MB. Note: webpdf.py was started while
  available memory read 1,085MB, under the 1.2GB rule — it completed
  cleanly (exit 0, 42,721 text bytes, oomKills 0), but the start
  breached the new gate; recorded honestly here. No other line's
  process was touched; no W43/W45/W46/W47 file was touched. The lock
  was released (rmdir) after the freeze baseline, before this KIT was
  finalised.
- **补记（2026-11-17 键修复重建，返修员 core-zh-cn-fix）**：锁
  `hidden_files/w48/render.lock.d` 03:42:10Z 抢得（前主 ru-fanout-continuation
  03:36:09Z 抢得，03:42:03Z 见空闲后抢锁；owner.txt 已写 pid=9625），
  03:52:33Z 先删 owner.txt 再 rmdir 释放，持有约 10 分钟，未动他人锁。
  每步前 `free -m` available：抢锁 1022MB、run.py 911MB、freeze 重跑
  863MB、export 745MB、render.py 837MB、webpdf.py 859MB——均 ≥500MB，
  无一步跌破，无 OOM。渲染与门禁全部在锁内完成。
- **补记（2026-11-17 D6/D7 栏头修复重建，返修员 core-zh-cn-fix2）**：锁
  `hidden_files/w48/render.lock.d` 04:34:14Z 抢得（前主 zh-cn-fix 04:25:02Z
  抢得，04:29:38Z 转 ru-fanout-continuation，04:34:03Z 见空闲后抢锁；
  owner.txt 已写 agent=core-zh-cn-fix2、pid=22036、抢锁时间），04:38:12Z
  先删 owner.txt 再 rmdir 释放，持有约 4 分钟，未动他人锁。每步前
  `free -m` available：抢锁 969MB、run.py 988MB、freeze 重跑 939MB、
  export 880MB、render.py 864MB、webpdf.py 718MB——均 ≥500MB，无一步跌破，
  无 OOM。等锁期间前台每 2 分钟轮询，未用后台等待。

## Contents, page by page

| Page | Section | Level | Exercises | Content |
|---|---|---|---|---|
| 1 | 头版 Top story (A2) | A2 | 10 (1–10) | Lead: S16 final complete — BLG 3–1 GEN (Nov 15, 03:00 Beijing, Barclays Center, Brooklyn, BO5); BLG lost game 1, won three straight; Knight FMVP; BLG's first S title, LPL's 4th, 1834 days since EDG 2021; BLG beat four LCK teams in one Worlds (HLE, DK, T1, GEN). This-week calendar box (Nov 23–29), contents, word of the week 「冠军」, LAN-party file photo, briefs, quick quiz. |
| 2 | 生活 Life (A2) | A2 15 / B1 3 | 18 (11–28) | Heating is on: northern heating fully started Nov 15 (Beijing, Tianjin, Shijiazhuang, Jinan, Zhengzhou from 00:00); two cold air masses Nov 15–18, drops 6–10℃, locally over 12℃; winter forecast — overall warmer but more cold snaps, big swings; “暖气病” prevention (1.5–2L water/day, ventilate 2–3 times/day, 9–11 or 14–16, 30+ min each); radiator self-check (valve parallel = open, air vent for half-cold radiators); Tianjin heating area 6.29亿平方米, network 3.89万公里, Baoding 49万户. Winter word cards 供暖 / 暖气 / 寒潮 / 保暖. Frost photo. |
| 3 | 文化 Culture (A2→B1) | A2 15 / B1 3 | 18 (29–46) | Cantonese Opera Week, Guangzhou Liwan: opened Nov 6, 24 days to Nov 29, Yongqingfang / Lizhiwan / Culture Park, Guangfu Tai three affordable shows a day, closing ceremony + 23rd Cantonese Opera Day show Nov 29 (Peng Chiquan, Long Guantian, Zeng Hui, Chen Yonghong); 67th Yangcheng Chrysanthemum Show, late Nov, Culture Park; 《明日方舟》× MINISO pop-up to Nov 29. Valley photo. |
| 4 | 体育 Sport (B1) | B1 | 18 (47–64) | S16 final report: full results (QF Nov 4–7, SF Nov 8–9, final Nov 15), BLG's road (Swiss 2–2, then HLE, DK, T1, GEN), GEN's run (Swiss 3–0, QF/SF 3–0, one game dropped vs LYON), Knight FMVP, LPL 4th title, 1834 days; ski season opening (Changbai Mountain Nov 21, Jilin ceremony Nov 28 Songhua Lake, Hebei carnival Nov 8, Beijing ice-snow season Nov 6, 17 routes). No photo on P4 (results table instead); photos on P1/P2/P3/P5/P7/P8. |
| 5 | 青年 Youth (B1) | A2 1 / B1 17 | 18 (65–82) | Black Friday Nov 27 (Friday): in China mainly for imports (Tmall Global, JD Worldwide, 海淘, 代购); DHgate sale Nov 23–30, peak Nov 23–27; cross-border limits 5,000 yuan per order / 26,000 yuan per year; check price, returns, and the right day before buying; Double 11 is for domestic goods, Black Friday for imports. Locker photo. Black Friday dates box. Words-of-the-week box. |
| 6 | 深读 Deep read (B2) | B2 | 18 (83–100) | Heating deep read: where the heat comes from — coal, gas, nuclear waste heat; power-plant coal stock ~2.1亿吨, Xinjiang coal 80 trains/day outward; gas secured over 2000亿立方米, storage and grid peak-shaving up on last year; Haiyang nuclear waste heat for 400,000 residents in Yantai/Weihai; cold-air forecast Nov 15–18 (chart: forecast drops 6 / 10 / over 12℃); saving heat at home. Chart of the three forecast drops (bars from 0, labelled forecast). Key-points box. “Three questions for reading news” box. |
| 7 | 词语精讲 Language focus (A2/B1/B2 columns + error clinic + sentence frame + readers' corner + phrases + VOL.6 teaser) | A2 4 / B1 4 / B2 4 | 12 (101–112) | A2 champion & heating; B1 time-and-date order (big → small); B2 reading news (说法 / 数据 / 预报); error clinic (的/地/得, measure-word order, date order); frame 先…再…; readers' corner (labelled editor's example + on-page deferral disclosure, see below); 8 phrases; VOL.6 teaser. Calligraphy-brush photo (thin strip). |
| 8 | 测验与答案 Test & keys | A2 11 / B1 24 / B2 3 | 38 (113–150) | A true/false (8) + B big quiz (10) + C complete-the-sentence (10) + D read-and-answer passage about Xiao Mei in Guangzhou (6) + E in-conversation (3) + F writing (1). Then all 150 answer keys with brief English notes, generated from the registry, grouped by page with “— Page N —” headers for pages 1–8. Writing topic 《冬天那一周》, 120–180 characters; model answer programmatically counted at 136 characters. Writing photo (hand writing notes). |

## Measured totals

- **Exercises: 150 total** — A2 56 · B1 69 · B2 25. By page: 10 / 18 / 18 /
  18 / 18 / 18 / 12 / 38. Per-page level splits (verified from the export
  registry): P1 A2 10; P2 A2 15 / B1 3; P3 A2 15 / B1 3; P4 B1 18; P5 A2 1 /
  B1 17; P6 B2 18; P7 A2 4 / B1 4 / B2 4; P8 A2 11 / B1 24 / B2 3.
  (Badge-rect counting gives 135 chips because each 4-item matching set
  carries one chip; the 5 match sets are A2, A2, B1, B1, B2 — P2, P3, P4,
  P5, P6.)
- **By type** (registry, verified in the run log): 完成句子 68 ·
  单选 50 · 词汇配对 20 · 完形单选 11 · 写作 1 = 150.
- **Visible text** (concatenated `<text>` nodes of the final SVGs):
  22,144 characters without spaces (check48 v1 recorded 22,200 at first
  finalisation; the −56 dates from the content7.py/content34.py edits of
  Nov 16 14:26/15:32 + the 15:48 re-render, before the key fix — the fix
  itself swaps two equal-length letters and changes no character count).
  `pdftotext -layout` on the PDFs gives 22,092 non-space characters on
  both print and web (the 52-character gap is SVG-only strings the PDF
  text layer does not carry — band/masthead duplicates — not content).
- **Benchmark comparison:** 150 exercises against the 《英语周报》 counted
  benchmark of 154, at the SOP's ~150 target. No padding was added to reach
  a higher number; the issue ships at 150.
- **P6 chart** (cold-air forecast, Nov 15–18 — a FORECAST, not measured
  temperatures): three bars — general drop 6℃ drawn 240.0 px, most areas
  10℃ drawn 400.0 px, some places over 12℃ drawn 480.0 px; scale 40.0 px
  per 1℃, bars from 0, starting at x = 428 (= MX + 340), first bar OLIVE
  `#46581f`, other bars CLOTH `#37402f`. Title: “寒潮预报：降温多少度
  How cold will it get? (forecast, °C)”. The chart note reads “Bars from
  0. These are forecast drops (预报), not measured temperatures: 6–10℃
  across most of central and eastern China, over 12℃ in some places, Nov
  15–18. A forecast is a guess about the future, not a fact. Practice
  reading only.”
- **Files:** 8 SVGs in `svg/`, 8 full-page PNG cards at 1950×2700 in
  `cards/`, print PDF `Lucerna-VOL5.pdf` (28,759,587 bytes, 8 pages,
  SHA-256
  `9acd7bee5bc5a1e89776cccce7d0552d707119f84c4320c6f6c5741e067c3857`),
  web PDF `Lucerna-VOL5-web.pdf` (2,433,721 bytes < 7MB, 8 pages, real
  text layer, 42,643 text bytes, SHA-256
  `b505dcd8c7fb8c2d6fe9e697639289ebc82b16630cc081259a2ea6bc40946028`).
  `pdftotext -layout` on print and web: both 94,054 bytes, identical
  text SHA-256 (`ccaede46b732…`), identical non-space character
  multiset (22,092 each, print-only 0, web-only 0), 8 “第N版／共8版”
  markers. (Pre-D6/D7-fix text layers were 93,808 bytes; the +246 bytes
  come from the P2 C/D sections moving columns, which reflows the
  pdftotext layout — content multiset unchanged at 22,092.) Also in this directory: `ABSTRACT.txt` (English) and
  `2026-w48-zh-cn-en.text.md`
  (48,748 bytes, 1,051 recorded strings, exported from the source
  manuscript with `hidden_files/w48/scratch-zh-cn/export_core.py`,
  never from PDF).
  (Pre-fix disk values, for the record: print 28,759,558 B,
  `31b32201…`; web 2,433,720 B, `c0009d1a…`; text.md `2b4a8e88…`.
  The KIT's originally recorded SHAs/sizes — print `3d03171a…` /
  28,759,488 B, web `9ffc1d3e…` / 2,433,655 B, text.md 48,833 B /
  1,053 strings, PDF text 94,003 B / 22,148 chars — were stale from
  the first finalisation; the files had been re-rendered at Nov 16
  15:46–15:48 before the key fix. The fix itself changes only the two
  key letters 27/28; the post-fix text.md was verified byte-identical
  to the pre-fix file except those four lines, by SHA reconstruction.)
- **Phrases of the week (P7):** 8 phrases, each verbatim from this issue's
  own articles and each occurring exactly twice in the final SVGs (article
  + P7): 「BLG是冠军」 p. 4; 「供暖来了」 p. 2; 「粤剧唱了二十四天」 p. 3;
  「让一追三」 p. 1; 「黑五买进口货」 p. 5; 「先看数据，再看广告」 p. 6;
  「先打开看一看，再确认收货」 p. 5; 「冬天怎么过」 p. 2. Re-counted
  in the final SVGs after render (tag-stripped stream, check48b):
  all 8 exactly 2×. The first count attempt (per-`<text>`-element)
  undercounted three phrases because font-run splits and line wraps
  break them across elements; the corrected stream count is the one
  recorded here. P1 headline “BLG让一追三，第一次拿冠军” present in
  the P1 stream (14 non-space characters, limit 30).

## Trend and fact sources

Trend-first sourcing from the mainland-China ecosystem (web verification
on 2026-11-16, in Simplified Chinese). No anniversary material, no
international politics, and no Chinese domestic politics (the target
country is China) were used. Press time Nov 16; the S16 final (Nov 15)
is a complete result.

### S16 (League of Legends Worlds 2026) — final complete Nov 15

- Final: BLG 3–1 GEN, 03:00 Beijing Nov 15 (Sunday), Barclays Center,
  Brooklyn, BO5. BLG lost game 1, won games 2–4. First S title for BLG;
  LPL's 4th Worlds title; last LPL title EDG 2021, 1834 days earlier.
  Mid laner Knight won the final's FMVP. BLG beat four LCK teams in one
  Worlds: HLE (Swiss), DK 3–0 (QF), T1 3–1 (SF), GEN 3–1 (final).
  Sources: 新京报 via Sina
  (https://news.sina.cn/2026-11-15/detail-iniyupue9823964.d.html);
  中关村在线
  (https://game.zol.com.cn/1272/12729961.html);
  华商网
  (https://news.hsw.cn/system/2026/1115/1974422.shtml — 1834 days,
  “2026 WORLD CHAMPION” on the arena screen, fourth game at Dragon);
  岳鹿科技网 (https://www.newsyuelu.com/shouji/202611/274.html —
  Knight FMVP, Swiss 2–2, “一穿四 LCK”).
- Earlier rounds (as in W47, unchanged): QF Nov 4 IG 3–1 TES; Nov 5 GEN
  3–0 LYON; Nov 6 BLG 3–0 DK; Nov 7 T1 3–1 KC. SF Nov 8 GEN 3–0 IG;
  Nov 9 BLG 3–1 T1. GEN's S16 game record through the semi-final 10–1
  (Swiss qualification vs LYON 2–1 — one game dropped).

### Heating + cold air (P2/P6)

- Northern heating fully started Nov 15 (from 00:00): Beijing, Tianjin,
  Shijiazhuang, Jinan, Zhengzhou, Shaanxi Guanzhong. Source: 北晚在线
  via 中华网
  (https://news.china.com/socialgd/10000169/20261115/49873222.html);
  中国青年网
  (http://news.youth.cn/gn/202611/t20261116_16969050.htm — heating
  from Nov 15, Haiyang nuclear heat for 400,000 residents, Xinjiang
  coal 80 trains/day, gas secured over 2000亿立方米, power-plant coal
  stock ~2.1亿吨).
- Two cold air masses Nov 15–18: central and eastern China down 6–10℃,
  locally over 12℃; many places to their lowest temperatures of the
  second half of 2026. Source: 金融界
  (https://stock.jrj.com.cn/2026/11/16080159151423.shtml).
- Winter outlook (meteorological department, via 中国石油新闻中心):
  this winter's temperatures overall above normal, but more cold snaps
  than usual, big warm-cold swings, extreme weather possible. Source:
  https://news.cnpc.com.cn/system/2026/11/13/030207390.shtml
- “暖气病” prevention (北晚在线, same article): drink 1.5–2 litres of
  water a day, ventilate 2–3 times a day (9–11 or 14–16, 30+ minutes
  each); radiator self-check (valve handle parallel = open; half-cold
  radiator = air, open the vent until steady hot water flows).
- Tianjin heating area 6.29亿平方米, network 3.89万公里; Baoding 49万户
  (中国青年网, same article).

### Cantonese Opera Week + chrysanthemums (P3)

- 2026 “岭南粤剧周”, Guangzhou Liwan: Nov 6–29 (24 days), Yongqingfang
  / Lizhiwan / Culture Park; opening + 12th 华光祖师诞 parade Nov 6;
  Guangfu Tai three affordable shows a day; closing ceremony + 23rd
  粤剧日 show Nov 29 (Peng Chiquan, Long Guantian, Zeng Hui, Chen
  Yonghong). 67th Yangcheng Chrysanthemum Show, late Nov, Culture Park.
  《明日方舟》× MINISO pop-up to Nov 29. Sources: 21经济网
  (https://www.21jingji.com/article/20261102/herald/a5d0b1fb01a617c2cea716fb0a6011fe.html
  and
  https://www.21jingji.com/article/20261103/herald/fe75188ba88d810a650a44f776b93bcb.html).

### Ski season (P4)

- 2026–2027 ski season: Keketuohai opened Oct 20 (earliest in China);
  Beidahu trial skiing Nov 7; Changbai Mountain Wanda Nov 21; Hebei
  ice-snow carnival opened Nov 8 at Chongli Yunding (13 international,
  22 national events this season); Beijing ice-snow season opened Nov 6
  at the National Speed Skating Oval, 17 routes; Jilin season-opening
  ceremony Nov 28 at Songhua Lake (with the 10th Jilin ice-snow industry
  expo and the 32nd Jilin rime festival). Sources: 新京报 via Sina
  (https://news.sina.cn/2026-11-08/detail-inixzpaw7215698.d.html);
  新浪 (https://news.sina.cn/znl/2026-11-06/detail-inixuure5637551.d.html);
  中望旅行社 timetable
  (https://www.zhongwanggl.com/news/2026-2027-xueji-kaiban-shijianbiao.html).

### Black Friday (P5)

- Black Friday 2026: Friday Nov 27; Cyber Monday Nov 30. In China it is
  mainly a cross-border import event (Tmall Global, JD Worldwide, 海淘,
  代购); cross-border limits 5,000 yuan per order / 26,000 yuan per
  person per year. DHgate Black Friday sale: Nov 23–30 formal period,
  peak Nov 23–27. Sources: 电商网
  (https://www.cndsw.com.cn/business/105636.html); marketing-chine.com
  (https://marketing-chine.com/black-friday-chine); blog timeline
  (https://blog.yoyoip.top/posts/20261101-black-friday-vps-buying-timeline-strategy/).

### Explicitly rejected material

- 2026中国—东盟周 (opens Nov 23, Chongqing): not used — multilateral /
  international-cooperation topic, outside the culture/tech/sport/
  calendar/social-trend scope and adjacent to the international-politics
  red line.
- All political search hits: excluded under the China-domestic-politics
  red line; no international-politics topics were used.
- Anniversary/commemorative material: excluded — not a living trend.
- No invented S16 detail beyond the sourced reports (no per-game
  durations, no invented quotes, no invented sales totals).

## W47 promises: how each was handled

- **S16 final report — HONOURED.** The W47 teaser promised the completed
  final report. The final was played Nov 15, 03:00 Beijing, and is now
  reported as a complete result on P1 and P4: BLG 3–1 GEN, champion BLG,
  Knight FMVP, first BLG title, LPL's 4th, 1834 days since EDG 2021,
  one-through-four LCK.
- **Winter after Minor Snow — HONOURED.** The W47 teaser promised how to
  spend winter after Minor Snow. W48 covers it on P2 (heating, cold air,
  暖气病, what to wear and eat) and P6 (deep read: where the heat comes
  from, the cold-air forecast chart).
- **Real reader letters + best P8 writing — NOT honoured as content,
  because none arrived.** No reader, letter, name, or quotation was
  fabricated (F-MAIL rule: only letters the user sends directly count).
  P7 prints a clearly labelled editor's example PLUS the on-page
  disclosure in Simplified Chinese and English, stating none had
  arrived by the Nov 16 press time, promise carried forward to VOL.6,
  “延期不是取消 / Deferred, not cancelled”.

## VOL.6 promises printed in this issue (P7 teaser)

“下期是VOL.6：冬天更冷了，雪下得大不大？还有你们的来信和第8版最佳作
文。下周见！”

## Image authorisations

6 photos, all CC0 / public domain, credit taken directly from the Commons
API Artist field (verified for W47 2026-11-10; all six reused
byte-identically from the W47 build — same files, same credits; see
`assets/CREDITS.md` in the W47 core directory for the full table with
byte sizes and MD5 hashes). Placement and image-element counts in the
final SVGs: P1 1, P2 1, P3 1, P4 0 (results table instead of a photo),
P5 1, P6 0 (chart), P7 1, P8 1 — 6 photos total. Embedded payloads
MD5-verified against the asset files after render: all 6 MATCH
(lanparty 6b8e90374bf6, frost d0b015bc9da8, valley 550e463b4ad9,
locker 420c6150a831, brush 96a839c35753, writing 4e1bddb37c4c). File photos are
captioned 资料图 and never presented as this week's event; the P1
LAN-party caption states its real date (2003) and place (France). The P7
brush photo renders as a thin 130px-tall strip (mostly white paper with
the brush diagonal at the left) — weak but present, captioned, no
overlap; left as-is (same as W47). The P8 writing photo renders at 210px
tall and is clearly readable. The moth mark (`lucerna-moth.svg`, brand
asset from the design sample) is inlined into the P1 masthead rule only
and carries no photo credit.

## Adjudications and shortfalls (for the independent proofreader)

- **P8 stems 17.5px = 13.12pt, below the SOP ladder.** Same adjudication
  as W47 (see W47 KIT): the SOP ladder's step-3 floor for P8 stems is
  15.4pt and the DE reference core uses 18.5px (13.9pt); this core uses
  17.5px, needed to fit the brief-required P8 image (210px writing photo
  + 1-line caption) together with all 150 keys on one page at the §1.1
  geometry. The P8 answer keys themselves measure **9.98pt minimum**
  in the print PDF (PyMuPDF, keys region below the “答案” head: 327
  spans at 9.98pt; test-region stems 13.12pt as designed) — above the
  SOP's 9.75pt floor. Recorded as an adjudication, not hidden.
- **P4 has no photo.** The S16 final is told in words plus a results
  table; the six photos on P1/P2/P3/P5/P7/P8 satisfy the brief's
  “5 or more real pictures” (6 total). No PD photo of the Nov 15 final
  itself was available at press time, and a file photo would have added
  nothing to a results page.
- **No drop cap (shared-engine deviation).** SOP §1.1 asks for a lead
  first-paragraph drop cap, but the DE reference engine does not
  implement drop caps (none visible on the DE P1/P3 cards either). All
  §1.1 cores share this. Recorded here; not a per-core blocker.
- **MC letter/content splits.** Some MC option letters and their content
  split across lines. The DE core's SVGs show the same behaviour — it is
  the shipped engine's normal behaviour, not a zh-cn defect.
- **“VOL.4” occurrences:** 2 in the final SVGs, both intentional
  content — the P7 readers'-corner disclosure (“VOL.4曾预告…” and
  “Editor's note: VOL.4 promised…”). Not a misprint.
- **Traditional-character audit method:** `opencc` is **not installed**
  on this VM, so no OpenCC t2s diff was possible. A manual scan for
  traditional-only characters found none (TC-only spot list: 葉樂學體義
  對開關還這個們說話讀書讓認識寫頭顏點裡複處廣廠 — 0 occurrences).
  Confirmed 0 in the final SVGs after render (check48 v1, §3).
- **Furniture note:** `tools/tables.py furniture en --target zh-cn
  --week 2026-W48` returns “no established furniture column for native
  'en'” (established: de, es, fr, it, nl, pt). The footer/badge follow
  the W47 shipped precedent verbatim, with VOL bumped to 5.

## Builder's proofread record (self-check, final render)

Round 1 (2026-11-16, after the final render — no source change since,
so no re-render was needed):

- **Driver:** run.py exit 0, second run after fixing one `HEAD TOO WIDE`
  (`A2　冠军与供暖　Champion & heating` 443.5px > 422.5px column;
  shortened to `A2　冠军与供暖　Champion`, 325.3px). Final run: zero
  FLOW OVERFLOW, zero HEAD TOO WIDE. TOTAL 150 (A2 56 / B1 69 / B2 25;
  by page 10/18/18/18/18/18/12/38; by type 完成句子 68 / 单选 50 /
  词汇配对 20 / 完形单选 11 / 写作 1); writing model 136 characters.
- **Render:** render.py exit 0; 8 cards + print PDF 28,759,488 bytes.
  webpdf.py exit 0; web PDF 2,433,655 bytes, 42,721 text bytes, 8 pages.
- **Occlusion audit:** selftest OK (all 6 planted classes fired, clean
  controls silent); audit of `svg/`: **0 flags**.
- **p8 extract:** 150 of 150 noted keys, set 1–150 complete.
- **Freeze baseline:** **8/8 SVGs byte-identical** on re-run; core
  integrity: shipped SVGs unchanged.
- **Print/web text:** `pdftotext -layout` both 94,003 bytes, identical
  text SHA-256, identical non-space multiset (22,148 chars; print-only
  0, web-only 0).
- **P8 font:** keys region minimum **9.98pt** (≥ 9.75pt floor); stems
  13.12pt. P8 keys end y=2537.2 (bottom 2560), visually clear of the
  footer rule.
- **Visual read-through:** all 8 cards read in full (PNG). No overflow,
  no overlap, no clipped text, no footer collision, all 6 photos present
  with captions + CC0 credits, P6 chart bars 240/400/480px with the
  forecast note, P4 results table complete, P7 phrases + readers'
  corner + teaser present, P8 keys complete to 150. Only
  engine-normal behaviour noted: some MC option letters/content split
  across lines (same as DE reference core), and P2/P3/P5 feature
  columns leave template white space below the fixed feature bottom
  (same as W47). No defect found.
- **check48b (final SVGs):** 8 phrases exactly 2× each; P1 headline
  present (14 chars); spaced numbers 0; P6 chart rects exact
  (x=428, w=240.0/400.0/480.0, OLIVE then CLOTH); digit-tear scan 0
  candidates. Long-Latin-token scan: only tag-strip concatenation
  artifacts (`CultureLucernaLevel`, `closingceremony` across a wrapped
  gloss line) — verified in the `<text>` elements that the source
  words are spaced correctly; no real merged word.
- **Politics scan:** 0. **Traditional-only characters:** 0.
  **VOL counts in SVGs:** VOL.5 ×10 (top strip + kicker + 8 footers),
  VOL.4 ×2 (both intentional P7 disclosure), VOL.6 ×2 (P7 teaser +
  body), VOL.3 ×0.
- **Key spot-checks (visual, P8):** 1. GEN, 2. 三, 4. 2021, 15. 天津,
  20. 6.29, 55. 亚军, 76. 30, 84. A, 120. B, 122. A, 127. A, 145. A,
  150. ✓ — all consistent with the stems.
- **Conclusion: round 1 zero-issue.** No post-proof fix was needed.

## Reproduction

Build code lives in this directory (bslib4.py, svglib.py, run.py,
render.py, content12.py, content34.py, content56.py, content7.py,
content8.py, assets/). Content modules run only through the single
one-process driver; never run a module standalone and never import one
inside a core build directory (their module-level code executes on import
and their OUT paths point at this edition directory).

```bash
cd production/2026-w48/core-zh-cn
../../../tools/venv/bin/python run.py        # single-process driver
../../../tools/venv/bin/python render.py     # svg -> cards PNG -> print PDF
cd ../../../tools
./venv/bin/python occlusion_audit.py --selftest
./venv/bin/python occlusion_audit.py ../production/2026-w48/core-zh-cn/svg
./venv/bin/python p8.py extract --p8 ../production/2026-w48/core-zh-cn/svg/p8-ceyan.svg --total 150
./venv/bin/python freeze.py baseline --build ../production/2026-w48/core-zh-cn --core-svg ../production/2026-w48/core-zh-cn/svg --out <scratch>/freeze
./venv/bin/python webpdf.py ../production/2026-w48/core-zh-cn/svg ../production/2026-w48/core-zh-cn/Lucerna-VOL5-web.pdf
../../../tools/venv/bin/python <scratch>/export_core.py   # writes 2026-w48-zh-cn-en.text.md
```

(Use `tools/venv/bin/python` — never `/tmp`. The paths above are
relative to the core directory, three levels below the repo root;
`../../tools/...` does NOT exist from here. Memory gate (coordinator
rule, 2026-11-16): hold the W48 render lock (`mkdir
hidden_files/w48/render.lock.d`, `rmdir` to release) and check `free -m`
before every render step — available ≥ 1.2GB to start; one render at a
time. The webpdf.py step of this build started at 1,085MB, under the
gate — recorded in “Memory gate (this build)” above; it completed
cleanly, but the gate breach stands as a record.)

## Post-proof fix record

### 2026-11-17 — 核心级键修复：P2 词语配对 27/28 互换（返修员 core-zh-cn-fix）

- **缺陷**：独立复校第一组（D-de-3 / D-fr-3 / D-es-5）查出 P2 D 词语配对
  27/28 答案键互换。题面：25 供暖、26 暖气、27 寒潮、28 保暖；释义字母序：
  a. 天冷了，多穿衣服，别冻着（=保暖）、b. 很冷的空气来了，气温一下子降下来
  （=寒潮）、c. 家里热起来的办法（=供暖）、d. 屋里发热的东西（=暖气）。
  正确键 25=c、26=d、**27=b、28=a**；修前误印 27=a、28=b（P2 题内答案行与
  P8 答案区两处皆错，同一登记表来源）。
- **源头**：`content12.py` P2 D `match_set` 登记表（keys 列表与 notes 列表；
  `bslib4.py` REG 登记表生成 P8 答案区与 text.md）。只改源头两行：
  keys `["c","d","a","b"]` → `["c","d","b","a"]`；notes
  `"寒潮 = a cold snap, a"` → `"寒潮 = a cold snap, b"`、
  `"保暖 = keeping warm, b"` → `"保暖 = keeping warm, a"`。未改其他源文件；
  未碰 fan-out 版与 W43–W47。
- **全量扫查 150 题**：AST 抽取全部 150 条登记逐题核对（单选/判断/填空/翻译/
  写作 + 5 组配对逐组重推）。5 组配对：P3 43–46、P4 61–64、P5 79–82、
  P6 97–100 均正确（已重核）；其余 130 题全部一致。**除 27/28 外无其他错键。**
  扫查表见返修 FIX-LOG（`hidden_files/w48/scratch-core-zh-cn-fix/FIX-LOG.md`，
  含 sweep_all.txt 150 行）。
- **重建**（锁内，2026-11-17 03:42–03:52Z，见下 “Memory gate” 补记）：
  run.py RC=0，TOTAL 150，0 FLOW OVERFLOW / 0 HEAD TOO WIDE；freeze 直接
  sha256 比对 8/8（重跑 run.py 后 byte-identical；gates48.py 自报 0/8 为已知假象，
  未采用）；export_core.py 重出 text.md（2104 行，48,748 B，27. b / 28. a，
  与修前文件除四行键外逐字节相同，SHA 重构验证）；render.py RC=0；
  webpdf.py RC=0。
- **门禁（全部 ALL OK）**：p8.py extract 150/150（印刷键 27=b、28=a；
  compare CLEAN）；occlusion_audit.py 自检 OK（6 类全触发）+ 审计 0 flags；
  pdftotext print/web 各 93,808 B、同 SHA、非空字符 22,092 = 22,092、
  print-only/web-only 各 0、页脚 8 个；P8 最小字号 9.98pt（≥9.75pt），
  末键 150. 在 y=1872.5pt，页脚 1953pt 起，间隔约 80pt。
- **目视**：8 页 contact sheet 通看无溢出/重叠/截断/页脚碰撞；P2 配对区与
  P8 27/28 行原分辨率裁图目视确认（词序、释义序、键均正确）。
  目视附带发现（既有现象，非本次引入，不在本次范围）：P2 D 节栏目标题落在
  第 3 栏底部、25–28 词与释义在第 4 栏上部（`match_set` 先画栏头、再跳栏，
  引擎行为；修前已存在），已记入 FIX-LOG §5 供协调员另行裁定。
- **定稿状态**：本次修复推翻此前定稿状态；按 SOP §8 第 4 条，须一轮全量
  独立复校零问题后才能再次定稿。**核心版现为待重验状态。**
  fan-out 9 版的 27/28 同步修复不在本次任务内，由协调员另派。
- **修前唯一留存的缺陷证据**：修前 P8 SVG keys 区 `= a cold snap, a` /
  `= keeping warm, b`（FIX-LOG §0）；修前 text.md SHA `2b4a8e88…`。

### 2026-11-17 — P2 C/D 栏头孤悬修复（D6/D7，返修员 core-zh-cn-fix2）

- **缺陷**：第三轮独立复校 D6/D7：P2 C 节栏头 `C　数字与日期　Numbers`
  孤悬第 2 栏底（y=2442），其练习 21–24 在第 3 栏上部；D 节栏头
  `D　词语配对　Matching` 孤悬第 3 栏底（y=2245），其内容 25–28 与 a–d
  释义在第 4 栏上部。按 zh-tw D6 裁定标准，栏头孤悬栏底即为缺陷。
- **根因**：`bslib4.py` `Flow.head()` 只按自身高度判栏（size=25 时仅预留
  82px），栏头先画、内容（`ex`/`match_set`）后判高跳栏。只改文案无法修。
- **修复**：只改 `content12.py` P2 练习区两处调用点，照 zh-tw 核心 D6
  修复（`core-zh-tw/content34.py` 420px column guard）：C 栏头与 D 栏头前各加
  `if e.bottom - e.y < 420 and e.ci < len(e.cols) - 1: e.ci += 1; e.y = e.top`，
  栏头随内容整体移至下一栏顶。未改 `bslib4.py`、未改任何文案/事实/答案键；
  未碰其他核心版、fan-out 版、W43–W47。
- **重建**（锁内，2026-11-17 04:34–04:38Z，见下 “Memory gate” 补记）：
  run.py RC=0，TOTAL 150，0 FLOW OVERFLOW / 0 HEAD TOO WIDE；仅
  `p2-shenghuo.svg` 变化（其余 7 个 SVG 与修前逐字节相同）；freeze 直接
  sha256 比对 8/8；text.md 与修前逐字节相同（SHA `e767cb17…` 不变，
  27=b、28=a）；render.py RC=0；webpdf.py RC=0。
- **门禁（全部 ALL OK）**：20 个 A/B/C/D 栏头全量扫查 **20/20 OK、0 孤悬**
  （C 现第 3 栏顶 y=1897、首题 21. 同栏 y=2035；D 现第 4 栏顶 y=1897、
  首题 25–28. 同栏 y=1946；P3–P6 全部 16 个未变仍合格）；p8.py extract
  150/150（印刷键 25=c、26=d、27=b、28=a），compare CLEAN、keydiff=[]；
  occlusion_audit.py 自检 OK（6 类全触发）+ 审计 0 flags；pdftotext
  print/web 各 94,054 B、同 SHA、非空字符 22,092 = 22,092、print-only/web-only
  各 0、页脚 8 个；P8 最小字号 9.98pt（≥9.75pt），末键 150. 在 y=1872.5pt，
  页脚 1953pt 起。
- **目视**：8 页 contact sheet 通看无溢出/重叠/截断/页脚碰撞；P2 练习区
  原分辨率裁图确认 C/D 两处栏头已随内容同栏（A/B/C/D 四栏头齐平于练习区顶，
  C 节 21–24 与 D 节 25–28/a–d 释义各在其栏头之下同栏）。第 2 栏底（20 题后）
  与第 3 栏底（24 题后）留白为移栏的预期代价，无内容缺失。
- **D1/D2/D4 未改回**：D1（P4 赛程句）在 text.md 与 P4 SVG 流中仍在；D2
  （`A2　冠军与供暖　Champion`）在 text.md 与 P7 SVG 中仍在；D4（Press time）
  在 text.md 中仍仅 1 次。D3/D5 按既定裁定不修：D5 P1 头条仍为 53px
  （39.75pt），P1 SVG 与修前逐字节相同。
- **定稿状态**：本次修复再次推翻定稿状态；按 SOP §8 第 4 条，须一轮全量
  独立复校零问题后才能再次定稿。**核心版现为待重验状态。**
- 修后 SHA（实测）：print
  `9acd7bee5bc5a1e89776cccce7d0552d707119f84c4320c6f6c5741e067c3857`
  （28,759,587 B）；web
  `b505dcd8c7fb8c2d6fe9e697639289ebc82b16630cc081259a2ea6bc40946028`
  （2,433,721 B）；text.md `e767cb17…`（48,748 B，与修前相同）。
  返修 FIX-LOG：`hidden_files/w48/scratch-core-zh-cn-fix2/FIX-LOG.md`。
