# FIX1-LOG — es-nl P1 两框题出框修正（2026-12-01）

缺陷来源：proofread round3（`proofread-round3.md`）发现 P1 两框题出框
（与 es-ko M1 同类同位置）：D1「Om de week te begrijpen」出框 +25.3px、
D2「In dit nummer」出框 +21.7px（框右缘 1862）。

## 源码改动（仅 `content12.py`，荷兰语讲解层；西班牙语正文一字未动）

- D1（:78）：`Vijf aandachtspunten　Om de week te begrijpen` 19pt
  → `Vijf aandachtspunten　De week begrijpen` 19pt（去 `Om … te`，含义不变）。
  PIL 实测 advance 370.8px，ink 右缘 ≈1832，余量 ≈30px（改前 ink 1887.3，+25.3px）。
- D2（:99）：`EN ESTA EDICIÓN　In dit nummer` 24pt
  → `EN ESTA EDICIÓN　Dit nummer` 23pt（去 `In ` + 降 1pt，含义不变）。
  PIL 实测 advance 379.6px，ink 右缘 ≈1841，余量 ≈21px（改前 ink 1883.7，+21.7px；
  24pt 下 `Dit nummer` 余量仅 4.5px，故降至 23pt 以对齐核心同位置 22px 余量）。
- 测量方法：版内自带 `svglib.text_w`（与 boxtitle_check 同款字体/字号数学）；
  改前实测与 round3 报告的 ink 值吻合（D1 1887.2 vs 1887.3；D2 1884.1 vs 1883.7），
  误差 ±1px 以内。见 `scratch-es-nl-fix1/measure_candidates.py`。
- 旧串仅存于两行尾注释与 `proofread-round3.md` 缺陷记录；`p.text` 实参旧串 0 命中。

## 渲染经过（第四轮 fix1d，2026-12-01 16:33–16:35 UTC）

- 前三轮（fix1/fix1b/fix1c）均 20 分钟取锁超时停手，产物未动；
  本轮锁空闲，`wait-and-render-fix1b.sh` 16:33:52Z 立即取锁
  （token `[es-nl-fix1b 2026-12-01T16:33:52Z pid 9087]`），16:34:55Z 释放。
- `run.py` rc=0：TOTAL 150，无 FLOW OVERFLOW / HEAD TOO WIDE；
  `render.py` rc=0；`webpdf.py` 显式 rc=0；`dump_reg.py` rc=0。
  渲染前内存 available 843MB（≥500MB 门）。
- 仅 P1 SVG 变化（其余 7 张逐字节一致，见 §最终文件）。

## `.text.md` 重导

- `scratch-es-sync-B/extract_text2_syncB.py` 重导后与已交文件 diff 恰为两行：
  第 25 行 D1、第 93 行 D2；其余 1,932 行逐字一致。已替换。

## 门禁（对照 fix1 后核心 `core-es/svg`；日志 `scratch-es-nl-fix1/gates-fix1.log`）

- `p8.py extract --p8 … --total 150`：**150/150**，编号 1–150 连续无缺重。
- `p8.py compare`：**CLEAN**（missing=[]、extra_count=0、uncertain=[]、
  keydiff=[137, 138]，翻译题，与 sync-B 四版一致，属 informational）。
- `freeze.py diff`：rc=0；新增 CJK 字符 8，全部为全角空格 U+3000（家具分隔符）；
  新增 Latin 字符串 447（荷兰语讲解层）；P1 新增串含新 D1/D2 两条。
- `occlusion_audit.py`：自检 OK（6 类 planted 全部触发）；**0 flags**。
- `boxtitle_check.py`：27 titles、271 body lines、**0 DEFECT**、1 OBSERVE
  （P2 `EL PUENTE, COMUNIDAD A COMUNIDAD` over +102.5px，inherited from core，
  fix1 未动，与 sync-B 一致）。
- `spill_sweep.py`：29 boxes、80 candidates、**1 SPILL**、79 OBSERVE。
  该 1 SPILL 已裁图裁定为误报：P1 col-3 底框 `BREVES` 末行
  `Muñoz Machado? (Página 3)`（baseline y=2300.4，框底 2290）——核心层原文，
  核心 `core-es/svg/p1-portada.svg` 同坐标同文，fix1 未动；目检
  （`scratch-es-nl-fix1/spill-crop-p1-col3-bottom.png`）字形完整可读，
  无遮挡、无裁切、无压线，仅末行贴框底边；框无可见边框线，墨迹顶越框底约 7px
  即触发工具阈值。属既有核心紧排版，非 fix1 回归，不阻塞。
- print/web PDF 文字层：各 107,847 字节，**逐字节一致**。
- P8 最小字号：10.125 pt（PyMuPDF 实测 print PDF P8 全部 391 个 span；
  0 个 span <9.75 pt；SOP §1.1 下限 9.75 pt，与核心同值）。
- registry：TOTAL 150，编号 1–150 连续。
- `.text.md`：47,546 字节，1,934 行；TO-FILL 22 处（与 sync-B 一致，未变）；
  CJK 表意/音节字符 0；U+3000 计 102；旧 D1/D2 串 0 命中，新串各 1 命中；
  `jugando` 0 命中、`75. jugar` 在；旧 C-1 `el 16 y el 17` 0 命中、
  新 C-1 `del 15 al 17` 1 命中。
- `pixel_check_fix1.py`（P1 PNG 两波段 x>1862 墨点复核）：D1 0 个、D2 0 个，
  **PASS**（cream 右缘 1861）。另目检 D1/D2 裁图
  （`scratch-es-nl-fix1/d1d2-crop.png`）：两串均在框内、右缘留白清晰。
- 注：`run_gates_fix1.sh` 原版两处有 CLI/ heredoc 缺陷，已绕过并如实记录——
  (1) p8/freeze 三行用的旧位置参数被新版 argparse 拒绝（rc=2），
  已按 `--help` 所示关键字参数重跑，结论如上；
  (2) 两段 `python - … | tee <<EOF` 把 heredoc 喂给了 tee 而非 python，
  致 python 空等 stdin 挂起，已 kill 挂起进程（P8 字号与 registry 两步），
  改用脚本文件（`p8min.py`、`regcheck.py`）重跑，结论如上。
  脚本本身未改，供后人修。

## 最终文件（2026-12-01 16:35 UTC 实测值）

- `La-Lucerna-VOL7-es-nl.pdf`（print）：2,095,991 字节，
  SHA-256 4c7f85d38cc9847991764c5707da2024d7edd3f0726240442e0ed2addd78a0e0
- `La-Lucerna-VOL7-es-nl-web.pdf`（web）：401,097 字节，
  SHA-256 aa7f4d2eab3bd3c6f78f5e79fef85fe928d708b536c79010dce210a912d77bcb
- `2026-w50-es-nl.text.md`：47,546 字节，
  SHA-256 8932a5cc388ed93d1f220f6ad7bb70e48657d82756b6f0403c74de4da0a4086d
- `registry.json`：SHA-256 f4df1a4ccb159d6915ff32e541de37405a151ceda83346598dd10187de6ec5af
- SVG 哈希：P1 3851bb5ce9cd42f7、P2 0a038906e89e0e24、P3 efbeb1c8d15fd959、
  P4 ccf70680480a8fbe、P5 c06268118847fe9b、P6 e44c6c67ff30c62c、
  P7 355f1a40d99720c8、P8 5aa741a2d3d1f7d7（仅 P1 变化）。

## 待办

- round4 独立校对另派（本轮为渲染员 fix1d，不做校对结论）。
- 无 commit/push/insert/lint --write/index.json 手改；无其他周改动；未发 Discord。
