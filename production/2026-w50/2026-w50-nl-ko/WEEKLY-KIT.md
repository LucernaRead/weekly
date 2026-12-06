# WEEKLY-KIT — De Lucerna · VOL.7 · 荷兰语扩散版（W50，读者语：韩语）

> 最小 KIT：本版在 nl-sync-B 同步时新建（2026-12-05）。fanout-B 未留 KIT；
> 仅含 §9 最终文件与 §10 同步记录；完整 fanout 规格/校对记录待 fanout 方补。

## 9. 最终文件（2026-12-05 18:19 同步 core-nl build 13 后实测值）

- `De-Lucerna-VOL7-nl-ko.pdf`（print）：13,204,222 字节，SHA-256 3679fe5548ef550f65a0593982611537505b0960f2c4c5688c12809a360ec6ad
- `De-Lucerna-VOL7-nl-ko-web.pdf`（web）：1,880,621 字节，SHA-256 c75ffb52bf42bb45a7e0417fe3270c280cb66404366a125e93a1e02710388a49
- `2026-w50-nl-ko.text.md`：51,027 字节，SHA-256 6db26b50ec2a6c5a9d3af6e1efb468dbbd09acf7edbe729f0bd89eac00a4e037
- `ABSTRACT.txt`：**缺失**（fanout 遗留缺口，见 §10）。
- 8 张 `cards/*.png`（1950×2700）：p1-voorpagina.png 1,087,241；p2-leven.png 856,577；
  p3-cultuur.png 952,016；p4-sport.png 1,040,251；p5-jongeren.png 952,956；
  p6-verdieping.png 778,579；p7-taal.png 1,161,608；p8-toets.png 1,384,070。
- 8 张 `svg/*.svg`（渲染中间件，可由构建代码复现；SVG 哈希：
- p1-voorpagina.svg: 5259ba1ec8813d867b8cbc35669b07b1aba234a2e435db66fe3442afc9113f66
- p2-leven.svg: d8894858764e32fd53c826a92470fa889ba7c720e955b675e8c9caae043a7c3e
- p3-cultuur.svg: e72f298671fe6a98398886c3dc7fa0234e5eb3f3ab50ca479c24e6aea6780817
- p4-sport.svg: 6b474f46eda62753147de7cba15f79d75ac2f01790ba19dad83f64647e5b2c64
- p5-jongeren.svg: ba43498ef4b547375e4cdc3677517efc713a961fa5f989d23110c8be9a69ff5c
- p6-verdieping.svg: d67c41cf2fbd34e1a38f6f1726a85e093fadef8c9aec327b832bfeee270063c8
- p7-taal.svg: 0dddb24aab9d062219dc6f8f0227afa1cef1abbfcb4a1c7b3b8375e6e72d01f9
- p8-toets.svg: 7e1d40057bb2dfaaa096a721d8a816edbd94dc9ac9260771d36efe5404d2d683
- 本 KIT、文本导出与构建源码均在 `production/2026-w50/2026-w50-nl-ko/`；
  门禁日志在 `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-sync-b/`
  （`*sync-ko.log`、`print/web-sync-ko.txt`、`products-after-ko.sha256`）。

## 10. 同步 core-nl build 13（nl-sync-B，2026-12-05 18:03–18:19 UTC）

- 全记录：本版 `SYNC-LOG.md`；门禁日志见 §9 末行。
- 同步前三产物：print/web/.text.md 均不存在（首次渲染导出）；SVG 已存在（旧 Q36），重建后仅 p3/p8 变化、其余 6 页逐字节相同。
- 源码改动：仅 Q36（`content34.py:76-77` 题干 + 键 `tellen af` → `af`）；F1/F2/F3 源码核验在位、一字未改。
- 渲染：双锁 5 秒紧轮询 145 轮后 18:17:35Z 取锁（token `nl-sync-b-ko-2026-12-05T18:05:33Z-pid-2242`），内存 1,005MB，render.py + webpdf.py 均 rc=0，18:19:04Z 验 token 后释放。
- 门禁全绿：freeze 8/8、p8 150/150（vs 核心 CLEAN keydiff=[137, 138]；vs 同步前 CLEAN keydiff=[36]）、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL、print==web 文字层 raw 48,626 B / layout 106,965 B 逐字节一致、P8 最小 10.125pt、五层新旧串核查全过、8 卡逐张目检干净。
- **遗留缺口：ABSTRACT.txt 缺失**（fanout 未产出；insert.py 要求每版有读者语 abstract，须由 fanout/协调员补，不在本同步范围）。
- 同步完成 ≠ 定稿：仍须独立全量校对（round2）后才算交付。

## 11. 校对记录 round 1（独立全量校对，2026-12-05，SOP §8）

- 报告：本版 `proofread-round1.md`（版目录下此前无 proofread-round 文件，本轮为 round 1；
  §10 的“round2”指把 core-nl build 13 的 round1 计在内）。
- **结论：定稿（零问题）**——零 blocker。
- 校对三产物（两次实测一致）：
  - `De-Lucerna-VOL7-nl-ko.pdf`（print）：13,204,222 字节，SHA-256 3679fe5548ef550f65a0593982611537505b0960f2c4c5688c12809a360ec6ad
  - `De-Lucerna-VOL7-nl-ko-web.pdf`（web）：1,880,621 字节，SHA-256 c75ffb52bf42bb45a7e0417fe3270c280cb66404366a125e93a1e02710388a49
  - `2026-w50-nl-ko.text.md`：51,027 字节，SHA-256 6db26b50ec2a6c5a9d3af6e1efb468dbbd09acf7edbe729f0bd89eac00a4e037
- 要点：Q36 五层验证全过（新题干各 ×1、旧题干各 ×0，键 af）；门禁全绿
  （freeze 8/8、p8 150/150、occlusion 0、boxtitle 0 DEFECT、spill 0 SPILL、
  print==web 文字层逐字节一致、P8 最小 10.12pt、TO-FILL 0、8 卡逐张目检干净）；
  keydiff [137, 138] 为 E 节翻译题预期差、[36] 为 Q36 单行改动，均已 adjudicate；
  全版事实独立复核无矛盾。非 blocker 备注：ABSTRACT.txt 在本轮写报告前已由补 abstract
  的 agent 补上（359 字节，2026-12-05 22:44；内容未纳入本轮校对范围）；Coevorden
  “rond 18:30”落在许可窗口内但精确分钟未见直接来源（约数表述，无事实错误）。
- 门禁日志：`goals/lucernaread-social-media-operations/hidden_files/w50/scratch-nl-ko-round-syncb/`。
