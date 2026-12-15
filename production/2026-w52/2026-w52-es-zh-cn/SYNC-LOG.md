# SYNC-LOG — 2026-w52-es-zh-cn

- 2026-12-14 前任 builder（被 restart drain 杀）：拷 core-es（FINAL，独立
  校对第 3 轮零问题）到版目录；map.json 6 处家具/命名替换（页脚
  「正文西班牙语　讲解简体中文」、刊别行、P8「— 第 {pg} 版 —」、
  render.py PDF 命名）；讲解层承核心简体中文，未重译。run.py TOTAL 150
  零警告；freeze baseline 8/8 + diff（新增 CJK 143，家具字）；p8 compare
  CLEAN 150/150 keydiff=[]；occlusion 0；boxtitle 0 DEFECT；spill 0；
  text.md + ABSTRACT.txt（简中单行）已写。渲染未完成（render.log 空）。
- 2026-12-15 takeover builder：核核心四 SHA 与 KIT 一致；源 diff 仅
  map 6 处；复跑 run.py（日志与前任逐字节相同）+ occlusion/p8/boxtitle/
  spill 全绿；text.md 首行标题修复（slug → 刊名标题 + 简中副行）；
  全量自校（proofread-round1.md）；持渲染锁渲染 cards/print/web，
  flate q80 + font_dedup（print）、web 渲染差实测（见 KIT），8 卡目检，
  写 WEEKLY-KIT/SYNC/proofread。
- 未发布：不 insert/commit/push，不动 index.json，不碰 weekly-direct。
- 2026-12-15 takeover7（本任）：核核心四 SHA 与 KIT 一致、源 diff 仅
  家具/命名 4 文件；run.py TOTAL 150、8 SVG 逐字节不变；p8 CLEAN
  keydiff=[]、occlusion 0、boxtitle 0、spill 0、freeze 新增 CJK 143
  Latin 0；紧轮询抢渲染锁（avail≥500MB）渲染 cards/print/web，
  web q80 diff worst 0.000150，pdftotext print=web 53,925 B；
  style/edge 全绿，8 卡目检干净；写 WEEKLY-KIT（四 SHA 实测）。
