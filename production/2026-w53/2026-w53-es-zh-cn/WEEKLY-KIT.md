# WEEKLY-KIT — La Lucerna · VOL.10 · 西班牙语周报（简体中文讲解版，W53）

刊期：2026-12-28（周一）至 2027-01-03（周日）。目标语：西班牙语（es）。
读者母语：简体中文（zh-cn）。核心：core-es（FINAL，独立校对第 6 轮整轮
零问题）；讲解层承核心简体中文原生讲解（SC 面），未重译、未简繁互译。
构建者自校本，不自认证 FINAL，待独立校对整轮。只构建+自校，未发布
（不 insert、不 commit、不 push、不动 index.json）。

## 1. Spec
- 8 版，1950×2700 px/版，SOP §1.1。刊名 La Lucerna，VOL.10。
- 与核心源 diff 仅 7 处（map.json，带 count 断言两阶段核写）：bslib4
  页脚「正文西班牙语　讲解简体中文」、content12 刊别行「西班牙语正文
  简体中文讲解 — 给简体中文读者的版本」、content8 P8「— 第 {pg} 版 —」、
  content8 题 148 简析「¿dónde está la plaza? 广场在哪」→「Puerta del
  Sol 太阳门」（核心误作 plaza；西语题干「¿Dónde está la ___ del
  Sol?」冻结不动，答案 A 不变）、render.py PDF 命名与 docstring。
  西语正文冻结逐字节不动。
- 练习 150 题（A2 43 / B1 79 / B2 28；按版 10/18/18/18/18/18/12/38；
  按题型完成句子 51、单选 52、词汇配对 12、句型转换 9、判断对错 4、
  完形单选 13、造句 4、翻译 4、写作 1），P8 范文 83 词。
  P8 答案最小字号 10.12 pt，末行 baseline 实测 y=2535.64 px
  （页脚线 y=2596，间距 60.36 px）。
- 头条 Doce uvas, doce meses: así entra España en 2027。
  excerpt（发布时从已发布 donor 逐字复制，es-en 与 es-de frontmatter
  一致，exercises=150）：El jueves 31 de diciembre, España come doce
  uvas a medianoche. Una uva por cada campanada, un deseo por cada mes.

## 2. Contents
逐版同核心 KIT §2（P1 头版十二颗葡萄、P2 玩笑日与葡萄、P3 圣门与
电视战、P4 年末跑与双德比、P5 群聊玩笑与决心、P6 元旦改数+两图、
P7 三级语言点+读者园地示例信披露顺延 VOL.11+金句 8 句+下期预告、
P8 综合评估 38 题+全部答案中文简析）。

## 3. TO-FILL（11 处，与核心逐字一致）
核心 KIT §6 五组：P1 campanadas 收视 1、P3 圣门实况 1 + 元旦档票房 1、
P4 San Silvestre 成绩与 LaLiga 第 18 轮比分 5、P6 12 月 IPC 预估 2。
text.md 与 SVG 计数均为 11。

## 4. Build / repro commands
```sh
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-es-zh-cn
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
# 文本导出：scratch export_text.py（SVG 可见文本源序；对核心复现逐字节一致）
# 渲染：available ≥500MB（实测 2147MB）+ 原子 mkdir tools/render.lock.d
# 写 owner.txt，渲染完只释自己锁；驱动见 scratch render_driver.sh
# （cards PNG + print PDF + webpdf web PDF + flate_to_jpeg q80 两 PDF）
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w53/core-es --core-svg production/2026-w53/core-es/svg --out <scratch>/freeze-base
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w53/core-es/svg --edition-svg production/2026-w53/2026-w53-es-zh-cn/svg --json <scratch>/freeze-diff.json
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w53/2026-w53-es-zh-cn/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w53/core-es/svg/p8-ejercicios.svg --edition-p8 production/2026-w53/2026-w53-es-zh-cn/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w53/2026-w53-es-zh-cn/svg --core production/2026-w53/core-es/svg --json <scratch>/occlusion.json
tools/venv/bin/python tools/boxtitle_check.py production/2026-w53/2026-w53-es-zh-cn --json-dir <scratch>
tools/venv/bin/python tools/spill_sweep.py production/2026-w53/2026-w53-es-zh-cn --json-dir <scratch>
tools/venv/bin/python tools/style_check.py production/2026-w53/2026-w53-es-zh-cn/La-Lucerna-VOL10-es-zh-cn.pdf production/2026-w53/2026-w53-es-zh-cn/svg
tools/venv/bin/python tools/pdf_edge_scan.py production/2026-w53/2026-w53-es-zh-cn
```
scratch：/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-es-zh-cn/
（apply_map.py、map.json 7 条、export_text.py、render_driver.sh、各门日志/JSON、registry 双份 TSV）

## 5. Measurements（本版实测，2026-12-22）
- 核心四 SHA 复核一致：text 51,241 B d4e937a0…、print 2,087,228 B
  27a784aa…、web 675,636 B aef7041d…、ABSTRACT 270 B 14518432…。
- run.py：TOTAL 150，零 FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE；
  MODELO 83 词。P8-keys flow ended y=2411/2560。
- freeze baseline：核心 8/8 SVG byte-identical，核心未被改动。
- freeze diff：新增 CJK 146（全为家具「正文西班牙语 讲解简体中文」×8、
  刊别行、P8「第 N 版」×8、太阳门）；新增 Latin 1（题 148 简析
  「148. A — Puerta del Sol 」，讲解层引用，按派单修正）；删除串逐条
  裁定：刊别行英文 1、页脚 LUCERNA SPANISH WEEKLY ×8、— PÁGINA N — ×8、
  题 148 旧简析两段。西语正文零漂移。
- p8 extract 150/150；p8 compare CLEAN，missing=[] extra=0
  uncertain=[] keydiff=[]（note-set equality）。
- 答案三方：登记表（dump_reg）与核心 diff 仅题 148 简析一行，键
  150/150 不变；P8 印刷集合 150/150；compare keydiff 空。
- occlusion_audit：自检 OK（6 类 planted 全触发），0 flags，NEW vs
  core 0。boxtitle_check：48 titles / 397 body lines，0 DEFECT。
  spill_sweep：38 boxes，0 SPILL（173 OBSERVE）。pdf_edge_scan：
  8 页，0 TOUCH，0 NEAR。
- style_check rc=0：8 页，纸色 #fbfaf6，徽章 141（A2 40/B1 76/B2 25）
  错配 0，CJK 可见 455，字号 P8 最小 10.12 pt、余 11.62–12.75 pt；
  palette 外色为 moth 自带色 + 继承色，非新增。
- 字体 pdffonts 双层齐全：Newsreader（拉丁核心层）+
  UnifrakturMaguntia（刊头）+ Noto Serif/Sans CJK SC（简体讲解层，
  SC 面，无 TC/JP/KR 串入）；web 为 Lucerna* 子集改名版。
- pdftotext print 与 web 均 52,208 字节，cmp 逐字节一致。
- print PDF La-Lucerna-VOL10-es-zh-cn.pdf：2,094,668 B，8 页
  （raw 3,917,716 → flate_to_jpeg q80；全量 CJK 字体嵌入，如核心
  记录，偏大不入仓）。
- web PDF La-Lucerna-VOL10-es-zh-cn-web.pdf：682,545 B，8 页
  （raw 1,085,941 → q80），文字层 52,208 B。
- text 2026-w53-es-zh-cn.text.md：51,361 B（SVG 可见文本源序导出，
  导出器对核心复现逐字节一致）；内部语义全类 grep 0（serif/sans
  独立行、色值、字体名、saved,/exercises so far/TOTAL exercises/
  MODEL words/flow tag、SOP/proofread/lint/scratch），连续重复行 0。
- ABSTRACT.txt：352 B，简中单行，无 ASCII 双引号。
- 日期星期 date -d（Europe/Madrid）核：12-28 周一、12-30 周三、
  12-31 周四、1-1 周五、1-2 周六、1-3 周日、1-5 周二、1-6 周三、
  1-7 周四、1-14 周四、2027-07-25 周日，全对。
- 金句 8 句源内各出现 2 次（正文+P7），逐字一致。
- 繁体独有字扫描 0；讲解全简体，限定词保留（往年惯例、待国会追认、
  农户个人说法非官方均价、12 月 20 日价、上限 40,000、预估非定版）。
- 8 卡全目检：badge/页脚配对（正文西班牙语　讲解简体中文），右缘不压
  图框、不触边；P8 题 148 简析印「Puerta del Sol 太阳门」，答案分组
  「— 第 1 版 —」至「— 第 8 版 —」；读者来信披露完整，VOL.11 不断行。
- SHA-256：
  text `77a167daa475fbf2e92e53564d0989ec54db78f8b9e945687e9e3ffc001cc949`
  print `9e4ec4db067ff0b6df9daeee69e856f363455bc9ae7d4ead6cb6842d3f9c70b3`
  web `2b75baacf6c1fa97330c8dd84d4b615e6b8ba7152849eabad10be9d1f27e01c1`
  ABSTRACT `1d38c37ba4826e7ca890a223dc3f38d178cba90b36f0f14f7d34fa74a3b52d68`

## 6. Proofread record
见 proofread-round1.md（构建者自校一轮，零新问题，不自认证 FINAL）
与 SYNC-LOG.md。待独立校对整轮。
未发布：不 insert/commit/push，不动 index.json。
