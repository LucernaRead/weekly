# FIX4-LOG — 2026-w50-pt-zh-tw（M8：`.text.md` 導出丟 P1 頭條詞注欄 + P7 三條中文語法講解）

- 版：`2026-w50-pt-zh-tw`（pt 核心 × 繁體中文讀者），VOL.7，刊期 2026-12-07–2026-12-13
- 修復員：pt-zh-tw fix4，2026-12-01 UTC
- 依據：`proofread-round4.md` §1 M8（中等 1 項，2 處子項，簡體版校對報告；繁體版同病同修）。印刷成品（print/web PDF）零問題，問題只在交付物 `.text.md`；本次未動印品、未重渲染
- 紅線遵守：只在 `production/2026-w50/` 與 `hidden_files/w50/scratch-pt-zh-cn-fix4/` 內工作；未重渲染、未改 `.text.md` 以外任何版文件、未跑 insert.py、未 commit、未 push、未發 Discord、未跑 lint --write、未手改 index.json、未取渲染鎖；未直接 import 任何 `content*.py`（regeneration 走 fix3 同款 `export_textmd_fix4.py`，`runpy` 執行版內 content 文件對 stub bslib4）；未碰 M9（P4「另一模擬器」三數）與 R3-n1、core-pt `.text.md` 6 行錯配；工作日誌均在 `hidden_files/w50/scratch-pt-zh-cn-fix4/`，未用 /tmp
- 簡體版同修：見 §6（兩版新舊 SHA、字節數、行數、diff）與 §3 各表末行；簡體版目錄另存一份內容相同的 `FIX4-LOG.md`（僅版名、SHA、圖注文字為簡體）

## 1. 根因（已核实，同一导出器，`Flow.bridge` 调用点未列入白名单）

共享导出工具 `production/2026-w50/core-ko/textmd.py`（fix3 版）。M8 的 4 行全部是 `Flow.bridge(s)` 调用——`bslib4.py:156` 的 `bridge` 直接委托 `self.para`，即已印出的灰色桥接行，但导出器的 `CALL_ARGS` 白名单里没有任何 `bridge` 条目：

| 调用点 | 源码 | 印品 |
|---|---|---|
| P1 頭條尾隨詞注行 | `content12.py:42` `f.bridge("título — 冠軍的獎賞 · taça — 冠軍獎盃 · pênalti — 十二碼 · jogo único — 單場決出冠軍。")` | `p1-capa.svg` y=1531–1561 在位；print 文字層 3 個中文釋義各 1× |
| P7 A2 欄中文講解 | `content7.py:19` `a.bridge("說第十三薪，用 «em» 加日期…")` | `p7-lingua.svg` y=627–687 在位；print 文字層 1× |
| P7 B1 欄中文講解 | `content7.py:36` `b.bridge("講蒙特維多決賽用完成過去式…")` | 同上；print 文字層 1× |
| P7 B2 欄中文講解 | `content7.py:52` `c.bridge("«quando」「se」「quem」後面用虛擬式未來式…")` | 同上；print 文字層 1× |

与 M6/M7 同族（fix2 的 `caption`/练习项、fix3 的模块级行格子，都是“已印出但白名单漏列”的调用点），但调用点不同：前两轮修的是 `caption` 函数与模块级列表行，本轮是 `Flow.bridge` 方法。

**未修的同名調用（有意保留）：** `e.bridge`（16 處，`content12/34/56.py` 的練習指令頭，如“讀第 2 版文章，選出正確答案。”）**不**列入白名單——練習指令頭不導出是既有導出格式（proofread-round4 §7.4），新 `.text.md` 核驗 0×（見 §3 末）。`content8.py:108` 的 `f.bridge(f"…{NWORDS}…")` 是 f-string，AST 收集器取不到常量，本次不動（不屬 M8；改動 JoinedStr 收集會擴大影響面）。

## 2. 修法（修共享工具本身，非手工贴补）

改 `production/2026-w50/core-ko/textmd.py`（fix2/fix3 的修复保留未动）：

- **`CALL_ARGS` 新增**：`("f", "bridge"): [0]`、`("a", "bridge"): [0]`、`("b", "bridge"): [0]`、`("c", "bridge"): [0]`。按 F8 先例逐 receiver 列出，不按方法名統收——`("e", "bridge")` 仍排除在外，`("af", "bridge")` 不存在。`bridge` 字符串含 CJK，走 `is_prose` 的 CJK 分支准入；`is_prose` 的路徑/代碼守衛照舊。
- **影響面核查**：新增的 4 個調用點在兩版中文版裡各對應恰好 4 行常量（P1 詞注行 + P7 三欄講解行；f-string 那行不產常量）。干跑 body diff 先驗：相對 fix3 版 body 恰為 **+8 行（4 行內容 + 4 行空行）、−0 行**，無其他新增。
- 再生脚本 `scratch-pt-zh-cn-fix4/export_textmd_fix4.py`（fix3 脚本原样复制，仅改头注）：正文走修好的共享导出器 + `## Answers` 附录走练习登记表（与 fix2/fix3 同款流程）。两版再生命令与参数见 §6。

## 3. M8 逐项核验（`verify_fix4.py` → `verify_fix4.log`，两版各 68 PASS / 0 FAIL）

新 `.text.md` 两版均为 **979 行**（旧 971 行；diff **+8 行、−0 行**，纯新增 = 4 行恢复内容 + 4 行空行；无删行、无重复行）。以下行号两版相同（两版正文结构一致，仅讲解层字形不同）。

### (a) P1 头条词注栏——整行恢复（L37）

| 内容 | 行号 | print |
|---|---|---|
| `título — 冠軍的獎賞 · taça — 冠軍獎盃 · pênalti — 十二碼 · jogo único — 單場決出冠軍。` | L37 | 3 個中文釋義各 1× ✓ |
| `冠軍的獎賞` / `十二碼` / `單場決出冠軍` | 各 1× | ✓ |

位置在頭條正文末尾、“A SEMANA EM NÚMEROS”之前，與印品版式一致。簡體版同行：`título — 冠军头衔 · taça — 冠军奖杯 · pênalti — 11 米点球 · jogo único — 单场决出冠军。`（`冠军头衔` / `11 米点球` / `单场决出冠军` 各 1×；print 文字層各 1×）。

### (b) P7 三条中文语法讲解——全部恢复

| 栏 | 内容（首句） | 行号 | print |
|---|---|---|---|
| A2 | `說第十三薪，用 «em» 加日期（«em 18 de dezembro»），說星期幾用 «na sexta, 18»；動詞 «cair» 和詞 «parcela» 也要會用。` | L717 | 1× ✓ |
| B1 | `講蒙特維多決賽用完成過去式：vencer、marcar、empatar 的過去式，單數和複數。` | L733 | 1× ✓ |
| B2 | `«quando」「se」「quem」後面用虛擬式未來式：chegar、ganhar、for、tiver。縮合符 «à» 標時間：«às 21h30»。` | L749 | 1× ✓ |

每行均在其欄講解正文之後、練習題之前，與印品版式一致。簡體版同行：A2 `说第十三薪，用 «em» 加日期…`（L717）、B1 `讲蒙得维的亚决赛用完成过去时…`（L733）、B2 `«quando」「se」「quem」后面用虚拟式将来时…`（L749）；print 文字層各 1×。

**計數說明（非差異）：** print 文字層“虛擬式未來式”為 4×、`.text.md` 為 1×——其餘 3 處是 P8 印刷答案簡析（109–112 題注），附錄按設計只給鍵、無簡析（proofread-round4 §7.3），不屬 M8 損失。M8(b) 的 B2 橋接行本身雙側各 1×，一致。

**e.bridge 指令頭仍排除：** “讀第 2 版文章，選出正確答案。”等 16 條指令頭在新 `.text.md` 中仍為 0×（簡體版“读第 2 版文章…”同），既有格式未變。

## 4. M7 回归核验（全部在位，计数与 FIX3-LOG 一致，行号按插入点后移）

| 子项 | 新行号/计数 | FIX3-LOG 旧值 |
|---|---|---|
| (a) P1 目录 `Pág. 2–8` + 难度徽章 | `Pág. N` 各 1×（L81–L121 区间不变，P1 词注行在其后）；徽章 A2/A2→B1/B1/B1/B2/A2→B2/todos 齐全 | 同 |
| (b) P2 日历 SEG 7 / TER 8 / SEX 18 / DOM 13 | 各 1×（L209/213/217/221 区间，+2 行后移） | 同 |
| (c) P4 赛程表 | `Sáb 28.11` 1×、`Libertadores` 12×、`Brasileirão` 5×、`Qua 02.12` 2×、`Sáb 05.12` 1×、`Fórmula 1` 6×、`Dom 06.12` 2× | 同 |
| (d) P6 时间线 | `31 AGO.` / `4,93%` 3× / `2,3%` 3× / `R$ 120` 7× / `7,4%` 6× / `DEZ.` | 同 |
| (e) P6 图表 Fonte 行 | L649（fix3 L647，P1 词注行 +2 行后移）：`Fonte: projeto de Orçamento de 2027 (PLN 24/2026), enviado em 31 de agosto de 2026.`；`PLN` 1× | L647 |

## 5. M6 回归核验（全部在位，计数与 FIX2/FIX3-LOG 一致）

| 子项 | 新行号/计数 | FIX3-LOG 旧值 |
|---|---|---|
| `O TETRA` | L143，1×（P1 词注行 +2 行后移） | L141，1× |
| `a taça` | 12× | 12× |
| `a vela` | 14× | 14× |
| 5 圖注 + 出處行 | L133（Luis Dantas）、L309（Honthorst）、L547（Gary Todd）、L759（卡蒙斯《盧濟塔尼亞人之歌》初版，1572 年）、L957（Ferrigno） | L131、307、545、751、949（注：FIX3-LOG“Camões 1572”指中文圖注行本身，拉丁串 `Camões` 從未在 .text.md 出現過；新舊兩版該行逐字一致） |
| P7 金句页码标注 | 8 条顺序 1/1/2/3/4/5/6/3（L801、807、813、819、825、831、837、843） | L793–835，同顺序 |
| P4 B 组 4 词 / P8 F 组 4 词 | 齐全 | 齐全 |
| 附录 Answers | 150 条（1–150 连续有序，逐号解析验证通过），1–149 与 P8 SVG 答案键逐键一致（fix3 已验，本次附录由同一登记表流程重建，编号断言 1–150 通过） | 同 |

## 6. 产物 SHA（fix4 未动印刷成品，print/web 与 FIX2/FIX3-LOG 一致）

再生命令（`export_textmd_fix4.py`，`tools/venv/bin/python`）：

- cn：`export_textmd_fix4.py /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-pt-zh-cn 2026-w50-pt-zh-cn "写作" "A Lucerna 葡萄牙语周报 VOL.7（2026-W50，2026年12月7–13日）"`
- tw：`export_textmd_fix4.py /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-pt-zh-tw 2026-w50-pt-zh-tw "寫作" "A Lucerna 葡萄牙語週報 VOL.7（2026-W50，2026年12月7–13日）"`

再生前旧版已备份至 `hidden_files/w50/scratch-pt-zh-cn-fix4/2026-w50-pt-zh-{cn,tw}.text.md.orig`。

| 文件 | 尺寸 | 行数 | SHA-256 |
|---|---|---|---|
| cn print `A-Lucerna-VOL7.pdf`（未变） | 15,370,112 B | — | `82101c28fbeaddc16dab87a2ac11d1adac573dafa49480e381f05cf2f578962f` |
| cn web `2026-w50-pt-zh-cn.web.pdf`（未变） | 1,415,084 B | — | `fa7775f09856cdd2dc32ae994bb41303ac31144d46d168d6c6233716a5587dc9` |
| cn `.text.md`（旧，fix3） | 36,497 B | 971 | `46aebc3fde1fd198f50c208a127992dea1d8cfd057151f3237888d8888a5274a` |
| cn `.text.md`（新，fix4） | 37,018 B | 979 | `41c164e373388c9a78ee6239f89c7909ba778903ca71243f01838d1da14f8b9f` |
| tw print `A-Lucerna-VOL7.pdf`（未变） | 15,427,810 B | — | `1688529fcbb7c35c1b4154760dc187d813e80d9a16f4b4bbf39f39dac3d57676` |
| tw web `2026-w50-pt-zh-tw.web.pdf`（未变） | 1,522,091 B | — | `c26e98223066dc262e467c60eb7e1ae826817a398c61ac331ebbf79742f8002a` |
| tw `.text.md`（旧，fix3） | 36,491 B | 971 | `0a14101d41365a3f8d5e0c8a381765702e026b80ba6d845d6bd1bccd34623c47` |
| tw `.text.md`（新，fix4） | 37,009 B | 979 | `f64eeb6d52470bd971e57eb18de03cb8b5cab1530e39a1c49e47a2bd9956cbd4` |

两版 diff 均为 **+8 行、−0 行**（纯新增）；新增内容逐行核对见 §3–§5，无删行、无重复行。zh-tw 版 M8 两子项恢复行号与简体版完全相同（§3 各表；verify 日志两版各 68 PASS）。

## 7. 未修项

- **M9**（P4“另一模拟器”三数无具名来源，核心层正文）：按任务书不修，已列入填数轮核心修复清单，与 R3-n1 打包。本次未动。
- **R3-n1**（复仇者上映日 17→16 日）与 **core-pt `.text.md` 6 行错配**：核心级问题，由填数轮统一处理，本次未动。
- `content8.py:108` 的 f-string `f.bridge`（P8 写作题注）本次未修（见 §1）；其内容不在 M8 之列。

## 8. 结论

M8 两子项（P1 头条词注栏 3 个中文释义 + P7 三条中文语法讲解）逐项核验全部恢复在位，print 侧逐项一致；M7 五组与 M6 全部回归无回退；附录 150 条连续有序；印刷成品未动。fix4 完成，待协调员按 SOP §8 安排第 5 轮全量校对（重点复核本日志 §3 的 M8 两子项 + M7 五组 + M6 回归）。
