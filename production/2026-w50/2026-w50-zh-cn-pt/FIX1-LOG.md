# FIX1 修复记录 — 2026-W50 zh-cn × pt（2026-12-01）

修复员：W50 zh-cn B 组 fix1。针对 B 组 KIT 收尾（2026-12-01）门禁失败项。
核心 zh-cn 未动；只修本版源码。

## 1. 根因（P8 答案区 E 节塌行，三版同源；本版最重）

- P8 答案区（`af = Flow(..., 1384, 2560, tag="P8-keys")`）共 4 栏、容量 4704 px。
  核心英文注释简短，答案多为 1 行（仅 5 题 2 行），总需 4632 px，余 72 px，末行 y=2535.1。
- 本版葡萄牙语注释译得偏长，15 题答案折成 2 行，总需 4786 px，**超容 82 px**。
- `bslib4.py Flow._fit` 在最后一栏放不下时不报错，而是 `self.y = self.bottom`（2560）
  静默钳制；随后每个 `para(split=False)` 都在同一基线 2560+13.3=2573.3 px（1930.0 pt；
  fitz 段顶 1922.6 pt）起笔——146–150 五题及开放题注六行叠成一团。
  it 超容 21 px（148 起塌）、nl 超容 52 px（148 起塌），机理相同。
- 模拟复现（`scratch-zh-cn-b-fix1/probe_keys2.py`，AST 取注释 + 本版 `wrap()`）：
  修前 pt 需 4786 px、首钳 answer-146；修后需 4632 px，与核心逐字相同，余 72 px，无钳制。

## 2. 源码改动（只缩短译注，不改题面、不改数字、不改字号/行距）

每条改后注均经 `wrap(..., 13.3, 422.5)` 验证为 1 行；其余 5 题 2 行答案（38/85/95/102/103）
与核心相同，保留。

| 位置 | 题 | 旧注 → 新注 |
|---|---|---|
| content12.py ×2（#4、#10） | — | `Os cartões de admissão à pós-graduação abrem por volta de 9 dez.` → `Os cartões da pós-graduação abrem por volta de 9 dez.` |
| content12.py ×2（#13、#18）、content8.py #123 | — | `O grupo etário dos 5–14 anos tem a taxa de positividade mais alta.` → `Os 5–14 anos têm a taxa de positividade mais alta.` |
| content34.py #47 | — | `Depois do Guangdong, o Liaoning joga dois jogos fora seguidos.` → `Depois do Guangdong, o Liaoning joga duas vezes fora.` |
| content56.py #83 | — | `A maior parte da China fica 2–5℃ acima do normal, 30 nov.–9 dez.` → `Quase toda a China, 2–5℃ acima do normal, 30 nov.–9 dez.` |
| content56.py #84 | — | `Depois de 5 dez., a temperatura cai 4–8℃, localmente 10–12℃.` → `Depois de 5 dez., cai 4–8℃, localmente 10–12℃.` |
| content8.py #140 | — | `Depois da Neve Grande, o tempo primeiro aquece, depois arrefece.` → `Depois da Neve Grande, aquece, depois arrefece.` |
| content8.py #145 | — | `Ordem: cartão, depois notícias do Nobel, depois CET-4, depois filme.` → `Ordem: cartão, Nobel, CET-4, filme.` |

## 3. 渲染（串行取锁，全量）

- 锁 `render.lock.d`：2026-12-01T08:40:57Z 取锁（noclobber，token `zh-cn-b-fix1-pt-27385`），
  内存门可用 1192 MB；渲染完 08:43:25Z 校验 owner 后释放。
- `run.py` → `render.py` → `render_pdf.py` → `webpdf.py`，rc 全 0，无 FLOW OVERFLOW /
  HEAD TOO WIDE。`P8 keys flow ends col/y: 3 2535.1`（= 核心值）；`P8 saved, exercises total: 150`。
- `.text.md` 用核心通行导出器（SVG `<text>` 文档顺序，
  `scratch-zh-cn-b-fix1/export-textmd-ed.py`）重导：51,467 字节、3,961 行；
  页脚家具行随之恢复，VOL.7 计数 11（修前 ×3）与核心一致（观察项已顺手修复）。

## 4. 产物（新 SHA）

- print PDF `Lucerna-VOL7-zh-cn-pt.pdf`：20,464,002 字节，8 页；
  SHA-256 `877d338a8941ac4d15b93b9028f8936702b4abb403a6f3202e503e6a39f36f89`
- web PDF `Lucerna-VOL7-zh-cn-pt-web.pdf`：2,607,755 字节（< 7 MB），8 页；
  SHA-256 `d31a116f31f2f2ef9e14a98ce5c7019fbbc37d1f0ba0de2a7316e3cfd9ed4e20`
- `.text.md`：51,467 字节，3,961 行；
  SHA-256 `f6285d89d382db1157060e047886be31d8306f003322e73c74b836f44121acf9`
- ABSTRACT.txt 未变（340 字节，SHA `09f56cca6c7ccd3be9fd620e68f1ade4d029afc43845873e940dc6d9a990d27a`）。
- SVG 哈希（freeze baseline 实测，16 位）：p1 `4ee4606a6e9c4d32`、p2 `ad3e0b52f4595be0`、
  p3 `de7eda9f0b847754`、p4 `481dd257356e5fef`、p5 `73c6a56e64d412b4`、p6 `cf4b767ebe0d7086`、
  p7 `b73aae9719c8b66d`、p8 `02240a3f2e39a9d0`（仅 p8 变：所改注释只印在 P8 答案区）。

## 5. 门禁重跑（2026-12-01，日志 `scratch-zh-cn-b-fix1/logs-fix1/`）

| 门禁 | 结果 |
|---|---|
| freeze baseline 8/8 | ✅ rc=0；edition SVG 跑后哈希不变 |
| freeze diff vs core `--strict-cjk` | ✅ rc=0；新增 CJK 0；新增 Latin 562（修前 571） |
| p8 extract 150/150 | ✅ rc=0，`noted set = 150 of 150 (parse: lines)` |
| p8 compare vs core | ✅ rc=0，`status: CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[]` |
| occlusion audit | ✅ rc=0，**0 flags**（自检 6 类全触发；修前 25 flags） |
| boxtitle 栏头扫查 | ✅ rc=0；53 titles、520 body lines、0 DEFECT、1 OBSERVE（P5 标题右溢 +69.1 px，核心同题 +99.1 px，继承自核心） |
| 栏外溢出扫查 sweep | ✅ rc=0；0 flags |
| print/web 文字层逐字节一致 | ✅ pdftotext 各 49,393 字节、SHA `bfbbe4c35a45597249a00a98181fc4fe3a9ad728d829c102229035ae37425aef`；逐页 token posdiff 0 / msdiff 0 |
| P8 最小字号 | ✅ 最小 9.98 pt，0 处 < 9.75 pt；P8 答案区 316 个文字段 |
| P8 PDF 文字段重叠 | 剩 3 对，均为 `℃` 度数符号与前段框 2.1–2.5 pt 重叠——fitz 段框伪报（真墨盒审计 0 标记），与 B 组收尾裁定一致，非缺陷 |
| SVG 文本 vs print PDF | 6 条缺失，均为刊头字距/多词标题在 PDF 文本提取中的正常拆分（B 组收尾已裁定为伪报），与修前相同 |
| .text.md | ✅ 3,961 行；VOL.7 ×11、VOL.6 ×2、VOL.8 ×4；TO-FILL 5/5/5（SVG/PDF/.text.md 一致） |
| ABSTRACT.txt | ✅ 340 字节，单行，无 ASCII 双引号 |

## 6. 目检（卡面，`qc-crops/`）

- P8 答案区末行（`p8-answers-pt.png`）：141–150 逐行分明，行距 21.5 pt；
  探针实测 146 y=1796.3、147 y=1817.8、148 y=1839.3、149 y=1860.9、150 y=1882.4 pt，
  与核心逐值相同；150 开放题注同行可读，末行距页脚线有清晰间隙。

## 7. 观察项（未改，留待 round1 裁定）

- P7 下期预告框：本版 col3 末端比核心高 29 px（`P7 col3 ends 1708.34`），预告框底
  2608.1，贴住页脚线 2596（框底越线 12 px）。预告文基线 2574.1 在框内、未被线穿过；
  occlusion 0 flags、sweep 0 flags，B 组收尾亦裁定 P7 无标记。属修复范围外（任务只定 it
  修 P7）、修前已存在、非门禁失败，故本次未动；请 round1 目检裁定是否要修
  （修法同 it：把 P7 col3 译注缩短 1 行即可回落至核心值 2579.1）。

## 8. 未做 / 待办

- 未 commit、未 push、未跑 insert.py、未跑 lint --write、未手改 index.json、未发 Discord。
- 本修复**不等于定稿**：仍须另派 round1 全量校对（SOP §8，一整轮零问题才算定稿）。
- 机制遗留（未改共享库，仅记于此）：`Flow._fit` 在末栏放不下时静默钳制 y=bottom，
  是塌行叠字的直接成因；本次修的是超容的内容根因。后续若再出现 FLOW OVERFLOW，
  按 SOP §7 必须处理或看图裁定，不得忽略。
