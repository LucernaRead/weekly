# FIX1-LOG — 2026-w50-es-ko（2026-12-01，proofread-round2 M1 + m1 修复）

依据：`proofread-round2.md`（2026-12-01 02:52，未定稿）：M1（P1 第 4 栏韩语说明行出框 ~33px）+ m1（P3 图注首行出框 ~7px）。
修完不等于定稿：须另派 round3 全量校对（SOP §8 循环规则）。

## 1. 源码核验（两处，前任已改；本轮逐项核对属实，无补改）

- **M1 — `content12.py:94`**：P1 第 4 栏韩语说明行已缩短为
  `다섯 가지 핵심: 숫자 조작 없이, 결과는 이번 호에.`
  （原 `다섯 가지 핵심: 숫자는 지어내지 않고, 결과는 이번 호에.`；含义不变——西语原文
  "Cinco claves, sin números inventados: el resultado se completa en esta edición." 的两分句都在；
  PIL 实测 383.5px（前任，Noto Sans CJK KR 19pt）；本轮同字体复测 388.4px，起 x=1461.5 → 右缘 ~1850px，
  均收进 1862 框内，余量 ≥12px）。
- **m1 — `content34.py:40`**：P3 图注 caption 调用 wrap 宽 CW → CW-8（414.5px）。
  图注文字本身一字未动（核心西班牙语冻结）；重断行后仍为 3 行：
  L1 `El Teatro Real en 1853, fotografiado por`（350.1px）、
  L2 `Charles Clifford. Hoy, el sorteo de El Gordo se`（400.1px PIL，实测约 406px）、
  L3 `celebra allí cada 22 de diciembre.`（289.3px）；credit 两行 wrap 不变；
  行数不变故 cy3 不变、下方版式不动。

## 2. 核心 P3 同款图注核查（只核查，未动核心）

- 核心 es 成品 `production/2026-w50/core-es/La-Lucerna-VOL7.pdf` P3，PyMuPDF 实测（本轮独立复测，
  与前任 05:1x 结论一致）：
  图注首行 `El Teatro Real en 1853, fotografiado por Charles` 14.25pt，
  右缘 1400.2pt = 1866.9px，**超栏缘（1862px）4.9px，与本版改前同一行、同一 bbox、同一超框量**。
- 结论：**核心 P3 同图注同样出框**。核心文件绝未动；列入填数轮核心修复清单（由协调员汇总，
  与核心 P3 该图注的 CW-8 同款重断行一并修）。

## 3. 重渲染（2026-12-01 08:15–08:17 UTC）

- 锁：`render.lock.d` 合规脚本 `render_lock.sh`（noclobber 原子创建、读回验 token、10s 轮询 20 分钟、
  stale 仅 >30 分钟且无 render.py 进程、放锁前验 owner）。
  08:08 取锁时 `fr-de-fix1` 持有（其 PDF 08:10/08:11 已出，锁 08:15:36 释放后本任务取到，
  owner `es-ko-fix1-6922 2026-12-01T08:15:36Z`）；渲染前 `free -m` available 793MB（≥500MB 门），
  磁盘 53G 可用；渲染后立即放锁（`RELEASED es-ko-fix1-6922 2026-12-01T08:15:36Z`）。
- 命令（全量，绝无单跑 content8.py）：
  `tools/venv/bin/python run.py` → `render.py`（内含 webpdf.py）→ `webpdf.py` 显式再跑一次。
- `run.py`：RC=0，TOTAL 150（A2 47 / B1 75 / B2 28；按版 P1 10、P2–P6 各 18、P7 12、P8 38），
  MODELO 99 词，**0 条 FLOW OVERFLOW / HEAD TOO WIDE**，ALL DONE。
- 产物（2026-12-01 08:16–08:17 UTC）：
  - print PDF `La-Lucerna-VOL7-es-ko.pdf`：3,936,770 字节，
    SHA-256 `b4e6a831c93ccb19154ef3336e028d2df42e605e47bd221a951f55ac5f7a3675`
  - web PDF `La-Lucerna-VOL7-es-ko-web.pdf`：672,818 字节，
    SHA-256 `67a5ec82cb8613f8ecdc69c1ffd9c04a2940c221f9b4a9545ea7e1441963515f`
  - `.text.md` 重导（`scratch-es-fanout-C/extract_text2_fanout.py`）：48,816 字节、1,898 行，
    SHA-256 `69e3fe9caac569b82fd960e972a62624aa53bd1dfa136402bfe203330628f1c2`
  - 8 张 `cards/*.png`（1950×2700）随之重生成；8 张 `svg/*.svg` 与渲染前逐字节相同
    （本轮 run.py 重跑与前任 05:17 的 SVG 完全一致；相对 KIT §9 同步值仅 P1、P3 两页变：
    P1 `40b246ee1993`、P3 `e7724ef3d712`，其余 6 页哈希不变）。

## 4. 两处修复实测（新成品，三重验证一致）

- **M1（P1 第 4 栏）**：print PDF PyMuPDF span bbox——末词 ` 결과는이번호에` 右缘 1840.3px，
  句号 `.` 右缘 **1845.0px**（改前 1897.5px，超框 35.5px），**收进 1862 框内，余量 17.0px**；
  像素实测（cards/p1-portada.png，y 1270–1302 带）墨迹最右 x=1842，余量 20px；
  目检：该行完整落在 CINCO CLAVES 米色框内。
- **m1（P3 图注）**：print PDF——L1 `El Teatro Real en 1853, fotografiado por` 右缘 **1795.2px**，
  L2 `Charles Clifford. Hoy, el sorteo de El Gordo se` 右缘 **1845.7px**，
  credit 行 1819.4px，**全部收进 1862 栏内**（改前 L1 1866.9px）；
  像素实测（cards/p3-cultura.png，照片底缘 y=481 已排除）L1 墨迹最右 1798px、L2 1851px；
  目检：`Charles` 的 `s` 不再探出照片右缘，图注三行齐整。
- 旧文 0 残留：`지어내` 在新 SVG / `.text.md` / 双 PDF 文字层均为 0 命中；
  新文 `숫자 조작 없이` 在 `.text.md` 与 print/web 文字层在位（SVG 内为分词 text 节点，PDF 文字层为准）。

## 5. 全部门禁（本轮重渲染后实测）

- **freeze baseline（core-es 代码重跑）**：**8/8 SVGs byte-identical**，核心已发 SVG 未被改动
  （`run_gates_fix1.py --baseline`；P8 亦 8/8——核心 fix3 后 stale 问题已无）。
- **freeze diff（vs 核心已发 SVG）**：rc=0；新增 CJK 3,404 字（韩语讲解层），新增拉丁串 98 条
  （读者语讲解＋答案注释＋重排碎片，预期内）；
  P3 西语重排碎片即本次 m1 断行（旧 3 行移出、新 3 行加入，词句一字未变，见 §1）；
  P1 移除的西语长串 2 条为韩语讲解中引用的西语词重排碎片（`4–7 — diciembre: el escrutinio general` 等），
  西班牙语正文句零移除。**裁定留给 round3**。
- **p8.py extract**：**150/150**（编号 1–150 连续无缺重）。
- **p8.py compare（vs fix3 核心 P8）**：**CLEAN**（missing=[]、extra_count=0、keydiff=[137, 138]，
  翻译题答案本身为译句、按读者语重定向，预期差异，与同步轮一致）。
- **occlusion_audit.py**：自检 OK（6 类 planted 全部触发，clean controls 静默）；**0 flags**。
- **栏头出框扫查（`sweep_text_overflow_fix1.py`）**：**0 flags**（right>1890 或 y>2690）；
  另含韩文音节区宽度实测（Noto Sans CJK KR 19pt）：M1 行 388.4px、右缘 ~1850px，见 §4——
  不只报句号。
- **print/web 文字层**：PyMuPDF 位置排序后逐页比对 8 页全部相同；
  `pdftotext` 各 **49,876 字节、逐字节一致**；均为 8 页。
- **P8 答案最小字号**：PyMuPDF 实测 **10.125 pt**（≥ SOP §1.1 下限 9.75 pt，与核心同值）。
- **TO-FILL**：SVG / `.text.md` / print / web 四处一致，**22 处**；`jugando` 全版 0 命中
  （Q75 同步修复保持）。

## 6. 8 卡目检（本轮新 cards，全看过）

- P1：M1 行收进框内（§4）；其余顶栏/目录/词栏/TO-FILL 框完整，无溢出、重叠、压页脚。
- P2：无溢出；中部留白带为 round2 已记观察项（与核心同版式，不阻塞）。
- P3：图注收进栏内（§4）；EL GORDO 三数据框、¿Y TÚ? 框齐整。
- P4：赛程表 10 行完整，TO-FILL 框完整。
- P5：Q75 桥接句 `동명사(-ando / -iendo)로 문장을 완성하세요. 단, dejar de 뒤에는 부정사가 옵니다.` 在位；
  `75. jugar — dejar de + 부정사` 见 P8 答案区；中部留白带为已知观察项。
- P6：结果表与图表完整，TO-FILL 框完整。
- P7：金句 8 条、诊所、来信、下期预告齐整；祈祷书图与出处在位。
- P8：150 题答案全数印刷，范文 99 词，天鹅钢笔图与出处在位；页脚 `제 8 면／총 8 면` 完整。

## 7. 未做

- 未跑 insert.py、未 commit、未 push、未发 Discord；未动核心任何文件；未预写 TO-FILL；
  `production/volumes.json` 未动；未做校对结论（round3 另派）。
- 门禁日志：`hidden_files/w50/scratch-es-ko-fix1/`（`run-fix1.log`、`render-fix1.log`、
  `webpdf-fix1.log`、`textmd-fix1.log`、`gates-fix1.log`、`gates-ko.json`、
  `gates-fix1-baseline.log`、`freeze-diff-ko.json`、`p8-extract-ko.json`、`p8-compare-ko.json`、
  `occlusion-ko.json`、`sweep-fix1.log`、`svg-hashes-pre.txt`、`svg-hashes-post.txt`、
  `take-lock.log`、`WORKLOG.md`）。
