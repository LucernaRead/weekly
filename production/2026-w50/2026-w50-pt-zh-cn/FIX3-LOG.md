# FIX3-LOG — 2026-w50-pt-zh-cn（M7：`.text.md` 导出丢表格/时间线/目录标签格）

- 版：`2026-w50-pt-zh-cn`（pt 核心 × 简体中文读者），VOL.7，刊期 2026-12-07–2026-12-13
- 修复员：pt-zh-cn fix3，2026-12-01 UTC
- 依据：`proofread-round3.md` §1 M7（中等 1 项，5 处子项）。印刷成品（print/web PDF）round3 零问题，问题只在交付物 `.text.md`；本次未动印品、未重渲染
- 红线遵守：只在 `production/2026-w50/` 与 `hidden_files/w50/scratch-pt-zh-cn-fix3/` 内工作；未重渲染、未改 `.text.md` 以外任何版文件、未跑 insert.py、未 commit、未 push、未发 Discord、未跑 lint --write、未手改 index.json、未取渲染锁；未直接 import 任何 `content*.py`（ regeneration 走 fix2 同款 `export_textmd_fix3.py`，`runpy` 执行版内 content 文件对 stub bslib4）；工作日志均在 `hidden_files/w50/scratch-pt-zh-cn-fix3/`，未用 /tmp
- zh-tw 版同修：见 §6（两版新旧 SHA/字节数/行数/diff）与 §3 各表末行；zh-tw 版目录另存一份内容相同的 `FIX3-LOG.md`（仅版名、SHA、图注文字为繁體）

## 1. 根因（已核实，三条机理，同一导出器）

共享导出工具 `production/2026-w50/core-ko/textmd.py`（fix2 版）。先在 scratch 复现：对 fix2 后 `.text.md`（897 行，SHA `08e1adfb…`）逐项核对 M7 的 5 组——Pág. 0×、SEG 7/TER 8/SEX 18/DOM 13 0×、Sáb 28.11/Sáb 05.12 0×、31 AGO./DEZ./PLN 0×，而 print 文字层与 core-pt `.text.md` 均有。机理：

1. **准入丢格（a/b/d 三组）**：P1 目录、P2 日历、P4 赛程表、P6 时间线均以模块级元组列表（`som`/`times`/`rows`/`steps`）存放、循环逐格印出，导出器只走模块级记录分支的 `is_prose(short_ok=True)`。短标签格全被该测试拦下：`Pág. 2`（6 字 < 7）、徽章 `A2`/`B1`/`B2`/`todos`（无空格短串）、`SEG 7`（5 字）、`Sáb 28.11`（`á` 断开 `[a-zA-Z]{3}`）、`Libertadores`/`Brasileirão`（单字无空格）、`31 AGO.`/`R$ 120`（数字开头被 letter-led guard 拦）、`4,93%`/`2,3%`/`7,4%`/`DEZ.`（短、无空格）。诊断脚本 `diagnose.py` 逐一列出：`som` 丢 14/21、`times` 丢 4/8、`rows` 丢 6/24、`steps` 丢 6/12。
2. **全局去重吃格（c 组）**：通过准入的格（`Qua 02.12`、`Dom 06.12`、`Fórmula 1`）在全局 `seen` 里只留首份——同一日期/赛事合法地标注多行（赛程表 8 行里 `Brasileirão` ×3、`Fórmula 1` ×3、`Qua 02.12` ×2、`Dom 06.12` ×2），后出现的行被当重复丢掉。`Libertadores` 全文 11×（core 版 13×）即由此而来。
3. **斜杠守卫误杀（e 组）**：P6 图表 Fonte 行是 `p.para` 直接调用，本应被采集，但 `is_prose` 的 D7 守卫 `\S/\S` 把 `PLN 24/2026` 里的 `4/2` 当成路径（`assets/x` 类）整行拒掉。全版唯一数字夹斜杠串就是这一处（`grep "[0-9]/[0-9]" content*.py` 仅此一行）。

## 2. 修法（修共享工具本身，非手工贴补）

改 `production/2026-w50/core-ko/textmd.py`（fix2 的修复保留未动）：

- **`is_cell(s)`（新增）**：模块级列表里元组/列表行的每个字符串元素即一个已印出的标签格——行结构本身就是“已印出”的证据，准入只用宽松测试（长度 ≥ 2 + 路径/代码守卫）。短标签、单字格、数字开头值至此全部准入。
- **按行保留（`collect()` 模块级分支重构）**：列表值按顶层元素分行；元组/列表行走 `is_cell` 并标记 `is_cell=True`，去重循环里与 `.ex`/`.match_set` 同理——每行保留一份，不进全局 `seen`（同一日期/赛事可合法标注多行）。非行元素（`semana`/`facts`/`doms` 整句）与 Dict 值保持 fix2 旧路（`is_prose(short_ok=True)` + 全局去重），不动。
- **`_path_slash(s)`（D7 守卫收紧）**：斜杠仅当字母贴着它时才算路径（`assets/x`、`e/ou` 仍拒）；数字夹斜杠（`24/2026`、`1/2`）是印出的内容，放行。`is_prose` 与 `is_exercise_prose` 共用此守卫。
- 再生脚本 `scratch-pt-zh-cn-fix3/export_textmd_fix3.py`（fix2 脚本原样复制，仅改头注）：正文走修好的共享导出器 + `## Answers` 附录走练习登记表（与 fix2 同款流程）。两版再生命令与参数见 §6。
- 影响面核查：改动只放宽“行内格子”与“数字斜杠”两处；其余采集/去重逻辑逐行未动。再生后 diff 为纯新增（§3），无删行、无重复行。


## 3. M7 逐项核验（`verify_fix3.py` → `verify_fix3.log`，140 PASS / 0 FAIL，两版）

新 `.text.md` 两版均为 **971 行**（旧 897 行；diff **+74 行、−0 行**，纯新增 = 37 个恢复格 ×（行 + 空行）；无删行）。以下行号两版相同（两版正文结构一致，仅讲解层字形不同）。

### (a) P1 目录 `Pág. N` + 难度徽章——7 行全部恢复

| 行 | 内容 | print |
|---|---|---|
| L81 / L85 | `Pág. 2` / `A2` | ✓（print `Pág.` 7×） |
| L87 / L91 | `Pág. 3` / `A2→B1` | ✓ |
| L93 / L97 | `Pág. 4` / `B1` | ✓ |
| L99 / L103 | `Pág. 5` / `B1` | ✓ |
| L105 / L109 | `Pág. 6` / `B2` | ✓ |
| L111 / L115 | `Pág. 7` / `A2→B2` | ✓ |
| L117 / L121 | `Pág. 8` / `todos` | ✓ |

顺序与印品一致（页码—标题—徽章逐行交错）。zh-tw 同。

### (b) P2 金钱日历 4 个日期标签——全部恢复

| 标签 | 行号 | print |
|---|---|---|
| `SEG 7` | L209 | ✓ |
| `TER 8` | L213 | ✓ |
| `SEX 18` | L217 | ✓ |
| `DOM 13` | L221 | ✓ |

zh-tw 同（行号相同）。

### (c) P4 足球赛程表 10 格——全部恢复（另见 §5 注）

| 赛程行 | 恢复的格（行号） | .text.md 现计数 |
|---|---|---|
| 行 1 | `Sáb 28.11`（L401）、`Libertadores`（L403） | `Sáb 28.11` 1×；`Libertadores` 全文 11×→**12×** |
| 行 2 | `Brasileirão`（L409） | `Brasileirão` 全文 2×→**5×** |
| 行 3 | `Qua 02.12`（L413）、`Brasileirão`（L415） | `Qua 02.12` 1×→**2×** |
| 行 4 | `Qua 02.12`（L419）、`Brasileirão`（L421） | 同上 |
| 行 5 | `Sex 04.12`（L425，已在位）、`Fórmula 1`（L427，已在位 1 份） | — |
| 行 6 | `Sáb 05.12`（L431）、`Fórmula 1`（L433） | `Sáb 05.12` 0×→**1×**（纯信息损失已补）；`Fórmula 1` 全文 4×→**6×** |
| 行 7 | `Dom 06.12`（L437）、`Fórmula 1`（L439） | `Dom 06.12` 1×→**2×** |
| 行 8 | `Dom 06.12`（L443）、`Copa do Brasil`（L445，已在位 1 份） | — |

10 格计数：`Sáb 28.11` ×1、`Libertadores` ×1、`Brasileirão` ×3、`Qua 02.12` 第 2 行 ×1、`Sáb 05.12` ×1、`Fórmula 1` ×2、`Dom 06.12` 第 2 行 ×1。zh-tw 同（行号相同）。

### (d) P6 时间线 6 个标签——全部恢复

| 标签 | 行号 | print |
|---|---|---|
| `31 AGO.` | L611 | ✓ |
| `4,93%` | L615 | ✓ |
| `2,3%` | L619 | ✓ |
| `R$ 120` | L623 | ✓ |
| `7,4%` | L627 | ✓ |
| `DEZ.` | L631 | ✓ |

zh-tw 同（行号相同）。注：全文计数 4,93% 2×→3×、2,3% 2×→3×、R$ 120 6×→7×、7,4% 5×→6×——正文句与练习题里的同值不受影响，时间线标签各 +1 份在位。

### (e) P6 图表 Fonte 行（含 `PLN 24/2026`）——已恢复

- `.text.md` L647：`Fonte: projeto de Orçamento de 2027 (PLN 24/2026), enviado em 31 de agosto de 2026.`（`PLN` 全文 0×→**1×**；纯信息损失已补）
- print 侧同一行在位 ✓。zh-tw 同（L647）。

## 4. M6 回归核验（全部在位，计数与 FIX2-LOG 一致）

| 子项 | 新行号/计数 | FIX2-LOG 旧值 |
|---|---|---|
| `O TETRA` | L141，1×（行号因 TOC +28 行后移，内容不变） | L113，1× |
| `a taça` | 12×（P4 B 组 L469、P8 F 组 L913） | 12× |
| `a vela` | 14×（P8 F 组 L917） | 14× |
| 5 图注 + 出处行 | L129、305、543、751、947（出处行随行在位） | L101、269、487、677、873 |
| P7 金句页码标注 | 8 条顺序 1/1/2/3/4/5/6/3（L793、799、805、811、817、823、829、835） | 同顺序 |
| P4 B 组 4 词 / P8 F 组 4 词 | 齐全（`o rebaixamento`/`a rodada`/`o piloto`/`a taça`；`a taça`/`o 13º salário`/`a vela`/`o rebaixamento`） | 齐全 |
| 附录 Answers | 150 条（L955 起），1–149 与 P8 SVG 答案键逐键一致（`p8.py extract` 比对，mismatches=[]），150 为写作题注 `✓ …` | 同 |


## 5. 同机理附带恢复与 core 版计数差异说明

- **图表年份格（同机理，非 M7 列举）**：P6 柱状图年份标签 `2026`（L641）、`2027`（L643）随同一修法恢复——二者是 `sal` 行的第 0 格，印品上有、core-pt `.text.md` 亦有（L701/705）。diff 里除 M7 的 34 格 + Fonte 行 1 格外，仅此 2 格，无其他新增。
- **赛程表 `Copa do Brasil` 格**：未新增——该格在 fix2 版已以 1 份在位（L445，行 8 唯一出现），本次按行保留仍为 1 份，无重复。
- **`Libertadores` 12× vs core 版 13×**：差 1 份不是本版丢失。core 的第 13 份是 P7 金句 gloss `O tetra da Libertadores.`（core-pt `content7.py:116` 记录第 2 元）；简/繁版同一位置的 gloss 是讲解层中文（`解放者杯第四冠。`/`解放者盃第四冠。`），印品亦无此葡语串。本版 12× = 印品文字层 12× = 源码字面 12 处，齐全。
- **`Brasileirão` 5× / `Fórmula 1` 6× vs core 版 6×/7×**：各差 1 份，均不是本版丢失——core 多出的 1 份来自 core 独有的行：`Brasileirão` 是 P7 金句 gloss `A última rodada do Brasileirão. (Página 4)`（简/繁版同位置 gloss 为中文 `巴甲最后一轮。`）；`Fórmula 1` 是 core 独有的词汇边栏行 `Nota — cair — … piloto — quem dirige o carro de Fórmula 1 …`（简/繁版 `content34.py` 无此串；本版同义配对词 `quem dirige o carro de Fórmula 1` 在 L477 在位）。本版计数 = 印品 = 源码，齐全。
- **未修项**：round3 §2 两项核心级问题（R3-n1 复仇者 17→16 日；core-pt `.text.md` 6 行错配）按任务书不列为本版问题，本次未动，由填数轮统一处理。

## 6. 产物 SHA（fix3 未动印刷成品，print/web 与 FIX2-LOG 一致）

再生命令（`export_textmd_fix3.py`，`tools/venv/bin/python`）：

- cn：`export_textmd_fix3.py /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-pt-zh-cn 2026-w50-pt-zh-cn "写作" "A Lucerna 葡萄牙语周报 VOL.7（2026-W50，2026年12月7–13日）"`
- tw：`export_textmd_fix3.py /home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-pt-zh-tw 2026-w50-pt-zh-tw "寫作" "A Lucerna 葡萄牙語週報 VOL.7（2026-W50，2026年12月7–13日）"`

再生前旧版已备份至 `hidden_files/w50/scratch-pt-zh-cn-fix3/2026-w50-pt-zh-{cn,tw}.text.md.orig`。

| 文件 | 尺寸 | 行数 | SHA-256 |
|---|---|---|---|
| cn print `A-Lucerna-VOL7.pdf`（未变） | 15,370,112 B | — | `82101c28fbeaddc16dab87a2ac11d1adac573dafa49480e381f05cf2f578962f` |
| cn web `2026-w50-pt-zh-cn.web.pdf`（未变） | 1,415,084 B | — | `fa7775f09856cdd2dc32ae994bb41303ac31144d46d168d6c6233716a5587dc9` |
| cn `.text.md`（旧，fix2） | 36,097 B | 897 | `08e1adfb938ac777f19f8ec79a03e4bde4eb01d2ae06cbbb3122c84988cd6372` |
| cn `.text.md`（新，fix3） | 36,497 B | 971 | `46aebc3fde1fd198f50c208a127992dea1d8cfd057151f3237888d8888a5274a` |
| tw print `A-Lucerna-VOL7.pdf`（未变） | 15,427,810 B | — | `1688529fcbb7c35c1b4154760dc187d813e80d9a16f4b4bbf39f39dac3d57676` |
| tw web `2026-w50-pt-zh-tw.web.pdf`（未变） | 1,522,091 B | — | `c26e98223066dc262e467c60eb7e1ae826817a398c61ac331ebbf79742f8002a` |
| tw `.text.md`（旧，fix2） | 36,091 B | 897 | `3f04585868a024930f827dac80d63868834fcd9e7178ad40b34987d34d0c0cb0` |
| tw `.text.md`（新，fix3） | 36,491 B | 971 | `0a14101d41365a3f8d5e0c8a381765702e026b80ba6d845d6bd1bccd34623c47` |

两版 diff 均为 **+74 行、−0 行**（纯新增）；新增内容逐行核对见 §3–§5，无删行、无重复行。zh-tw 版 M7 五组恢复计数与行号与简体版完全相同（§3 各表；verify 日志两版各 70 PASS）。

## 7. 结论

M7 5 组子项（P1 目录 7 行页码 + 徽章、P2 日历 4 日期标签、P4 赛程表 10 格、P6 时间线 6 标签、P6 图表 Fonte 行含 `PLN 24/2026`）逐项核验全部恢复在位，`Sáb 05.12` 与 `PLN 24/2026` 两处纯信息损失已补；M6 全部回归无回退；附录 150 条与 P8 SVG 逐键一致；印刷成品未动。fix3 完成，待协调员按 SOP §8 安排第 4 轮全量校对（重点复核本日志 §3 的 5 个子项 + M6 回归）。
