# FIX2-LOG — 2026-W50 · Deutsch × 한국어 (2026-w50-de-ko)

- **修复对象**：与 de-zh-cn / de-zh-tw 同款 fanout 遗漏：P2 UND SIE 写作提示无读者语翻译——`content12.py:204–210` 的 etvous 框只渲染德语原文，无翻译段落、无预留框高。
- **注**：本版 round3（2026-12-02 13:4x–15:0x）结论为 0 问题，未报此项；但修复前 print/web PDF 文字层实测 `도이칠란트티켓` 均为 0 次，证实同款遗漏在本版同样存在，上一任按三版同款补齐。
- **修复员**：de-c-etvous fix2（首任：源码 + SVG 重建 + `.text.md` 重导出）+ 本核验员（收尾：重渲染、门禁重跑、FIX2-LOG/KIT、P2/P8 卡目检）。
- **状态（截至本文件最后更新）**：见 §0。

## §0 状态总览

- [x] 源码改动在位：`content12.py:204–210` 翻译段落 + 框高公式（§1）
- [x] `run.py` 全量重建 SVG：rc=0，TOTAL 150，零 FLOW OVERFLOW / TOO WIDE（§2）
- [x] `.text.md` 已重导出（2026-12-02 16:27:26），含翻译句（§4）
- [x] 渲染已完成：print 2026-12-05 01:13:51、web 2026-12-05 01:14:56（一次成功，无 EDQUOT 重试），01:14:56 验 tag 释放锁（§3）
- [x] 机械门禁全绿：freeze 8/8、occlusion 0、p8 extract 150/150、p8 compare CLEAN、boxtitle 0 DEFECT、spill 0 SPILL、print/web 文字层一致（105,405 B）、P8 最小字号 9.75pt（§5）
- [x] 五层核查通过：源码 / SVG / print / web / `.text.md`（§6）
- [x] P2/P8 卡目检通过：P2 etvous 框 + 练习区、P8 练习与答案区均干净（§7）
- [x] KIT 已更新（§3 三产物新 SHA + fix2/核验小节）

**修完 ≠ 定稿**：本修复只清 P2 etvous 翻译遗漏；按 SOP §8.4，修复后须从头再做一轮全量校对（round4，协调员另派），零问题方可定稿。

## §1 源码改动（`content12.py:204–210`，仅此一处；与 de-zh-cn 逐字同构，仅翻译句为韩语）

- 新增翻译段落（20pt sans，GREY，紧跟德语原文之后）：
  `도이칠란트티켓이 있어요? 해지할까요, 계속 이용할까요? 어떤 선물을 찾고 있어요? 독일어로 두 문장을 써서 보내 주세요.`
- 框高公式改为按两段文字计：
  `eh = 140 + 30.53 * len(wrap(etvous, "serif", False, 21.5, CW - 44)) + 12 + len(wrap("도이칠란트티켓이 있어요? 해지할까요, 계속 이용할까요? 어떤 선물을 찾고 있어요? 독일어로 두 문장을 써서 보내 주세요.", "sans", False, 20, CW - 44)) * 29 + 20 - 60`
  注释：公式多预留约 93px；`-60` 后保留约 33px 框底留白，同时给 P2 练习区腾空间。
- 框题同步为 `UND SIE?　당신은요?`（原已有韩语框题，未改）。
- 零其他文字改动：`content34/56/7/8.py` 未动；core-de 未动。

## §2 SVG 重建（run.py，2026-12-02 15:54–16:08 UTC，上一任）

- 命令：`tools/venv/bin/python run.py`（日志 `scratch-de-c-etvous-fix2/ko-run.log`）；rc=0；**零 FLOW OVERFLOW / TOO WIDE**；TOTAL 150（P2 exercises so far: 28 之后不变）。
- 8 个 SVG 全部 16:07:32–16:08 重建；P2 变化（etvous 框增高 + 翻译行），其余 7 页为同源码重跑。
- P2 几何（实测 `svg/p2-leben.svg`）：etvous 框 `#f0eee5` x=1439.5、y=936.89、h=351.65（底 1288.54）；翻译行首行基线 y=1198.54；下框 DIE ADVENTSZEIT 自 y=1314.54 起，间距 26px——无溢出、无压框。注：韩语框比中文版高（351.65 vs 322.65），因韩语译文折行更多；框底留白约 33px，与 `-60` 设计一致。

## §3 渲染经过（上一任中断 + 本核验员收尾）

- 上一任渲染脚本 `render_fix2_retry.sh` 2026-12-02 22:10:56 启动后一直在等锁（`nl-es-sync-fix1` → `ja-it-fix2` → `fr-sync-D` 轮转），日志最后写入 22:29:19 时仍未取到锁，冻结时刻起未再推进；**上一任未渲染出任何新 PDF**——print/web 当时仍为 de-sync-C 旧版（print 2026-12-02 01:58:45、web 04:22:33），不含翻译句。
- 本核验员收尾渲染（脚本 `scratch-de-c-etvous-verify/render_ko.sh`，与上一任 retry 脚本同协议：noclobber 原子取锁 + 读回验证；5 秒轮询；45 分钟 cap；每步 6 次重试、间隔 15 秒；渲染前测内存 ≥500MB；日志直接写 workspace scratch，不经 /tmp）：
  - 2026-12-05 01:09:57 启动，等 `ko-fanout-B2-it-2026-12-05T01:06:58Z` 的锁；**01:12:30 取锁成功**（等待约 2 分 33 秒）；取锁时可用内存 2370MB。
  - `render_serial.py` p1–p8 逐页全部 attempt 1 exit=0（01:12:38–01:13:19）；pdf 合并 **01:13:51** exit=0；`webpdf.py` attempt 1 于 **01:14:56** 成功（无 EDQUOT 重试）。
  - **01:14:56 验 owner.txt 仍是本 tag 后释放锁**；未删他人锁、未动共享锁目录。
- 三产物新 SHA（全文）：
  - print `Die-Lucerna-VOL7-de-ko.pdf`：16,541,488 B，SHA-256 `12b58c35b79a0931c760b8a8a5b65423a2a22d369e98ba6e15e928405a591a18`
  - web `Die-Lucerna-VOL7-de-ko-web.pdf`：1,956,649 B，SHA-256 `2f23dc35b145f7bc00a93aeaa10f5ab1c85698942cbb166faecee14883a6bf8a`
  - `.text.md` `2026-w50-de-ko.text.md`：47,762 B，SHA-256 `95d2584da56e5f9b4d6f9261bf0e9b440aa47f68ffd45ca8d8609a1ea1d43dc8`
- 旧版 SHA（de-sync-C，已取代，仅备查）：print 16,539,695 B `1ac61998eab381f71dce3717bad8773f53040e53f4bae9853ea29ecd244834ad`；web 1,954,446 B `0a0d405c7daf58952ef9d65c63fc20c976df7fdefff2135b347d1641141c7d9e`；`.text.md` 47,597 B `7f02da834648c2d7ddc6160307d4c3f280ce3295b63b40681dc69e589da0f22c`。

## §4 `.text.md` 重导出（2026-12-02 16:27:26 UTC，上一任）

- 工具：`scratch-de-c-etvous-fix2/export_text_edition.py`；含翻译句 `도이칠란트티켓이 있어요? 해지할까요, 계속 이용할까요? 어떤 선물을 찾고 있어요? 독일어로 두 문장을 써서 보내 주세요.`（grep 命中 1 次）。
- 47,762 B，1193 行（旧版 47,597 B / 1191 行，+165 B / +2 行，与新增翻译段落一致）；SHA 与 §3 一致（`95d2584d…`），与核验 gates.json 记录一致。

## §5 机械门禁（本核验员独立重跑，`scratch-de-c-etvous-verify/gates_fix2.py` + boxtitle/spill，日志 `scratch-de-c-etvous-verify/gates/ko/`）

| 门禁 | 结果 |
|---|---|
| freeze baseline（本版重跑） | **8/8 SVG 逐字节一致**，rc=0 |
| freeze diff（core-de SVG vs 本版 SVG） | rc=0（信息性：fanout 加入读者语串属设计） |
| p8 extract | **150/150**，rc=0（noted 149，见注） |
| p8 compare | **CLEAN**，missing=[] extra=[] keydiff=[]，rc=0 |
| occlusion_audit | 自检 PASS；**0 flags**，rc=0 |
| boxtitle_check | 43 titles，448 body lines，**0 DEFECT，0 OBSERVE，0 marginal**，rc=0 |
| spill_sweep | 32 boxes，113 candidates，**0 SPILL，113 OBSERVE**，rc=0 |
| print/web 文字层 | pdftotext -layout 各 **105,405 B**，多重集字符差 **0**，均非空 |
| P8 最小字号（PyMuPDF） | print **9.75pt**、web **9.75pt**，各 8 页 |

注：p8 noted 149（非 150）与 zh-tw 核验重跑相同，是 `p8.py` 对第 150 题开放题（`150. offene Aufgabe`）的 join 边界抖动——同批 zh-cn 重跑则为 noted 150 / EXTRA_ONLY extra=[150]；三版两次运行 missing 均为 []、keydiff 均为 []，门禁口径（CLEAN 或 EXTRA_ONLY）均满足，非内容缺陷。另：de-sync-C 时期 KIT 所记文字层 48,476 B 为旧口径实测（非 -layout），本次 105,405 B 与 zh-cn/zh-tw 同口径（-layout）可比，print/web 逐字节一致为准。

## §6 五层核查（etvous 翻译句逐层实测，本核验员）

| 层 | 证据 |
|---|---|
| ① 源码 | `content12.py:210` 翻译段落原文在位 |
| ② SVG | `svg/p2-leben.svg` 去标签后含完整翻译句；翻译行首行基线 y=1198.54，在 etvous 框内（框底 1288.54） |
| ③ print PDF | `pdftotext -layout -f 2 -l 2` 命中 1 次（修复前 0 次） |
| ④ web PDF | `pdftotext -layout -f 2 -l 2` 命中 1 次（修复前 0 次） |
| ⑤ `.text.md` | 命中 1 次 |

## §7 卡目检（`cards/*.png`，2026-12-05 01:12–01:13 重渲染）

- **P2：UND SIE 框内德语提示 + 韩语翻译（三行）齐全，框底留白正常，与 DIE ADVENTSZEIT 框间距 26px；RECHNEN 区与练习 11–28 完整，无压线、无溢出。**
- **P8：练习 113–150 与答案区完整，最小字号 9.75pt，页脚无侵入。**
- P1/P3–P7：本次源码未动（仅 content12.py 改 P2），SVG 由 freeze 8/8 复现、与 round3 已目检版同源，未逐张重检。
