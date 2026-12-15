# WEEKLY-KIT — La Lucerna · VOL.9 · 西班牙语周报（简体中文讲解版，W52）

刊期：2026-12-21（周一）至 2026-12-27（周日）。目标语：西班牙语（es）。
读者母语：简体中文（zh-cn）。核心：core-es（FINAL，独立校对第 3 轮整轮
零问题）；讲解层承核心简体中文原生讲解（SC 面），未重译、未简繁互译。
构建者自校本，不自认证 FINAL，待独立校对整轮。

## 1. Spec
- 8 版，1950×2700 px/版，SOP §1.1。刊名 La Lucerna，VOL.9。
- 与核心源 diff 仅家具/命名：bslib4 页脚「正文西班牙语　讲解简体中文」、
  content12 刊别行「西班牙语正文　简体中文讲解 — 给简体中文读者的版本」、
  content8 P8「— 第 {pg} 版 —」、render.py PDF 命名。西语正文冻结逐字节不动。
- 练习 150 题（A2 48 / B1 74 / B2 28；按版 10/18/18/18/18/18/12/38），
  P8 范文 89 词。P8 答案最小字号 10.12 pt，末行 baseline y=2535.64 px
  （承核心实测，页脚线 y=2596）。
- 头条 «Compartir nos da la vida»: el martes de El Gordo（El Gordo
  12-22 周二 9:00 Teatro Real；新国会 12-23 周三 10:00；29-N 宣告
  12-14 截稿未完成，不印任何党派席位为正式结果）。

## 2. Contents
逐版同核心 KIT §2（P1 头版 El Gordo、P2 家中圣诞、P3 Corazonada 与
市集、P4 西甲冬歇与年末跑、P5 二手礼物与剧集、P6 新国会深读+概率与税、
P7 三级语言点+读者园地示例信披露顺延 VOL.10+金句 8 句+下期预告、
P8 综合评估 38 题+全部答案中文简析）。

## 3. TO-FILL（10 处，与核心逐字一致）
核心 KIT §6 清单 1–8：El Gordo 结果、国王致辞主题、OCU 第三次测量、
Jumanji 票房、LaLiga 第 17 轮赛果（P4 共 3 处）、San Silvestre
Salmantina 成绩、29-N 正式宣告、Congreso/Senado 主席人选。
text.md 与 SVG 计数均为 10。

## 4. Build / repro commands
```sh
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-es-zh-cn
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
# 渲染：available ≥500MB + 原子 mkdir tools/render.lock.d 写 owner.txt，
# 紧轮询抢锁，只释自己锁；驱动见 scratch render_takeover7.py
# （cards PNG + print PDF + webpdf web PDF + flate_to_jpeg q80 两 PDF，
#   web 与未压 fat 逐页渲染差实测）
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/occlusion_audit.py production/2026-w52/2026-w52-es-zh-cn/svg --core production/2026-w52/core-es/svg --json <scratch>/occlusion-takeover7.json
tools/venv/bin/python tools/boxtitle_check.py production/2026-w52/2026-w52-es-zh-cn --json-dir <scratch>
tools/venv/bin/python tools/spill_sweep.py production/2026-w52/2026-w52-es-zh-cn --json-dir <scratch>
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w52/core-es/svg/p8-ejercicios.svg --edition-p8 production/2026-w52/2026-w52-es-zh-cn/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w52/core-es/svg --edition-svg production/2026-w52/2026-w52-es-zh-cn/svg --json <scratch>/freeze-diff-takeover7.json
tools/venv/bin/python tools/style_check.py production/2026-w52/2026-w52-es-zh-cn/La-Lucerna-VOL9-es-zh-cn.pdf production/2026-w52/2026-w52-es-zh-cn/svg
tools/venv/bin/python tools/pdf_edge_scan.py production/2026-w52/2026-w52-es-zh-cn
```
scratch：/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fix-es-zh-cn/（修复轮）

## 5. Measurements（本版实测，2026-12-15 第3轮修复后：P2 题21 21:00 拆行、P5 31 % 分行；svglib wrap token 合并 kinsoku，见 FIX-LOG）
- run.py：TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE；重跑 8/8 SVG
  与既有逐字节相同。
- freeze diff：新增 CJK 404（不变），新增 Latin 72（选项标签/闭合符号 token 合并重排的西语子串，逐条核 71 条为核心同页子串，余 1 条为简中答案注 OCU；西语原文未改）。
- p8 compare：core 150 noted / edition 150 noted，CLEAN，
  missing=[] extra=0 uncertain=[] keydiff=[]（137/138 翻译键简中，
  与核心同，实测为空）。
- occlusion_audit：自检 OK，0 flags，NEW vs core 0。
- boxtitle_check：47 titles / 498 body lines，0 DEFECT。
- spill_sweep：38 boxes，0 SPILL（181 OBSERVE / 181 candidates）。
- style_check rc=0：8 页，纸色 #fbfaf6，徽章 138（A2 42/B1 71/B2 25）
  错配 0，CJK 可见 482，字号 P8 最小 10.12 pt、余 11.62–12.75 pt。
- pdf_edge_scan：8 页，0 TOUCH，0 NEAR。
- 字体 pdffonts：Newsreader + UnifrakturMaguntia + Noto Serif/Sans
  CJK SC（SC 面，无繁体残留）；web 为 Lucerna* 子集。
- pdftotext print 与 web 均 54,646 字节，cmp 逐字节一致。
- print PDF La-Lucerna-VOL9-es-zh-cn.pdf：2,446,262 B，8 页
  （raw 3,023,150 → flate_to_jpeg q80；全量 CJK 字体嵌入，如核心记录；偏大不入仓）。
- web PDF La-Lucerna-VOL9-es-zh-cn-web.pdf：728,521 B，8 页
  （raw 865,792 → q80）；与未压 fat 逐页渲染差 mean 0.000037、
  worst 0.000150（P1），≤0.0005，q80 采用，未升 q85（q85 预授权未动用）。
- text 2026-w52-es-zh-cn.text.md：54,091 B，首行刊名标题 + 简中副行，
  box 标题齐。ABSTRACT.txt：309 B，简中单行，无 ASCII 双引号。
- 8 卡全目检：badge/页脚配对（正文西班牙语　讲解简体中文），右缘不压
  图框、不触边；读者来信披露完整，VOL.10 不断行。
- SHA-256：
  print `8d3c8c0ec3ce7aa108f8d28733a0674dc935efcf6d637638cd2d11de6cb52d8a`
  web `ab23ad6796ab959825a6d60f06a7f811367b0b16809a49b4490b7f9edd79db0a`
  text `64e835ef06ee9b85e2c6de91696bbe5c7d0c04ee0f0f31468a7af29feb62a3ee`
  ABSTRACT `4f5ae3cfa59ef58bd7df51994021f2ac54d80900ba5ca6c5624a1cd30f3dd8b6`

## 6. Proofread record
见 proofread-round1.md、proofread-round2-independent.md（NOT FINAL 9 组）、proofread-round3-independent.md（NOT FINAL 2 处断行）、FIX-LOG.md（逐项修复）与 SYNC-LOG.md。不自认证 FINAL，待新一轮独立全量校对。
未发布：不 insert/commit/push，不动 index.json。
