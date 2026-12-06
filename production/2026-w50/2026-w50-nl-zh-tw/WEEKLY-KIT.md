# WEEKLY-KIT — De Lucerna · VOL.7 · 荷兰语扩散版（W50，读者语：繁体中文）

> 最小 KIT：本版在 nl-sync-B 同步时新建（2026-12-05）。fanout-B 未留 KIT；
> 仅含 §9 最终文件与 §10 同步记录；完整 fanout 规格/校对记录待 fanout 方补。

## 9. 最终文件（2026-12-05 22:38 同步 core-nl build 13 后实测值）

- `De-Lucerna-VOL7-nl-zh-tw.pdf`（print）：12,824,853 字节，SHA-256 1f18c3e6a2cf7fcc6f8005bec325d4f28988cc24b2a5c2ccabb4fca403c2b890
- `De-Lucerna-VOL7-nl-zh-tw-web.pdf`（web）：2,047,475 字节，SHA-256 81ca79a825fcf914a9a1ef2002be75851ee58e5108142a6c08caedad3b0fb7f0
- `2026-w50-nl-zh-tw.text.md`：46,910 字节，SHA-256 304e09bc9f39d2dd04d57882e785b0bb1ba8fda5dd0f3e143589bfadc38efc28
- `ABSTRACT.txt`：**缺失**（fanout 遗留缺口，见 §10）。
- 8 张 `cards/*.png`（1950×2700）：p1-voorpagina.png 1,094,948；p2-leven.png 874,931；
  p3-cultuur.png 966,634；p4-sport.png 1,054,540；p5-jongeren.png 952,965；
  p6-verdieping.png 790,020；p7-taal.png 1,193,080；p8-toets.png 1,312,107。
- 8 张 `svg/*.svg`（渲染中间件，可由构建代码复现；SVG 哈希：
- p1-voorpagina.svg: 2d07037600f3c8e67e2dd925a2b49b67648e43260ed0f1bfb865990b1d25881c
- p2-leven.svg: 94da0094e05f162828962afe81ee7ea34ae07c7c78c105c707d77ac8f59335d6
- p3-cultuur.svg: 2f468079d83539f5e41298edeabb48e41cdaeca202e2973436dc8d8e8b1b0ba9
- p4-sport.svg: eb0248a8a1e8bccdad2133bd2f19d84a2de29ecfdb4d093b8ba8111c02d7d04f
- p5-jongeren.svg: 620828473a3712dbd5dc2fc7dc0155148f8d293d4deaffabad224c39010d2cc4
- p6-verdieping.svg: 6eb875ae28d6c604873893708bba5469684b8a676120fc71a84babad1dd1871b
- p7-taal.svg: 582bcb37b3ebf7ce594d6cc4b309b6d1559c771750cf335de5a1a4ccb416e86e
- p8-toets.svg: 504c362df9722df61166587f1af3b3cc2e27b8f5a640a260be847d41fd8979e8
- 本 KIT、文本导出与构建源码均在 `production/2026-w50/2026-w50-nl-zh-tw/`；
  门禁日志在 `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-sync-b/`
  （`*sync-zh-tw.log`、`print/web-sync-zh-tw.txt`、`products-after-zh-tw.sha256`）。

## 10. 同步 core-nl build 13（nl-sync-B，2026-12-05 21:56–22:38 UTC）

- 全记录：本版 `SYNC-LOG.md`；门禁日志见 §9 末行。
- 同步前三产物：print/web/.text.md 均不存在（首次渲染导出）；SVG 已存在（旧 Q36），重建后仅 p3/p8 变化、其余 6 页逐字节相同。
- 源码改动：仅 Q36（`content34.py:76-77` 题干 + 键 `tellen af` → `af`）；F1/F2/F3 源码核验在位、一字未改。
- 渲染：双锁 5 秒紧轮询 354 轮后 22:30:39Z 取锁（token `nl-sync-b-zh-tw-2026-12-05T22:01:01Z-pid-2304`），内存 1,531MB，render.py + webpdf.py 均 rc=0，22:37:38Z 验 token 后释放。
- 门禁全绿：freeze 8/8、p8 150/150（vs 核心 CLEAN keydiff=[137, 138]；同步前无有效 P8 对照——p8-before 系已同步 SVG，改前/改后以源码断言与五层核查为准）、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL、print==web 文字层 raw 45,377 B / layout 102,187 B 逐字节一致、P8 最小 10.125pt、五层新旧串核查全过、8 卡逐张目检干净。
- **遗留缺口：ABSTRACT.txt 缺失**（fanout 未产出；insert.py 要求每版有读者语 abstract，须由 fanout/协调员补，不在本同步范围）。
- 同步完成 ≠ 定稿：仍须独立全量校对（round2）后才算交付。

## 11. 校对记录 round 1（2026-12-05 22:44–22:55 UTC，独立全量校对，sync-B 之后）

- **结论：定稿（零问题）。** 报告：本版 `proofread-round1.md`（版目录内第一份校对报告；SYNC-LOG 称 round2 是把核心 round1-build13 计为第 1 轮，顺延编号以版目录磁盘为准）。
- 校对对象三产物（实测值，与 §9 一致）：
  - `De-Lucerna-VOL7-nl-zh-tw.pdf`（print）：12,824,853 字节，SHA-256 1f18c3e6a2cf7fcc6f8005bec325d4f28988cc24b2a5c2ccabb4fca403c2b890
  - `De-Lucerna-VOL7-nl-zh-tw-web.pdf`（web）：2,047,475 字节，SHA-256 81ca79a825fcf914a9a1ef2002be75851ee58e5108142a6c08caedad3b0fb7f0
  - `2026-w50-nl-zh-tw.text.md`：46,910 字节，SHA-256 304e09bc9f39d2dd04d57882e785b0bb1ba8fda5dd0f3e143589bfadc38efc28
- Q36 五层全过（源码/SVG/print/web/.text.md 新题干各 ×1、旧题干各 ×0，键 `af`）；F1/F2/F3 及 Elmer、年度词、Dickens、VVD 均经本轮独立新鲜来源重验证实；150 题键与核心一致（除简繁转换外）；门禁独立重跑全绿（freeze 8/8、p8 150/150 CLEAN keydiff=[137,138]、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL、print==web 文字层逐字节一致、P8 最小 10.125pt）；8 卡逐张目检干净；keydiff [137,138] 裁定为预期简繁差；TO-FILL 0 处；简体字残留 0 命中。
- 遗留缺口：**ABSTRACT.txt 仍缺失**（fanout 遗留，见 §10），须补齐后方可 insert；不影响本轮校对结论。
- 门禁日志：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-zh-tw-round-syncb/`（`*round1.*`）。
